"""The Pricing page: the rate table comes from the price list, and the calculator works out a whole evaluation."""

from __future__ import annotations

import re
from pathlib import Path

from conftest import ROOT, build_site


def test_under_the_rate_table_the_pricing_page_has_one_short_footnote(tmp_path: Path) -> None:
    build_site(tmp_path / "out").check_returncode()
    html = (tmp_path / "out" / "pricing.html").read_text()
    rates = re.search(r'<section class="band close" id="rates">.*?</section>', html, re.S).group(0)
    tail = rates[rates.index('id="calculator"'):]
    assert re.findall(r"<p class=\"pf-note\">([^<]*)</p>", tail) == ["In a simulator, a minute is simulated time."]
    assert "pf-example" not in html and "pf-budget" not in html and "A whole evaluation of" not in html


def test_the_pricing_source_carries_no_price() -> None:
    text = (ROOT / "content/pages/pricing.md").read_text()
    assert "{PRICE_RATES}" in text
    assert "$" not in text


def test_the_pricing_page_has_a_calculator_that_the_script_fills_from_the_rate_table(tmp_path: Path) -> None:
    build_site(tmp_path / "out").check_returncode()
    html = (tmp_path / "out" / "pricing.html").read_text()
    calc = re.search(r'<div class="pf-calc" id="calculator" hidden>(.*?)</div>', html, re.S)
    assert calc, "no calculator"
    assert 'id="pf-episodes"' in calc.group(1) and '<select id="pf-env"></select>' in calc.group(1)
    assert html.index('class="pf-rates"') < html.index('id="calculator"')
    script = (ROOT / "theme/positronic/static/js/pricing.js").read_text()
    for needle in ('getElementById("calculator")', 'getElementById("pf-episodes")', "calc.hidden = false", "row.dataset.minute"):
        assert needle in script, needle


def test_the_calculator_opens_on_a_small_first_evaluation() -> None:
    # At 100 episodes the real-robot total opened at $1,200, which reads as the price of a first try.
    text = (ROOT / "content/pages/pricing.md").read_text()
    default = re.search(r'id="pf-episodes"[^>]*value="(\d+)"', text)
    assert default and int(default.group(1)) == 10


def test_the_calculator_names_the_episode_length_it_uses() -> None:
    text = (ROOT / "content/pages/pricing.md").read_text()
    total = re.search(r'<p class="pf-calc-total"[^>]*>(.*?)</p>', text).group(1)
    assert '<span>at <span class="pf-length-value">2.0 min</span> per episode</span>' in total
    assert 'id="pf-length" min="30" max="600" step="30" value="120"' in text
    script = (ROOT / "theme/positronic/static/js/pricing.js").read_text()
    assert 'querySelectorAll(".pf-length-value")' in script
