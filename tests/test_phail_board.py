"""The home page's PhAIL panel reads the "Best generalist policy" board of the phail.ai front page."""

from __future__ import annotations

import re

import phail_board
import pytest
from conftest import PHAIL_PAGE


def test_the_board_holds_the_ranked_rows_and_the_human_reference_of_the_droid_board_only() -> None:
    board = phail_board.parse(PHAIL_PAGE.read_text())
    assert board.reference == phail_board.Row("–", "Human operator", "", "95.5", reference=True)
    assert [(row.rank, row.name, row.maker, row.score) for row in board.models] == [
        ("1", "GPT-6.2 Astra", "OpenAI", "80.9"),
        ("2–5", "FLUX-mimic-x", "mimic", "68.1"),
        ("2–6", "Cosmos3 Nano", "NVIDIA", "64.4"),
        ("2–6", "Praxis-1", "Runway", "62.8"),
        ("2–8", "Claude Fable 5.2", "Anthropic", "60.7"),
        ("3–6", "FLUX 3 Action", "Black Forest Labs", "60.5"),
    ]


def test_a_faded_row_under_the_board_adds_nothing_to_the_last_ranked_row() -> None:
    page = PHAIL_PAGE.read_text()
    assert "rank-row--fade" in page
    last = phail_board.parse(page).models[-1]
    assert (last.name, last.maker, last.score) == ("FLUX 3 Action", "Black Forest Labs", "60.5")


def test_a_board_shorter_than_the_panel_fails_the_build() -> None:
    page = PHAIL_PAGE.read_text()
    rows = re.findall(r'<li class="rank-row(?: rank-row--lead)?">.*?</li>', page, re.DOTALL)
    short = page
    for row in rows[phail_board.SHOWN - 1 :]:
        short = short.replace(row, "", 1)
    with pytest.raises(ValueError, match="ranked rows"):
        phail_board.parse(short)


def test_a_page_without_the_board_fails_the_build() -> None:
    with pytest.raises(ValueError):
        phail_board.parse("<html><body><p>Maintenance</p></body></html>")


def test_the_panel_sells_no_place_on_the_board() -> None:
    """The submit link opens phail.ai, where each entry starts with a conversation; no place is tied to a paid evaluation."""
    panel = phail_board.panel(phail_board.parse(PHAIL_PAGE.read_text()))
    assert re.findall(r'<a href="([^"]+)">([^<]+)</a>', panel) == [
        ("https://phail.ai", "See the full leaderboard"),
        ("https://phail.ai/eval", "submit your model to our public leaderboard"),
    ]
    assert "Every entry starts with a conversation." in panel and "Updated" not in panel
    assert 'class="act' not in panel and "<button" not in panel
    assert "$" not in panel and "pricing" not in panel and "evaluat" not in panel.lower()
    assert panel.count('<li class="toplist-row') == phail_board.SHOWN
