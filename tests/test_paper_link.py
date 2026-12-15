"""Every page links the first-principles PhAIL paper; only the posts written before it link the May paper."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from conftest import build_site

PAPER = "https://arxiv.org/abs/2612.16633"
MAY_PAPER = "2605.29710"
POSTS_BEFORE_THE_PAPER = {"introducing-phail.html", "measuring-robot-progress.html"}


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def _main(html: str) -> str:
    match = re.search(r"<main[^>]*>(.*?)</main>", html, re.DOTALL)
    assert match, "no main"
    return match.group(1)


def test_every_page_and_post_footer_links_the_paper(site: Path) -> None:
    pages = sorted(site.glob("*.html"))
    assert pages
    for page in pages:
        footer = re.search(r'<footer class="site-footer">.*?</footer>', page.read_text(), re.DOTALL)
        assert footer, page.relative_to(site)
        assert f'<a href="{PAPER}" class="site-footer-link">Methodology paper</a>' in footer.group(0), page.relative_to(site)


def test_only_the_posts_written_before_the_paper_link_the_may_paper(site: Path) -> None:
    pages = sorted(site.rglob("*.html"))
    assert pages
    for page in pages:
        html = page.read_text()
        if page.name in POSTS_BEFORE_THE_PAPER:
            html = html.replace(_main(html), "")
        assert MAY_PAPER not in html, page.relative_to(site)
