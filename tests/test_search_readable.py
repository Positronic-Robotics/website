"""Search engines and AI assistants read each post's facts, a whole preview text, and one list of the site's pages."""

from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path

import pytest
from conftest import ROOT, build_site
from preview_text import whole_sentences

ORIGIN = "https://positronic.ro"
DESCRIPTION_LIMIT = 155


def _front_matter(path: Path) -> dict[str, str]:
    head = path.read_text().split("\n\n", 1)[0]
    return {key.strip().lower(): value.strip() for key, _, value in (line.partition(":") for line in head.splitlines())}


def _posts() -> dict[str, dict[str, str]]:
    """The front matter of each post, by its output file."""
    posts = {}
    for path in sorted((ROOT / "content/blog").glob("*.md")):
        meta = _front_matter(path)
        posts[meta.get("save_as", f"{meta['slug']}.html")] = meta
    return posts


def _posting(page: str) -> dict:
    blocks = [json.loads(text) for text in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)]
    postings = [block for block in blocks if block["@type"] == "BlogPosting"]
    assert len(postings) == 1, blocks
    return postings[0]


def _description(page: str) -> str:
    return html.unescape(re.search(r'<meta name="description" content="([^"]*)"', page).group(1))


def _content_with_post(tmp_path: Path, header: str) -> Path:
    content = tmp_path / "content"
    shutil.copytree(ROOT / "content", content)
    (content / "blog/added.md").write_text(f"Date: 2026-12-01\nCategory: Blog\nSlug: added\n{header}\n\nText.\n")
    return content


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def test_every_post_states_its_title_dates_author_publisher_and_picture_as_data(site: Path) -> None:
    posts = _posts()
    assert len(posts) > 10
    for output, meta in posts.items():
        page = (site / output).read_text()
        posting = _posting(page)
        canonical = re.search(r'<link rel="canonical" href="([^"]*)"', page).group(1)
        assert posting["@context"] == "https://schema.org", output
        assert posting["headline"] == meta["title"], output
        assert posting["description"] == _description(page), output
        assert posting["datePublished"] == meta["date"][:10], output
        assert posting["dateModified"] == meta.get("modified", meta["date"])[:10], output
        assert posting["mainEntityOfPage"] == canonical, output
        assert posting["image"] == re.search(r'<meta property="og:image" content="([^"]*)"', page).group(1), output
        assert posting["publisher"]["@type"] == "Organization", output
        assert posting["publisher"]["name"] == "Positronic Robotics", output
        logo = posting["publisher"]["logo"]["url"]
        assert (site / logo.removeprefix(f"{ORIGIN}/")).is_file(), (output, logo)


def test_a_post_by_the_team_names_the_company_as_author_and_any_other_post_a_person(site: Path) -> None:
    types = set()
    for output, meta in _posts().items():
        author = _posting((site / output).read_text())["author"]
        assert author["name"] == meta["author"], output
        assert author["@type"] == ("Organization" if meta["author"] == "Positronic Team" else "Person"), output
        types.add(author["@type"])
    assert types == {"Organization", "Person"}


def test_a_title_with_quotes_and_a_script_tag_leaves_the_data_whole(tmp_path: Path) -> None:
    title = 'A "quoted" title with </script> in it'
    out = tmp_path / "output"
    build_site(out, content=_content_with_post(tmp_path, f"Title: {title}\nSummary: One sentence.")).check_returncode()
    posting = _posting((out / "added.html").read_text())
    assert posting["headline"].startswith('A "quoted" title with')
    assert posting["description"] == "One sentence."


def test_no_preview_text_stops_in_the_middle_of_a_sentence(site: Path) -> None:
    for output in _posts():
        description = _description((site / output).read_text())
        assert description.endswith((".", "!", "?")), (output, description)
        assert len(description) <= DESCRIPTION_LIMIT, (output, description)


def test_a_long_summary_previews_as_its_first_whole_sentences(tmp_path: Path) -> None:
    first, second, third = "GPT-6.3 scores 83.9 % here.", "The second sentence fits too.", "The third one is " + "very " * 25 + "long."
    out = tmp_path / "output"
    header = f"Title: A long summary\nSummary: {first} {second} {third}"
    build_site(out, content=_content_with_post(tmp_path, header)).check_returncode()
    assert _description((out / "added.html").read_text()) == f"{first} {second}"


def test_a_first_sentence_over_the_limit_stays_whole() -> None:
    sentence = "word " * 40 + "end."
    assert whole_sentences(f"{sentence} Next.", DESCRIPTION_LIMIT) == sentence


def test_llms_txt_lists_every_page_and_post_that_the_sitemap_lists(site: Path) -> None:
    listed = re.findall(rf"^- \[[^\n]+\]\(({ORIGIN}[^)]*)\)[^\n]*: \S", (site / "llms.txt").read_text(), re.M)
    in_sitemap = re.findall(r"<loc>([^<]*)</loc>", (site / "sitemap.xml").read_text())
    assert len(listed) == len(set(listed)) > 20
    assert set(listed) == set(in_sitemap)


def test_llms_txt_leaves_out_a_post_that_search_engines_must_not_index(site: Path) -> None:
    hidden = [output.removesuffix(".html") for output, meta in _posts().items() if "noindex" in meta.get("robots", "")]
    assert hidden
    guide = (site / "llms.txt").read_text()
    assert "/for/" not in guide
    for slug in hidden:
        assert slug not in guide, slug


def test_llms_txt_opens_with_the_company_and_links_its_two_other_sites(site: Path) -> None:
    guide = (site / "llms.txt").read_text()
    assert guide.startswith("# Positronic Robotics\n\n> ")
    assert "](https://phail.ai)" in guide
    assert "](https://competition.phail.ai)" in guide
