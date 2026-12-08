"""The How it works page at /physical-ai-evaluation: the intro, three steps, why to trust it, the quote, and the price line."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from conftest import PRICE_LIST, build_site

ROOT = Path(__file__).resolve().parent.parent
APP = "https://console.positronic.ro"
ADDRESS = "https://positronic.ro/physical-ai-evaluation"
PAPER = "https://arxiv.org/abs/2605.29710"
GITHUB = "https://github.com/Positronic-Robotics/positronic"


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


def _section(main: str, cls: str) -> str:
    match = re.search(rf'<section class="{cls}"[^>]*>.*?</section>', main, re.DOTALL)
    assert match, cls
    return match.group(0)


def test_the_page_has_its_own_title_heading_and_address(site: Path) -> None:
    html = _page(site)
    assert "<title>Physical AI evaluation: why and how to evaluate robot models</title>" in html
    assert f'<link rel="canonical" href="{ADDRESS}" />' in html
    headings = re.findall(r"<h1>(.*?)</h1>", _main(html))
    assert [_text(h) for h in headings] == ["How physical AI evaluation works"]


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


SECTIONS = ["page-head", "story", "story", "flow", "story", "trust", "page-quote", "pay"]


def test_the_page_runs_intro_problem_method_steps_results_trust_quote_price(site: Path) -> None:
    main = _main(_page(site))
    assert re.findall(r'<section class="([^"]+)"', main) == SECTIONS


def test_the_intro_says_who_it_helps_and_has_no_buttons(site: Path) -> None:
    head = _section(_main(_page(site)), "page-head")
    assert ('<p class="hero-lede">We help labs improve their models, and teams that deploy robots choose the right one, '
            "with independent tests on real robots and in simulation.</p>") in head
    assert "Robots seem to be everywhere" not in _page(site)
    assert "<a " not in head


STEPS = [
    ("droid-praxis-1-banana-plate-poster.jpg", "Send your model", "An endpoint you serve or a container image."),
    ("hero-droid-grid-poster.jpg", "We run it on real robots or in simulation", "The same tasks for every model. Every run is blind and filmed."),
    ("phail-droid-1086-poster.jpg", "You get the results", "The video, the robot data, the score and the report, usually the same day."),
]


def test_three_steps_each_with_a_picture_a_number_a_heading_and_one_line(site: Path) -> None:
    flow = _section(_main(_page(site)), "flow")
    steps = re.findall(
        r'<li class="flow-step"(?: id="[^"]+")?><img src="/media/([^"]+)" alt="[^"]+" width="\d+" height="\d+" loading="lazy">'
        r'<span class="flow-num">(\d)</span><h2>([^<]+)</h2><p>([^<]+)</p></li>', flow)
    assert steps == [(image, str(n), heading, line) for n, (image, heading, line) in enumerate(STEPS, 1)]
    for image, _, _ in STEPS:
        assert (site / "media" / image).is_file(), image


def test_the_home_page_link_to_results_lands_on_the_third_step(site: Path) -> None:
    flow = _section(_main(_page(site)), "flow")
    assert '<li class="flow-step" id="results"><img src="/media/phail-droid-1086-poster.jpg"' in flow


def test_why_you_can_trust_it_names_independence_the_team_and_the_public_method(site: Path) -> None:
    trust = _section(_main(_page(site)), "trust")
    assert "<h2>Why you can trust it</h2>" in trust
    assert re.findall(r"<li>(.*?)</li>", trust) == [
        "We train no models and sell no robots, so no result is a result about us.",
        '<a href="/about">Built by engineers from Google Search, Snowflake and Farfetch</a>.',
        "The scoring is fixed before the first run.",
        f'The method is public: the <a href="{PAPER}">PhAIL paper</a> and <a href="{GITHUB}">GitHub</a>.',
    ]


def test_the_method_links_are_the_footer_links(site: Path) -> None:
    footer = re.search(r'<footer class="site-footer">.*?</footer>', _page(site), re.S)
    assert footer
    assert f'<a href="{PAPER}" class="site-footer-link">PhAIL paper</a>' in footer.group(0)
    assert f'<a href="{GITHUB}" class="site-footer-link">GitHub</a>' in footer.group(0)


def test_the_runway_quote_sits_between_trust_and_the_price_line(site: Path) -> None:
    main = _main(_page(site))
    quote = _section(main, "page-quote")
    assert quote.startswith('<section class="page-quote"><figure class="quote quote-lead"><blockquote>Positronic lets us evaluate checkpoints continuously')
    assert "<figcaption>Andy Chen, Head of Robotics, Runway</figcaption>" in quote
    assert main.index('class="trust"') < main.index('class="page-quote"') < main.index('class="pay"')
    assert main.count("<blockquote>") == 1


def test_the_page_closes_with_the_price_line_and_two_buttons(site: Path) -> None:
    price = _section(_main(_page(site)), "pay")
    # The fixture: $0.21 for the cheapest simulator episode, $30 for a real-robot episode, both of 2 minutes.
    assert ('<p class="pay-line">Pay as you go: from $0.21 an episode in simulation, $30 on a real robot. '
            "Welcome credits for new teams.</p>") in price
    assert re.findall(r'<a class="act act-[a-z]+" href="([^"]+)">([^<]+)</a>', price) == [
        (f"{APP}/start", "Evaluate my model"),
        ("/contact?topic=welcome-credits", "Apply for welcome credits"),
    ]


def test_the_price_line_follows_the_price_list(tmp_path: Path) -> None:
    price_list = json.loads(PRICE_LIST.read_text())
    price_list["sim"].append(
        {"simulator": "molmospaces", "hosting": "hosted", "price": {"episode_units": 1, "minute_units": 1, "duration_rounding_sec": 10}})
    price_list["rig"]["episode_units"] = 1000
    source = tmp_path / "pricing.json"
    source.write_text(json.dumps(price_list))
    build_site(tmp_path / "out", source).check_returncode()
    html = (tmp_path / "out" / "physical-ai-evaluation.html").read_text()
    # $0.005 + 2 × $0.005, and $5 + 2 × $10.
    assert "Pay as you go: from $0.015 an episode in simulation, $25 on a real robot." in html


def test_the_page_source_carries_no_price() -> None:
    text = (ROOT / "content/pages/physical-ai-evaluation.md").read_text()
    assert "{PRICE_LINE}" in text
    assert "$" not in text


def test_the_long_blocks_are_gone(site: Path) -> None:
    main = _main(_page(site))
    for gone in ("section-links", 'class="standing"', 'class="reel"', 'class="band', "<video", 'class="shots"', 'class="split"',
                 "Physical AI needs an independent test", "How teams solve it", "PhAIL is our public leaderboard", "report-sample-"):
        assert gone not in main, gone


def test_the_page_is_not_built_for_coding_agents(site: Path) -> None:
    text = _text(_main(_page(site)))
    assert "built for coding agents" not in text.lower() and "few prompts" not in text


def test_the_steps_are_three_across_and_one_column_on_a_phone() -> None:
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert re.search(r"\.home \.flow-steps \{[^}]*grid-template-columns: repeat\(3, minmax\(0, 1fr\)\);", css)
    narrow = css[css.rindex("@media (max-width: 900px)"):]
    assert ".home .flow-steps { grid-template-columns: minmax(0, 1fr);" in narrow


def test_the_page_says_physical_ai_for_the_field() -> None:
    text = (ROOT / "content/pages/physical-ai-evaluation.md").read_text()
    assert "robot AI" not in text.lower()


def test_the_page_says_leaderboard_and_never_benchmark(site: Path) -> None:
    html = _page(site)
    assert "benchmark" not in html.lower()
    assert "evals" not in _text(_main(html)).lower()


def test_the_page_offers_no_place_on_the_leaderboard(site: Path) -> None:
    text = _text(_main(_page(site))).lower()
    for offer in ("leaderboard", "submit to", "phail.ai"):
        assert offer not in text, offer
    assert "phail.ai" not in _main(_page(site))


def test_headings_write_simulation_in_full(site: Path) -> None:
    headings = [_text(h) for h in re.findall(r"<h[1-3]>(.*?)</h[1-3]>", _main(_page(site)))]
    assert headings
    assert [h for h in headings if re.search(r"\bsim\b", h, re.I)] == []


def test_the_method_lives_on_the_product_page_and_not_on_about(site: Path) -> None:
    about = (site / "about.html").read_text()
    assert 'id="how-it-works"' not in about
    assert "nobody picks" not in about.lower()


def test_the_story_is_the_problem_our_method_and_what_you_get(site: Path) -> None:
    main = _main(_page(site))
    heads = re.findall(r'<section class="story" id="([a-z]+)"><h2>([^<]+)</h2>', main)
    assert heads == [("problem", "The problem: no independent test"), ("method", "Our method"), ("get", "What you get")]
    assert "The operator does not know which model runs, the scoring is fixed before the first run" in main
