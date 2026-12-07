"""The home page leads with the product; the old home page is the For labs page at /labs."""

from __future__ import annotations

import json
import re
from decimal import Decimal
from pathlib import Path

import pytest
import phail_board
import pricing
from conftest import PHAIL_PAGE, PRICE_LIST, build_site

ROOT = Path(__file__).resolve().parent.parent
APP = "https://console.positronic.ro"


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def _main(html: str) -> str:
    match = re.search(r"<main>(.*?)</main>", html, re.DOTALL)
    assert match, "no main"
    return match.group(1)


def _sections(site: Path) -> list[str]:
    return re.findall(r"<section\b.*?</section>", _main((site / "index.html").read_text()), re.DOTALL)


def _band(site: Path, label: str) -> str:
    bands = [s for s in _sections(site) if f'<span class="label">{label}</span>' in s]
    assert len(bands) == 1, label
    return bands[0]


def test_home_opens_on_the_headline_one_short_line_two_buttons_and_a_small_price_line(site: Path) -> None:
    # The fixture: the cheapest 2-min sim episode is MolmoSpaces at $0.21.
    assert _sections(site)[0] == (
        '<section class="hero"><p class="hero-kicker">Is your model a top model?</p>'
        '<h1>The new standard for <em>physical AI evaluation</em></h1>'
        '<p class="hero-lede">Robots seem to be everywhere, or soon will be. How well they will perform is still a guess. '
        'Test your model on real robots and in simulation, with a video and a result for every run.</p>'
        '<div class="actions actions-even">'
        '<a class="act act-primary" href="/physical-ai-evaluation">Evaluate my model</a>'
        '<a class="act act-ghost" href="#report">See a sample report</a></div>'
        f'<p class="hero-note">Pay as you go, <a href="/pricing">from $0.21 an episode in simulation</a>. '
        'No sales call, no upfront commitment. <a href="/labs#talk">Talk to us</a></p></section>'
    )


def test_the_sample_report_button_opens_the_report_tab(site: Path) -> None:
    band = _band(site, "What you get")
    assert '<div class="slides tabs" id="report" data-slides>' in band
    assert '<button type="button" role="tab" data-hash="report">Report</button>' in band
    js = (ROOT / "theme/positronic/static/js/slides.js").read_text()
    assert 'location.hash' in js and 'addEventListener("hashchange", openHash)' in js


def test_home_and_labs_headlines_share_the_hero_accent(site: Path) -> None:
    for page in ("index.html", "labs.html"):
        hero = _main((site / page).read_text()).split("</section>", 1)[0]
        assert re.search(r'<section class="hero">(?:<p class="hero-kicker">[^<]+</p>)?<h1>[^<]*<em>[^<]+</em>', hero), page
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert css.count(".home h1 em {") == 1


def test_home_sections_come_in_the_approved_order(site: Path) -> None:
    def name(section: str) -> str:
        label = re.search(r'<span class="label">([^<]+)</span>', section)
        return label.group(1) if label else re.match(r'<section class="([^"]+)"', section).group(1)

    # The logo row comes before the clip, so both fit the first screen of a 1440x900 window.
    # Then the problem, how we solve it, and what you get; the secondary parts come last.
    assert [name(s) for s in _sections(site)] == [
        "hero", "trusted", "reel", "The problem", "How we solve it", "What you get", "Robots and simulators", "PhAIL", "Community",
    ]
    main = _main((site / "index.html").read_text())
    assert "Proof" not in main and "What you get back" not in main and "Where it runs" not in main
    assert "Why Positronic" not in main and "Latest" not in main
    assert "<h2>What you get" not in main and 'class="cards"' not in main and 'id="report"' in main


def test_no_one_phrase_home_heading_ends_with_a_full_stop(site: Path) -> None:
    """A heading of two sentences keeps both full stops: "Send your model. See how it performs."."""
    headings = re.findall(r"<h[1-4][^>]*>(.*?)</h[1-4]>", _main((site / "index.html").read_text()), re.DOTALL)
    assert headings
    texts = [re.sub(r"<[^>]+>", "", h).strip() for h in headings]
    assert [h for h in texts if h.endswith(".") and ". " not in h] == []


