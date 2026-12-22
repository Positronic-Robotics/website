# /// script
# requires-python = ">=3.11"
# dependencies = ["cryptography>=42"]
# ///
"""Seal one private page: encrypt its HTML and write it as a hidden page at /for/<token>/.

The page holds only the ciphertext; the HTML and the key file stay outside this repository. The link that opens it
is /for/<token>/#<key>, and a browser never sends the part after the # to a server.

    uv run scripts/seal_private_page.py --html <page.html> --key-file <key.json>

A story page (`--story --clips <dir>`) is a whole HTML document that fills the window without the site around it. The
clips in the directory are sealed with the same key, as /media/for/<token>/<name>.bin.
"""

from __future__ import annotations

import argparse
import base64
import dataclasses
import json
import os
import secrets
from dataclasses import dataclass
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

CONTENT = Path(__file__).resolve().parent.parent / "content"
PAGES = CONTENT / "pages"
CLIPS = CONTENT / "media" / "for"
IV_BYTES = 12


@dataclass(frozen=True)
class PageKey:
    token: str
    key: str

    @property
    def key_bytes(self) -> bytes:
        return unb64url(self.key)


@dataclass(frozen=True)
class SealedBox:
    """The `Sealed:` metadata that private-page.js decrypts."""

    iv: str
    ct: str
    v: int = 1

    def open(self, key: bytes) -> str:
        return AESGCM(key).decrypt(unb64url(self.iv), unb64url(self.ct), None).decode()


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def unb64url(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def load_or_make_key(path: Path) -> PageKey:
    """A missing key file gets a new token and key, at mode 600, so a page sealed again keeps its link."""
    if path.exists():
        return PageKey(**json.loads(path.read_text()))
    page_key = PageKey(token=secrets.token_hex(8), key=b64url(AESGCM.generate_key(bit_length=256)))
    path.write_text(json.dumps(dataclasses.asdict(page_key)))
    os.chmod(path, 0o600)
    return page_key


def seal(html: str, key: bytes) -> SealedBox:
    iv = secrets.token_bytes(IV_BYTES)
    return SealedBox(iv=b64url(iv), ct=b64url(AESGCM(key).encrypt(iv, html.encode(), None)))


def seal_clips(source: Path, target: Path, key: bytes) -> list[Path]:
    """Each .mp4 becomes <name>.bin: the IV, then the ciphertext. The target keeps no clip of an earlier version."""
    target.mkdir(parents=True, exist_ok=True)
    for old in target.glob("*.bin"):
        old.unlink()
    sealed = []
    for clip in sorted(source.glob("*.mp4")):
        iv = secrets.token_bytes(IV_BYTES)
        out = target / f"{clip.stem}.bin"
        out.write_bytes(iv + AESGCM(key).encrypt(iv, clip.read_bytes(), None))
        sealed.append(out)
    return sealed


def page_source(token: str, sealed: SealedBox, template: str = "private") -> str:
    return "\n".join([
        "Title: Your 2026 with Positronic",
        f"Slug: for-{token}",
        f"Save_as: for/{token}/index.html",
        f"URL: for/{token}/",
        "Status: hidden",
        f"Template: {template}",
        "Close: none",
        "Newbar: none",
        "Description: A private page from Positronic Robotics.",
        f"Sealed: {json.dumps(dataclasses.asdict(sealed))}",
        "",
        "",
    ])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--html", type=Path, required=True, help="the page content, an HTML fragment")
    parser.add_argument("--key-file", type=Path, required=True, help="the token and the key of the page")
    parser.add_argument("--story", action="store_true", help="the HTML is a whole document; __TOKEN__ in it is the token")
    parser.add_argument("--clips", type=Path, help="a directory of .mp4 clips to seal with the page")
    args = parser.parse_args()
    page_key = load_or_make_key(args.key_file)
    html = args.html.read_text().replace("__TOKEN__", page_key.token)
    sealed = seal(html, page_key.key_bytes)
    assert sealed.open(page_key.key_bytes) == html
    out = PAGES / f"for-{page_key.token}.md"
    out.write_text(page_source(page_key.token, sealed, "private-story" if args.story else "private"))
    if args.clips:
        print(f"{len(seal_clips(args.clips, CLIPS / page_key.token, page_key.key_bytes))} clips sealed")
    print(f"{out.relative_to(PAGES.parent.parent)}  opens at /for/{page_key.token}/#<key in {args.key_file}>")

if __name__ == "__main__":
    main()
