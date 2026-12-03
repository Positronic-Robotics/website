"""Draw the 1200x630 link picture of each page, from the Card_title and Card_line of its front matter.

Run `uv run python scripts/make_link_cards.py` after you add a page or change its card text, and commit the
pictures in content/media/cards. The blog index and the blog posts with no Image of their own use the
two cards that BLOG_CARDS names.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "content" / "pages"
OUT = ROOT / "content" / "media" / "cards"
ASSETS = Path(__file__).resolve().parent / "link_cards"

WIDTH, HEIGHT = 1200, 630
MARGIN = 80
TEXT_WIDTH = WIDTH - 2 * MARGIN
BAND = 18

INK = "#111111"
LIME = "#b1e74f"
GREY = "#555555"
MUTED = "#8a8a8a"
PAGE = "#ffffff"


@dataclass(frozen=True)
class Card:
    name: str
    title: str
    line: str


BLOG_CARDS = (
    Card("blog", "Blog", "Benchmark results and notes on robot evaluation"),
    Card("blog-post", "Positronic blog", "Notes on robot evaluation and benchmark results"),
)


def front_matter(path: Path) -> dict[str, str]:
    meta: dict[str, str] = {}
    for line in path.read_text().splitlines():
        if not line.strip():
            break
        key, _, value = line.partition(":")
        meta[key.strip().lower()] = value.strip()
    return meta


def page_cards() -> list[Card]:
    cards = []
    for path in sorted(PAGES.glob("*.md")):
        meta = front_matter(path)
        if meta.get("status") == "hidden":
            continue
        if not meta.get("card_title") or not meta.get("card_line"):
            raise SystemExit(f"{path.relative_to(ROOT)}: add Card_title and Card_line to the front matter")
        cards.append(Card(meta["slug"], meta["card_title"], meta["card_line"]))
    return cards


def font(weight: int, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(ASSETS / f"Inter-{weight}.ttf"), size)


def wrap(text: str, face: ImageFont.FreeTypeFont, width: int, tracking: float) -> list[str]:
    lines: list[str] = []
    for word in text.split():
        candidate = f"{lines[-1]} {word}" if lines else word
        if lines and text_width(candidate, face, tracking) <= width:
            lines[-1] = candidate
        else:
            lines.append(word)
    return lines


def text_width(text: str, face: ImageFont.FreeTypeFont, tracking: float) -> float:
    return face.getlength(text) + tracking * face.size * (len(text) - 1)


def draw_text(draw: ImageDraw.ImageDraw, xy: tuple[float, float], text: str, face: ImageFont.FreeTypeFont, fill: str, tracking: float) -> None:
    x, y = xy
    for i, char in enumerate(text):
        draw.text((x + face.getlength(text[:i]) + tracking * face.size * i, y), char, font=face, fill=fill)


def fit(text: str, weight: int, sizes: range, tracking: float, max_lines: int) -> tuple[ImageFont.FreeTypeFont, list[str]]:
    # The largest size that keeps the text on one line, down to the middle of the range; else the largest on max_lines.
    one_line = sizes[: len(sizes) // 2 + 1]
    for lines_allowed, candidates in ((1, one_line), (max_lines, sizes)):
        for size in candidates:
            face = font(weight, size)
            lines = wrap(text, face, TEXT_WIDTH, tracking)
            if len(lines) <= lines_allowed and all(text_width(line, face, tracking) <= TEXT_WIDTH for line in lines):
                return face, lines
    raise SystemExit(f"Text does not fit on the card: {text!r}")


def draw_card(card: Card) -> Image.Image:
    image = Image.new("RGB", (WIDTH, HEIGHT), PAGE)
    draw = ImageDraw.Draw(image)

    logo = Image.open(ASSETS / "logo.png").convert("RGBA")
    logo_size = 76
    logo = logo.resize((logo_size, logo_size), Image.LANCZOS)
    image.paste(logo, (MARGIN - 6, 62), logo)
    brand = font(700, 32)
    draw_text(draw, (MARGIN + logo_size + 6, 62 + (logo_size - 40) / 2), "Positronic Robotics", brand, INK, -0.01)

    title_tracking, line_tracking = -0.03, -0.01
    title_face, title_lines = fit(card.title, 700, range(104, 63, -4), title_tracking, 2)
    line_face, line_lines = fit(card.line, 400, range(40, 29, -2), line_tracking, 2)
    title_step = title_face.size * 1.1
    line_step = line_face.size * 1.3
    gap = 28
    block = title_step * len(title_lines) + gap + line_step * len(line_lines)
    top = 170 + (HEIGHT - BAND - 70 - 170 - block) / 2
    for i, text in enumerate(title_lines):
        draw_text(draw, (MARGIN - title_face.size * 0.06, top + i * title_step), text, title_face, INK, title_tracking)
    top += title_step * len(title_lines) + gap
    for i, text in enumerate(line_lines):
        draw_text(draw, (MARGIN, top + i * line_step), text, line_face, GREY, line_tracking)

    address = font(400, 26)
    draw_text(draw, (WIDTH - MARGIN - text_width("positronic.ro", address, 0), HEIGHT - BAND - 62), "positronic.ro", address, MUTED, 0)
    draw.rectangle((0, HEIGHT - BAND, WIDTH, HEIGHT), fill=LIME)
    return image


def contact_sheet(paths: list[Path]) -> Image.Image:
    columns, width, height, gap, caption = 3, 600, 315, 20, 40
    rows = -(-len(paths) // columns)
    sheet = Image.new("RGB", (columns * (width + gap) + gap, rows * (height + caption) + gap), "#e0e0e0")
    draw = ImageDraw.Draw(sheet)
    for i, path in enumerate(paths):
        x, y = gap + (i % columns) * (width + gap), gap + (i // columns) * (height + caption)
        sheet.paste(Image.open(path).resize((width, height), Image.LANCZOS), (x, y))
        draw.text((x, y + height + 8), path.name, font=font(400, 18), fill=INK)
    return sheet


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=OUT, help="the folder for the pictures")
    parser.add_argument("--sheet", type=Path, help="also save all the pictures on one contact sheet here")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    paths = []
    for card in (*page_cards(), *BLOG_CARDS):
        path = args.out / f"{card.name}.png"
        draw_card(card).save(path, optimize=True)
        paths.append(path)
        print(path.relative_to(ROOT) if path.is_relative_to(ROOT) else path)
    if args.sheet:
        contact_sheet(paths).save(args.sheet, optimize=True)
        print(args.sheet)


if __name__ == "__main__":
    main()
