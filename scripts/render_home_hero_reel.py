#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10,<3.13"
# dependencies = ["pillow==10.4.0", "numpy<3"]
# ///
"""Render the home page reel of the proof block: four AI models do one task on the PhAIL DROID arm, side by side, at real speed.

Usage
  nice -n 19 scripts/render_home_hero_reel.py content/media/home-hero-reel.mp4

The script reads the public run table of https://phail.ai/benchmark/droid and the data of each episode in TILES. It
downloads the episode videos and the Archivo and IBM Plex Mono fonts, crops the outer camera picture of each run and
plays the four runs at 1x in a 2x2 grid. Each tile names its model and counts the seconds. When a run reaches the
success mark, its tile shows the time and the rank. At the end the picture fades back to the first frame, so the
video loops. The output is H.264, 1280x720, 30 fps, with no audio track and the index at the start of the file. The
script writes a JPEG poster of the first frame next to the video (`<name>-poster.jpg`). It needs ffmpeg on the PATH.
To show other runs, change TASK and TILES.
"""

import argparse
import json
import re
import subprocess
import tempfile
import urllib.request
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

SITE = "https://phail.ai"
BENCHMARK = f"{SITE}/benchmark/droid"
TASK = "Remove the toy from the bowl and put it on the table"
FONTS_COMMIT = "4662aa00aa3cbe69de11428b65ead922c2ab9683"
FONTS = {
    "archivo": f"https://raw.githubusercontent.com/google/fonts/{FONTS_COMMIT}/ofl/archivo/Archivo%5Bwdth%2Cwght%5D.ttf",
    "plex_mono": f"https://raw.githubusercontent.com/google/fonts/{FONTS_COMMIT}/ofl/ibmplexmono/IBMPlexMono-Medium.ttf",
}


@dataclass(frozen=True)
class Tile:
    episode: int
    # Crop of the 640x360 outer camera picture: x, y, width. The height follows from the tile's shape.
    crop: tuple[int, int, int]


# Four runs of TASK on one table, one for each model; the order is the grid order, row by row.
TILES = [Tile(4158, (40, 20, 520)), Tile(4157, (40, 20, 520)), Tile(3599, (40, 55, 600)), Tile(3596, (40, 55, 600))]

# The site's colours (theme/positronic/static/css/style.css and home.css).
GROUND = (15, 17, 13)
PANEL = (22, 24, 20)
BRIGHT = (232, 240, 213)
BODY = (205, 210, 196)
DIM = (153, 161, 137)
ACCENT = (177, 231, 79)

WIDTH, HEIGHT, FPS = 1280, 720, 30
HEADER, FOOTER, GAP = 52, 44, 6
TILE_W = (WIDTH - GAP) // 2
TILE_H = (HEIGHT - HEADER - FOOTER - GAP) // 2
SOURCE_W, SOURCE_H = 640, 360  # The outer camera is the top half of the episode video.
PAD = 12
REVEAL_S = 0.35  # The result card comes in over this time.
HOLD_S = 1.2  # The last result stays this long before the fade.
FADE_S = 0.5  # The fade back to the first frame, for the loop.


@dataclass(frozen=True)
class Run:
    tile: Tile
    vendor: str
    model: str
    success_s: float
    video_url: str
    rank: int = 0


def _get(url: str) -> bytes:
    # phail.ai refuses the default Python client name.
    request = urllib.request.Request(url, headers={"User-Agent": "render-home-hero-reel/1"})
    with urllib.request.urlopen(request, timeout=300) as response:
        return response.read()


def _runs() -> list[Run]:
    page = _get(BENCHMARK).decode()
    table = json.loads(re.search(r'<script type="application/json">(.*?)</script>', page, re.S).group(1))
    rows = {int(row["details"].split("/")[3]): row for row in table["rows"]}
    runs = []
    for tile in TILES:
        row = rows[tile.episode]
        data = json.loads(_get(f"{SITE}/api/episode/{tile.episode}/static_data"))
        assert row["label"] == data["task"] == TASK, (tile.episode, row["label"])
        assert data["outcome"] == "Success", (tile.episode, data["outcome"])
        name = row["model"]
        short = row["values"]["model"]["text"]
        vendor = name.removesuffix(short).strip()
        runs.append(Run(tile, vendor, short, float(data["time_to_success_s"]), f"{SITE}{row['phone']}"))
    order = sorted(runs, key=lambda run: run.success_s)
    return [Run(r.tile, r.vendor, r.model, r.success_s, r.video_url, order.index(r) + 1) for r in runs]


