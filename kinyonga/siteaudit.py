"""Clean and audit a rendered Quarto website: what a page asks of the browser, and the basics of search and access.

Quarto and its Bootswatch themes do a few things a careful site does not want, and a site can slip on the basics of
search engines and screen readers without a build failing. ``clean_site`` repairs the first kind after every render
(it runs as the ``post-render`` step of the site profile); ``audit_site`` reports the second kind and fails the build
(``make audit``, and the Pages workflow before it publishes). Both read only the rendered folder.
"""

from __future__ import annotations

from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

import yaml

# The Bootswatch themes (cosmo and darkly) start their CSS with an @import of a Google font. The brand ships its own
# fonts, so the import is removed and no page contacts a font service.
FONT_IMPORT = re.compile(r"@import\s*(?:url\()?\s*[\"']https://fonts\.googleapis\.com[^\"')]*[\"']?\)?\s*;?")
# Quarto writes small icons (such as the licence icon of a footer) as inline data images without an alt attribute; a
# screen reader would then read the file name, so each gets an empty alt. An image that points to a file is never
# touched: it needs real text, and the audit fails when it is missing.
# Quarto writes the picture of a listing card without an alt attribute. The card's title, right beside it, says what the
# card is, so the picture is decorative and gets an empty alt.
CARD_IMAGE = re.compile(
    r'<img\b(?![^>]*\balt=)([^>]*\bclass="[^"]*\b(?:thumbnail-image|card-img|card-img-top)\b[^>]*)>'
)
DATA_IMAGE = re.compile(r'<img\b(?![^>]*\balt=)([^>]*\bsrc="data:[^>]*)>')
# Quarto puts role="menu" on the button that opens the navbar on a phone. A button already has a role.
TOGGLER_ROLE = re.compile(r'(<button class="navbar-toggler[^>]*?) role="menu"')
# A page smaller than this is a stub (a draft that is "gone", or a redirect), not a page of the site.
STUB_BYTES = 600
SKIPPED_FOLDERS = frozenset({"site_libs"})
LOADED_RELATIONS = frozenset({"stylesheet", "preload", "modulepreload", "icon", "manifest"})
REQUIRED_FILES = ("404.html", "sitemap.xml", "robots.txt", "search.json")


def clean_page(html: str) -> str:
    """Repair one rendered page.

    Args:
        html: The text of the page.

    Returns:
        The page with empty alt text on inline icons and card pictures, and without the wrong role of the navbar
        button.
    """
    html = DATA_IMAGE.sub(r'<img alt=""\1>', html)
    html = CARD_IMAGE.sub(r'<img alt=""\1>', html)
    return TOGGLER_ROLE.sub(r"\1", html)


def clean_site(folder: Path) -> list[Path]:
    """Repair the rendered pages and stylesheets of a site in place.

    Args:
        folder: The folder of the rendered site.

    Returns:
        The files that changed, sorted.
    """
    changed = []
    for path in sorted(folder.rglob("*.css")):
        text = path.read_text(encoding="utf-8", errors="ignore")
        cleaned = FONT_IMPORT.sub("", text)
        if cleaned != text:
            path.write_text(cleaned, encoding="utf-8")
            changed.append(path)
    for path in sorted(folder.rglob("*.html")):
        text = path.read_text(encoding="utf-8", errors="ignore")
        cleaned = clean_page(text)
        if cleaned != text:
            path.write_text(cleaned, encoding="utf-8")
            changed.append(path)
    return changed


