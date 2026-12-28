from pathlib import Path

import pytest

from kinyonga.generate import PROFILES, Project, new_project, validate_name
from kinyonga.sync import check_project


@pytest.mark.parametrize("name", ["my-cv", "cv", "a1-b2-c3"])
def test_valid_names_are_returned_unchanged(name: str):
    assert validate_name(name) == name


@pytest.mark.parametrize("name", ["My-CV", "my_cv", "-cv", "cv-", "my--cv", "1cv", ""])
def test_invalid_names_are_refused(name: str):
    with pytest.raises(ValueError, match="invalid project name"):
        validate_name(name)


def test_a_new_project_has_its_names_replaced_and_passes_the_check(tmp_path: Path):
    project = Project(
        "my-letter", "letter", owner="someone", description="My letters", author="A. Writer", email="a@b.org"
    )
    created = new_project(project, tmp_path / "my-letter", git=False)
    assert (created / ".pre-commit-config.yaml").is_file()
    assert (created / ".gitignore").is_file()
    assert (created / "letter.qmd").is_file()
    assert (created / "tools" / "kn" / "sync.py").is_file()
    assert 'name = "my-letter"' in (created / "pyproject.toml").read_text(encoding="utf-8")
    assert "A. Writer" in (created / "profile.yml").read_text(encoding="utf-8")
    assert "sample-project" not in "".join(
        path.read_text(encoding="utf-8") for path in (created / "README.md", created / "CLAUDE.md")
    )
    assert check_project(created) == []


def test_a_new_project_with_git_has_a_repository(tmp_path: Path):
    created = new_project(Project("my-letter", "letter"), tmp_path / "my-letter")
    assert (created / ".git").is_dir()


def test_an_unknown_profile_or_an_existing_folder_is_refused(tmp_path: Path):
    with pytest.raises(ValueError, match="unknown profile"):
        new_project(Project("my-doc", "poster"), tmp_path / "my-doc")
    (tmp_path / "taken").mkdir()
    with pytest.raises(FileExistsError):
        new_project(Project("taken", PROFILES[0]), tmp_path / "taken")


def test_a_new_cv_project_has_its_data_icons_and_extra_target_and_passes_the_check(tmp_path: Path):
    project = Project("my-cv", "cv", author="A. Writer")
    created = new_project(project, tmp_path / "my-cv", git=False)
    assert (created / "cv.yml").is_file()
    assert (created / "profile.mk").is_file()
    assert (created / "icons" / "envelope.svg").is_file()
    assert (created / "_extensions" / "kinyonga-cv" / "filters" / "cv.lua").is_file()
    assert (created / "tools" / "kn" / "cvdata.py").is_file()
    assert "title: A. Writer" in (created / "cv.qmd").read_text(encoding="utf-8")
    assert not (created / "letter.qmd").exists()
    assert check_project(created) == []


def test_a_letter_project_does_not_carry_the_icons(tmp_path: Path):
    created = new_project(Project("my-letter", "letter"), tmp_path / "my-letter", git=False)
    assert not (created / "icons").exists()


def test_a_new_slides_project_has_its_deck_shared_components_and_timing_target(tmp_path: Path):
    created = new_project(Project("my-talk", "slides", author="A. Writer"), tmp_path / "my-talk", git=False)
    assert (created / "deck.qmd").is_file()
    assert (created / "profile.mk").read_text(encoding="utf-8").startswith("# Extra targets of the slides profile")
    assert (created / "shared" / "_components.scss").is_file()
    assert (created / "_extensions" / "kinyonga-slides" / "scss" / "kinyonga-slides.scss").is_file()
    assert (created / "_extensions" / "kinyonga-slides" / "shared" / "_components.scss").is_file()
    assert not (created / "icons").exists()
    assert "rendered_output/index.html" in (created / ".github" / "workflows" / "pages.yaml").read_text(
        encoding="utf-8"
    )
    assert check_project(created) == []


def test_a_new_book_project_has_chapters_the_book_extension_and_shared_components(tmp_path: Path):
    created = new_project(Project("my-book", "book", author="A. Writer"), tmp_path / "my-book", git=False)
    assert "type: book" in (created / "_quarto.yml").read_text(encoding="utf-8")
    assert (created / "ch1.qmd").is_file()
    assert (created / "_extensions" / "kinyonga-book" / "scss" / "kinyonga-book.scss").is_file()
    assert (created / "_extensions" / "kinyonga-book" / "shared" / "_components.scss").is_file()
    assert (created / "_extensions" / "kinyonga-book" / "tokens" / "colors.typ").is_file()
    assert "kinyonga-book-html" in (created / ".github" / "workflows" / "pages.yaml").read_text(encoding="utf-8")
    assert check_project(created) == []