class Frames:
    """The cropped outer camera frames of one episode video, at the video's own rate; the last frame stays."""

    def __init__(self, video: Path, crop: tuple[int, int, int]):
        x, y, w = crop
        h = round(w * TILE_H / TILE_W)
        assert x + w <= SOURCE_W and y + h <= SOURCE_H, crop
        grade = "eq=brightness=0.03:contrast=1.12:saturation=1.35:gamma=1.15"
        scale = f"scale={TILE_W}:{TILE_H}:flags=lanczos"
        command = ["ffmpeg", "-v", "error", "-threads", "1", "-i", str(video), "-vf", f"crop={w}:{h}:{x}:{y},{scale},{grade}"]
        self._process = subprocess.Popen([*command, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self._size = TILE_W * TILE_H * 3
        self._last: np.ndarray | None = None
        self.ended_s: float | None = None
        self._count = 0

    def at(self, t: float) -> np.ndarray:
        while self.ended_s is None and self._count <= t * FPS:
            data = self._process.stdout.read(self._size)
            if len(data) < self._size:
                self.ended_s = self._count / FPS
                self._process.wait()
                break
            self._last = np.frombuffer(data, np.uint8).reshape(TILE_H, TILE_W, 3)
            self._count += 1
        assert self._last is not None
        return self._last

    def close(self) -> None:
        self._process.stdout.close()
        self._process.kill()
        self._process.wait()


class Fonts:
    def __init__(self, folder: Path):
        self._paths = {}
        for name, url in FONTS.items():
            path = folder / f"{name}.ttf"
            if not path.exists():
                path.write_bytes(_get(url))
            self._paths[name] = path

    def archivo(self, size: int, weight: int) -> ImageFont.FreeTypeFont:
        font = ImageFont.truetype(self._paths["archivo"], size)
        font.set_variation_by_axes([weight, 100])
        return font

    def mono(self, size: int) -> ImageFont.FreeTypeFont:
        return ImageFont.truetype(self._paths["plex_mono"], size)


def _ease(x: float) -> float:
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def _origin(index: int) -> tuple[int, int]:
    return (index % 2) * (TILE_W + GAP), HEADER + (index // 2) * (TILE_H + GAP)


def _ordinal(n: int) -> str:
    suffix = {1: "st", 2: "nd", 3: "rd"}.get(n, "th")
    return f"{n}{suffix}"


def _chrome(fonts: Fonts, runs: list[Run]) -> Image.Image:
    """The parts that do not move: the task line, the label line and the model names."""
    layer = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    middle = HEADER // 2
    draw.text((20, middle), "Task", font=fonts.mono(20), fill=DIM, anchor="lm")
    draw.text((78, middle), TASK, font=fonts.archivo(27, 600), fill=BRIGHT, anchor="lm")
    draw.text((WIDTH - 20, middle), "Franka arm · DROID", font=fonts.mono(20), fill=DIM, anchor="rm")
    bottom = HEIGHT - FOOTER // 2
    draw.rectangle((20, bottom - 5, 29, bottom + 4), fill=ACCENT)
    draw.text((42, bottom), "Real robot · Real speed (1x) · No remote control", font=fonts.mono(21), fill=BODY, anchor="lm")
    draw.text((WIDTH - 20, bottom), "phail.ai", font=fonts.mono(21), fill=ACCENT, anchor="rm")
    vendor_font, model_font = fonts.archivo(23, 500), fonts.archivo(24, 700)
    for index, run in enumerate(runs):
        x, y = _origin(index)
        vendor_w = draw.textlength(f"{run.vendor} ", font=vendor_font)
        model_w = draw.textlength(run.model, font=model_font)
        box = (x + PAD, y + PAD, x + PAD + 24 + vendor_w + model_w, y + PAD + 38)
        draw.rounded_rectangle(box, radius=4, fill=(*GROUND, 215))
        draw.text((box[0] + 12, box[1] + 19), f"{run.vendor} ", font=vendor_font, fill=DIM, anchor="lm")
        draw.text((box[0] + 12 + vendor_w, box[1] + 19), run.model, font=model_font, fill=BRIGHT, anchor="lm")
    return layer


def _tile_overlay(draw: ImageDraw.ImageDraw, fonts: Fonts, index: int, run: Run, t: float) -> None:
    x, y = _origin(index)
    shown = min(t, run.success_s)
    done = _ease((t - run.success_s) / REVEAL_S) if t >= run.success_s else 0.0
    # The clock: white while the run goes, lime when it ends.
    clock_font = fonts.mono(24)
    clock = f"{shown:4.1f} s"
    clock_w = draw.textlength("00.0 s", font=clock_font)
    box = (x + TILE_W - PAD - clock_w - 24, y + PAD, x + TILE_W - PAD, y + PAD + 38)
    fill = tuple(round(g + (a - g) * done) for g, a in zip(GROUND, ACCENT))
    draw.rounded_rectangle(box, radius=4, fill=(*fill, 215 + round(40 * done)))
    ink = GROUND if done > 0.3 else BRIGHT
    draw.text((box[2] - 12, box[1] + 19), clock, font=clock_font, fill=ink, anchor="rm")
    if not done:
        return
    alpha = round(255 * done)
    draw.rectangle((x + 1, y + 1, x + TILE_W - 2, y + TILE_H - 2), outline=(*ACCENT, alpha), width=3)
    # The result card rises from the bottom left.
    lift = round(18 * (1 - done))
    card = (x + PAD, y + TILE_H - PAD - 84 + lift, x + PAD + 230, y + TILE_H - PAD + lift)
    draw.rounded_rectangle(card, radius=4, fill=(*PANEL, round(235 * done)))
    draw.rectangle((card[0], card[1], card[0] + 4, card[3]), fill=(*ACCENT, alpha))
    draw.text((card[0] + 18, card[1] + 22), f"Success · {_ordinal(run.rank)}", font=fonts.mono(21), fill=(*ACCENT, alpha), anchor="lm")
    draw.text((card[0] + 17, card[1] + 57), f"{run.success_s:.1f} s", font=fonts.archivo(40, 700), fill=(*BRIGHT, alpha), anchor="lm")


def _frame(fonts: Fonts, chrome: Image.Image, runs: list[Run], frames: list[Frames], t: float) -> Image.Image:
    canvas = np.empty((HEIGHT, WIDTH, 3), np.uint8)
    canvas[:] = GROUND
    for index, (run, source) in enumerate(zip(runs, frames)):
        picture = source.at(t).astype(np.float32)
        done = _ease((t - run.success_s) / REVEAL_S) if t >= run.success_s else 0.0
        # A short lime flash at the success mark, then the picture dims a little under the card.
        flash = 0.22 * max(0.0, 1 - (t - run.success_s) / 0.5) if t >= run.success_s else 0.0
        picture = picture * (1 - 0.18 * done) * (1 - flash) + np.array(ACCENT, np.float32) * flash
        x, y = _origin(index)
        canvas[y : y + TILE_H, x : x + TILE_W] = picture.clip(0, 255).astype(np.uint8)
    image = Image.fromarray(canvas).convert("RGBA")
    image.alpha_composite(chrome)
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    for index, run in enumerate(runs):
        _tile_overlay(draw, fonts, index, run, t)
    image.alpha_composite(overlay)
    return image.convert("RGB")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("output", type=Path, help="the MP4 to write")
    parser.add_argument("--crf", type=int, default=27, help="x264 quality; higher makes a smaller file")
    parser.add_argument("--cache", type=Path, help="a folder that keeps the downloads between runs")
    parser.add_argument("--still", type=float, help="write only the frame at this second, as a PNG next to the output")
    args = parser.parse_args()

    with tempfile.TemporaryDirectory() as temp:
        folder = args.cache or Path(temp)
        folder.mkdir(parents=True, exist_ok=True)
        runs = _runs()
        fonts = Fonts(folder)
        frames = []
        for run in runs:
            video = folder / f"episode-{run.tile.episode}.mp4"
            if not video.exists():
                video.write_bytes(_get(run.video_url))
            frames.append(Frames(video, run.tile.crop))
        chrome = _chrome(fonts, runs)
        if args.still is not None:
            path = args.output.with_name(f"{args.output.stem}-{args.still:g}s.png")
            _frame(fonts, chrome, runs, frames, args.still).save(path)
            for source in frames:
                source.close()
            print(path)
            return
        first = _frame(fonts, chrome, runs, frames, 0.0)
        poster = args.output.with_name(f"{args.output.stem}-poster.jpg")
        first.save(poster, quality=84, optimize=True, progressive=True)
        last_s = max(run.success_s for run in runs)
        total = round((last_s + HOLD_S + FADE_S) * FPS)
        fade_from = total - round(FADE_S * FPS)
        encoder = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS), "-i", "-"]
            + ["-an", "-c:v", "libx264", "-preset", "slow", "-crf", str(args.crf), "-pix_fmt", "yuv420p", "-threads", "2"]
            + ["-x264-params", "keyint=60", "-movflags", "+faststart", str(args.output)],
            stdin=subprocess.PIPE,
        )
        first_pixels = np.asarray(first, np.float32)
        for n in range(total):
            frame = first if n == 0 else _frame(fonts, chrome, runs, frames, n / FPS)
            if n >= fade_from:
                mix = _ease((n - fade_from + 1) / (total - fade_from))
                pixels = np.asarray(frame, np.float32) * (1 - mix) + first_pixels * mix
                frame = Image.fromarray(pixels.round().astype(np.uint8))
            encoder.stdin.write(frame.tobytes())
        encoder.stdin.close()
        assert encoder.wait() == 0
        for run in runs:
            print(f"{run.vendor} {run.model}: episode {run.tile.episode}, success in {run.success_s:.1f} s, rank {run.rank}")
        print(f"{args.output}: {total / FPS:.2f} s, {args.output.stat().st_size} bytes; {poster}: {poster.stat().st_size} bytes")


if __name__ == "__main__":
    main()
