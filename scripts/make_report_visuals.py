# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.47", "pillow>=10"]
# ///
"""Draw the dark report pictures of the labs page and the home tabs, from one real run.

The numbers come from the report of a real run on the Franka FR3, 24 Nov 2026. The episode
picture is a real capture of the episode viewer (scripts/report_visuals/rerun-episode-light*.webp),
turned dark with the camera views and the 3D view kept as they are.

    uv run --script scripts/make_report_visuals.py      # then: playwright install chromium, once

It writes content/media/report-*.webp (labs page) and content/media/home-tab-*.webp (home tabs).
"""

from __future__ import annotations

import base64
import io
from dataclasses import dataclass
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SOURCE = Path(__file__).resolve().parent / "report_visuals"
MEDIA = ROOT / "content" / "media"

RUN = "Franka FR3 · 24 Nov 2026"
OUTCOMES = [("Success", 84, "#b1e74f"), ("Fail", 57, "#e26d5a"), ("Ran out of time", 9, "#8a8f80"), ("Safety stop", 10, "#e8b94a")]


@dataclass(frozen=True)
class Model:
    name: str
    episodes: int
    successes: int
    per_minute: float
    earlier_per_minute: float


MODELS = [Model("gr00t17", 80, 48, 0.726, 0.455), Model("gr00t17-rtc", 80, 36, 0.513, 0.688)]
EARLIER = "13 Nov 2026"


def percent(part: int, whole: int) -> int:
    """Round half up, as the report itself does (84 of 160 shows as 53%)."""
    return (200 * part + whole) // (2 * whole)

# Where the camera views and the 3D view sit in each viewer capture: (left, top, right, bottom).
KEEP_LIGHT = {
    "rerun-episode-light.webp": [(0, 98, 449, 352), (450, 98, 899, 352), (0, 482, 449, 736), (450, 427, 899, 792)],
    "rerun-episode-light-16x9.webp": [(0, 106, 599, 445), (600, 106, 1199, 445), (0, 498, 599, 836), (600, 496, 1199, 838)],
}

STYLE = """
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; }
  body { margin: 0; background: #111111; color: #cdd2c4; font-family: Inter, sans-serif; }
  .card { width: 100%; height: 100vh; padding: 6vh 6vw; display: flex; flex-direction: column; justify-content: center; }
  .eyebrow { font-family: "IBM Plex Mono", monospace; font-size: 2.1vh; letter-spacing: 0.08em; color: #b1e74f; text-transform: uppercase; }
  h1 { margin: 1.6vh 0 0; font-size: 7vh; line-height: 1.1; color: #f2f5ec; letter-spacing: -0.02em; }
  .sub { margin: 1.6vh 0 0; font-size: 3vh; color: #9aa08e; }
  .bar { display: flex; height: 6vh; margin-top: 6vh; border-radius: 4px; overflow: hidden; gap: 3px; }
  .legend { display: flex; flex-wrap: wrap; gap: 2vh 5vw; margin-top: 3vh; font-size: 3vh; }
  .legend b { color: #f2f5ec; font-size: 4.4vh; display: block; }
  .dot { display: inline-block; width: 1.8vh; height: 1.8vh; border-radius: 2px; margin-right: 1vh; vertical-align: middle; }
  .models { margin-top: 5vh; display: grid; gap: 4.5vh; }
  .model { display: grid; grid-template-columns: 30% 1fr; gap: 3vw; align-items: center; }
  .name { font-size: 3.2vh; color: #f2f5ec; font-weight: 600; }
  .rate { font-size: 6vh; font-weight: 700; color: #b1e74f; line-height: 1.1; }
  .rate small { display: block; font-size: 2.4vh; font-weight: 400; color: #9aa08e; }
  .bars { display: grid; gap: 1.4vh; }
  .row { display: grid; grid-template-columns: 1fr 15vw; align-items: center; gap: 1.5vw; font-size: 2.6vh; white-space: nowrap; }
  .track { height: 3.6vh; background: rgba(148, 163, 184, 0.10); border-radius: 3px; }
  .fill { height: 100%; border-radius: 3px; }
  .val { color: #f2f5ec; font-variant-numeric: tabular-nums; }
  .note { margin-top: 4vh; font-size: 2.4vh; color: #8a8f80; }
</style>
"""


def summary_html() -> str:
    total = sum(count for _, count, _ in OUTCOMES)
    bar = "".join(f'<span style="flex:{count};background:{colour}"></span>' for _, count, colour in OUTCOMES)
    legend = "".join(
        f'<span><span class="dot" style="background:{colour}"></span>{label}<b>{count} <small style="font-size:2.6vh;color:#9aa08e;font-weight:400">{percent(count, total)}%</small></b></span>'
        for label, count, colour in OUTCOMES
    )
    return f"""{STYLE}<div class="card"><div class="eyebrow">From a real run · {RUN}</div>
<h1>{OUTCOMES[0][1]} successes in {total} episodes</h1>
<p class="sub">Two models, 20 everyday tasks, 4 episodes of each task per model. Every episode is on video.</p>
<div class="bar">{bar}</div><div class="legend">{legend}</div></div>"""


def score_html() -> str:
    top = max(max(m.per_minute, m.earlier_per_minute) for m in MODELS)
    rows = ""
    for m in MODELS:
        rows += f"""<div class="model"><div><div class="name">{m.name}</div><div class="rate">{percent(m.successes, m.episodes)}%<small>{m.successes} successes in {m.episodes} episodes</small></div></div>
<div class="bars"><div class="row"><div class="track"><div class="fill" style="width:{100 * m.per_minute / top:.1f}%;background:#b1e74f"></div></div><span class="val">{m.per_minute:.2f} · this run</span></div>
<div class="row"><div class="track"><div class="fill" style="width:{100 * m.earlier_per_minute / top:.1f}%;background:#5b6152"></div></div><span class="val" style="color:#9aa08e">{m.earlier_per_minute:.2f} · {EARLIER[:6]}</span></div></div></div>"""
    return f"""{STYLE}<div class="card"><div class="eyebrow">Score · from a real run · {RUN}</div>
<h1>Success rate, and successes per minute of robot time</h1>
<div class="models">{rows}</div>
<p class="note">Bars: successes per minute of robot time, this run next to the earlier run on {EARLIER}.</p></div>"""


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
        html, size = dark_viewer_html("rerun-episode-light-16x9.webp")
        save(page, html, size, "home-tab-robot-data.webp")
        save(page, summary_html(), (1200, 560), "report-summary.webp")
        save(page, summary_html(), (1600, 900), "home-tab-report.webp")
        save(page, score_html(), (1200, 700), "report-score.webp")
        save(page, score_html(), (1600, 900), "home-tab-score.webp")
        browser.close()
    # The replay list is already dark; seven rows say what it holds.
    Image.open(SOURCE / "replay-list.webp").convert("RGB").crop((0, 0, 1200, 560)).save(MEDIA / "report-replay.webp", "WEBP", quality=86, method=6)
    print("report-replay.webp", (1200, 560))


if __name__ == "__main__":
    main()
