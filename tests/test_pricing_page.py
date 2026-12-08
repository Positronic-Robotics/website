"""The Pricing page: the cost of a whole evaluation under the rate table comes from the price list."""

from __future__ import annotations

import json
import re
from pathlib import Path

from conftest import PRICE_LIST, ROOT, build_site


def test_the_whole_evaluation_line_follows_the_price_list(tmp_path: Path) -> None:
    build_site(tmp_path / "out").check_returncode()
    html = (tmp_path / "out" / "pricing.html").read_text()
    # 100 × ($10 + 2 × $10) on the rig, 100 × ($0.02 + 2 × $0.50) in RoboLab; MolmoSpaces runs on the team's own server only.
    assert ('<p class="pf-budget">A whole evaluation of 100 episodes of 2 minutes costs $3,000 on a real robot '
            "and $102 in RoboLab, with the model on our servers.</p>") in html


def test_the_whole_evaluation_line_names_only_the_hosted_simulators(tmp_path: Path) -> None:
    price_list = json.loads(PRICE_LIST.read_text())
    price_list["sim"].append(
        {"simulator": "molmospaces", "hosting": "hosted", "price": {"episode_units": 2, "minute_units": 40, "duration_rounding_sec": 10}})
    source = tmp_path / "pricing.json"
    source.write_text(json.dumps(price_list))
    build_site(tmp_path / "out", source).check_returncode()
    html = (tmp_path / "out" / "pricing.html").read_text()
    assert "costs $3,000 on a real robot, $102 in RoboLab and $41 in MolmoSpaces, with the model on our servers." in html


def test_the_pricing_source_carries_no_price() -> None:
    text = (ROOT / "content/pages/pricing.md").read_text()
    assert "{PRICE_BUDGET}" in text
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
