"""Every page closes with "Evaluate my model" and one line for custom needs, and About shows the founders low on the page."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from conftest import build_site

APP = "https://console.positronic.ro"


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
        html = page.read_text()
        close = _close(html)
        assert f'<a class="page-cta-button" href="{APP}/start">Evaluate my model</a>' in close, page.name
        assert html.index("</main>") < html.index(close) < html.index('<footer class="site-footer">'), page.name
        assert "For custom requests, large volumes or other questions, use the" in close, page.name
        assert '<a href="mailto:hi@positronic.ro">hi@positronic.ro</a>' in close, page.name


def test_the_close_opens_the_form_on_the_page_or_on_the_evaluation_page(site: Path) -> None:
    for name, target in (
        ("physical-ai-evaluation.html", "#talk"),
        ("about.html", "#talk"),
        ("index.html", "https://positronic.ro/physical-ai-evaluation#talk"),
        ("pricing.html", "https://positronic.ro/physical-ai-evaluation#talk"),
        ("introducing-phail.html", "https://positronic.ro/physical-ai-evaluation#talk"),
    ):
        assert f'use the <a href="{target}">contact form</a>' in _close((site / name).read_text()), name


def test_about_shows_the_founders_after_how_it_works_and_independence(site: Path) -> None:
    labels = re.findall(r'<span class="label">([^<]+)</span>', (site / "about.html").read_text())
    assert labels == ["How it works", "Independence", "Founders", "Backing", "Talk to us"]
    assert 'src="theme/positronic/static/img/founder-sergey.jpg"' in (site / "about.html").read_text()
