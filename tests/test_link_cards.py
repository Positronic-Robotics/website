"""Each page names its own title, description and 1200x630 link picture, so a search result and a link preview show that page."""

from __future__ import annotations

import html
import os
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path

import pytest
from conftest import CONSOLE_SCRIPT, PRICE_LIST, ROOT, build_site

ORIGIN = "https://positronic.ro"
CARDS = ROOT / "content/media/cards"
# Google shows about 60 characters of a title and about 155 of a description.
TITLE_LIMIT = 62
DESCRIPTION_LIMIT = 155


def _front_matter(path: Path) -> dict[str, str]:
    head = path.read_text().split("\n\n", 1)[0]
    return {key.strip().lower(): value.strip() for key, _, value in (line.partition(":") for line in head.splitlines())}


def _pages() -> dict[str, str]:
    """The output file of each listed page, by the name of its card."""
    pages = {}
    for path in sorted((ROOT / "content/pages").glob("*.md")):
        meta = _front_matter(path)
        if meta.get("status") != "hidden":
            pages[meta["slug"]] = f"{meta['slug']}.html"
    return {**pages, "blog": "blog.html"}


def _posts() -> dict[str, str | None]:
    """The Image of each post, by its output file."""
    posts = {}
    for path in sorted((ROOT / "content/blog").glob("*.md")):
        meta = _front_matter(path)
        posts[meta.get("save_as", f"{meta['slug']}.html")] = meta.get("image")
    return posts


def _head(page: str) -> dict[str, list[str]]:
    tags = {
        "title": re.findall(r"<title>([^<]*)</title>", page),
        "description": re.findall(r'<meta name="description" content="([^"]*)"', page),
    }
    for key, value in re.findall(r'<meta (?:property|name)="((?:og|twitter):[a-z:_]+)" content="([^"]*)"', page):
        tags.setdefault(key, []).append(value)
    return {key: [html.unescape(value) for value in values] for key, values in tags.items()}


def _one(tags: dict[str, list[str]], key: str) -> str:
    assert len(tags.get(key, [])) == 1, (key, tags.get(key))
    return tags[key][0]


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def test_every_page_has_its_own_title_description_and_picture(site: Path) -> None:
    heads = {name: _head((site / output).read_text()) for name, output in _pages().items()}
    for key in ("title", "description", "og:image"):
        values = [_one(tags, key) for tags in heads.values()]
        assert len(set(values)) == len(values), (key, values)
    for name, tags in heads.items():
        assert _one(tags, "og:title") == _one(tags, "title"), name
        assert _one(tags, "og:description") == _one(tags, "description"), name
        assert _one(tags, "og:image") == f"{ORIGIN}/media/cards/{name}.png", name
        assert (_one(tags, "og:image:width"), _one(tags, "og:image:height")) == ("1200", "630"), name
        assert _one(tags, "twitter:card") == "summary_large_image", name
        assert _one(tags, "twitter:site") == "@positronic_ro", name


def test_every_title_and_description_fits_a_search_result(site: Path) -> None:
    for output in _pages().values():
        tags = _head((site / output).read_text())
        assert len(_one(tags, "title")) <= TITLE_LIMIT, (output, _one(tags, "title"))
        assert 0 < len(_one(tags, "description")) <= DESCRIPTION_LIMIT, (output, _one(tags, "description"))


def test_no_title_or_description_says_evals_or_sim(site: Path) -> None:
    for output in (*_pages().values(), *_posts()):
        tags = _head((site / output).read_text())
        for text in (_one(tags, "title"), _one(tags, "description")):
            assert not re.search(r"\b(evals|sim)\b", text, re.IGNORECASE), (output, text)


def test_a_post_with_its_own_image_shows_it(site: Path) -> None:
    posts = {output: image for output, image in _posts().items() if image}
    assert posts
    for output, image in posts.items():
        tags = _head((site / output).read_text())
        assert _one(tags, "og:image") == f"{ORIGIN}/{image}", output
        assert _one(tags, "twitter:card") == "summary_large_image", output


def test_every_picture_a_page_names_is_in_the_build(site: Path) -> None:
    for output in (*_pages().values(), *_posts()):
        image = _one(_head((site / output).read_text()), "og:image")
        assert image.startswith(f"{ORIGIN}/"), (output, image)
        assert (site / image.removeprefix(f"{ORIGIN}/")).is_file(), (output, image)


def _png_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()[:24]
    assert data[:8] == b"\x89PNG\r\n\x1a\n", path
    return struct.unpack(">II", data[16:24])


def test_each_page_has_one_1200x630_card_and_no_card_is_left_over() -> None:
    assert sorted(path.stem for path in CARDS.glob("*")) == sorted([*_pages(), "blog-post"])
    for path in CARDS.glob("*"):
        assert _png_size(path) == (1200, 630), path


def test_a_post_with_no_image_shows_the_blog_post_card(tmp_path: Path) -> None:
    content = tmp_path / "content"
    shutil.copytree(ROOT / "content", content)
    (content / "blog/no-image.md").write_text(
        "Title: A post with no image\nDate: 2026-12-01\nCategory: Blog\nSlug: no-image\nSummary: A post with no image.\n\nText.\n"
    )
    out = tmp_path / "output"
    subprocess.run(
        [sys.executable, "-m", "pelican", str(content), "-s", "publishconf.py", "-o", str(out), "-q"],
        cwd=ROOT,
        env={
            "PYTHONPATH": str(ROOT),
            "PATH": os.environ.get("PATH", ""),
            "PRICING_SOURCE": str(PRICE_LIST),
            "AGENT_PROMPT_SOURCE": str(CONSOLE_SCRIPT),
        },
        check=True,
    )
    tags = _head((out / "no-image.html").read_text())
    assert _one(tags, "og:image") == f"{ORIGIN}/media/cards/blog-post.png"
    assert (_one(tags, "og:image:width"), _one(tags, "og:image:height")) == ("1200", "630")
