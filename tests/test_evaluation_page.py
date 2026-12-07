"""The Product page at /physical-ai-evaluation: the problem, how teams solve it with us, the results, and Pricing."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from conftest import build_site

ROOT = Path(__file__).resolve().parent.parent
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


SECTIONS = [
    ("problem", "The problem", "Physical AI needs an independent test"),
    ("solution", "How teams solve it", "How teams solve it with us"),
    ("results", "Results", "What you get and how you use it"),
    ("start", "Pricing", "Start on your own and pay as you go"),
]
REPORT_SCREENS = ["summary", "successes", "replay", "episode"]


def test_the_page_has_three_parts_and_pricing_in_order(site: Path) -> None:
    main = _main(_page(site))
    anchors = re.findall(r'<section class="band(?: close)?" id="([^"]+)">', main)
    assert anchors == [anchor for anchor, _, _ in SECTIONS]
    for anchor, _, heading in SECTIONS:
        assert f"<h2>{heading}</h2>" in _section(main, anchor)


def test_the_three_parts_carry_headings_only_and_no_cards(site: Path) -> None:
    main = _main(_page(site))
    for anchor, _, _ in SECTIONS[:3]:
        assert '<div class="rail"></div>' in _section(main, anchor), anchor
    assert '<span class="label">Pricing</span>' in _section(main, "start")
    for gone in ('class="cards"', 'class="card"', "card-label", 'id="for-labs"', 'id="method"', 'id="protocol"'):
        assert gone not in main, gone


def test_the_page_keeps_its_head_partners_and_reel(site: Path) -> None:
    main = _main(_page(site))
    assert "<figcaption>Andy Chen, Head of Robotics, Runway</figcaption>" in main
    assert '<section class="standing">' in main
    assert re.findall(r'<span class="standing-role">([^<]+)</span>', main) == ["Our public leaderboard"]
    assert "Design partner" not in main and "Founding partner" not in main
    assert '<source src="/media/hero-droid-grid.mp4" type="video/mp4">' in main
    assert '<a class="act act-ghost" href="https://phail.ai">See the leaderboard' in main
    assert "<form" not in main


def test_the_runway_quote_is_the_first_thing_under_the_page_head(site: Path) -> None:
    main = _main(_page(site))
    head_end = main.index("</section>", main.index('<section class="page-head">'))
    after = main[head_end + len("</section>"):].lstrip()
    assert after.startswith('<section class="testimonial"><figure class="quote quote-lead"><blockquote>Positronic lets us')
    assert "quote" not in main[:head_end]


def test_the_page_says_physical_ai_for_the_field() -> None:
    text = (ROOT / "content/pages/physical-ai-evaluation.md").read_text()
    assert "robot AI" not in text.lower()


def test_how_teams_solve_it_links_the_paper_and_the_harness(site: Path) -> None:
    solution = _section(_main(_page(site)), "solution")
    assert 'read the <a href="https://arxiv.org/abs/2605.29710">PhAIL paper</a> on arXiv.' in solution
    assert '<a href="https://github.com/Positronic-Robotics/positronic">on GitHub</a>' in solution
    text = _text(solution)
    for fact in (
        "a served endpoint, the weights or a container image",
        "Every model gets the same robot, the same objects and the same tasks.",
        "The operator does not know which model runs, the scoring is fixed before the first run, and every run is filmed.",
        "It is built for coding agents: your agent submits the model, follows the run and reads the results.",
        "Teams tell us it takes a few prompts to get a model running.",
        "You pay as you go, for each run, with nothing up front.",
        "We train no models and we sell no robots",
    ):
        assert fact in text, fact
    assert 'class="point"' not in solution
    assert '<a href="/contact?topic=welcome-credits">apply for welcome credits</a>' in solution


def test_results_say_how_teams_use_them_and_show_the_sample_report(site: Path) -> None:
    results = _section(_main(_page(site)), "results")
    text = _text(results)
    assert ('<p class="split">PhAIL is our public leaderboard. Your own evaluation is private: '
            'the results go to you alone. <a href="https://phail.ai">See the leaderboard</a></p>') in results
    assert "pick the best checkpoint, find where the model fails, track progress through training" in text
    assert "show evidence to customers and investors" in text
    shots = re.findall(r'<li><figure><img src="/media/report-sample-([a-z]+)\.webp" alt="[^"]+"[^>]*><figcaption>[^<]+</figcaption></figure></li>', results)
    assert shots == REPORT_SCREENS
    for screen in REPORT_SCREENS:
        assert (site / "media" / f"report-sample-{screen}.webp").is_file(), screen


def test_the_sample_report_is_two_by_two_and_one_column_on_a_phone() -> None:
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert re.search(r"\.home \.shots \{[^}]*grid-template-columns: repeat\(2, minmax\(0, 1fr\)\);", css)
    phone = css[css.rindex("@media (max-width: 640px)"):]
    assert ".home .shots { grid-template-columns: minmax(0, 1fr); }" in phone


def test_the_page_says_leaderboard_and_never_benchmark(site: Path) -> None:
    html = _page(site)
    assert "benchmark" not in html.lower()
    assert "evals" not in _text(_main(html)).lower()


def test_the_page_offers_no_place_on_the_leaderboard(site: Path) -> None:
    text = _text(_main(_page(site))).lower()
    for offer in ("submit to the leaderboard", "on the leaderboard", "to the leaderboard"):
        assert offer not in text, offer


def test_headings_write_simulation_in_full(site: Path) -> None:
    headings = [_text(h) for h in re.findall(r"<h[1-3]>(.*?)</h[1-3]>", _main(_page(site)))]
    assert headings
    assert [h for h in headings if re.search(r"\bsim\b", h, re.I)] == []


def test_the_page_says_in_simulation_where_it_names_no_tool(site: Path) -> None:
    main = _main(_page(site))
    assert "in simulators" not in main
    assert main.count("on our real robots and in simulation") == 1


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
    assert links == [(anchor, label) for anchor, label, _ in SECTIONS]
    for anchor, _ in links:
        _section(main, anchor)
    # The row sits under the partner logos, above the clip, so it shows near the top of the page.
    assert main.index('class="standing"') < main.index("section-links") < main.index('class="reel"')


def test_the_method_lives_on_the_product_page_and_not_on_about(site: Path) -> None:
    about = (site / "about.html").read_text()
    assert 'id="how-it-works"' not in about
    assert "nobody picks" not in about.lower()
