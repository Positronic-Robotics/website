"""The page "What is physical AI evaluation?" answers at /physical-ai-evaluation and leads to the console, Docs and Pricing."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from conftest import build_site

APP = "https://console.positronic.ro"
ADDRESS = "https://positronic.ro/physical-ai-evaluation"


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def _page(site: Path) -> str:
    return (site / "physical-ai-evaluation.html").read_text()


def _main(html: str) -> str:
    match = re.search(r"<main>(.*?)</main>", html, re.DOTALL)
    assert match, "no main"
    return match.group(1)


def test_the_page_has_its_own_title_heading_and_address(site: Path) -> None:
    html = _page(site)
    assert "<title>What is physical AI evaluation? — Positronic Robotics</title>" in html
    assert f'<link rel="canonical" href="{ADDRESS}" />' in html
    assert "<h1>What is <em>physical AI evaluation</em>?</h1>" in _main(html)


def test_the_page_is_in_the_sitemap(site: Path) -> None:
    assert ADDRESS in re.findall(r"<loc>([^<]+)</loc>", (site / "sitemap.xml").read_text())


def test_no_redirect_sends_the_page_away(site: Path) -> None:
    redirects = site / "_redirects"
    rules = redirects.read_text().splitlines() if redirects.exists() else []
    assert [rule for rule in rules if rule.startswith("/physical-ai-evaluation")] == []


def test_the_page_leads_to_the_console_docs_pricing_and_the_leaderboard(site: Path) -> None:
    hrefs = re.findall(r'href="([^"]+)"', _main(_page(site)))
    for href in (f"{APP}/start", "/labs#talk", "/docs", "/pricing", "https://phail.ai"):
        assert href in hrefs, href

