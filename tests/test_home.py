"""The home page sells evaluation: the question, the logos, two doors (why evaluation matters to a lab and to industry), what each evaluation gives, a fair comparison on video, the price, the newest posts."""

from __future__ import annotations

import html
import json
import re
import shutil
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


def test_home_runs_hero_logos_doors_what_you_get_comparison_price_and_posts_in_that_order(site: Path) -> None:
    # What it is, who trusts it, which door is yours, what you get, the proof just before the close, what it costs, the newest posts.
    assert [_name(s) for s in _sections(site)] == ["hero", "trusted", "doors", "why", "proof", "price", "posts"]


def test_each_door_states_the_problem_then_our_solution_with_its_button_and_page_link(site: Path) -> None:
    doors = _section(site, "doors")
    assert doors.startswith('<section class="block doors" id="doors" aria-labelledby="doors-title">'
                            '<h2 id="doors-title">Why evaluation matters</h2><div class="doors-row">')
    found = re.findall(
        r'<div class="door"><h3>([^<]+)</h3><p class="door-label">The problem</p><p class="door-why">([^<]+)</p>'
        r'<p class="door-label">Our solution</p><p>([^<]+)</p><div class="actions">'
        r'<a class="act act-primary" href="([^"]+)">([^<]+)</a></div>'
        r'<p class="door-link"><a class="act-link" href="([^"]+)">([^<]+)</a></p></div>', doors)
    assert [(h, button, page) for h, _why, _give, _href, button, page, _label in found] == [
        ("Building a model?", "Evaluate my model", "/physical-ai-evaluation"),
        ("Deploying robots?", "Talk to us", "/robot-deployment"),
    ]
    lab, industry = found
    # The button leads where its label leads on every page.
    assert lab[3] == f"{APP}/start" and industry[3] == "/contact?topic=deployment"
    # The lab door names the agent-native platform and where the model runs, and does not repeat the hero line.
    assert "agent-native" in lab[2] and all(place in lab[2] for place in ("MolmoSpaces", "RoboLab", "real robots"))
    assert "real robots and in simulation" not in lab[1] + lab[2]
    # The lab door names the cost of an in-house loop and the pay-as-you-go answer to it.
    assert "expensive" in lab[1] and "pay as you go, only for the episodes you run" in lab[2]
    # The industry door leads with independent evaluation and recommends a model from the data.
    assert industry[2].startswith("An independent evaluation is the first step") and "based on the data" in industry[2]
    # The door links share the style of the PhAIL link under the reel.
    assert ".home .proof-link a, .home .door-link a {" in _css()
    # Each button sits at the foot of its card at one width, so the two buttons share a line on desktop.
    assert ".home .door { display: flex; flex-direction: column;" in _css()
    assert ".home .door .actions { margin-top: auto;" in _css() and ".home .door .actions .act { min-width: 200px; }" in _css()
    assert ".home .doors-row { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr));" in _css()
    assert "@media (max-width: 760px) {\n  .home .doors-row { grid-template-columns: minmax(0, 1fr); }" in _css()


def test_what_you_get_answers_the_three_questions_a_visitor_asks(site: Path) -> None:
    why = _section(site, "why")
    assert why.startswith('<section class="block why" id="why"><h2>What you get from each evaluation</h2><div class="why-text">'
                          '<p>For each model you test:</p>')
    assert "<img" not in why and "<video" not in why
    items = re.findall(r"<li><b>([^<]+)</b>", why)
    # Each card heading is the question a visitor brings: does it work, where does it fail, what did the robot do.
    assert items == ["Does it work?", "Where does it fail?", "What did the robot do?"]
    # The doors already say why evaluation is slow and costly and how the price works.
    assert "slow, expensive and hard" not in why and "pay as you go" not in why


FOUNDERS_NOTE = ('<figure class="quote quote-home quote-founders"><blockquote>We met at Google, where we both worked on Search. '
                 "There, evaluation is a full engineering discipline—something we took for granted for years. "
                 "Physical AI doesn’t have one yet, so we’re building it.</blockquote>"
                 '<figcaption>Sergey Arkhangelskiy and Vladimir Yakunin, <a href="/contact#founders">founders</a></figcaption></figure>')


def test_the_founders_note_closes_the_fair_comparison(site: Path) -> None:
    main = _main((site / "index.html").read_text())
    assert "<s>Hype</s>" not in main and "why-sign" not in main
    assert _section(site, "proof").endswith(FOUNDERS_NOTE + "</section>")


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
        'Get an independent score and actionable data to iterate faster and deploy with confidence.</p>'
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


def test_the_home_headline_has_the_hero_accent(site: Path) -> None:
    for page in ("index.html",):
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
    assert main.count("<blockquote") == 2 and "placeholder" not in main.lower()  # Runway, and the founders' note
    assert ".home .trusted-logos a { display: block; color: #8a8a8a;" in _css()
    # The founders' background line stays on Contact; Home carries only their short note.
    assert "Built by engineers" not in page and "trusted-team" not in _css()


REEL_CAPTION = ("<figcaption>Four models on one task, on the same Franka arm: Ai2 MolmoAct2, mimic FLUX-mimic-x, "
                "Physical Intelligence π0.5 and Runway Praxis-1.</figcaption>")


