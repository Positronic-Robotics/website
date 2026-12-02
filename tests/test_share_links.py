"""Every blog post ends with share links that open each network's own share page on the post's address and title."""

from __future__ import annotations

import html
import re
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import pytest
from conftest import ROOT, build_site

ORIGIN = "https://positronic.ro"
POST = "flux-mimic-x-and-praxis-1"
POST_URL = f"{ORIGIN}/{POST}"
POST_TITLE = "mimic's FLUX-mimic-x and Runway's Praxis-1 tested on real robots: top reliability, top speed, quick recovery"
SHARE_PAGES = {
    "LinkedIn": ("https://www.linkedin.com/sharing/share-offsite/", {"url": [POST_URL]}),
    "X": ("https://x.com/intent/post", {"url": [POST_URL], "text": [POST_TITLE]}),
    "Facebook": ("https://www.facebook.com/sharer/sharer.php", {"u": [POST_URL]}),
    "Reddit": ("https://www.reddit.com/submit", {"url": [POST_URL], "title": [POST_TITLE]}),
    "Hacker News": ("https://news.ycombinator.com/submitlink", {"u": [POST_URL], "t": [POST_TITLE]}),
}


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def _share_block(page: str) -> str:
    blocks = re.findall(r'<footer class="article-share".*?</footer>', page, re.S)
    assert len(blocks) == 1, blocks
    return blocks[0]


def _share_links(block: str) -> dict[str, str]:
    links = re.findall(r'<a class="share-link" href="([^"]+)" target="_blank" rel="noopener">([^<]+)</a>', block)
    return {text: html.unescape(href) for href, text in links}


def test_a_post_links_each_network_to_its_share_page_with_the_post_address_and_title(site: Path) -> None:
    links = _share_links(_share_block((site / f"{POST}.html").read_text()))
    assert list(links) == list(SHARE_PAGES)
    for network, (page, query) in SHARE_PAGES.items():
        parts = urlsplit(links[network])
        assert f"{parts.scheme}://{parts.netloc}{parts.path}" == page, network
        assert parse_qs(parts.query, strict_parsing=True) == query, network


def test_the_share_links_percent_encode_the_address_and_the_title(site: Path) -> None:
    links = _share_links(_share_block((site / f"{POST}.html").read_text()))
    assert links["Reddit"] == (
        "https://www.reddit.com/submit?url=https%3A//positronic.ro/flux-mimic-x-and-praxis-1"
        "&title=mimic%27s%20FLUX-mimic-x%20and%20Runway%27s%20Praxis-1%20tested%20on%20real%20robots%3A"
        "%20top%20reliability%2C%20top%20speed%2C%20quick%20recovery"
    )


def test_copy_link_copies_the_post_address(site: Path) -> None:
    block = _share_block((site / f"{POST}.html").read_text())
    assert f'<button type="button" class="share-link" data-copy-link="{POST_URL}" hidden>Copy link</button>' in block


def _post_urls() -> set[str]:
    urls = set()
    for path in (ROOT / "content/blog").glob("*.md"):
        front = path.read_text().split("\n\n", 1)[0]
        url = re.search(r"^URL: (\S+)$", front, re.M) or re.search(r"^Slug: (\S+)$", front, re.M)
        urls.add(url.group(1))
    return urls


def test_every_post_has_the_share_links_and_no_other_page_has_them(site: Path) -> None:
    posts = _post_urls()
    assert {POST, "press/phail-launch"} <= posts
    for path in sorted(site.rglob("*.html")):
        url = path.relative_to(site).with_suffix("").as_posix()
        page = path.read_text()
        if url in posts:
            posts.remove(url)
            assert _share_links(_share_block(page))["LinkedIn"].endswith(f"?url=https%3A//positronic.ro/{url}"), url
        else:
            assert 'class="article-share"' not in page, url
    assert posts == set()
