"""The home page sells evaluation: the question, the logos, two doors (labs and industry), what an evaluation includes, why it matters, the price."""

from __future__ import annotations

import json
import re
from decimal import Decimal
from pathlib import Path

import pytest
import pricing
from conftest import PRICE_LIST, build_site

ROOT = Path(__file__).resolve().parent.parent
APP = "https://console.positronic.ro"


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def _main(html: str) -> str:
    match = re.search(r"<main[^>]*>(.*?)</main>", html, re.DOTALL)
    assert match, "no main"
    return match.group(1)


def _sections(site: Path) -> list[str]:
    return re.findall(r"<section\b.*?</section>", _main((site / "index.html").read_text()), re.DOTALL)


def _name(section: str) -> str:
    """A section's id, else its first class."""
    found = re.match(r'<section class="([^" ]+)[^"]*"(?: id="([^"]+)")?', section)
    assert found, section[:80]
    return found.group(2) or found.group(1)


def _section(site: Path, name: str) -> str:
    found = [s for s in _sections(site) if _name(s) == name]
    assert len(found) == 1, name
    return found[0]


def _text(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


def _css() -> str:
    return (ROOT / "theme/positronic/static/css/home.css").read_text()


# "Evaluate my model" opens the check-out on every page of the site.
EVALUATE = f'<a class="act act-primary" href="{APP}/start">Evaluate my model</a>'


def test_home_opens_two_doors_after_the_logos_and_shows_why_evaluation_matters_before_the_price(site: Path) -> None:
    # What it is, who trusts it, which door is yours, what you get, why it matters, what it costs.
    assert [_name(s) for s in _sections(site)] == ["hero", "trusted", "doors", "how", "proof", "price"]


def test_each_door_has_its_button_and_a_link_to_its_page(site: Path) -> None:
    doors = _section(site, "doors")
    assert doors.startswith('<section class="block doors" id="doors" aria-label="Who we work with"><div class="doors-row">')
    found = re.findall(
        r'<div class="door"><h2>([^<]+)</h2><p>([^<]+)</p><div class="actions"><a class="act act-primary" href="([^"]+)">([^<]+)</a></div>'
        r'<p class="door-link"><a class="act-link" href="([^"]+)">([^<]+)</a></p></div>', doors)
    # The button leads where its label leads on every page; the link under it opens the page, as the menu item does.
    assert found == [
        ("Building a model?", "Test it on real robots and in simulation. Get an independent score and the data of every episode.",
         f"{APP}/start", "Evaluate my model", "/physical-ai-evaluation", "For labs →"),
        ("Deploying robots?", "We run custom evaluations on your own tasks and objects, and advise you on which model to deploy.",
         "/contact?topic=deployment", "Talk to us", "/robot-deployment", "For industry →"),
    ]
    # The door links share the style of the PhAIL link under the reel.
    assert ".home .proof-link a, .home .door-link a {" in _css()
    # Both buttons are `.act` links and both page links `.act-link`, so Plausible counts each click as a CTA click.
    assert ".home .doors-row { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr));" in _css()
    assert "@media (max-width: 760px) {\n  .home .doors-row { grid-template-columns: minmax(0, 1fr); }" in _css()


def test_the_founders_evidence_block_left_the_home_page(site: Path) -> None:
    main = _main((site / "index.html").read_text())
    assert "<s>Hype</s>" not in main and "We met at Google" not in main and "why-sign" not in main


HERO_FILM = (
    '<video class="hero-film" autoplay muted loop playsinline preload="auto" poster="/media/home-hero-film-poster.jpg" '
    'aria-hidden="true" tabindex="-1"><source src="/media/home-hero-film-portrait.mp4" type="video/mp4" '
    'media="(max-width: 760px)" /><source src="/media/home-hero-film.mp4" type="video/mp4" /></video>'
)


def test_what_it_is_is_the_question_one_sentence_two_buttons_and_the_price_and_no_leaderboard_line(site: Path) -> None:
    # The fixture prices: $0.21 a simulation episode, $30 a real-robot episode.
    assert _sections(site)[0] == (
        '<section class="hero"><h1>Is your model a <em>top model</em>?</h1>'
        '<p class="hero-lede">Evaluate your physical AI model on real robots and in simulation. '
        'Get an independent, third-party score—plus detailed, actionable data you need to build and deploy with confidence.</p>'
        f'<div class="actions actions-even">{EVALUATE}'
        '<a class="act act-ghost" href="/pricing">See pricing</a></div>'
        '<p class="hero-price">Pay as you go: from $0.21 an episode in simulation, $30 on a real robot.</p>'
        f'{HERO_FILM}</section>'
    )


def test_the_first_screen_runs_over_a_muted_film_of_the_lab_that_keeps_the_text_readable(site: Path) -> None:
    for media in ("home-hero-film.mp4", "home-hero-film-portrait.mp4", "home-hero-film-poster.jpg"):
        assert (site / "media" / media).is_file(), media
    for media in ("home-hero-film.mp4", "home-hero-film-portrait.mp4"):
        assert (ROOT / "content/media" / media).stat().st_size < 1_200_000, media
    css = _css()
    assert ".home .hero-film {\n  position: absolute;\n  inset: 0;" in css
    assert "rgba(17, 17, 17, 0.70) 0%" in css
    assert "@media (prefers-reduced-motion: reduce) {\n  .home .hero-film { display: none; }" in css


def test_a_report_link_opens_the_report_tab(site: Path) -> None:
    band = _section(site, "how")
    assert '<div class="slides tabs" id="report" data-slides>' in band
    assert '<button type="button" role="tab" data-hash="report">Report</button>' in band
    js = (ROOT / "theme/positronic/static/js/slides.js").read_text()
    assert 'location.hash' in js and 'addEventListener("hashchange", openHash)' in js


def test_the_tabs_follow_the_tab_pattern_for_keys_and_screen_readers() -> None:
    js = (ROOT / "theme/positronic/static/js/slides.js").read_text()
    for part in ('setAttribute("aria-controls"', 'setAttribute("role", "tabpanel")', 'setAttribute("aria-labelledby"',
                 "ArrowRight:", "ArrowLeft:", "Home:", "End:", "tabIndex", ".inert ="):
        assert part in js, part


def test_a_visitor_can_pause_the_film_behind_the_heading(site: Path) -> None:
    assert "hero-film.js" in (site / "index.html").read_text()
    js = (ROOT / "theme/positronic/static/js/hero-film.js").read_text()
    assert 'document.querySelector(".hero-film")' in js and "prefers-reduced-motion: reduce" in js
    assert '"aria-pressed"' in js and "Pause the background film" in js
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert ".home .hero > .hero-film-toggle {" in css


def test_a_partner_logo_is_a_finger_wide_target_on_a_phone() -> None:
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    assert ".home .trusted-logos a { padding: 12px 8px; }" in css


def test_home_and_labs_headlines_share_the_hero_accent(site: Path) -> None:
    for page in ("index.html", "labs.html"):
        hero = _main((site / page).read_text()).split("</section>", 1)[0]
        assert re.search(r'<section class="hero">(?:<p class="hero-(?:kicker|makers)">.*?</p>)?<h1>[^<]*<em>[^<]+</em>', hero), page
    assert _css().count(".home h1 em {") == 1


def test_no_one_phrase_home_heading_ends_with_a_full_stop(site: Path) -> None:
    """A heading of two sentences keeps both full stops; a question keeps its question mark."""
    headings = re.findall(r"<h[1-4][^>]*>(.*?)</h[1-4]>", _main((site / "index.html").read_text()), re.DOTALL)
    assert headings
    texts = [re.sub(r"<[^>]+>", "", h).strip() for h in headings]
    assert [h for h in texts if h.endswith(".") and ". " not in h] == []


def test_the_two_hero_buttons_share_one_size_and_keep_one_line(site: Path) -> None:
    css = _css()
    assert ".home .actions-even { display: grid; grid-template-columns: repeat(2, 13rem); }" in css
    assert ".home .actions-even .act { justify-content: center; white-space: nowrap; }" in css


def test_why_trust_it_is_three_logos_and_the_full_runway_quote(site: Path) -> None:
    trusted = _section(site, "trusted")
    links = re.findall(r'<a class="trusted-(\w+)" href="([^"]+)"><svg [^>]*aria-label="([^"]+)"', trusted)
    assert links == [
        ("runway", "https://runwayml.com/product/robotics", "Runway"),
        ("nebius", "https://nebius.com/blog/posts/nebius-partners-with-positronic-on-physical-ai-leaderboard", "Nebius"),
        ("mimic", "https://www.mimicrobotics.com/", "mimic"),
    ]
    assert trusted.endswith(
        '</ul><figure class="quote quote-home"><blockquote>Positronic lets us evaluate checkpoints continuously '
        'as we train, so we can course-correct our research quickly. Day-to-day evaluation doesn’t compete with our '
        'robot fleet or operators for time, which keeps them focused on data collection and real-world deployment.</blockquote>'
        '<figcaption>Andy Chen, Head of Robotics, Runway</figcaption></figure></section>'
    )
    assert "trusted-role" not in trusted and "trusted-label" not in trusted and "partner" not in _text(trusted)
    page = (site / "index.html").read_text()
    assert "Trusted by" not in page and "Referenced by" not in page
    main = _main(page)
    assert main.count("<blockquote") == 1 and "placeholder" not in main.lower()
    assert ".home .trusted-logos a { display: block; color: #8a8a8a;" in _css()
    # The founders' background is on Contact, not on the home page.
    assert "Built by engineers" not in page and "trusted-team" not in _css()


REEL_CAPTION = ("<figcaption>Four models on one task, on the same Franka arm: Ai2 MolmoAct2, mimic FLUX-mimic-x, "
                "Physical Intelligence π0.5 and Runway Praxis-1.</figcaption>")


def test_why_evaluation_matters_is_the_four_model_reel_and_one_link_to_every_run_on_phail(site: Path) -> None:
    proof = _section(site, "proof")
    assert proof.startswith('<section class="block proof" id="proof"><h2>Why evaluation matters</h2>'
                            '<p class="block-lede">A demo shows the best run. An evaluation shows every run, on video, at real speed.</p>'
                            '<figure class="run"><video src="/media/home-hero-reel.mp4" poster="/media/home-hero-reel-poster.jpg" '
                            'muted loop playsinline controls preload="none" ')
    assert "Four models on the same task on one Franka arm" in proof
    assert proof.endswith(f'</video>{REEL_CAPTION}</figure><p class="proof-link"><a href="https://phail.ai" target="_blank" rel="noopener">'
                          'See every run on PhAIL, our public leaderboard<span aria-hidden="true"> ↗</span></a></p></section>')
    for media in ("home-hero-reel.mp4", "home-hero-reel-poster.jpg"):
        assert (site / "media" / media).is_file(), media
    assert (ROOT / "content/media/home-hero-reel.mp4").stat().st_size < 1_500_000
    assert ".proof video" in (ROOT / "theme/positronic/static/js/reel.js").read_text()


def _atoms(path: Path) -> list[str]:
    """The names of the top-level boxes of an MP4 file, in order."""
    data, names, at = path.read_bytes(), [], 0
    while at + 8 <= len(data):
        size = int.from_bytes(data[at:at + 4], "big")
        names.append(data[at + 4:at + 8].decode("latin-1"))
        if size < 8:
            break
        at += size
    return names


def test_a_phone_on_a_slow_link_gets_a_small_film_first_and_the_reel_only_near_the_screen(site: Path) -> None:
    # At 1.6 Mbps the portrait film starts in about 3 s; the reel waits until the visitor scrolls near it.
    portrait = ROOT / "content/media/home-hero-film-portrait.mp4"
    assert portrait.stat().st_size < 650_000
    for name in ("home-hero-film.mp4", "home-hero-film-portrait.mp4", "home-hero-reel.mp4"):
        atoms = _atoms(ROOT / "content/media" / name)
        assert atoms.index("moov") < atoms.index("mdat"), name
    reel = re.search(r'<video src="/media/home-hero-reel\.mp4"[^>]*>', _section(site, "proof")).group(0)
    assert 'preload="none"' in reel and "autoplay" not in reel
    js = (ROOT / "theme/positronic/static/js/reel.js").read_text()
    assert 'rootMargin: "400px 0px"' in js and "if (!near || !video.paused) return;" in js


def test_the_phail_board_panel_and_its_plugin_are_gone(site: Path) -> None:
    assert "{PHAIL_BOARD}" not in (site / "index.html").read_text() and "toplist" not in (site / "index.html").read_text()
    assert not (ROOT / "plugins/phail_board.py").exists() and "toplist" not in _css()


def test_what_you_get_is_the_heading_and_the_report_tabs(site: Path) -> None:
    how = _section(site, "how")
    assert how.startswith('<section class="block" id="how"><h2>What does an evaluation include?</h2>'
                          '<p class="block-lede">Robot evaluation at scale becomes an API call.</p>'
                          '<div class="slides tabs"')
    assert re.findall(r'<button type="button" role="tab"[^>]*>([^<]+)</button>', how) == ["Robot data", "Score", "Report"]
    assert how.endswith("</ol></div></section>") and "same day" not in how
    assert "<figcaption>Granular data on commercially relevant manipulation tasks: how far each episode got, and its time to success.</figcaption>" in how
    main = _main((site / "index.html").read_text())
    assert "<pre" not in main and "<code" not in main and "positronic eval" not in main
    # The name of the offer is not a heading.
    assert re.search(r"<h[1-4][^>]*>[^<]*(pay-as-you-go|pay as you go|self-serve)", main, re.IGNORECASE) is None


def test_the_close_is_one_line_and_the_evaluate_button(site: Path) -> None:
    # The prices sit in the first screen; the close repeats no figure.
    assert _section(site, "price") == (
        '<section class="block price" id="price"><p class="price-line">'
        '<a href="/pricing">Welcome credits</a> for new teams.</p>'
        f'<div class="actions">{EVALUATE}</div></section>'
    )


def test_the_price_line_takes_the_cheapest_sim_and_the_rig_total_from_pricing(tmp_path: Path) -> None:
    # Both hostings of each simulator, so the home page must take the cheaper one.
    price_list = json.loads(PRICE_LIST.read_text())
    price_list["sim"] += [
        {"simulator": "robolab", "hosting": "own_server", "price": {"episode_units": 1, "minute_units": 10, "duration_rounding_sec": 10}},
        {"simulator": "molmospaces", "hosting": "hosted", "price": {"episode_units": 5, "minute_units": 300, "duration_rounding_sec": 10}},
    ]
    source = tmp_path / "pricing.json"
    source.write_text(json.dumps(price_list))
    build_site(tmp_path / "out", source).check_returncode()
    totals = re.findall(r'<tr data-episode="[^"]+" data-minute="[^"]+"><td>([^<]+)</td>.*?<td class="pf-total">\$([^<]+)</td>',
                        (tmp_path / "out" / "pricing.html").read_text())
    sim = min(Decimal(total) for row, total in totals if " simulator" in row)
    rig = {total for row, total in totals if row.startswith("Real robot")}
    assert len(rig) == 1
    line = _sections(tmp_path / "out")[0]
    assert f"Pay as you go: from ${sim:f} an episode in simulation, ${rig.pop()} on a real robot.</p>" in line
    index = (tmp_path / "out" / "index.html").read_text()
    assert pricing.SIM_EPISODE_PLACEHOLDER not in index and pricing.ROBOT_EPISODE_PLACEHOLDER not in index


def test_the_removed_blocks_stay_off_the_home_page(site: Path) -> None:
    main = _main((site / "index.html").read_text())
    text = _text(main)
    for gone in ("Robots seem to be everywhere", "Robots and simulators", "Join the community", "The problem",
                 "How we solve it", "PhAIL is our public leaderboard", "Physical AI labs can submit",
                 "From PhAIL, the public leaderboard we run", "Top models on a real robot",
                 "no upfront commitment", "Send a container image", "What you get, in full", "Read the blog"):
        assert gone not in text, gone
    for href in ("discord.gg", "/labs#talk", "/docs"):
        assert href not in main, href
    # The console start page opens only from "Evaluate my model".
    assert set(re.findall(r'href="[^"]*/start">([^<]+)<', main)) == {"Evaluate my model"}
    for cls in ("hero-points", "hero-note", "hero-kicker", "slogan", "mission-line", "solve-lines", 'class="split"', "envs", "env-",
                "robots-line", "proofs", 'class="more"', 'class="band', 'class="reel'):
        assert cls not in main, cls
    css = _css()
    for rule in (".home .hero-note", ".home .hero-kicker", ".home .slogan", ".home .mission", ".home .solve",
                 ".home .split", ".home .envs", ".home .env", "#robots", ".home .robots-line", ".home .proofs",
                 ".home .community", ".home .more", ".home .toplist-kicker", ".home .toplist-entry", ".trusted + .reel",
                 "labs-cta", "claims", ".home .hero .hero-points"):
        assert rule not in css, rule
    assert not (ROOT / "content/media/phail-droid-1086.mp4").exists()
    assert "<!--" not in (ROOT / "content/pages/index.md").read_text()


def test_the_home_page_never_says_evals(site: Path) -> None:
    html = (site / "index.html").read_text()
    assert re.search(r"\bevals\b", html, re.IGNORECASE) is None
    assert re.search(r"\bevals\b", (ROOT / "content/pages/index.md").read_text(), re.IGNORECASE) is None


def test_home_headings_are_large_and_bold(site: Path) -> None:
    h2 = re.search(r"\.home h2 \{(.*?)\}", _css(), re.DOTALL).group(1)
    assert "font-size: 40px;" in h2 and "font-weight: 700;" in h2


def test_the_home_page_names_phail_once_as_proof_and_asks_for_no_submission(site: Path) -> None:
    """positronic.ro sells evaluation; PhAIL is where every run is on video, never a pitch to submit."""
    main = _main((site / "index.html").read_text())
    assert "benchmark" not in main.lower() and "submit" not in _text(main).lower()
    assert re.findall(r'href="(https://phail\.ai[^"]*)"', main) == ["https://phail.ai"]
    for name in ("hero", "trusted", "doors", "how", "price"):
        assert "phail" not in _section(site, name).lower(), name


def _newest_posts(count: int) -> list[tuple[str, str]]:
    """The slug and the title of the newest blog posts, read from the files of the posts."""
    posts = []
    for path in (ROOT / "content/blog").glob("*.md"):
        meta = dict(re.findall(r"^(\w+): (.+)$", path.read_text().split("\n\n", 1)[0], re.MULTILINE))
        posts.append((meta["Date"], meta.get("URL", meta["Slug"]), meta["Title"]))
    return [(url, title) for _date, url, title in sorted(posts, reverse=True)[:count]]


def test_the_top_bar_announces_the_launch_and_links_to_pricing(site: Path) -> None:
    main = _main((site / "index.html").read_text())
    assert re.search(r'^\s*<p class="newbar"><a href="/pricing"><b>New:</b> pay-as-you-go evaluation is live · '
                     r'<span>See pricing</span></a></p>\s*<div class="home">\s*<section class="hero">', main)
    assert main.count('class="newbar"') == 1


def test_the_top_bar_shows_on_every_page_but_the_one_it_links_to(site: Path) -> None:
    for page in ("docs.html", "blog.html", "privacy.html"):
        assert _main((site / page).read_text()).count('<p class="newbar"><a href="/pricing">') == 1, page
    assert 'class="newbar"' not in _main((site / "pricing.html").read_text())
    css = (ROOT / "theme/positronic/static/css/style.css").read_text()
    assert ".newbar { flex: 0 0 100%;" in css and "  flex-wrap: wrap;\n" in css


def test_one_setting_switches_the_top_bar_back_to_the_newest_blog_post(tmp_path: Path) -> None:
    build_site(tmp_path / "out", extra_settings=["HOME_NEWS=null"]).check_returncode()
    main = _main((tmp_path / "out" / "index.html").read_text())
    bar = re.search(r'^\s*<p class="newbar"><a href="/([^"]+)"><b>New:</b> ([^<]+) · <span>Read more</span></a></p>', main)
    assert bar, "no New bar at the top"
    assert [(bar.group(1), bar.group(2).replace("&#39;", "'"))] == _newest_posts(1)
    assert main.index('class="newbar"') < main.index('<section class="hero">')
    assert 'class="posts"' not in main and "{LATEST_POSTS}" not in main
    assert ".home .post" not in _css()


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


def test_what_you_get_is_three_report_screens_and_no_second_video(site: Path) -> None:
    band = _section(site, "how")
    # The proof reel is the one video on the page; each tab is one screen of the report.
    assert "<video" not in band
    images = re.findall(r'<img src="/media/([^"]+)" alt="[^"]+" width="\d+" height="\d+" loading="lazy">', band)
    assert images == [
        "home-tab-robot-data.webp",
        "home-tab-score.webp",
        "home-tab-report.webp",
    ]
    # Each screen is 16:9, so the tab frame keeps one height.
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




def test_the_page_plays_one_video_the_four_model_reel_over_the_background_film(site: Path) -> None:
    clips = re.findall(r'<video src="/media/([^"]+)"', _main((site / "index.html").read_text()))
    assert clips == ["home-hero-reel.mp4"]
    assert REEL_CAPTION in _section(site, "proof")