def test_the_two_hero_buttons_share_one_size_and_keep_one_line(site: Path) -> None:
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert ".home .actions-even { display: grid; grid-template-columns: repeat(2, 13rem); }" in css
    assert ".home .actions-even .act { justify-content: center; white-space: nowrap; }" in css


def test_how_it_works_says_what_you_send_in_one_line_and_shows_what_you_get_in_tabs(site: Path) -> None:
    band = _band(site, "What you get")
    assert '<section class="band" id="how">' in band
    assert "<h2>Send your model. See how it performs.</h2>" in band
    assert re.findall(r"<p>([^<]+)</p>", band) == [
        "Send a container image or an endpoint you serve. Pick real robots or simulation, the tasks and the number of episodes. "
        "Submit with our command line tool, its Python client or a coding agent.",
    ]
    assert re.findall(r'<button type="button" role="tab"[^>]*>([^<]+)</button>', band) == ["Video", "Robot data", "Score", "Report"]
    assert f'<p class="more"><a href="/physical-ai-evaluation#results">What you get, in full</a> · <a href="{APP}/start">See the steps</a> · <a href="/docs">Read the docs</a></p>' in band
    main = _main((site / "index.html").read_text())
    assert "<pre" not in main and "<code" not in main and "positronic eval" not in main
    # The name of the offer is not a heading.
    assert re.search(r"<h[1-4][^>]*>[^<]*(pay-as-you-go|self-serve)", main, re.IGNORECASE) is None


def _environments(site: Path) -> list[tuple[str, str, str]]:
    return re.findall(
        r'<li class="env"><span class="env-kind">([^<]+)</span><span class="env-name">([^<]+)</span>'
        r'<span class="env-price">([^<]+)</span></li>',
        _band(site, "Robots and simulators"),
    )


def test_where_it_runs_prices_a_two_minute_episode_from_the_price_list(site: Path) -> None:
    # The fixture: 1000 units a credit, $5 a credit. A 2-min rig episode is 2000 + 2 x 2000 units;
    # RoboLab (hosted only) 4 + 2 x 100 units; MolmoSpaces (own server only) 2 + 2 x 20 units.
    assert _environments(site) == [
        ("Real robot", "Franka FR3 (DROID)", "from $30 per 2-min episode"),
        ("Real robot", "Bimanual YAM", "from $30 per 2-min episode"),
        ("Simulator", "RoboLab", "from $1.02 per 2-min episode"),
        ("Simulator", "MolmoSpaces", "from $0.21 per 2-min episode"),
    ]
    band = _band(site, "Robots and simulators")
    assert ("<p class=\"robots-line\">Common manipulation tasks: tasks from the DROID dataset on the Franka arm, "
            "and the RoboLab and MolmoSpaces task sets in simulation.</p>") in band
    assert '<a href="/pricing">' in band
    assert "{PRICE_ENVIRONMENTS}" not in band


def test_each_home_figure_is_the_cheapest_default_total_on_pricing(tmp_path: Path) -> None:
    # Both hostings of each simulator, so the home page must take the cheaper one.
    price_list = json.loads(PRICE_LIST.read_text())
    price_list["sim"] += [
        {"simulator": "robolab", "hosting": "own_server", "price": {"episode_units": 3, "minute_units": 60, "duration_rounding_sec": 10}},
        {"simulator": "molmospaces", "hosting": "hosted", "price": {"episode_units": 5, "minute_units": 300, "duration_rounding_sec": 10}},
    ]
    source = tmp_path / "pricing.json"
    source.write_text(json.dumps(price_list))
    build_site(tmp_path / "out", source).check_returncode()
    totals = re.findall(r'<tr data-episode="[^"]+" data-minute="[^"]+"><td>([^<]+)</td>.*?<td class="pf-total">\$([^<]+)</td>',
                        (tmp_path / "out" / "pricing.html").read_text())
    rows = {"Franka FR3 (DROID)": "Real robot: Franka DROID", "Bimanual YAM": "Real robot: two-arm YAM",
            "RoboLab": "RoboLab simulator", "MolmoSpaces": "MolmoSpaces simulator"}
    for _kind, name, price in _environments(tmp_path / "out"):
        cheapest = min((Decimal(total) for row, total in totals if row.startswith(rows[name])), default=None)
        assert cheapest is not None, name
        assert price == f"from ${cheapest:f} per 2-min episode", name


