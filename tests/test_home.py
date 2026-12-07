"""The home page leads with the product; the old home page is the For labs page at /labs."""

from __future__ import annotations

import json
import re
from decimal import Decimal
from pathlib import Path

import pytest
from conftest import PRICE_LIST, build_site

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


def test_home_opens_on_the_headline_the_offer_a_pay_as_you_go_line_and_two_buttons(site: Path) -> None:
    # The fixture: the cheapest 2-min sim episode is MolmoSpaces at $0.21, a 2-min rig episode is $30.
    assert _sections(site)[0] == (
        '<section class="hero"><h1>Evaluate your physical AI model on <em>real robots</em> and in simulation</h1>'
        '<p class="hero-lede">A pay-as-you-go platform to evaluate your physical AI model in RoboLab, MolmoSpaces and on a real robot arm, '
        'on commercially relevant manipulation tasks. You get a video of every episode, a score and, on a real robot, a detailed report.</p>'
        '<p class="hero-note">Pay as you go: from $0.21 an episode in simulation, no sales call, no upfront commitment. '
        '<a href="/pricing">See pricing</a></p>'
        '<div class="actions actions-even">'
        '<a class="act act-primary" href="/physical-ai-evaluation">Evaluate my model</a>'
        '<a class="act act-ghost" href="/labs#talk">Talk to us</a></div></section>'
    )


def test_home_and_labs_headlines_share_the_hero_accent(site: Path) -> None:
    for page in ("index.html", "labs.html"):
        hero = _main((site / page).read_text()).split("</section>", 1)[0]
        assert re.search(r'<section class="hero"><h1>[^<]*<em>[^<]+</em>', hero), page
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert css.count(".home h1 em {") == 1


def test_home_sections_come_in_the_approved_order(site: Path) -> None:
    def name(section: str) -> str:
        label = re.search(r'<span class="label">([^<]+)</span>', section)
        return label.group(1) if label else re.match(r'<section class="([^"]+)"', section).group(1)

    assert [name(s) for s in _sections(site)] == [
        "hero", "reel", "trusted", "testimonial", "How it works", "Sample report", "Robots and simulators", "PhAIL", "Latest",
    ]
    main = _main((site / "index.html").read_text())
    assert "Proof" not in main and "What you get back" not in main and "Where it runs" not in main
    # "What you get" is in "How it works", and the other sections carry each point of "How we are different".
    assert "What you get" not in main and "How we are different" not in main and 'class="cards"' not in main


def test_no_home_heading_ends_with_a_full_stop(site: Path) -> None:
    headings = re.findall(r"<h[1-4][^>]*>(.*?)</h[1-4]>", _main((site / "index.html").read_text()), re.DOTALL)
    assert headings
    assert [h for h in headings if re.sub(r"<[^>]+>", "", h).rstrip().endswith(".")] == []


def test_the_two_hero_buttons_share_one_size_and_keep_one_line(site: Path) -> None:
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert ".home .actions-even { display: grid; grid-template-columns: repeat(2, 13rem); }" in css
    assert ".home .actions-even .act { justify-content: center; white-space: nowrap; }" in css