class _Page(HTMLParser):
    """Collect what the audit needs from one HTML page."""

    def __init__(self) -> None:
        """Start with an empty record."""
        super().__init__()
        self.lang: str | None = None
        self.title = ""
        self.meta: dict[str, str] = {}
        self.canonical: str | None = None
        self.headings: list[int] = []
        self.images: list[dict[str, str | None]] = []
        self.links: list[dict[str, str | None]] = []
        self.loaded: set[str] = set()
        self.ids: Counter[str] = Counter()
        self.nameless_links = 0
        self._in_title = False
        self._link: dict[str, str | None] | None = None
        self._link_text = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        """Record one opening tag.

        Args:
            tag: The tag name.
            attrs: Its attributes.
        """
        values = dict(attrs)
        if values.get("id"):
            self.ids[values["id"] or ""] += 1
        if tag == "html":
            self.lang = values.get("lang")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = values.get("name") or values.get("property")
            if key:
                self.meta[key] = values.get("content") or ""
        elif tag == "link":
            if values.get("rel") == "canonical":
                self.canonical = values.get("href")
            if LOADED_RELATIONS & set((values.get("rel") or "").split()):
                self._note_load(values.get("href"))
        elif tag == "script":
            self._note_load(values.get("src"))
        elif tag == "img":
            self.images.append(values)
            self._note_load(values.get("src"))
            if self._link is not None and values.get("alt"):
                self._link_text += values["alt"] or ""
        elif tag == "iframe":
            self._note_load(values.get("src"))
        elif re.fullmatch(r"h[1-6]", tag):
            self.headings.append(int(tag[1]))
        elif tag == "a" and "href" in values:
            self.links.append(values)
            self._link = values
            self._link_text = ""

    def handle_endtag(self, tag: str) -> None:
        """Close the title or a link.

        Args:
            tag: The tag name.
        """
        if tag == "title":
            self._in_title = False
        elif tag == "a" and self._link is not None:
            labelled = self._link.get("aria-label") or self._link.get("title")
            if not self._link_text.strip() and not labelled:
                self.nameless_links += 1
            self._link = None

    def handle_data(self, data: str) -> None:
        """Collect the title and the text of a link.

        Args:
            data: A run of text.
        """
        if self._in_title:
            self.title += data
        if self._link is not None:
            self._link_text += data

    def _note_load(self, address: str | None) -> None:
        """Remember the host of a resource that the browser fetches.

        Args:
            address: The ``href`` or ``src`` of the resource.
        """
        if address and address.startswith(("http://", "https://", "//")):
            self.loaded.add(urlsplit(address if not address.startswith("//") else f"https:{address}").netloc)


def _target_exists(base: Path, page: Path, address: str, prefix: str = "") -> bool:
    """Tell whether a relative link points to a file of the site.

    Args:
        base: The folder of the rendered site.
        page: The page that holds the link.
        address: The ``href`` of the link.
        prefix: The path the site is published under (``/repository`` for a project site), which a link that starts at
            the root carries; the 404 page uses such links because it is served from any depth.

    Returns:
        True when the file, the folder's index page or the page with ``.html`` added exists.
    """
    path = unquote(urlsplit(address).path)
    if prefix and path.startswith(f"{prefix}/"):
        path = path[len(prefix) :]
    target = (base / path.lstrip("/")) if path.startswith("/") else (page.parent / path)
    candidates = [target, target / "index.html", target.with_name(f"{target.name}.html")]
    return any(candidate.is_file() for candidate in candidates)