def test_where_it_runs_lists_only_the_simulators_the_price_list_names(tmp_path: Path) -> None:
    price_list = json.loads(PRICE_LIST.read_text())
    price_list["sim"] = [line for line in price_list["sim"] if line["simulator"] == "robolab"]
    source = tmp_path / "pricing.json"
    source.write_text(json.dumps(price_list))
    build_site(tmp_path / "out", source).check_returncode()
    html = (tmp_path / "out" / "index.html").read_text()
    assert re.findall(r'<span class="env-name">([^<]+)</span>', html) == ["Franka FR3 (DROID)", "Bimanual YAM", "RoboLab"]


def test_the_clip_and_the_phail_panel_sit_under_the_logo_row(site: Path) -> None:
    reel = _section(site, "reel")
    assert re.findall(r'<video [^>]*src="([^"]+)"', reel) == ["/media/phail-droid-1086.mp4"]
    assert 'poster="/media/phail-droid-1086-poster.jpg"' in reel
    assert "<figcaption" not in reel
    clip = ROOT / "content/media/phail-droid-1086.mp4"
    assert clip.stat().st_size < 5_000_000
    assert (site / "media/phail-droid-1086.mp4").is_file() and (site / "media/phail-droid-1086-poster.jpg").is_file()
    assert not (ROOT / "content/media/episode-1086.mp4").exists()
    assert reel.endswith("</figure>" + phail_board.panel(phail_board.parse(PHAIL_PAGE.read_text())) + "</section>")
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert ".home .trusted + .reel {" in css
    assert ".home .hero + .reel" not in css


def test_the_phail_panel_shows_the_top_five_of_the_public_board(site: Path) -> None:
    panel = _section(site, "reel").split("</figure>", 1)[1]
    rows = re.findall(
        r'<span class="toplist-rank">([^<]+)</span><span class="toplist-model"><span class="toplist-name">([^<]+)</span>'
        r'<span class="toplist-maker">([^<]+)</span></span><span class="toplist-score">([^<]+)</span>', panel)
    assert rows == [
        ("1", "GPT-6.2 Astra", "OpenAI", "80.9"),
        ("2–5", "FLUX-mimic-x", "mimic", "68.1"),
        ("2–6", "Cosmos3 Nano", "NVIDIA", "64.4"),
        ("2–6", "Praxis-1", "Runway", "62.8"),
        ("2–8", "Claude Fable 5.2", "Anthropic", "60.7"),
    ]
    assert '<p class="toplist-ref">Human operator: 95.5</p>' in panel
    assert '<p class="toplist-kicker">From PhAIL, the public leaderboard we run</p>' in panel
    assert '<p class="toplist-sub">DROID everyday tasks on a Franka arm · % success in 4&nbsp;min</p>' in panel
    assert ('<p class="toplist-entry">Physical AI labs can submit their model to PhAIL. Entries start on '
            '<a href="https://phail.ai">phail.ai</a>, and a person reviews each one.</p>') in panel
    assert '<p class="toplist-foot">Updated 1 Dec 2026 · <a href="https://phail.ai">See the leaderboard</a></p>' in panel
    assert phail_board.PLACEHOLDER not in (site / "index.html").read_text()


def _section(site: Path, cls: str) -> str:
    found = [s for s in _sections(site) if s.startswith(f'<section class="{cls}"')]
    assert len(found) == 1, cls
    return found[0]


def test_the_logo_row_links_each_logo_to_its_page_with_no_label_and_no_roles(site: Path) -> None:
    trusted = _section(site, "trusted")
    links = re.findall(r'<a class="trusted-(\w+)" href="([^"]+)"><svg [^>]*aria-label="([^"]+)"', trusted)
    assert links == [
        ("runway", "https://runwayml.com/product/robotics", "Runway"),
        ("bfl", "https://bfl.ai/models/flux-3-action", "Black Forest Labs"),
        ("nebius", "https://nebius.com/blog/posts/nebius-partners-with-positronic-on-physical-ai-leaderboard", "Nebius"),
        ("mimic", "https://www.mimicrobotics.com/", "mimic"),
    ]
    assert trusted.endswith('</figure><p class="trusted-team"><a href="/about">'
                            "Built by engineers from Google Search, Snowflake and Farfetch</a></p></section>")
    assert "trusted-role" not in trusted and "trusted-label" not in trusted and "partner" not in re.sub(r"<[^>]+>", "", trusted)
    page = (site / "index.html").read_text()
    assert "Trusted by" not in page and "Referenced by" not in page
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert ".home .trusted-logos a { display: block; color: #8a8a8a;" in css