def test_how_it_works_says_what_you_submit_and_what_you_get(site: Path) -> None:
    band = _band(site, "How it works")
    assert '<section class="band" id="how">' in band
    assert "<h2>You submit your model. You get videos, a score and a report</h2>" in band
    assert re.findall(r'<li><span class="flow-verb">([^<]+)</span><p>([^<]+)</p></li>', band) == [
        ("You submit", "Your model as a container image, or an endpoint you serve. "
         "Choose a real robot or a simulator, the tasks and the number of episodes. "
         "Use our command line tool or its Python client. "
         "Or give our prompt to a coding agent, such as Claude Code or Codex, and it submits for you."),
        ("You get", "A video of every episode from each camera, the robot data, a score and, on a real robot, a report. "
         "An email tells you when the run starts and ends, with the cost."),
    ]
    assert '<p class="flow-note">No sales call, no upfront commitment. Built to work with coding agents.</p>' in band
    assert f'<p class="more"><a href="{APP}/start">See the steps</a> · <a href="/docs">Read the docs</a></p>' in band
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
    assert ("<p>Common manipulation tasks: tasks from the DROID dataset on the Franka arm, "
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


def test_the_clip_of_one_public_phail_run_sits_under_the_buttons(site: Path) -> None:
    reel = _sections(site)[1]
    assert re.findall(r'<video [^>]*src="([^"]+)"', reel) == ["/media/phail-droid-1086.mp4"]
    assert 'poster="/media/phail-droid-1086-poster.jpg"' in reel
    assert "<figcaption" not in reel
    clip = ROOT / "content/media/phail-droid-1086.mp4"
    assert clip.stat().st_size < 5_000_000
    assert (site / "media/phail-droid-1086.mp4").is_file() and (site / "media/phail-droid-1086-poster.jpg").is_file()
    assert not (ROOT / "content/media/episode-1086.mp4").exists()
    # The clip sits in the hero's box, so it takes the width of the headline and the sub-line.
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert ".home .hero + .reel figure { max-width: none; }" in css
    assert "1064px" not in css and "1000px" not in css


def _section(site: Path, cls: str) -> str:
    found = [s for s in _sections(site) if s.startswith(f'<section class="{cls}"')]
    assert len(found) == 1, cls
    return found[0]


def test_customers_and_partners_links_each_logo_to_its_page(site: Path) -> None:
    trusted = _section(site, "trusted")
    assert '<p class="trusted-label">Customers and partners</p>' in trusted
    links = re.findall(r'<a class="trusted-(\w+)" href="([^"]+)"><svg [^>]*aria-label="([^"]+)"', trusted)
    assert links == [
        ("runway", "https://runway.com/", "Runway"),
        ("mimic", "https://www.mimicrobotics.com/", "mimic"),
        ("nebius", "https://nebius.com/blog/posts/nebius-partners-with-positronic-on-physical-ai-leaderboard", "Nebius"),
    ]
    assert re.findall(r'<span class="trusted-role">([^<]+)</span>', trusted) == ["design partner", "founding partner of PhAIL"]
    assert "Trusted by" not in (site / "index.html").read_text()


def test_the_home_page_quotes_no_partner(site: Path) -> None:
    """Runway is named only as a design partner, with its logo: no quote, no figure, no "referenced by"."""
    main = _main((site / "index.html").read_text())
    assert "Andy Chen" not in main and "Referenced by" not in main
    assert "independent third-party evaluations" not in main
    assert re.findall(r"<blockquote>([^<]+)</blockquote>", main) == ["Quote from mimic: placeholder, not yet asked."]


def test_the_mimic_quote_slot_says_it_is_a_placeholder(site: Path) -> None:
    """Nobody has asked mimic for a quote yet, so the slot puts no words in mimic's name."""
    card = _section(site, "testimonial")
    assert card == (
        '<section class="testimonial"><figure class="quote quote-empty"><blockquote>Quote from mimic: placeholder, not yet asked.</blockquote>'
        "<figcaption>mimic</figcaption></figure></section>"
    )


def test_the_partner_row_names_black_forest_labs_only_as_the_evaluator_of_flux_3_action(site: Path) -> None:
    trusted = _section(site, "trusted")
    assert trusted.endswith(
        '<p class="trusted-refs"><a href="https://bfl.ai/models/flux-3-action">'
        "Black Forest Labs names Positronic as the independent evaluator of FLUX 3 Action</a></p>"
        '<p class="trusted-independent">Independent: we train no models and we sell no robots.</p></section>'
    )
    # Black Forest Labs is not a partner, so it has no logo in the row.
    assert "trusted-bfl" not in trusted
    assert "before its release" not in (site / "index.html").read_text()


def test_the_price_line_is_quieter_than_the_name(site: Path) -> None:
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert ".home .env-price { font-size: 0.85rem; color: var(--dim); }" in css


def test_home_has_no_for_labs_card_and_no_closing_call_to_action(site: Path) -> None:
    main = _main((site / "index.html").read_text())
    assert "labs-cta" not in main and "home-more" not in main
    assert '<section class="band" id="latest">' in _sections(site)[-1]
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert "labs-cta" not in css


def test_every_no_commitment_line_says_no_upfront_commitment(site: Path) -> None:
    text = re.sub(r"<[^>]+>", " ", _main((site / "index.html").read_text()))
    assert text.count("no upfront commitment") == 2
    assert re.search(r"no commitment", text) is None


def test_the_home_page_never_says_evals(site: Path) -> None:
    html = (site / "index.html").read_text()
    assert re.search(r"\bevals\b", html, re.IGNORECASE) is None
    assert re.search(r"\bevals\b", (ROOT / "content/pages/index.md").read_text(), re.IGNORECASE) is None


def test_the_hero_names_only_the_simulators_the_price_list_names(tmp_path: Path) -> None:
    price_list = json.loads(PRICE_LIST.read_text())
    price_list["sim"] = [line for line in price_list["sim"] if line["simulator"] == "robolab"]
    source = tmp_path / "pricing.json"
    source.write_text(json.dumps(price_list))
    build_site(tmp_path / "out", source).check_returncode()
    hero = _sections(tmp_path / "out")[0]
    assert "evaluate your physical AI model in RoboLab and on a real robot arm, on commercially relevant manipulation tasks." in hero
    assert "MolmoSpaces" not in hero and "{PRICE_PLACES}" not in hero


def test_the_phail_band_links_the_leaderboard_only(site: Path) -> None:
    band = _band(site, "PhAIL")
    assert '<section class="band" id="phail">' in band
    # A heading that names the test says "benchmark".
    assert "<h2>We make PhAIL, the public benchmark for physical AI</h2>" in band
    assert re.findall(r"<p>([^<]+)</p>", band) == [
        "PhAIL ranks AI models that control robot arms, on real robots and in simulation, on a public leaderboard. "
        "Every run is on video.",
        "It is for teams who build robot models and want an independent score, and for teams who choose a model for their robots.",
        "1 Dec 2026: GPT-6.2 Astra takes first place on DROID: Everyday tasks.",
    ]
    assert "<h3>Latest result</h3>" in band
    assert '<img src="/media/phail-droid-gpt-6-2-astra-progress.png"' in band
    assert re.findall(r'<a href="([^"]+)">([^<]+)</a>', band) == [
        ("https://phail.ai", "See the leaderboard"),
    ]
    assert "$" not in band and "free" not in band.lower()


def test_the_home_page_offers_no_place_on_the_leaderboard(site: Path) -> None:
    """A leaderboard entry starts on phail.ai, and a person reviews it: the home page only evaluates."""
    page = (site / "index.html").read_text()
    assert "phail.ai/eval" not in page and "phail.ai/submit" not in page
    assert "Submit your model" not in page


def _newest_posts(count: int) -> list[tuple[str, str]]:
    """The slug and the title of the newest blog posts, read from the files of the posts."""
    posts = []
    for path in (ROOT / "content/blog").glob("*.md"):
        meta = dict(re.findall(r"^(\w+): (.+)$", path.read_text().split("\n\n", 1)[0], re.MULTILINE))
        posts.append((meta["Date"], meta.get("URL", meta["Slug"]), meta["Title"]))
    return [(url, title) for _date, url, title in sorted(posts, reverse=True)[:count]]


def test_latest_shows_the_three_newest_blog_posts(site: Path) -> None:
    band = _band(site, "Latest")
    cards = re.findall(
        r'<li><a class="post" href="/([^"]+)"><img src="/[^"]+" alt="" [^>]*loading="lazy">'
        r'<span class="post-date">[^<]+</span><span class="post-title">([^<]+)</span></a></li>',
        band,
    )
    assert [(url, title.replace("&#39;", "'")) for url, title in cards] == _newest_posts(3)
    assert '<p class="more"><a href="/blog">All posts</a></p>' in band
    assert "{LATEST_POSTS}" not in band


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
    assert f'<p class="hero-note">Pay as you go: from ${sim:f} an episode in simulation, no sales call, no upfront commitment. ' in hero
    assert "{PRICE_FROM}" not in hero


def test_the_sample_report_is_four_small_slides(site: Path) -> None:
    band = _band(site, "Sample report")
    assert "<h2>See a sample report</h2>" in band
    images = re.findall(r'<img src="/media/([^"]+)" alt="[^"]+" width="\d+" height="\d+" loading="lazy">', band)
    assert images == [
        "report-sample-summary.webp",
        "report-sample-successes.webp",
        "report-sample-replay.webp",
        "report-sample-episode.webp",
    ]
    for image in images:
        assert (ROOT / "content/media" / image).stat().st_size < 80_000
        assert (site / "media" / image).is_file()
    assert re.findall(r'<span class="slide-tag">([^<]+)</span>', band) == ["Report", "Successes", "Replay", "Episode"]
    assert len(re.findall(r'<button type="button" aria-label="[^"]+"></button>', band)) == 4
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