def test_the_fair_comparison_is_the_four_model_reel_and_the_phail_counts_with_one_link(site: Path) -> None:
    proof = _section(site, "proof")
    assert proof.startswith('<section class="block proof" id="proof"><h2>A fair comparison, in the open</h2>'
                            '<p class="block-lede">On PhAIL, our open leaderboard, models are tested blind ')
    assert "does not know which model runs" in proof and "Every result is published." in proof
    assert "A demo shows the best run" not in proof
    assert '<figure class="run"><video src="/media/home-hero-reel.mp4" poster="/media/home-hero-reel-poster.jpg" muted loop playsinline controls preload="none" ' in proof
    assert "Four models on the same task on one Franka arm" in proof
    assert proof.endswith(f'</video>{REEL_CAPTION}</figure><p class="proof-link">We have already run more than 10,000 episodes '
                          'of 15 models, with detailed data on each. <a href="https://phail.ai" target="_blank" rel="noopener">'
                          'Compare the models on PhAIL<span aria-hidden="true">&nbsp;↗</span></a></p>' + FOUNDERS_NOTE + '</section>')
    # The link keeps its arrow on its line.
    assert ".home .proof-link a { white-space: nowrap; }" in _css()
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


def test_the_home_page_shows_no_report_screens_and_names_no_offer_in_a_heading(site: Path) -> None:
    # The report screens are on For labs; on a phone their small text cannot be read.
    main = _main((site / "index.html").read_text())
    assert "What does an evaluation include?" not in main and 'id="how"' not in main and "data-slides" not in main
    assert "slides.js" not in (site / "index.html").read_text()
    assert not (ROOT / "theme/positronic/static/js/slides.js").exists()
    assert not list((ROOT / "content/media").glob("home-tab-*")) and ".home .slide" not in _css()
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
    for gone in ("Robots seem to be everywhere", "Robots and simulators", "Join the community",
                 "How we solve it", "Your results go to you alone", "PhAIL is our public leaderboard", "Physical AI labs can submit",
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
    # The titles in the blog list are the posts' own words.
    main = _main((site / "index.html").read_text()).replace(_section(site, "posts"), "")
    assert "benchmark" not in main.lower() and "submit" not in _text(main).lower()
    assert re.findall(r'href="(https://phail\.ai[^"]*)"', main) == ["https://phail.ai"]
    for name in ("hero", "trusted", "doors", "why", "price"):
        assert "phail" not in _section(site, name).lower(), name


def _newest_posts(count: int, indexed_only: bool = False) -> list[tuple[str, str]]:
    """The slug and the title of the newest blog posts, read from the files of the posts."""
    posts = []
    for path in (ROOT / "content/blog").glob("*.md"):
        meta = dict(re.findall(r"^(\w+): (.+)$", path.read_text().split("\n\n", 1)[0], re.MULTILINE))
        if indexed_only and "Robots" in meta:
            continue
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


def _listed_posts(section: str) -> list[tuple[str, str, str]]:
    """The address, the title and the machine-readable date of each post in the blog list."""
    rows = re.findall(r'<li><a href="/([^"]+)">([^<]+)</a> <time datetime="([^"]+)">[^<]+</time></li>', section)
    return [(url, html.unescape(title), date) for url, title, date in rows]


def test_home_lists_the_three_newest_posts_with_their_dates_and_links_without_html(site: Path) -> None:
    section = _section(site, "posts")
    assert section.startswith('<section class="block posts" id="posts"><h2>From the blog</h2>')
    listed = _listed_posts(section)
    assert section.count("<li>") == len(listed) == 3
    assert [(url, title) for url, title, _date in listed] == _newest_posts(3, indexed_only=True)
    assert [date for *_, date in listed] == sorted((date for *_, date in listed), reverse=True)
    for url, _title, _date in listed:
        assert not url.endswith(".html") and (site / f"{url}.html").is_file(), url


def test_a_post_that_search_engines_must_not_index_stays_off_the_home_list(tmp_path: Path) -> None:
    content = tmp_path / "content"
    shutil.copytree(ROOT / "content", content)
    header = "Date: 2099-01-0{day}\nCategory: Blog\nSlug: {slug}\nTitle: {slug}\nSummary: Text.\n"
    (content / "blog/unlisted.md").write_text(header.format(day=2, slug="unlisted") + "Robots: noindex\n\nText.\n")
    (content / "blog/listed.md").write_text(header.format(day=1, slug="listed") + "\nText.\n")
    build_site(tmp_path / "out", content=content).check_returncode()
    listed = _listed_posts(_section(tmp_path / "out", "posts"))
    assert [url for url, *_ in listed] == ["listed", *(url for url, _title in _newest_posts(2, indexed_only=True))]


def test_only_the_home_page_holds_the_blog_list(site: Path) -> None:
    assert [page.name for page in site.glob("*.html") if 'class="posts-list"' in page.read_text()] == ["index.html"]


def test_home_title_names_robot_evaluation_and_the_headline(site: Path) -> None:
    html = (site / "index.html").read_text()
    assert "<title>Robot evaluation on real robots and in simulation — Positronic</title>" in html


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


def test_every_talk_to_us_link_opens_the_contact_page(site: Path) -> None:
    pages = sorted(site.rglob("*.html"))
    assert pages
    for page in pages:
        html = page.read_text()
        assert "#talk" not in "".join(re.findall(r'href="([^"]+)"', html)), page.relative_to(site)
        targets = re.findall(r'<a class="act act-ghost" href="([^"]+)">Talk to us</a>', html)
        assert set(targets) <= {"/contact"}, page.relative_to(site)


def test_labs_is_gone_from_the_site_and_the_sitemap(site: Path) -> None:
    assert not (ROOT / "content/pages/labs.md").exists()
    assert not (site / "labs.html").exists()
    locs = re.findall(r"<loc>([^<]+)</loc>", (site / "sitemap.xml").read_text())
    assert "https://positronic.ro/labs" not in locs
    assert "https://positronic.ro/" in locs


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

