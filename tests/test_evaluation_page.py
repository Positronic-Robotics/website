"""The evaluation page at /physical-ai-evaluation carries the For labs section and leads to the console, Docs and Pricing."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from conftest import build_site

APP = "https://console.positronic.ro"
ADDRESS = "https://positronic.ro/physical-ai-evaluation"


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def _page(site: Path) -> str:
    return (site / "physical-ai-evaluation.html").read_text()


def _main(html: str) -> str:
    match = re.search(r"<main>(.*?)</main>", html, re.DOTALL)
    assert match, "no main"
    return match.group(1)


def _text(html: str) -> str:
    return re.sub(r"<[^>]+>", "", html)


def _section(main: str, anchor: str) -> str:
    match = re.search(rf'<section class="band(?: close)?" id="{anchor}">.*?</section>', main, re.DOTALL)
    assert match, anchor
    return match.group(0)


def test_the_page_has_its_own_title_heading_and_address(site: Path) -> None:
    html = _page(site)
    assert "<title>Physical AI evaluation: why and how to evaluate robot models</title>" in html
    assert f'<link rel="canonical" href="{ADDRESS}" />' in html
    headings = re.findall(r"<h1>(.*?)</h1>", _main(html))
    assert [_text(h) for h in headings] == ["Why physical AI models need evaluation on real robots and in simulation"]


def test_the_page_is_in_the_sitemap(site: Path) -> None:
    assert ADDRESS in re.findall(r"<loc>([^<]+)</loc>", (site / "sitemap.xml").read_text())


def test_no_redirect_sends_the_page_away(site: Path) -> None:
    redirects = site / "_redirects"
    rules = redirects.read_text().splitlines() if redirects.exists() else []
    assert [rule for rule in rules if rule.startswith("/physical-ai-evaluation")] == []


def test_labs_answers_with_a_301_to_the_page(site: Path) -> None:
    rules = [line.split() for line in (site / "_redirects").read_text().splitlines()]
    assert ["/labs", "/physical-ai-evaluation", "301"] in rules
    assert ["/labs.html", "/physical-ai-evaluation", "301"] in rules


def test_the_page_leads_to_the_console_docs_pricing_and_the_leaderboard(site: Path) -> None:
    hrefs = re.findall(r'href="([^"]+)"', _main(_page(site)))
    for href in (f"{APP}/start", "/contact", "/docs", "/pricing", "https://phail.ai"):
        assert href in hrefs, href


def test_the_bands_come_in_order_with_the_for_labs_section(site: Path) -> None:
    main = _main(_page(site))
    anchors = re.findall(r'<section class="band(?: close)?" id="([^"]+)">', main)
    assert anchors == ["for-labs", "problem", "method", "protocol", "start"]
    assert "<h2>Robot policy evaluation for labs</h2>" in _section(main, "for-labs")


def test_the_page_keeps_the_for_labs_content(site: Path) -> None:
    main = _main(_page(site))
    assert "<figcaption>Andy Chen, Head of Robotics, Runway</figcaption>" in main
    assert '<section class="standing">' in main
    assert '<source src="/media/hero-droid-grid.mp4" type="video/mp4">' in main
    assert 'read the <a href="https://arxiv.org/abs/2605.29710">PhAIL paper</a> on arXiv.' in main
    assert '<a class="act act-ghost" href="https://phail.ai">See the benchmark' in main
    assert "<form" not in main


def test_each_card_opens_its_band_on_the_page(site: Path) -> None:
    main = _main(_page(site))
    cards = re.findall(r'<a class="card" href="([^"]+)"><span class="card-label">([^<]+)</span>', main)
    assert cards == [("#problem", "Problem"), ("#method", "Method"), ("#protocol", "Protocol")]
    for anchor, label in cards:
        assert f'<span class="label">{label}</span>' in _section(main, anchor[1:])
    steps = re.findall(r'<span class="step-verb">([^<]+)</span>', _section(main, "protocol"))
    assert steps == ["You send", "We run", "You get"]


def test_the_page_sells_evaluation_and_names_phail_as_the_benchmark(site: Path) -> None:
    text = _text(_main(_page(site)))
    assert "PhAIL is our public benchmark for physical AI models." in text
    assert "evals" not in text.lower()


def test_headings_write_simulation_in_full(site: Path) -> None:
    headings = [_text(h) for h in re.findall(r"<h[1-3]>(.*?)</h[1-3]>", _main(_page(site)))]
    assert headings
    assert [h for h in headings if re.search(r"\bsim\b", h, re.I)] == []


def test_the_page_says_in_simulation_where_it_names_no_tool(site: Path) -> None:
    main = _main(_page(site))
    assert "in simulators" not in main
    assert main.count("on our real robots and in simulation") == 2


def test_the_evaluation_page_close_names_every_way_to_submit_and_no_commitment(site: Path) -> None:
    start = re.search(r'id="start".*?</section>', (site / "physical-ai-evaluation.html").read_text(), re.S)
    assert start
    text = start.group(0)
    assert "No sales call, no upfront commitment." in text
    assert "Submit your model with our command line tool, its Python client or a coding agent." in text
    assert "Your coding agent submits your model" not in text


def test_a_row_of_links_leads_to_each_section_of_the_page(site: Path) -> None:
    main = _main(_page(site))
    row = re.search(r'<nav class="section-links" aria-label="On this page">(.*?)</nav>', main, re.DOTALL)
    assert row
    links = re.findall(r'<a href="#([^"]+)">([^<]+)</a>', row.group(1))
    assert links == [
        ("for-labs", "For labs"), ("problem", "Why it is hard"), ("method", "How it works"),
        ("protocol", "What you get"), ("start", "Pricing"),
    ]
    for anchor, _ in links:
        _section(main, anchor)
    # The row sits under the partner logos, above the clip, so it shows near the top of the page.
    assert main.index('class="standing"') < main.index("section-links") < main.index('class="reel"')
