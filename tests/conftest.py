"""One build of the site for every test module, from a fake price list, a fake console script and a saved phail.ai page, so no test reads the network."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRICE_LIST = ROOT / "tests/fixtures/pricing.json"
CONSOLE_SCRIPT = ROOT / "tests/fixtures/console_script.js"
PHAIL_PAGE = ROOT / "tests/fixtures/phail.html"
# The plugins are plain modules on Pelican's PLUGIN_PATHS, so the tests import them from there too.
sys.path.insert(0, str(ROOT / "plugins"))


def build_site(
    out: Path,
    price_list: Path = PRICE_LIST,
    console_script: Path = CONSOLE_SCRIPT,
    content: Path = ROOT / "content",
    extra_settings: list[str] | None = None,
) -> subprocess.CompletedProcess[str]:
    """`extra_settings` are Pelican's `-e` overrides, each `NAME=<JSON value>`."""
    extra = ["-e", *extra_settings] if extra_settings else []
    return subprocess.run(
        [sys.executable, "-m", "pelican", str(content), "-s", "publishconf.py", "-o", str(out), "-q", *extra],
        cwd=ROOT,
        env={
            "PYTHONPATH": str(ROOT),
            "PATH": os.environ.get("PATH", ""),
            "PRICING_SOURCE": str(price_list),
            "AGENT_PROMPT_SOURCE": str(console_script),
            "PHAIL_SOURCE": str(PHAIL_PAGE),
        },
        capture_output=True,
        text=True,
        check=False,
    )
