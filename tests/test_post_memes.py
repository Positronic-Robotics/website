"""A post's looping clips load the script that pauses them for reduced motion and on a click."""

from __future__ import annotations

from pathlib import Path

import pytest
from conftest import build_site

POST = "everything-about-physical-intelligence-evaluation.html"


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def test_a_post_with_looping_clips_loads_the_pause_script(site: Path) -> None:
    html = (site / POST).read_text()
    assert 'class="post-meme"' in html
    assert "/theme/positronic/static/js/memes.js" in html


def test_the_pause_script_honours_reduced_motion(site: Path) -> None:
    script = (site / "theme/positronic/static/js/memes.js").read_text()
    assert "prefers-reduced-motion: reduce" in script
