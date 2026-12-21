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
        if meta.get("template") == "private":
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
        main = html.split('<main id="main">', 1)[1].split("</main>", 1)[0]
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
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM

    sys.path.insert(0, str(ROOT / "scripts"))
    import seal_private_page as seal

    key_file = tmp_path / "key.json"
    entry = seal.load_or_make_key(key_file)
    assert key_file.stat().st_mode & 0o777 == 0o600
    assert seal.load_or_make_key(key_file) == entry
    html = "<h1>Your 2026 with Positronic</h1><p>π0.5, 6,263 episodes</p>"
    box = seal.seal(html, seal.unb64url(entry["key"]))
    plain = AESGCM(seal.unb64url(entry["key"])).decrypt(seal.unb64url(box["iv"]), seal.unb64url(box["ct"]), None)
    assert plain.decode() == html
    source = seal.page_source(entry["token"], box)
    assert f"Save_as: for/{entry['token']}/index.html" in source and "Status: hidden" in source and "Template: private" in source


def test_the_page_script_decrypts_aes_gcm_with_the_key_after_the_hash() -> None:
    js = (ROOT / "theme/positronic/static/js/private-page.js").read_text()
    assert "window.location.hash.slice(1)" in js
    assert '"AES-GCM"' in js and "crypto.subtle.decrypt" in js
