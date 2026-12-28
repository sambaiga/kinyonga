from pathlib import Path

import pytest

from kinyonga.siteaudit import audit_page, audit_site, audit_styles, clean_page, clean_site, site_settings

GOOD = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Home</title>
<meta name="viewport" content="width=device-width">
<meta name="description" content="A page of the site, long enough to be a description.">
<meta property="og:image" content="https://me.github.io/site/images/social.png">
<link rel="canonical" href="https://me.github.io/site/">
<link rel="stylesheet" href="site_libs/style.css">
</head><body><h1>Home</h1><h2>Part</h2>
<a href="about.html">About</a> <a href="blog/">Blog</a>
<a href="https://example.org/" target="_blank"
 rel="noopener">Out</a>
<img src="images/a.png" alt="A chart"><p>{padding}</p></body></html>"""


def write_site(folder: Path, page: str = GOOD) -> Path:
    (folder / "blog").mkdir(parents=True)
    (folder / "site_libs").mkdir()
    (folder / "site_libs" / "style.css").write_text("body{color:#000}", encoding="utf-8")
    (folder / "index.html").write_text(page.replace("{padding}", "x" * 700), encoding="utf-8")
    (folder / "about.html").write_text(GOOD.replace("{padding}", "y" * 700), encoding="utf-8")
    nested = GOOD.replace("{padding}", "z" * 700).replace('href="about.html"', 'href="../about.html"')
    (folder / "blog" / "index.html").write_text(nested.replace('href="blog/"', 'href="./"'), encoding="utf-8")
    for name in ("404.html", "robots.txt", "sitemap.xml", "search.json"):
        (folder / name).write_text(
            GOOD.replace("{padding}", "q" * 700) if name == "404.html" else "x", encoding="utf-8"
        )
    return folder


def test_clean_page_gives_inline_icons_empty_alt_and_drops_the_navbar_button_role():
    html = '<img src="data:image/svg+xml;base64,AAA"><button class="navbar-toggler collapsed" role="menu">'
    cleaned = clean_page(html)
    assert '<img alt="" src="data:image/svg+xml;base64,AAA">' in cleaned
    assert 'role="menu"' not in cleaned
    assert clean_page('<img src="a.png" alt="A">') == '<img src="a.png" alt="A">'  # a real image is never touched
    card = clean_page('<img loading="lazy" src="a.svg" class="thumbnail-image card-img"/>')
    assert 'alt=""' in card  # the picture of a listing card is decorative
    assert clean_page('<img src="photo.png" class="figure-img">') == '<img src="photo.png" class="figure-img">'


def test_clean_site_removes_the_google_font_import_and_reports_what_changed(tmp_path: Path):
    sheet = tmp_path / "site_libs" / "bootstrap.css"
    sheet.parent.mkdir()
    sheet.write_text('@import url("https://fonts.googleapis.com/css2?family=Lato&display=swap");body{margin:0}')
    changed = clean_site(tmp_path)
    assert changed == [sheet]
    assert sheet.read_text() == "body{margin:0}"
    assert clean_site(tmp_path) == []  # a second pass has nothing to do
    assert audit_styles(tmp_path) == []


def test_a_stylesheet_that_imports_from_a_third_party_is_an_error(tmp_path: Path):
    sheet = tmp_path / "x.css"
    sheet.write_text('@import "https://cdn.example.org/font.css";')
    assert audit_styles(tmp_path) == ["x.css: imports from a third party"]


def test_a_good_site_passes_the_audit(tmp_path: Path):
    errors, warnings = audit_site(write_site(tmp_path), "https://me.github.io/site")
    assert errors == []
    assert warnings == []


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        ('<html lang="en">', "<html>", "no lang attribute"),
        ("<title>Home</title>", "<title> </title>", "empty <title>"),
        ('<link rel="canonical" href="https://me.github.io/site/">', "", "no canonical link"),
        ('<meta property="og:image" content="https://me.github.io/site/images/social.png">', "", "no og:image"),
        ("<h1>Home</h1>", "<h1>Home</h1><h1>Again</h1>", "2 headings of level one"),
        ('alt="A chart"', "", "image(s) without an alt attribute"),
        ('rel="noopener"', "", "without rel=noopener"),
        ('href="about.html"', 'href="missing.html"', "broken internal link"),
        ("site_libs/style.css", "https://fonts.example.org/a.css", "third-party hosts"),
    ],
)
def test_each_basic_fault_is_reported_on_the_page(tmp_path: Path, old: str, new: str, message: str):
    write_site(tmp_path, GOOD.replace(old, new))
    errors, _ = audit_page(tmp_path, tmp_path / "index.html", "me.github.io")
    assert any(message in error for error in errors), errors


def test_a_skipped_heading_level_and_a_link_without_text_are_warnings_not_errors(tmp_path: Path):
    write_site(tmp_path, GOOD.replace("<h2>Part</h2>", "<h4>Part</h4>").replace(">Blog<", "><"))
    errors, warnings = audit_page(tmp_path, tmp_path / "index.html", "me.github.io")
    assert errors == []
    assert "a heading level is skipped" in warnings
    assert any("without text or a label" in warning for warning in warnings)


def test_the_files_that_search_engines_expect_must_exist(tmp_path: Path):
    write_site(tmp_path)
    (tmp_path / "sitemap.xml").unlink()
    errors, _ = audit_site(tmp_path, "https://me.github.io/site")
    assert errors == ["sitemap.xml is missing"]


def test_an_empty_folder_has_no_page_and_the_settings_come_from_quarto_yml(tmp_path: Path):
    errors, _ = audit_site(tmp_path)
    assert "no page was found" in errors
    (tmp_path / "_quarto.yml").write_text(
        "project:\n  output-dir: out\nwebsite:\n  site-url: https://me.github.io/site\n", encoding="utf-8"
    )
    assert site_settings(tmp_path) == (tmp_path / "out", "https://me.github.io/site")
    (tmp_path / "_quarto.yml").write_text("project:\n  type: website\n", encoding="utf-8")
    assert site_settings(tmp_path) == (tmp_path / "rendered_output", "")


def test_a_link_carrying_the_site_path_is_checked_against_the_site_folder(tmp_path: Path):
    write_site(tmp_path)
    page = GOOD.replace('href="about.html"', 'href="/site/about.html"').replace("{padding}", "p" * 700)
    (tmp_path / "404.html").write_text(page, encoding="utf-8")
    errors, _ = audit_page(tmp_path, tmp_path / "404.html", "me.github.io", "/site")
    assert errors == []
    errors, _ = audit_page(tmp_path, tmp_path / "404.html", "me.github.io", "")
    assert any("broken internal link" in error for error in errors)


def test_an_image_inside_a_link_names_the_link(tmp_path: Path):
    write_site(tmp_path, GOOD.replace(">About<", '><img src="images/a.png" alt="Home">'))
    _, warnings = audit_page(tmp_path, tmp_path / "index.html", "me.github.io")
    assert not any("without text or a label" in warning for warning in warnings)


def _project(tmp_path: Path) -> Path:
    (tmp_path / "_quarto.yml").write_text(
        "project:\n  output-dir: out\nwebsite:\n  site-url: https://me.github.io/site\n", encoding="utf-8"
    )
    write_site(tmp_path / "out")
    return tmp_path


def test_the_site_audit_command_reports_a_good_site_and_returns_zero(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    from kinyonga.sync import main

    assert main(["site-audit", "--project", str(_project(tmp_path))]) == 0
    assert "site audit passed" in capsys.readouterr().out


def test_the_site_audit_command_prints_each_error_and_returns_one(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    from kinyonga.sync import main

    project = _project(tmp_path)
    (project / "out" / "robots.txt").unlink()
    assert main(["site-audit", "--project", str(project)]) == 1
    captured = capsys.readouterr()
    assert "robots.txt is missing" in captured.err
    assert "1 error(s)" in captured.out


def test_the_site_audit_command_prints_warnings(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    from kinyonga.sync import main

    project = _project(tmp_path)
    page = project / "out" / "about.html"
    page.write_text(page.read_text(encoding="utf-8").replace("<h2>Part</h2>", "<h4>Part</h4>"), encoding="utf-8")
    assert main(["site-audit", "--project", str(project)]) == 0
    assert "warning" in capsys.readouterr().out


def test_the_site_clean_command_lists_what_it_cleaned(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    from kinyonga.sync import main

    project = _project(tmp_path)
    css = project / "out" / "site_libs" / "style.css"
    css.write_text('@import url("https://fonts.googleapis.com/css?family=Lato");body{color:#000}', encoding="utf-8")
    assert main(["site-clean", "--project", str(project)]) == 0
    assert "cleaned" in capsys.readouterr().out
    assert "googleapis" not in css.read_text(encoding="utf-8")
