"""Every stylesheet parses into whole rules, and a band with a side label stacks into one column on a phone."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

CSS = sorted((Path(__file__).resolve().parent.parent / "theme/positronic/static/css").glob("*.css"))


def _strip_comments(css: str) -> str:
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def _preludes(css: str) -> list[str]:
    """The text before each `{`, at every nesting depth."""
    preludes, start = [], 0
    for i, ch in enumerate(css):
        if ch in "{}":
            if ch == "{":
                preludes.append(css[start:i].strip())
            start = i + 1
    return preludes


@pytest.mark.parametrize("path", CSS, ids=lambda p: p.name)
def test_braces_balance(path: Path) -> None:
    css = _strip_comments(path.read_text())
    depth = 0
    for ch in css:
        depth += {"{": 1, "}": -1}.get(ch, 0)
        assert depth >= 0, f"{path.name}: a closing brace has no opening brace"
    assert depth == 0, f"{path.name}: {depth} braces stay open"


@pytest.mark.parametrize("path", CSS, ids=lambda p: p.name)
def test_no_selector_runs_into_an_at_rule(path: Path) -> None:
    # A selector list left open with a trailing comma swallows the next @media block as its own selector,
    # and the browser drops the whole block.
    for prelude in _preludes(_strip_comments(path.read_text())):
        assert "@" not in prelude or prelude.startswith("@"), f"{path.name}: {prelude[:80]!r}"
        assert not prelude.endswith(","), f"{path.name}: {prelude[:80]!r}"


def test_a_band_with_a_side_label_is_one_column_on_a_phone() -> None:
    css = _strip_comments((Path(__file__).resolve().parent.parent / "theme/positronic/static/css/home.css").read_text())
    narrow = re.search(r"@media \(max-width: 900px\) \{(.*?)\n\}", css, re.S)
    assert narrow, "no narrow block"
    assert ".home .band { grid-template-columns: minmax(0, 1fr);" in narrow.group(1)


def test_every_block_keeps_the_logo_margin_on_a_phone() -> None:
    css = _strip_comments((Path(__file__).resolve().parent.parent / "theme/positronic/static/css/home.css").read_text())
    last = css[css.rindex("@media (max-width: 640px)"):]
    assert "padding-left: 16px; padding-right: 16px;" in last
    for block in (".home .page-head", ".home .band", ".home .flow", ".home .trust", ".home .report", ".home .support", ".home .pay", ".home .cards"):
        assert block in last, block


def _rules(css: str) -> list[tuple[str, str]]:
    return [(sel.strip(), body) for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", _strip_comments(css))]


@pytest.mark.parametrize("path", CSS, ids=lambda p: p.name)
def test_a_link_that_changes_its_fill_in_a_state_sets_its_text_colour_too(path: Path) -> None:
    # The base a:hover turns link text lime, so a filled button that names no colour in its state rule goes lime on lime.
    for selector, body in _rules(path.read_text()):
        if not re.search(r":(hover|focus|focus-visible|active)\b", selector):
            continue
        if re.search(r"(^|;)\s*background(-color)?\s*:", body):
            assert re.search(r"(^|;)\s*color\s*:", body), f"{path.name}: {selector}"
