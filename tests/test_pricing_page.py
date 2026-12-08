"""The Pricing page: the cost of a whole evaluation under the rate table comes from the price list."""

from __future__ import annotations

import json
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
