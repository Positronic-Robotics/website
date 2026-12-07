"""Renders the home page's PhAIL panel from the phail.ai front page, read once per build.

phail.ai serves its board as server-rendered HTML and has no JSON for it, so the panel reads the
"Best generalist policy" board (`<section aria-labelledby="b-droid">`) by its own classes: each
`rank-row` carries a `rank`, a `model-name`, a `model-maker` and a `score-value`. The panel shows the
same numbers phail.ai shows, so the website carries no copy of a score. `PHAIL_SOURCE` names another
URL or a local HTML file (the tests pass a fixture). A failed read, or a board with fewer rows than
the panel shows, fails the build.
"""

from __future__ import annotations

import html
import urllib.request
from dataclasses import dataclass, field
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

from pelican import signals

PLACEHOLDER = "{PHAIL_BOARD}"
DEFAULT_SOURCE = "https://phail.ai/"
BOARD_ID = "b-droid"
SHOWN = 5
# Cloudflare in front of phail.ai answers 403 to Python's default user agent.
USER_AGENT = "Mozilla/5.0 (compatible; positronic-website-build)"


@dataclass
class Row:
    rank: str = ""
    name: str = ""
    maker: str = ""
    score: str = ""
    reference: bool = False


@dataclass
class Board:
    updated: str = ""
    rows: list[Row] = field(default_factory=list)

    @property
    def models(self) -> list[Row]:
        return [row for row in self.rows if not row.reference]

    @property
    def reference(self) -> Row | None:
        return next((row for row in self.rows if row.reference), None)


class _BoardParser(HTMLParser):
    """Collects the rows of one board and the page's "Updated" date."""

    FIELDS = {"rank": "rank", "model-name": "name", "model-maker": "maker", "score-value": "score"}

    def __init__(self) -> None:
        super().__init__()
        self.board = Board()
        self._in_board = False
        self._section_depth = 0
        self._field: str | None = None
        self._row: Row | None = None
        self._in_updated_span = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr = dict(attrs)
        classes = (attr.get("class") or "").split()
        if tag == "time" and self._in_updated_span:
            self.board.updated = attr.get("datetime") or ""
        if tag == "span" and "hero-updated" in classes:
            self._in_updated_span = True
        if tag == "section":
            if self._in_board:
                self._section_depth += 1
            elif attr.get("aria-labelledby") == BOARD_ID:
                self._in_board = True
                self._section_depth = 0
        if not self._in_board:
            return
        if tag == "li":
            self._row = Row(reference="rank-row--ref" in classes) if "rank-row" in classes else None
            if self._row:
                self.board.rows.append(self._row)
        for cls, name in self.FIELDS.items():
            if cls in classes and self._row:
                self._field = name

    def handle_endtag(self, tag: str) -> None:
        if tag == "span":
            self._field = None
        if tag == "li":
            self._row = None
        if tag == "section" and self._in_board:
            if self._section_depth == 0:
                self._in_board = False
            else:
                self._section_depth -= 1
        if tag == "time":
            self._in_updated_span = False

    def handle_data(self, data: str) -> None:
        if self._in_board and self._field and self._row:
            setattr(self._row, self._field, (getattr(self._row, self._field) + data).strip())


def read_page(source: str) -> str:
    if source.startswith(("https://", "http://")):
        request = urllib.request.Request(source, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.read().decode("utf-8")
    return Path(source).read_text()


def parse(page: str) -> Board:
    parser = _BoardParser()
    parser.feed(page)
    board = parser.board
    if len(board.models) < SHOWN:
        raise ValueError(f"the phail.ai board {BOARD_ID!r} has {len(board.models)} ranked rows, the panel shows {SHOWN}")
    for row in board.rows:
        if not (row.name and row.score):
            raise ValueError(f"a row of the phail.ai board has no name or score: {row}")
    return board


def _updated(iso: str) -> str:
    """`2026-12-01` as the page writes dates: `1 Dec 2026`."""
    return date.fromisoformat(iso).strftime("%-d %b %Y")


def _row(row: Row, lead: bool) -> str:
    esc = html.escape
    maker = f'<span class="toplist-maker">{esc(row.maker)}</span>' if row.maker else ""
    return (
        f'<li class="toplist-row{" toplist-row-lead" if lead else ""}"><span class="toplist-rank">{esc(row.rank)}</span>'
        f'<span class="toplist-model"><span class="toplist-name">{esc(row.name)}</span>{maker}</span>'
        f'<span class="toplist-score">{esc(row.score)}</span>'
        f'<span class="toplist-bar" aria-hidden="true"><span style="width:{esc(row.score)}%"></span></span></li>'
    )


def panel(board: Board) -> str:
    rows = "".join(_row(row, i == 0) for i, row in enumerate(board.models[:SHOWN]))
    reference = board.reference
    ref = (
        f'<p class="toplist-ref">{html.escape(reference.name)}: {html.escape(reference.score)}</p>' if reference else ""
    )
    updated = f"Updated {_updated(board.updated)} · " if board.updated else ""
    return (
        '<aside class="toplist" aria-labelledby="toplist-title">'
        '<p class="toplist-kicker">From PhAIL, the public leaderboard we run</p>'
        '<h2 class="toplist-title" id="toplist-title">Top models on a real robot</h2>'
        '<p class="toplist-sub">DROID everyday tasks on a Franka arm · % success in 4&nbsp;min</p>'
        f'<ol class="toplist-rows">{rows}</ol>{ref}'
        '<p class="toplist-entry">Physical AI labs can submit their model to PhAIL. '
        'Entries start on <a href="https://phail.ai">phail.ai</a>, and a person reviews each one.</p>'
        f'<p class="toplist-foot">{updated}<a href="https://phail.ai">See the leaderboard</a></p>'
        "</aside>"
    )


_panel: str | None = None


def _read(pelican) -> None:
    global _panel
    _panel = panel(parse(read_page(pelican.settings.get("PHAIL_SOURCE") or DEFAULT_SOURCE)))


def _fill(content) -> None:
    text = getattr(content, "_content", None)
    if not text or PLACEHOLDER not in text:
        return
    assert _panel is not None
    content._content = text.replace(PLACEHOLDER, _panel)


def register() -> None:
    signals.initialized.connect(_read)
    signals.content_object_init.connect(_fill)
