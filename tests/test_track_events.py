"""track.js names one Plausible event for each click on a call to action or a link that leaves the site."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "theme" / "positronic" / "static" / "js" / "track.js"

# Loads track.js in a fake page, clicks each link once, and prints what reached window.plausible.
RUNNER = """
import { readFileSync } from "node:fs";
const source = readFileSync(process.argv[2], "utf8");
const links = JSON.parse(process.argv[3]);
const withPlausible = process.argv[4] === "on";
const sent = [];
let onClick;
const window = { location: { href: "https://positronic.ro/pricing", host: "positronic.ro", pathname: "/pricing" } };
if (withPlausible) window.plausible = (name, options) => sent.push([name, options.props]);
const document = { addEventListener: (type, fn) => { if (type === "click") onClick = fn; } };
new Function("window", "document", source)(window, document);
for (const [href, text, classes] of links) {
  const link = {
    href, textContent: text,
    getAttribute: () => null,
    classList: { contains: (c) => classes.includes(c) },
  };
  link.closest = () => (href === null ? null : link);
  onClick({ target: link });
}
console.log(JSON.stringify(sent));
"""


def _clicks(tmp_path: Path, links: list[tuple[str | None, str, list[str]]], plausible: bool = True) -> list:
    node = shutil.which("node")
    if node is None:
        pytest.skip("node is not installed")
    runner = tmp_path / "runner.mjs"
    runner.write_text(RUNNER)
    out = subprocess.run(
        [node, str(runner), str(SCRIPT), json.dumps(links), "on" if plausible else "off"],
        check=True, capture_output=True, text=True,
    )
    return json.loads(out.stdout)


def test_each_click_toward_a_customer_or_off_the_site_sends_its_named_event(tmp_path: Path) -> None:
    sent = _clicks(tmp_path, [
        ("https://console.positronic.ro/start", "Log in / Sign up", []),
        ("https://phail.ai/eval", "submit it to our public leaderboard", []),
        ("https://discord.gg/PXvBy4NBgv", "Discord", []),
        ("https://www.linkedin.com/company/positronic-robotics", "LinkedIn", []),
        ("https://positronic.ro/physical-ai-evaluation", "Evaluate  my\n model", ["act", "act-primary"]),
    ])
    assert sent == [
        ["Console click", {"label": "Log in / Sign up", "target": "console.positronic.ro/start", "page": "/pricing"}],
        ["PhAIL click", {"label": "submit it to our public leaderboard", "target": "phail.ai/eval", "page": "/pricing"}],
        ["Discord click", {"label": "Discord", "target": "discord.gg/PXvBy4NBgv", "page": "/pricing"}],
        ["Outbound click", {"label": "LinkedIn", "target": "www.linkedin.com/company/positronic-robotics", "page": "/pricing"}],
        ["CTA click", {"label": "Evaluate my model", "target": "/physical-ai-evaluation", "page": "/pricing"}],
    ]


def test_a_plain_link_inside_the_site_sends_nothing(tmp_path: Path) -> None:
    assert _clicks(tmp_path, [("https://positronic.ro/blog", "Blog", []), ("https://www.positronic.ro/contact", "Contact", [])]) == []


def test_without_plausible_a_preview_sends_nothing(tmp_path: Path) -> None:
    assert _clicks(tmp_path, [("https://console.positronic.ro/start", "Log in", [])], plausible=False) == []


def test_every_page_loads_the_tracking_script_and_the_subscribe_form_reports_a_sign_up() -> None:
    base = (ROOT / "theme/positronic/templates/base.html").read_text()
    assert '<script src="{{ SITEURL }}/theme/positronic/static/js/track.js"></script>' in base
    subscribe = (ROOT / "theme/positronic/static/js/subscribe.js").read_text()
    assert subscribe.index('say("Thanks, you are on the list.");') < subscribe.index('window.plausible("Subscribe"')


def test_a_text_link_marked_as_a_call_to_action_sends_a_cta_click(tmp_path: Path) -> None:
    sent = _clicks(tmp_path, [("https://positronic.ro/robot-deployment", "For industry →", ["act-link"])])
    assert sent == [["CTA click", {"label": "For industry →", "target": "/robot-deployment", "page": "/pricing"}]]
