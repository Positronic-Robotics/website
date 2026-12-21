# /// script
# requires-python = ">=3.11"
# dependencies = ["cryptography>=42"]
# ///
"""Seal one private page: encrypt its HTML and write it as a hidden page at /for/<token>/.

The HTML stays outside this repository, and so does the key. The page holds only the ciphertext. The link that
opens it is https://positronic.ro/for/<token>/#<key>: a browser never sends the part after the # to a server.

    uv run scripts/seal_private_page.py --html <page.html> --key-file <key.json>

The key file holds {"token": ..., "key": ...}. A file that does not exist yet gets a new token and key (mode 600),
so a page sealed again keeps its link.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import secrets
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

PAGES = Path(__file__).resolve().parent.parent / "content" / "pages"
ORIGIN = "https://positronic.ro"


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def unb64url(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def load_or_make_key(path: Path) -> dict[str, str]:
    if path.exists():
        return json.loads(path.read_text())
    entry = {"token": secrets.token_hex(8), "key": b64url(AESGCM.generate_key(bit_length=256))}
    path.write_text(json.dumps(entry))
    os.chmod(path, 0o600)
    return entry


def seal(html: str, key: bytes) -> dict[str, object]:
    iv = secrets.token_bytes(12)
    return {"v": 1, "iv": b64url(iv), "ct": b64url(AESGCM(key).encrypt(iv, html.encode(), None))}


def page_source(token: str, sealed: dict[str, object]) -> str:
    return "\n".join([
        "Title: Your 2026 with Positronic",
        f"Slug: for-{token}",
        f"Save_as: for/{token}/index.html",
        f"URL: for/{token}/",
        "Status: hidden",
        "Template: private",
        "Close: none",
        "Newbar: none",
        "Description: A private page from Positronic Robotics.",
        f"Sealed: {json.dumps(sealed)}",
        "",
        "",
    ])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--html", type=Path, required=True, help="the page content, an HTML fragment")
    parser.add_argument("--key-file", type=Path, required=True, help="the token and the key of the page")
    args = parser.parse_args()
    entry = load_or_make_key(args.key_file)
    key = unb64url(entry["key"])
    html = args.html.read_text()
    sealed = seal(html, key)
    iv, ct = unb64url(str(sealed["iv"])), unb64url(str(sealed["ct"]))
    assert AESGCM(key).decrypt(iv, ct, None).decode() == html
    out = PAGES / f"for-{entry['token']}.md"
    out.write_text(page_source(entry["token"], sealed))
    print(f"{out.relative_to(PAGES.parent.parent)}  opens at {ORIGIN}/for/{entry['token']}/#<key in {args.key_file}>")


if __name__ == "__main__":
    main()