def audit_page(base: Path, path: Path, site_host: str = "", prefix: str = "") -> tuple[list[str], list[str]]:
    """Audit one page.

    Args:
        base: The folder of the rendered site.
        path: The HTML file.
        site_host: The host of the site, which a page may load from; every other host is third-party.
        prefix: The path the site is published under, such as ``/repository``.

    Returns:
        The errors and the warnings found on the page.
    """
    page = _Page()
    page.feed(path.read_text(encoding="utf-8", errors="ignore"))
    errors: list[str] = []
    warnings: list[str] = []
    expected = {
        "no lang attribute on <html>": bool(page.lang),
        "empty <title>": bool(page.title.strip()),
        "no meta description": bool(page.meta.get("description", "").strip()),
        "no canonical link": bool(page.canonical),
        "no og:image": bool(page.meta.get("og:image", "").strip()),
        "no viewport meta": "viewport" in page.meta,
    }
    errors.extend(message for message, present in expected.items() if not present)
    headings_of_level_one = page.headings.count(1)
    if headings_of_level_one != 1:
        errors.append(f"{headings_of_level_one} headings of level one (expected 1)")
    without_alt = sum(1 for image in page.images if "alt" not in image)
    if without_alt:
        errors.append(f"{without_alt} image(s) without an alt attribute")
    unsafe = sum(
        1
        for link in page.links
        if link.get("target") == "_blank" and not {"noopener", "noreferrer"} & set((link.get("rel") or "").split())
    )
    if unsafe:
        errors.append(f"{unsafe} link(s) open a new tab without rel=noopener")
    foreign = sorted(page.loaded - {site_host, ""})
    if foreign:
        errors.append(f"loads from third-party hosts: {foreign}")
    broken = sorted(
        {
            link["href"] or ""
            for link in page.links
            if link.get("href")
            and not (link["href"] or "").startswith(("http:", "https:", "//", "mailto:", "tel:", "#", "javascript:"))
            and not _target_exists(base, path, link["href"] or "", prefix)
        }
    )
    if broken:
        errors.append(f"broken internal link(s): {broken[:3]}")
    if any(later - earlier > 1 for earlier, later in zip(page.headings, page.headings[1:], strict=False)):
        warnings.append("a heading level is skipped")
    if page.nameless_links:
        warnings.append(f"{page.nameless_links} link(s) without text or a label")
    duplicated = [name for name, count in page.ids.items() if count > 1 and not name.startswith("quarto-")]
    if duplicated:
        warnings.append(f"duplicate ids: {duplicated[:3]}")
    return errors, warnings


def audit_styles(folder: Path) -> list[str]:
    """Find stylesheets that import from a third party.

    Args:
        folder: The folder of the rendered site.

    Returns:
        One message for each stylesheet with an ``@import`` of an outside address.
    """
    return [
        f"{sheet.relative_to(folder)}: imports from a third party"
        for sheet in sorted(folder.rglob("*.css"))
        if re.search(r"@import\s*(?:url\()?\s*[\"']?https?://", sheet.read_text(encoding="utf-8", errors="ignore"))
    ]


def site_pages(folder: Path) -> list[Path]:
    """List the pages of a rendered site, without stubs and library files.

    Args:
        folder: The folder of the rendered site.

    Returns:
        The HTML files that are pages, sorted.
    """
    return [
        path
        for path in sorted(folder.rglob("*.html"))
        if path.relative_to(folder).parts[0] not in SKIPPED_FOLDERS
        and path.stat().st_size > STUB_BYTES
        and "var redirects = " not in path.read_text(encoding="utf-8", errors="ignore")
    ]


def audit_site(folder: Path, site_url: str = "") -> tuple[list[str], list[str]]:
    """Audit a rendered site: every page, the stylesheets and the files that search engines expect.

    Args:
        folder: The folder of the rendered site.
        site_url: The address of the published site; its host is the only one a page may load from.

    Returns:
        The errors, which fail the build, and the warnings, each prefixed with the page.
    """
    parts = urlsplit(site_url)
    host, prefix = parts.netloc, parts.path.rstrip("/")
    errors = [f"{name} is missing" for name in REQUIRED_FILES if not (folder / name).is_file()]
    warnings: list[str] = []
    pages = site_pages(folder)
    if not pages:
        errors.append("no page was found")
    for path in pages:
        name = path.relative_to(folder).as_posix()
        page_errors, page_warnings = audit_page(folder, path, host, prefix)
        errors.extend(f"{name}: {message}" for message in page_errors)
        warnings.extend(f"{name}: {message}" for message in page_warnings)
    errors.extend(audit_styles(folder))
    return errors, warnings


def site_settings(project: Path) -> tuple[Path, str]:
    """Read the output folder and the address of a website project from its ``_quarto.yml``.

    Args:
        project: The project folder.

    Returns:
        The rendered folder (``rendered_output`` when none is set) and the ``site-url`` (empty when none is set).
    """
    config = yaml.safe_load((project / "_quarto.yml").read_text(encoding="utf-8")) or {}
    output = (config.get("project") or {}).get("output-dir", "rendered_output")
    return project / output, str((config.get("website") or {}).get("site-url", ""))