def test_one_runway_quote_sits_under_the_logo_row(site: Path) -> None:
    trusted = _section(site, "trusted")
    assert ('</ul><figure class="quote quote-home"><blockquote>Positronic lets us evaluate checkpoints continuously '
            'as we train, so we can course-correct our research quickly.</blockquote>'
            '<figcaption>Andy Chen, Head of Robotics, Runway</figcaption></figure><p class="trusted-team">') in trusted
    main = _main((site / "index.html").read_text())
    assert main.count("<blockquote") == 1 and "placeholder" not in main.lower()
    assert "<!--" not in (ROOT / "content/pages/index.md").read_text()


def test_the_problem_is_the_slogan_and_one_line_with_no_links(site: Path) -> None:
    band = _band(site, "The problem")
    assert '<h2 class="slogan"><s>Hype</s> Evidence</h2>' in band
    assert '<p class="mission-line">A demo shows the best run. We show every run, on a real robot.</p>' in band
    assert "<a " not in band and "proofs" not in band


def test_how_we_solve_it_is_three_short_lines_of_one_sentence(site: Path) -> None:
    band = _band(site, "How we solve it")
    assert re.findall(r"<li><b>([^<]+)</b> ([^<]+)</li>", band) == [
        ("Real robots first.", "Simulation when you need scale."),
        ("Blind runs.", "The scoring is fixed before the first run."),
        ("Independent.", "We train no models and we sell no robots."),
    ]


def test_the_price_line_is_quieter_than_the_name(site: Path) -> None:
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert ".home .env-price { font-size: 0.85rem; color: var(--dim); }" in css


def test_home_has_no_for_labs_card_and_no_closing_call_to_action(site: Path) -> None:
    main = _main((site / "index.html").read_text())
    assert "labs-cta" not in main and "home-more" not in main
    assert '<section class="band" id="phail">' in _sections(site)[-2]
    assert '<section class="band community" id="community">' in _sections(site)[-1]
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert "labs-cta" not in css


def test_every_no_commitment_line_says_no_upfront_commitment(site: Path) -> None:
    text = re.sub(r"<[^>]+>", " ", _main((site / "index.html").read_text()))
    assert text.count("no upfront commitment") == 1
    assert re.search(r"no commitment", text) is None


def test_the_home_page_never_says_evals(site: Path) -> None:
    html = (site / "index.html").read_text()
    assert re.search(r"\bevals\b", html, re.IGNORECASE) is None
    assert re.search(r"\bevals\b", (ROOT / "content/pages/index.md").read_text(), re.IGNORECASE) is None


def test_home_headings_are_large_and_bold(site: Path) -> None:
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    h2 = re.search(r"\.home h2 \{(.*?)\}", css, re.DOTALL).group(1)
    assert "font-size: 40px;" in h2 and "font-weight: 700;" in h2


def test_the_phail_band_splits_the_public_board_from_a_private_run(site: Path) -> None:
    band = _band(site, "PhAIL")
    assert '<section class="band" id="phail">' in band
    assert ('<p class="split">PhAIL is our public leaderboard. Your own evaluation is private: '
            'the results go to you alone. <a href="https://phail.ai">See the leaderboard</a></p>') in band
    assert "<img" not in band and "<h2" not in band and "<h3" not in band
    assert re.findall(r'<a href="([^"]+)">([^<]+)</a>', band) == [
        ("https://phail.ai", "See the leaderboard"),
    ]
    assert "$" not in band and "free" not in band.lower()


def test_the_home_page_offers_no_place_on_the_leaderboard(site: Path) -> None:
    """A leaderboard entry starts on phail.ai, and a person reviews it: the home page only evaluates."""
    page = (site / "index.html").read_text()
    assert "benchmark" not in _main(page).lower()
    assert "phail.ai/eval" not in page and "phail.ai/submit" not in page
    assert "Submit your model" not in page


