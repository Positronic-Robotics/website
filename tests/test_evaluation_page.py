"""The labs page at /physical-ai-evaluation: a short first screen, two steps (send the model; choose the robots and the scenes), the robots, a real report and the price line."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from conftest import PRICE_LIST, build_site

ROOT = Path(__file__).resolve().parent.parent
APP = "https://console.positronic.ro"
ADDRESS = "https://positronic.ro/physical-ai-evaluation"
PAPER = "https://arxiv.org/abs/2612.16633"
GITHUB = "https://github.com/Positronic-Robotics/positronic"


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def _page(site: Path) -> str:
    return (site / "physical-ai-evaluation.html").read_text()


def _main(html: str) -> str:
    match = re.search(r"<main[^>]*>(.*?)</main>", html, re.DOTALL)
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
    assert "<title>Physical AI evaluation: how we test robot models</title>" in html
    assert f'<link rel="canonical" href="{ADDRESS}" />' in html
    headings = re.findall(r"<h1>(.*?)</h1>", _main(html))
    assert [_text(h) for h in headings] == ["Physical AI evaluation is now an API call"]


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


SECTIONS = ["page-head page-head-strong", "flow", "support", "report", "pay"]


def test_the_page_runs_steps_support_report_price(site: Path) -> None:
    main = _main(_page(site))
    assert re.findall(r'<section class="([^"]+)"', main) == SECTIONS


def test_the_first_screen_goes_from_the_short_line_straight_to_the_buttons(site: Path) -> None:
    head = _section(_main(_page(site)), "page-head page-head-strong")
    lede = '<p class="hero-lede">The evaluation API for labs: send your model, choose the robots and the scenes, and get a score plus the camera views and robot data of each episode. Self-service and agent-native, so your coding agent can run it too.</p>'
    assert head.index("</h1>") < head.index(lede) < head.index('<div class="actions">')
    assert "method-points" not in head
    assert re.findall(r'<a class="act act-[a-z]+" href="([^"]+)">([^<]+)</a>', head) == [
        (f"{APP}/start", "Evaluate my model"),
        ("#results", "See report data"),
    ]


STEPS = [
    ("droid-praxis-1-banana-plate-poster.jpg", "Send your model",
     "An endpoint you serve or a container image, sent with one command. ",
     "/docs", "How to send it"),
    ("hero-droid-grid-poster.jpg", "Choose the robots and the scenes",
     "Real robots or simulation. Use randomized scenes, with different camera positions and clutter, or set each parameter yourself. We run the robots and reset the scenes, so your team stays on research. ",
     "#support", "Our robots and simulators"),
]


def test_two_steps_each_with_a_picture_a_number_a_heading_and_one_line(site: Path) -> None:
    flow = _section(_main(_page(site)), "flow")
    steps = re.findall(
        r'<li class="flow-step"(?: id="[^"]+")?><img src="/media/([^"]+)" alt="[^"]+" width="\d+" height="\d+" loading="lazy">'
        r'<span class="flow-num">(\d)</span><h2>([^<]+)</h2><p>([^<]+)<a href="([^"]+)">([^<]+)</a></p></li>', flow)
    assert steps == [(image, str(n), heading, line, href, label) for n, (image, heading, line, href, label) in enumerate(STEPS, 1)]
    for image, *_ in STEPS:
        assert (site / "media" / image).is_file(), image


SUPPORT = [
    ("Franka FR3, DROID setup", "Real robot arm with a Robotiq 2F-85 gripper."),
    ("Two-arm YAM", "Real robot with two arms, for tasks that need both hands."),
    ("RoboLab, on NVIDIA Isaac Lab", "Simulator with 120 tasks in three categories,"),
    ("MolmoSpaces", "Simulator with a Franka arm in household scenes: pick, pick-and-place, open and close tasks."),
]


def test_the_support_block_names_each_robot_and_simulator_a_customer_can_pick(site: Path) -> None:
    support = _section(_main(_page(site)), "support")
    # The block sits between steps 2 and 3, so it is a framed insert and keeps no step number.
    assert support.startswith('<section class="support" id="support"><div class="support-panel"><h2>Robots, simulators and tasks</h2>')
    assert "flow-num" not in support
    items = re.findall(r"<li><b>([^<]+)</b>([^<]+)</li>", support)
    assert [name for name, _ in items] == [name for name, _ in SUPPORT]
    for (_, line), (_, start) in zip(items, SUPPORT):
        assert line.startswith(start), line
    assert '<a href="/pricing">Pricing</a>' in support


SAMPLES = ["report-episode.webp"]


def test_step_three_draws_the_report_of_a_real_run_and_shows_one_real_episode_screen(site: Path) -> None:
    report = _section(_main(_page(site)), "report")
    assert report.startswith('<section class="report" id="results"><span class="flow-num">3</span><h2>You get in-depth data on each run</h2>')
    assert re.findall(r'<img src="/media/([^"]+)"', report) == SAMPLES
    assert re.findall(r'<a class="report-zoom" href="/media/([^"]+)" target="_blank" rel="noopener">', report) == SAMPLES
    assert '<a href="/contact?topic=evaluations">Talk to us</a>' in report
    assert re.findall(r'<figure class="([a-z-]+)"', report) == ["stage-chart", "report-card", "shot-wide"]
    card = re.search(r'<figure class="report-card".*?</figure>', report, re.S).group(0)
    # The drawn report keeps the numbers of the real run: 160 episodes, two models, three rows of its list.
    assert "<b>84 successes</b> in 160 episodes" in card and "<img" not in card
    assert re.findall(r'<p class="rc-rate">([^<]+)</p>', card) == ["60%", "45%"]
    # A reader sees model names, as in the stage chart above it, not the checkpoint ids of the run.
    assert re.findall(r'<p class="rc-name">([^<]+)</p>', card) == ["GR00T N1.7", "GR00T N1.7 RTC"]
    assert "gr00t" not in card
    assert [int(n) for n in re.findall(r'flex-grow:(\d+)', card)] == [84, 57, 9, 10]
    assert len(re.findall(r'<li><span class="rc-task">', card)) == 3
    assert "drawn from a real run" in card
    for image in SAMPLES:
        assert (site / "media" / image).is_file(), image
    assert "You get the results" not in _main(_page(site))


DECK = ROOT / "content/robo-house-0926/index.html"


def test_step_three_shows_the_stage_chart_of_the_robo_house_deck_with_its_own_numbers(site: Path) -> None:
    report = _section(_main(_page(site)), "report")
    chart = re.search(r'<figure class="stage-chart">.*?</figure>', report, re.S).group(0)
    assert report.index("report-metrics") < report.index(chart) < report.index('<figure class="report-card"')
    deck_svg = re.search(r'<section id="reach".*?(<svg.*?</svg>)', DECK.read_text(), re.S).group(1)
    page_svg = re.search(r"<svg.*?</svg>", chart, re.S).group(0)
    assert page_svg == deck_svg.replace('role="img"', 'tabindex="0" role="img" aria-describedby="stage-chart-caption"', 1)
    for model in ("Cosmos3 nano", "GR00T N1.7", "MolmoAct2 (3 cam)", "Galaxea G0.5", "π0.5"):
        assert f"{model} — " in chart, model
    for name in ("runway", "praxis", "mimic", "flux"):
        assert name not in chart.lower(), name
    assert '<div class="hover-tip" aria-live="polite"></div>' in chart
    # One short visible line under the chart; the help for the readout is for screen readers only.
    caption = re.search(r'<figcaption id="stage-chart-caption">(.*?)</figcaption>', chart).group(1)
    assert caption.startswith('How far each episode got: five public models on a Franka arm, September 2026. '
                              '<a href="/robo-house-0926/#reach">See the full talk</a><span class="visually-hidden">')
    assert "Point at the chart" not in caption and "Each line is" not in caption
    assert (site / "theme/positronic/static/js/stage-chart.js").is_file()
    assert "stage-chart.js" in _page(site) and "stage-chart.js" not in (site / "index.html").read_text()


def test_on_a_phone_the_open_readout_is_the_legend_of_the_stage_chart() -> None:
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    phone = css[css.index("@media (max-width: 700px) {\n  .home .stage-chart"):]
    phone = phone[:phone.index("\n}")]
    assert ".home .stage-chart .ramp-hover.is-live .legend { display: none; }" in phone and "display: none; margin-top" not in phone
    js = (ROOT / "theme/positronic/static/js/stage-chart.js").read_text()
    assert 'window.matchMedia("(max-width: 700px)")' in js and "if (narrow.matches) return;" in js and "pin();" in js
    # Without the script the readout stays empty, so the legend stays visible.
    assert ".home .stage-chart .legend { display: none; }" not in phone and 'figure.classList.add("is-live")' in js


def test_the_old_light_report_screens_are_gone(site: Path) -> None:
    assert not list((site / "media").glob("report-sample-*")), "the dark screens replace the light ones"


PHAIL_MODELS = {
    "OpenAI": "OpenAI%20GPT-6.2%20Astra", "Anthropic": "Anthropic%20Claude%20Fable%205.2", "NVIDIA": "NVIDIA%20Cosmos3%20Nano",
    "Physical Intelligence": "Physical%20Intelligence%20%CF%80%E2%82%80.%E2%82%85", "Runway": "Runway%20Praxis-1",
    "mimic": "mimic%20FLUX-mimic-x",
}


def test_the_page_pitches_no_leaderboard_and_lists_no_other_models(site: Path) -> None:
    main = _main(_page(site))
    assert "phail.ai/model/" not in main and "Open evaluation for the whole field" not in main
    assert "See the PhAIL leaderboard" not in main and "submit" not in _text(main).lower()


def test_the_method_links_are_the_footer_links(site: Path) -> None:
    footer = re.search(r'<footer class="site-footer">.*?</footer>', _page(site), re.S)
    assert footer
    assert f'<a href="{PAPER}" class="site-footer-link">Methodology paper</a>' in footer.group(0)
    assert f'<a href="{GITHUB}" class="site-footer-account" aria-label="GitHub"' in footer.group(0)


def test_the_runway_quote_stays_on_the_home_page_only(site: Path) -> None:
    assert "<blockquote>" not in _main(_page(site))


def test_the_page_closes_with_the_price_line_and_two_buttons(site: Path) -> None:
    price = _section(_main(_page(site)), "pay")
    assert "<h2>Is your model a top model?</h2>" in price
    # The fixture: $0.21 for the cheapest simulator episode, $30 for a real-robot episode, both of 2 minutes.
    assert ('<p class="pay-line">Pay as you go: a 2-minute episode costs from $0.21 in simulation and $30 on a real robot. '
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
    assert "Pay as you go: a 2-minute episode costs from $0.015 in simulation and $25 on a real robot." in html


def test_the_page_source_carries_no_price() -> None:
    text = (ROOT / "content/pages/physical-ai-evaluation.md").read_text()
    assert "{PRICE_LINE}" in text
    assert "$" not in text


def test_the_long_blocks_are_gone(site: Path) -> None:
    main = _main(_page(site))
    for gone in ("section-links", 'class="standing"', 'class="reel"', 'class="band', "<video", 'class="shots"', 'class="split"',
                 "Physical AI needs an independent test", "How teams solve it", "PhAIL is our public leaderboard",
                 "The problem: no independent test", "Why you can trust it", "What you get"):
        assert gone not in main, gone


def test_the_steps_sit_side_by_side_and_the_report_is_one_column_everywhere() -> None:
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert re.search(r"\.home \.flow-steps \{[^}]*grid-template-columns: repeat\(3, minmax\(0, 1fr\)\);", css)
    narrow = css[css.rindex("@media (max-width: 900px)"):]
    assert ".home .flow-steps { grid-template-columns: minmax(0, 1fr);" in narrow
    assert ".home .flow-steps.flow-two { grid-template-columns: repeat(2, minmax(0, 1fr)); }" in css
    # The two-step rule is more specific than the narrow one-column rule, so the narrow block repeats it;
    # without it the two steps stay side by side on a phone and their links run off the screen.
    assert ".home .flow-steps.flow-two { grid-template-columns: minmax(0, 1fr); }" in narrow
    assert ".home .support .method-points { grid-template-columns: minmax(0, 1fr); }" in narrow
    assert ".home .report-samples { display: grid; grid-template-columns: minmax(0, 1fr);" in css
    assert ".home .method-points { list-style: none; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr));" in css
    assert ".home .method-points { grid-template-columns: minmax(0, 1fr);" in narrow


def test_the_page_says_physical_ai_for_the_field() -> None:
    text = (ROOT / "content/pages/physical-ai-evaluation.md").read_text()
    assert "robot AI" not in text.lower()


def test_the_page_says_leaderboard_and_never_benchmark(site: Path) -> None:
    html = _page(site)
    assert "benchmark" not in html.lower()


def test_the_page_offers_no_place_on_the_leaderboard(site: Path) -> None:
    text = _text(_main(_page(site))).lower()
    for offer in ("submit to", "submit your model", "place on", "get on the leaderboard"):
        assert offer not in text, offer
    assert "phail.ai/eval" not in _main(_page(site))


def test_headings_write_simulation_in_full(site: Path) -> None:
    headings = [_text(h) for h in re.findall(r"<h[1-3]>(.*?)</h[1-3]>", _main(_page(site)))]
    assert headings
    assert [h for h in headings if re.search(r"\bsim\b", h, re.I)] == []


def test_the_site_has_no_about_page_to_repeat_the_method(site: Path) -> None:
    assert not (site / "about.html").exists()


def test_the_page_sells_no_method_and_no_blind_runs(site: Path) -> None:
    main = _main(_page(site))
    text = _text(main).lower()
    assert 'id="method"' not in main and "our method" not in text and "phail paper" not in text
    for claim in ("blind", "standardized", "does not know the model", "same robot", "same objects", "not demos"):
        assert claim not in text, claim


def test_the_scene_choice_is_a_numbered_step_and_the_agent_line_is_said_once(site: Path) -> None:
    main = _main(_page(site))
    assert 'class="trust setup"' not in main and "You choose the scenes" not in main
    assert _text(main).lower().count("agent") == 2  # "agent-native, so your coding agent" in the lede only
    head = _section(main, "page-head page-head-strong")
    assert "agent-native" in head


def test_the_report_says_plainly_that_results_stay_private(site: Path) -> None:
    report = _section(_main(_page(site)), "report")
    assert "Your results stay private to your team." in report and "alone" not in report
    support = _section(_main(_page(site)), "support")
    assert "In simulation, a model runs many more episodes at a lower price." in support


def test_the_report_names_the_metrics_its_screens_show(site: Path) -> None:
    report = _section(_main(_page(site)), "report")
    metrics = re.search(r'<ul class="report-metrics">(.*?)</ul>', report, re.S)
    assert metrics
    assert re.findall(r"<li>([^<]+)</li>", metrics.group(1)) == [
        "The success rate of each model",
        "Successes per minute of robot time",
        "How each episode ended: success, failure, timeout or safety stop",
        "How far each episode got, and how long it took",
        "Camera views and robot data, step by step",
    ]
    assert report.index("report-metrics") < report.index("report-samples")
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    phone = ".home .report .report-metrics { grid-template-columns: minmax(0, 1fr); }"
    # The phone rule must come after the two-column base rule, or the base rule wins on a phone.
    assert css.index(".home .report .report-metrics { list-style: none;") < css.index(phone)


def test_the_report_captions_do_not_repeat_the_home_captions(site: Path) -> None:
    captions = set(re.findall(r"<figcaption>([^<]+)</figcaption>", _main(_page(site))))
    home = set(re.findall(r"<figcaption>([^<]+)</figcaption>", (site / "index.html").read_text()))
    assert captions and not captions & home


def test_every_button_row_is_centred_as_on_the_home_page() -> None:
    css = (Path(__file__).parent.parent / "theme/positronic/static/css/home.css").read_text()
    assert "justify-content: center;" in re.search(r"\.home \.actions \{[^}]*\}", css).group(0)
    assert not re.findall(r"\.actions \{[^}]*flex-start", css)
