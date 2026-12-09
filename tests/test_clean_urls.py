"""The host answers 308 on `<name>.html`, so the build must name only the address without it."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from conftest import build_site

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def _pages(site: Path) -> list[Path]:
    return sorted(site.glob("*.html")) + sorted(site.glob("press/*.html"))


def test_canonical_and_og_url_name_the_address_without_html(site: Path) -> None:
    for page in _pages(site):
        html = page.read_text()
        for attr in ("canonical", "og:url"):
            urls = re.findall(rf'(?:rel="{attr}" href|property="{attr}" content)="([^"]+)"', html)
            assert urls, f"{page.name} has no {attr}"
            assert not any(u.endswith(".html") for u in urls), f"{page.name} {attr}: {urls}"


def test_sitemap_names_the_address_without_html(site: Path) -> None:
    locs = re.findall(r"<loc>([^<]+)</loc>", (site / "sitemap.xml").read_text())
    assert "https://positronic.ro/contact" in locs
    assert "https://positronic.ro/about" not in locs
    assert [loc for loc in locs if loc.endswith(".html")] == []


def test_internal_links_name_the_address_without_html(site: Path) -> None:
    for page in _pages(site):
        hrefs = re.findall(r'href="([^"]+)"', page.read_text())
        internal = [h for h in hrefs if not h.startswith("http") or h.startswith("https://positronic.ro")]
        assert [h for h in internal if ".html" in h] == [], page.name


def test_each_page_is_still_written_as_an_html_file(site: Path) -> None:
    for name in ("index", "contact", "blog", "physical-ai-evaluation", "404"):
        assert (site / f"{name}.html").is_file()
    assert (site / "press" / "phail-launch.html").is_file()


def test_the_about_address_answers_with_a_301_to_contact(site: Path) -> None:
    rules = [line.split() for line in (site / "_redirects").read_text().splitlines()]
    assert ["/about", "/contact", "301"] in rules
    assert ["/about.html", "/contact", "301"] in rules
    assert not (site / "about.html").exists()


def test_the_renamed_evaluation_post_redirects_to_its_new_address(site: Path) -> None:
    rules = [line.split() for line in (site / "_redirects").read_text().splitlines()]
    new = "/everything-about-physical-ai-evaluation"
    assert ["/everything-about-physical-intelligence-evaluation", new, "301"] in rules
    assert ["/everything-about-physical-intelligence-evaluation.html", new, "301"] in rules
    assert (site / "everything-about-physical-ai-evaluation.html").is_file()
    assert not (site / "everything-about-physical-intelligence-evaluation.html").exists()