def _newest_posts(count: int) -> list[tuple[str, str]]:
    """The slug and the title of the newest blog posts, read from the files of the posts."""
    posts = []
    for path in (ROOT / "content/blog").glob("*.md"):
        meta = dict(re.findall(r"^(\w+): (.+)$", path.read_text().split("\n\n", 1)[0], re.MULTILINE))
        posts.append((meta["Date"], meta.get("URL", meta["Slug"]), meta["Title"]))
    return [(url, title) for _date, url, title in sorted(posts, reverse=True)[:count]]


def test_a_thin_bar_at_the_top_names_the_newest_blog_post(site: Path) -> None:
    main = _main((site / "index.html").read_text())
    bar = re.search(r'<div class="home">\s*<p class="newbar"><a href="/([^"]+)"><b>New:</b> ([^<]+) · <span>Read more</span></a></p>', main)
    assert bar, "no New bar at the top"
    assert [(bar.group(1), bar.group(2).replace("&#39;", "'"))] == _newest_posts(1)
    assert main.index('class="newbar"') < main.index('<section class="hero">')
    assert 'class="posts"' not in main and "{LATEST_POSTS}" not in main
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert ".home .post" not in css


def test_home_title_names_the_headline(site: Path) -> None:
    html = (site / "index.html").read_text()
    assert "<title>Positronic Robotics: test your physical AI on real robots and in sim</title>" in html


def test_home_keeps_the_footer(site: Path) -> None:
    html = (site / "index.html").read_text()
    assert '<footer class="site-footer">' in html
    assert 'id="contact-form"' not in html


def test_no_page_shows_the_competition_strip(site: Path) -> None:
    pages = sorted(site.rglob("*.html"))
    assert pages
    for page in pages:
        html = page.read_text()
        assert 'class="announce' not in html, page.name
        assert "utm_medium=banner" not in html, page.name
    assert ".announce" not in (ROOT / "theme/positronic/static/css/style.css").read_text()


def test_labs_carries_the_old_home_page(site: Path) -> None:
    main = _main((site / "labs.html").read_text())
    assert "<h1>The new standard&nbsp;of <em>Physical AI evaluation</em></h1>" in main
    assert "<figcaption>Andy Chen, Head of Robotics, Runway</figcaption>" in main
    assert '<a class="act act-primary" href="#talk">Talk to us</a>' in main
    assert '<a class="act act-ghost" href="https://phail.ai">See the leaderboard' in main
    assert re.findall(r'<span class="card-label">([^<]+)</span>', main) == ["Problem", "Method", "Protocol"]
    assert 'read the <a href="https://arxiv.org/abs/2605.29710">PhAIL paper</a> on arXiv.' in main
    assert '<section class="band close" id="talk">' in main
    assert '<form class="contact" id="contact-form">' in main
    assert "contact.js" in (site / "labs.html").read_text()


def test_no_link_opens_the_contact_form_on_the_home_page(site: Path) -> None:
    pages = sorted(site.rglob("*.html"))
    assert pages
    for page in pages:
        hrefs = re.findall(r'href="([^"]+)"', page.read_text())
        stale = [h for h in hrefs if h.endswith("/#talk") or (h.startswith("#talk") and page.name != "labs.html")]
        assert stale == [], page.relative_to(site)


def test_labs_is_in_the_sitemap(site: Path) -> None:
    locs = re.findall(r"<loc>([^<]+)</loc>", (site / "sitemap.xml").read_text())
    assert "https://positronic.ro/labs" in locs
    assert "https://positronic.ro/" in locs


def test_the_hero_price_line_takes_the_cheapest_sim_and_the_rig_total_from_pricing(tmp_path: Path) -> None:
    price_list = json.loads(PRICE_LIST.read_text())
    price_list["sim"] += [
        {"simulator": "robolab", "hosting": "own_server", "price": {"episode_units": 1, "minute_units": 10, "duration_rounding_sec": 10}},
    ]
    source = tmp_path / "pricing.json"
    source.write_text(json.dumps(price_list))
    build_site(tmp_path / "out", source).check_returncode()
    totals = re.findall(r'<tr data-episode="[^"]+" data-minute="[^"]+"><td>([^<]+)</td>.*?<td class="pf-total">\$([^<]+)</td>',
                        (tmp_path / "out" / "pricing.html").read_text())
    sim = min(Decimal(total) for row, total in totals if " simulator" in row)
    rig = {total for row, total in totals if row.startswith("Real robot")}
    assert len(rig) == 1
    hero = _sections(tmp_path / "out")[0]
    assert f'<p class="hero-note">Pay as you go, <a href="/pricing">from ${sim:f} an episode in simulation</a>. ' in hero
    assert pricing.FROM_PLACEHOLDER not in hero


