# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.47", "pillow>=10"]
# ///
"""Draw the dark episode picture of the labs page, from one real run.

The picture is a real capture of the episode viewer (scripts/report_visuals/rerun-episode-light.webp),
turned dark with the camera views and the 3D view kept as they are. The rest of the report on the
labs page is drawn in its HTML, with the numbers of the same run.

    uv run --script scripts/make_report_visuals.py      # then: playwright install chromium, once

It writes content/media/report-episode.webp (labs page).
"""

from __future__ import annotations

import base64
import io
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SOURCE = Path(__file__).resolve().parent / "report_visuals"
MEDIA = ROOT / "content" / "media"

# Where the camera views and the 3D view sit in each viewer capture: (left, top, right, bottom).
KEEP_LIGHT = {
    "rerun-episode-light.webp": [(0, 98, 449, 352), (450, 98, 899, 352), (0, 482, 449, 736), (450, 427, 899, 792)],
}

def dark_viewer_html(source: str) -> tuple[str, tuple[int, int]]:
    data = (SOURCE / source).read_bytes()
    size = Image.open(io.BytesIO(data)).size
    url = "data:image/webp;base64," + base64.b64encode(data).decode()
    # Inverting the light viewer and turning the hue back gives the dark viewer with the same plot colours.
    keep = "".join(
        f'<div style="position:absolute;left:{l}px;top:{t}px;width:{r - l}px;height:{b - t}px;background:url({url}) -{l}px -{t}px"></div>'
        for l, t, r, b in KEEP_LIGHT[source]
    )
    html = f"""<style>body{{margin:0;background:#111}}</style><div style="position:relative;width:{size[0]}px;height:{size[1]}px">
<img src="{url}" style="position:absolute;inset:0;filter:invert(1) hue-rotate(180deg) brightness(0.92)">{keep}</div>"""
    return html, size


def save(page, html: str, size: tuple[int, int], name: str) -> None:
    page.set_viewport_size({"width": size[0], "height": size[1]})
    page.set_content(html, wait_until="networkidle")
    png = page.screenshot(type="png")
    Image.open(io.BytesIO(png)).convert("RGB").save(MEDIA / name, "WEBP", quality=86, method=6)
    print(name, size)


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        html, size = dark_viewer_html("rerun-episode-light.webp")
        save(page, html, size, "report-episode.webp")
        browser.close()


if __name__ == "__main__":
    main()