def test_the_latex_cover_shows_a_finished_cover_alone_when_one_is_supplied(tmp_path: Path):
    created = new_project(Project("my-book", "book", author="A. Writer"), tmp_path / "my-book", git=False)
    cover = (created / "_extensions" / "kinyonga-book" / "latex" / "cover.tex").read_text(encoding="utf-8")
    assert "assets/cover-full.pdf" in cover
    assert cover.count("{") == cover.count("}")


def test_a_new_onepager_project_has_its_page_filter_and_no_icons_and_passes_the_check(tmp_path: Path):
    created = new_project(Project("my-explainer", "onepager"), tmp_path / "my-explainer", git=False)
    page = (created / "onepager.qmd").read_text(encoding="utf-8")
    assert "format: kinyonga-onepager-typst" in page
    assert all(block in page for block in ("::: key", "::: sources", "::: {.grid"))
    extension = created / "_extensions" / "kinyonga-onepager"
    assert (extension / "filters" / "onepager.lua").is_file()
    assert (extension / "typst" / "typst-show.typ").is_file()
    assert (extension / "fonts" / "JetBrainsMono-Regular.ttf").is_file()
    assert not (created / "icons").exists() and not (created / "shared").exists()
    assert check_project(created) == []


def test_a_new_site_project_has_its_pages_the_site_extension_and_the_owner_in_the_address(tmp_path: Path):
    project = Project("my-site", "site", owner="ada", author="Ada Example", email="ada@example.org")
    created = new_project(project, tmp_path / "my-site", git=False)
    for page in (
        "index.qmd",
        "about.qmd",
        "404.qmd",
        "blog/index.qmd",
        "projects/index.qmd",
        "talks/index.qmd",
        "software/index.qmd",
    ):
        assert (created / page).is_file()
    assert (created / "publications" / "publications.yml").is_file()
    for template in (
        "talks.ejs",
        "publications.ejs",
        "software.ejs",
        "news.ejs",
        "highlights.ejs",
        "carousel.js",
        "listing.js",
    ):
        assert (created / "templates" / template).is_file()
    assert (created / "_extensions" / "kinyonga-site" / "scss" / "_site-rules.scss").is_file()
    assert (created / "_extensions" / "kinyonga-site" / "shared" / "_components.scss").is_file()
    config = (created / "_quarto.yml").read_text(encoding="utf-8")
    assert 'site-url: "https://ada.github.io/my-site"' in config
    assert "kinyonga-site-html" in config
    assert "https://ada.github.io/my-site/sitemap.xml" in (created / "robots.txt").read_text(encoding="utf-8")
    assert "DOCS := site" in (created / "profile.mk").read_text(encoding="utf-8")
    assert "uv run quarto render" in (created / ".github" / "workflows" / "pages.yaml").read_text(encoding="utf-8")
    assert not (created / "icons").exists()
    assert check_project(created) == []


def test_a_personal_site_repository_is_published_at_the_root_of_the_address(tmp_path: Path):
    project = Project("ada.github.io", "site", owner="ada", author="Ada Example", email="ada@example.org")
    created = new_project(project, tmp_path / "ada.github.io", git=False)
    assert 'site-url: "https://ada.github.io"' in (created / "_quarto.yml").read_text(encoding="utf-8")
    assert "https://ada.github.io/sitemap.xml" in (created / "robots.txt").read_text(encoding="utf-8")
    assert 'name = "ada.github.io"' in (created / "pyproject.toml").read_text(encoding="utf-8")


def test_a_new_project_names_the_kit_author_in_the_notice_and_the_profile_by_default(tmp_path: Path):
    created = new_project(Project("my-letter", "letter"), tmp_path / "my-letter", git=False)
    assert "Copyright 2026 Anthony Faustine" in (created / "NOTICE").read_text(encoding="utf-8")
    assert "author: Anthony Faustine" in (created / "profile.yml").read_text(encoding="utf-8")


def test_the_site_footer_and_posts_carry_the_licence(tmp_path: Path):
    created = new_project(Project("my-site", "site", owner="ada"), tmp_path / "my-site", git=False)
    assert "CC BY 4.0" in (created / "_quarto.yml").read_text(encoding="utf-8")
    assert 'license: "CC BY"' in (created / "blog" / "posts" / "_metadata.yml").read_text(encoding="utf-8")
    config = (created / "_quarto.yml").read_text(encoding="utf-8")
    for field in ("identity.orcid", "identity.pgp-key", "identity.pgp-fingerprint", "https://github.com/ada/my-site"):
        assert field in config
    profile = (created / "profile.yml").read_text(encoding="utf-8")
    assert "schedule: https://calendly.com/ada" in profile
    assert (created / "files" / "cv.pdf").read_bytes().startswith(b"%PDF")
    about = (created / "about.qmd").read_text(encoding="utf-8")
    assert "files/cv.pdf" in about
    assert "identity.schedule" in about
    assert "orcid:" in profile
    assert "pgp-fingerprint:" in profile
