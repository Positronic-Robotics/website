"""The footer link row of every page holds the company's LinkedIn and X accounts, and the home page's Organization JSON-LD lists every account in sameAs."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from conftest import build_site

ACCOUNTS = [
    ("LinkedIn", "https://www.linkedin.com/company/positronic-robotics"),
    ("X", "https://x.com/positronic_ro"),
    ("YouTube", "https://www.youtube.com/@positronic-robotics"),
    ("GitHub", "https://github.com/Positronic-Robotics"),
    ("Discord", "https://discord.gg/PXvBy4NBgv"),
]
# The footer shows icons for the toolkit on GitHub, LinkedIn, X and Discord. YouTube stays out of the footer.
FOOTER_ACCOUNTS = [("GitHub", "https://github.com/Positronic-Robotics/positronic"), ACCOUNTS[0], ACCOUNTS[1], ACCOUNTS[4]]


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def _accounts(html: str) -> list[tuple[str, str]]:
    footer = re.search(r'<footer class="site-footer">.*?</footer>', html, re.DOTALL)
    assert footer, "no footer"
    row = re.search(r'<div class="site-footer-links">.*?</div>', footer.group(0), re.DOTALL)
    assert row, "no footer link row"
    nav = re.search(r'<nav class="site-footer-accounts" aria-label="Positronic accounts">(.*?)</nav>', row.group(0), re.DOTALL)
    assert nav, "no accounts in the footer"
    links = re.findall(r'<a href="([^"]+)" class="site-footer-account" aria-label="([^"]+)" title="\2"><svg class="site-footer-icon" [^>]*aria-hidden="true"[^>]*><path d="[^"]+"/></svg></a>', nav.group(1))
    assert len(links) == nav.group(1).count("<a "), "an account link without its icon"
    return [(name, url) for url, name in links]


@pytest.mark.parametrize("page", ["index.html", "pricing.html", "docs.html", "blog.html", "privacy.html"])
def test_every_page_footer_links_the_company_accounts(site: Path, page: str) -> None:
    assert _accounts((site / page).read_text()) == FOOTER_ACCOUNTS


def test_an_article_footer_links_the_company_accounts(site: Path) -> None:
    article = site / "introducing-phail.html"
    assert _accounts(article.read_text()) == FOOTER_ACCOUNTS


def test_home_organization_json_ld_lists_the_accounts_in_same_as(site: Path) -> None:
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', (site / "index.html").read_text(), re.DOTALL)
    organizations = [data for data in map(json.loads, blocks) if data.get("@type") == "Organization"]
    assert len(organizations) == 1
    [organization] = organizations
    assert organization["name"] == "Positronic Robotics"
    assert organization["url"] == "https://positronic.ro/"
    assert organization["logo"] == "https://positronic.ro/icon-512.png"
    assert organization["sameAs"] == [url for _, url in ACCOUNTS]


def test_on_a_phone_the_footer_links_stand_in_three_columns() -> None:
    css = (Path(__file__).resolve().parent.parent / "theme/positronic/static/css/style.css").read_text()
    phone = css[css.index("@media (max-width: 640px) {\n  .site-footer-links a"):]
    phone = phone[: phone.index("\n}\n")]
    assert "grid-template-columns: repeat(3, minmax(0, max-content));" in phone
    assert ".site-footer-accounts {\n    grid-column: 1 / -1;" in phone