def test_what_you_get_is_a_video_tab_and_three_report_screens(site: Path) -> None:
    band = _band(site, "What you get")
    # The Video tab plays a real episode; each other tab is one screen of the report.
    video = re.search(r'<li class="slide"><figure><video src="/media/([^"]+)" poster="/media/([^"]+)" autoplay muted loop playsinline controls', band)
    assert video and band.index("<video") < band.index("<img")
    for media in video.groups():
        assert (site / "media" / media).is_file(), media
    assert (ROOT / "content/media" / video.group(1)).stat().st_size < 1_000_000
    images = re.findall(r'<img src="/media/([^"]+)" alt="[^"]+" width="\d+" height="\d+" loading="lazy">', band)
    assert images == [
        "home-tab-robot-data.webp",
        "home-tab-score.webp",
        "home-tab-report.webp",
    ]
    # Each screen has the shape of the episode video, so the tab frame keeps one height.
    for width, height in re.findall(r'<img src="/media/home-tab-[^"]+" alt="[^"]+" width="(\d+)" height="(\d+)"', band):
        assert int(width) * 9 == int(height) * 16
    for image in images:
        assert (ROOT / "content/media" / image).stat().st_size < 80_000
        assert (site / "media" / image).is_file()
    assert "slides-prev" not in band and "slides-next" not in band
    assert "slides.js" in (site / "index.html").read_text()
    assert (site / "theme/positronic/static/js/slides.js").is_file()
    # A share link of a run expires after 7 days, so the sample is pictures only.
    assert "app.positronic.ro" not in band


def test_the_slides_fit_the_column_on_a_narrow_screen() -> None:
    """The wide-screen rule pulls the slides left into the rail; a narrow screen has no rail, so a later rule undoes it."""
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    base = css.index(".home .slides { margin: 22px 0 0 calc(-1 * (var(--rail) + var(--gutter))); }")
    narrow = css.rfind("@media (max-width: 900px) {\n  .home .slides { margin-left: 0; }\n}")
    assert narrow > base


def _css_rules(css: str) -> list[tuple[str, str, int]]:
    """Each rule of a style sheet as (media query or "", selector, position), in file order."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)
    rules, media, depth, start = [], "", 0, 0
    for match in re.finditer(r"[{}]", css):
        if match.group() == "{":
            head = css[start:match.start()].strip()
            if head.startswith("@"):
                media = head
            else:
                rules.append((media if depth else "", head, match.start()))
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                media = ""
        start = match.end()
    return rules


def test_every_phone_rule_of_the_home_page_comes_after_its_base_rule() -> None:
    """A narrow-screen override that comes before its base rule loses to it, and the page overflows a phone."""
    rules = _css_rules((ROOT / "theme/positronic/static/css/home.css").read_text())
    base = {}
    for media, selectors, pos in rules:
        if not media:
            for selector in selectors.split(","):
                base.setdefault(selector.strip(), []).append(pos)
    late = []
    for media, selectors, pos in rules:
        if "max-width" not in media:
            continue
        for selector in selectors.split(","):
            if any(b > pos for b in base.get(selector.strip(), [])):
                late.append(selector.strip())
    assert late == []


def test_the_home_page_fits_a_phone_screen_in_one_column_of_proofs() -> None:
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    phone = [sel for media, sel, _ in _css_rules(css) if "max-width: 640px" in media]
    assert ".home .proofs" in phone
    assert "claims" not in css


def test_the_home_page_ends_with_discord_the_paper_and_open_source(site: Path) -> None:
    community = _sections(site)[-1]
    assert "<h2>Join the community</h2>" in community
    assert "<p>People who build and test physical AI share results, tools and research.</p>" in community
    assert re.findall(r'<li><a href="([^"]+)"><b>([^<]+)</b>', community) == [
        ("https://discord.gg/PXvBy4NBgv", "Discord"),
        ("https://arxiv.org/abs/2605.29710", "Our paper"),
        ("https://github.com/Positronic-Robotics/positronic", "Open source"),
    ]
    assert '<p class="more"><a href="/blog">Read the blog</a></p>' in community
