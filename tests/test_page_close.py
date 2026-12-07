"""Every page closes with "Evaluate my model" and one line for custom needs, and About shows the founders low on the page.

The home page and the How it works page end with their own price block and button, so they carry no close band.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from conftest import build_site

APP = "https://console.positronic.ro"
NO_CLOSE = {"index.html", "physical-ai-evaluation.html"}


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def _close(html: str) -> str:
    match = re.search(r'<section class="page-cta".*?</section>', html, re.S)
    assert match, "no page close"
    return match.group(0)


def test_every_page_closes_with_evaluate_my_model_above_the_footer(site: Path) -> None:
    pages = sorted(site.glob("*.html")) + sorted(site.glob("press/*.html"))
    assert len(pages) > 10
    for page in pages:
        if page.name in NO_CLOSE:
            continue
        html = page.read_text()
        close = _close(html)
        # The close opens the evaluation page; that page itself closes with the check-out.
        evaluate = f"{APP}/start" if page.name == "physical-ai-evaluation.html" else "https://positronic.ro/physical-ai-evaluation"
        assert f'<a class="page-cta-button" href="{evaluate}">Evaluate my model</a>' in close, page.name
        assert html.index("</main>") < html.index(close) < html.index('<footer class="site-footer">'), page.name
        assert "No sales call, no upfront commitment. To talk to us, use the" in close, page.name
        assert "custom requests" not in close, page.name
        assert '<a href="mailto:hi@positronic.ro">hi@positronic.ro</a>' in close, page.name


def test_the_close_links_the_contact_page(site: Path) -> None:
    for page in sorted(set(site.glob("*.html")) - {site / name for name in NO_CLOSE}):
        assert 'use the <a href="https://positronic.ro/contact">contact form</a>' in _close(page.read_text()), page.name


def test_about_shows_the_founders_after_independence(site: Path) -> None:
    labels = re.findall(r'<span class="label">([^<]+)</span>', (site / "about.html").read_text())
    assert labels == ["Independence", "Founders", "Backing"]
    assert 'src="theme/positronic/static/img/founder-sergey.jpg"' in (site / "about.html").read_text()


def test_the_home_and_how_it_works_pages_have_no_second_evaluate_band(site: Path) -> None:
    for name in NO_CLOSE:
        html = (site / name).read_text()
        assert '<section class="page-cta"' not in html, name
    assert '<section class="page-cta"' in (site / "pricing.html").read_text()
