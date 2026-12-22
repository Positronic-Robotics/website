"""A private page under /for/<token>/ holds only ciphertext, stays out of the index, the sitemap and every link, and shows no top bar or close."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest
from conftest import ROOT, build_site

PAGES = ROOT / "content/pages"


def _private_sources() -> dict[str, str]:
    """The token of each private page, by its source file name."""
    out = {}
    for path in sorted(PAGES.glob("*.md")):
        head = path.read_text().split("\n\n", 1)[0]
        meta = {k.strip().lower(): v.strip() for k, _, v in (line.partition(":") for line in head.splitlines())}
        if meta.get("template") in ("private", "private-story"):
            out[path.name] = meta["save_as"].split("/")[1]
    return out


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def test_each_private_page_is_built_at_its_token_and_holds_only_ciphertext(site: Path) -> None:
    tokens = _private_sources()
    assert tokens
    for token in tokens.values():
        assert re.fullmatch(r"[0-9a-f]{16}", token)
        html = (site / "for" / token / "index.html").read_text()
        sealed = json.loads(re.search(r'<script type="application/json" id="private-sealed">(.*?)</script>', html, re.S).group(1))
        assert sealed["v"] == 1 and len(sealed["iv"]) == 16 and len(sealed["ct"]) > 100
        body = html.split("<body", 1)[1].split(">", 1)[1]
        main = body.split('<main id="main">', 1)[1].split("</main>", 1)[0] if '<main id="main">' in body else body
        text = re.sub(r"<script.*?</script>|<[^>]+>", " ", main, flags=re.S)
        assert " ".join(text.split()).startswith("This page opens only from the full link that we sent you.")
        assert "<title>Your 2026 with Positronic</title>" in html


def test_a_private_page_asks_every_search_engine_to_leave_it_out(site: Path) -> None:
    for token in _private_sources().values():
        html = (site / "for" / token / "index.html").read_text()
        assert '<meta name="robots" content="noindex, nofollow" />' in html
        assert '<meta name="referrer" content="no-referrer" />' in html
    headers = (site / "_headers").read_text()
    assert re.search(r"^/for/\*\n  X-Robots-Tag: noindex, nofollow$", headers, re.M)


def test_no_sitemap_blog_index_or_other_page_names_a_private_page(site: Path) -> None:
    assert "/for/" not in (site / "sitemap.xml").read_text()
    for page in [*site.glob("*.html"), *site.glob("*.xml"), *site.glob("*.txt")]:
        for token in _private_sources().values():
            assert token not in page.read_text(), page.name


def test_a_private_page_shows_no_top_bar_and_no_evaluate_close(site: Path) -> None:
    for token in _private_sources().values():
        html = (site / "for" / token / "index.html").read_text()
        assert 'class="newbar"' not in html
        assert '<section class="page-cta"' not in html


def test_the_seal_script_writes_a_page_that_its_key_opens(tmp_path: Path) -> None:
    sys.path.insert(0, str(ROOT / "scripts"))
    import seal_private_page as seal

    key_file = tmp_path / "key.json"
    page_key = seal.load_or_make_key(key_file)
    assert key_file.stat().st_mode & 0o777 == 0o600
    assert seal.load_or_make_key(key_file) == page_key
    html = "<h1>Placeholder title</h1><p>Placeholder text, 1,234 placeholder runs</p>"
    sealed = seal.seal(html, page_key.key_bytes)
    assert sealed.open(page_key.key_bytes) == html
    source = seal.page_source(page_key.token, sealed)
    assert f"Save_as: for/{page_key.token}/index.html" in source
    assert "Status: hidden" in source and "Template: private" in source
    assert "Placeholder" not in source


def test_a_story_page_seals_its_clips_with_the_page_key(tmp_path: Path) -> None:
    sys.path.insert(0, str(ROOT / "scripts"))
    import seal_private_page as seal
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM

    page_key = seal.load_or_make_key(tmp_path / "key.json")
    clips, out = tmp_path / "clips", tmp_path / "sealed"
    clips.mkdir()
    out.mkdir()
    (clips / "first.mp4").write_bytes(b"placeholder clip")
    (out / "old.bin").write_bytes(b"a clip of an earlier version")
    assert seal.seal_clips(clips, out, page_key.key_bytes) == [out / "first.bin"]
    assert [p.name for p in out.iterdir()] == ["first.bin"]
    data = (out / "first.bin").read_bytes()
    assert b"placeholder" not in data
    assert AESGCM(page_key.key_bytes).decrypt(data[: seal.IV_BYTES], data[seal.IV_BYTES :], None) == b"placeholder clip"
    story = seal.page_source(page_key.token, seal.seal("<h1>x</h1>", page_key.key_bytes), "private-story")
    assert "Template: private-story" in story


def test_every_clip_of_a_private_page_is_sealed() -> None:
    clips = [p for p in (ROOT / "content/media/for").rglob("*") if p.is_file()]
    for clip in clips:
        assert clip.suffix == ".bin", clip.name
        assert b"ftyp" not in clip.read_bytes()[:64], clip.name
