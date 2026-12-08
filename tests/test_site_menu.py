"""The menu of every page, and the Pricing and Docs pages that it opens on the website."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from conftest import CONSOLE_SCRIPT, PRICE_LIST, build_site

ROOT = Path(__file__).resolve().parent.parent
APP = "https://console.positronic.ro"
PAGES = ["index.html", "contact.html", "pricing.html", "docs.html", "about.html", "physical-ai-evaluation.html", "blog.html", "privacy.html", "terms.html", "introducing-phail.html"]


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def _block(html: str, pattern: str) -> str:
    match = re.search(pattern, html, re.S)
    assert match, pattern
    return match.group(0)


def _links(block: str) -> list[tuple[str, str]]:
    return [(text.strip(), href) for href, text in re.findall(r'<a href="([^"]+)"[^>]*>([^<]*)</a>', block)]


def test_every_page_has_the_same_menu(site: Path) -> None:
    for page in PAGES:
        html = (site / page).read_text()
        site_nav = _block(html, r'<nav aria-label="Site">.*?</nav>')
        app_nav = _block(html, r'<nav class="navbar-app".*?</nav>')
        assert _links(site_nav) == [
            ("How it works", "https://positronic.ro/physical-ai-evaluation"),
            ("Pricing", "https://positronic.ro/pricing"),
            ("Docs", "https://positronic.ro/docs"),
            ("Blog", "https://positronic.ro/blog"),
            ("Contact", "https://positronic.ro/contact"),
        ], page
        # The button opens the evaluation page; on that page it opens the check-out.
        evaluate = f"{APP}/start" if page == "physical-ai-evaluation.html" else "https://positronic.ro/physical-ai-evaluation"
        assert _links(app_nav) == [("Log in", f"{APP}/signin"), ("Evaluate my model", evaluate)], page
        assert f'<a href="{APP}/signin" class="navbar-login">Log in</a>' in app_nav, page
        assert f'<a href="{evaluate}" class="navbar-start">Evaluate my model</a>' in app_nav, page


def test_the_menu_has_no_for_labs_item(site: Path) -> None:
    for page in PAGES:
        header = _block((site / page).read_text(), r'<header class="navbar">.*?</header>')
        assert "For labs" not in header and "positronic.ro/labs" not in header, page


def test_how_it_works_and_contact_are_current_only_on_their_own_pages(site: Path) -> None:
    for page in PAGES:
        site_nav = _block((site / page).read_text(), r'<nav aria-label="Site">.*?</nav>')
        current = re.findall(r'<a href="[^"]+" class="is-current" aria-current="page">([^<]+)</a>', site_nav)
        assert ("How it works" in current) == (page == "physical-ai-evaluation.html"), page
        assert ("Contact" in current) == (page == "contact.html"), page


def test_the_header_carries_the_brand_and_the_menus_only(site: Path) -> None:
    """The PhAIL line sits in the home page's logo row, not under the brand."""
    for page in PAGES:
        header = _block((site / page).read_text(), r'<header class="navbar">.*?</header>')
        assert "Makers of the PhAIL leaderboard" not in header and "navbar-maker" not in header, page


def test_the_menu_stays_at_the_top_while_the_page_scrolls() -> None:
    css = (ROOT / "theme/positronic/static/css/style.css").read_text()
    navbar = _block(css, r"\n\.navbar \{.*?\}")
    assert "position: sticky;" in navbar and "top: 0;" in navbar
    # An anchor scrolls its section clear of the menu.
    assert "scroll-padding-top:" in css


def test_every_footer_links_the_toolkit_on_github_and_the_menu_does_not(site: Path) -> None:
    for page in PAGES:
        html = (site / page).read_text()
        footer = _block(html, r'<footer class="site-footer">.*?</footer>')
        assert '<a href="https://github.com/Positronic-Robotics/positronic" class="site-footer-link">GitHub</a>' in footer, page
        assert "github.com" not in _block(html, r'<header class="navbar">.*?</header>'), page


def test_every_footer_links_the_community_on_discord_and_the_blog(site: Path) -> None:
    for page in PAGES:
        footer = _block((site / page).read_text(), r'<footer class="site-footer">.*?</footer>')
        assert '<a href="https://discord.gg/PXvBy4NBgv" class="site-footer-link">Discord</a>' in footer, page
        assert '<a href="https://positronic.ro/blog" class="site-footer-link">Blog</a>' in footer, page


def test_every_footer_lists_its_links_in_order_with_contact_after_the_blog(site: Path) -> None:
    for page in PAGES:
        footer = _block((site / page).read_text(), r'<footer class="site-footer">.*?</footer>')
        links = re.findall(r'class="site-footer-link"(?: [^>]*)?>([^<]+)<', footer)
        assert links == ["Discord", "PhAIL paper", "GitHub", "Blog", "Contact", "About", "Privacy policy", "Cookie settings"], page
        assert '<a href="https://positronic.ro/contact" class="site-footer-link">Contact</a>' in footer, page


def test_the_about_page_is_in_every_footer_and_not_in_the_menu(site: Path) -> None:
    """The company page, with the team on it, stays out of the top menu, as on product sites; the footer links it."""
    for page in PAGES:
        html = (site / page).read_text()
        footer = _block(html, r'<footer class="site-footer">.*?</footer>')
        assert '<a href="https://positronic.ro/about" class="site-footer-link">About</a>' in footer, page
        assert "/about" not in _block(html, r'<header class="navbar">.*?</header>'), page


def test_the_logo_goes_home(site: Path) -> None:
    header = _block((site / "index.html").read_text(), r'<header class="navbar">.*?</header>')
    assert '<a href="https://positronic.ro/" class="navbar-brand">' in header


def test_only_sign_in_start_account_and_docs_links_leave_for_the_console(site: Path) -> None:
    # The terms define the console's pricing page by its address, so they keep that link.
    for page in (page for page in PAGES if page != "terms.html"):
        html = (site / page).read_text()
        assert "{APP_URL}" not in html, page
        console = set(re.findall(rf'href="{APP}(/[^"]*)"', html))
        assert console <= {"/signin", "/start", "/account"}, (page, console)


def test_pricing_centers_its_buttons_like_the_home_page(site: Path) -> None:
    hero = _block((site / "pricing.html").read_text(), r'<section class="page-head">.*?</section>')
    assert f'<div class="actions"><a class="act act-primary" href="{APP}/signin">Create an account</a>' in hero
    assert '<p class="pf-steps">Create a free account, add funds or apply for welcome credits, then submit your model.</p>' in hero
    assert "Sign up" not in hero
    assert '<a class="act act-ghost" href="/contact">Talk to us</a>' in hero
    css = (ROOT / "theme/positronic/static/css/platform.css").read_text()
    assert "justify-content: flex-start" not in css


GUIDE = "https://github.com/Positronic-Robotics/positronic/blob/main/client/README.md"


DOCS_SECTIONS = [("quick-start", "Quick start"), ("what-the-agent-does", "What the agent does"), ("full-guide", "Full guide")]


def test_docs_sections_take_the_label_rail_like_the_other_pages(site: Path) -> None:
    main = _block((site / "docs.html").read_text(), r"<main>.*?</main>")
    assert "docs-nav" not in main and "<h2" not in main
    sections = re.findall(
        r'<section class="band(?: close)?" id="([^"]+)"><div class="rail"><span class="label">([^<]+)'
        r'<a class="anchor" href="#([^"]+)" aria-label="Link to ([^"]+)">#</a></span></div><div class="col">', main)
    assert [(anchor, title) for anchor, title, _, _ in sections] == DOCS_SECTIONS
    assert all(anchor == target and title == label for anchor, title, target, label in sections)
    assert main.count('<section class="band') == len(DOCS_SECTIONS)


def test_docs_open_on_the_agent_quick_start(site: Path) -> None:
    main = _block((site / "docs.html").read_text(), r"<main>.*?</main>")
    assert main.index('id="quick-start"') < main.index('<div class="prompt">') < main.index('id="what-the-agent-does"')
    assert re.findall(r'<span class="step-verb">([^<]+)</span>', main) == ["1. Sign in", "2. Add credits", "3. Submit"]
    assert "Claude Code, Codex or another coding agent" in main


def test_docs_put_get_started_where_the_console_steps_were(site: Path) -> None:
    main = _block((site / "docs.html").read_text(), r"<main>.*?</main>")
    assert "Without an agent" not in main
    cta = f'<div class="actions docs-cta"><a class="act act-primary" href="{APP}/start">Get started</a></div>'
    assert main.index("</ol>") < main.index(cta) < main.index('id="full-guide"')


def test_docs_show_the_console_agent_prompt_with_a_copy_button(site: Path) -> None:
    html = (site / "docs.html").read_text()
    prompt = _block(html, r'<div class="prompt">.*?</div>')
    assert '<pre><code id="agent-prompt">Help me test a policy.\n1. Install the tool.\n2. Ask help@example.com for credits.</code></pre>' in prompt
    assert '<button class="act act-ghost prompt-copy" type="button" data-copy="agent-prompt">Copy</button>' in prompt
    assert "copy.js" in html
    assert "{AGENT_PROMPT}" not in html


def test_docs_link_the_full_guide_on_github_and_embed_none_of_it(site: Path) -> None:
    main = _block((site / "docs.html").read_text(), r"<main>.*?</main>")
    assert f'<a href="{GUIDE}">client/README.md</a>' in main
    assert "pf-guide" not in main and "Registering" not in main


def test_a_console_script_without_the_prompt_fails_the_build(tmp_path: Path) -> None:
    script = tmp_path / "console.js"
    script.write_text(CONSOLE_SCRIPT.read_text().replace("id:`agent-prompt`", "id:`other`"))
    result = build_site(tmp_path / "out", console_script=script)
    assert result.returncode != 0
    assert "agent-prompt" in result.stderr + result.stdout


def test_a_prompt_that_names_an_unknown_string_fails_the_build(tmp_path: Path) -> None:
    script = tmp_path / "console.js"
    script.write_text(CONSOLE_SCRIPT.read_text().replace("${hr}", "${zz}"))
    assert build_site(tmp_path / "out", console_script=script).returncode != 0


def test_an_unreadable_console_script_fails_the_build(tmp_path: Path) -> None:
    assert build_site(tmp_path / "out", console_script=tmp_path / "missing.js").returncode != 0


def test_pricing_rates_come_from_the_price_list(site: Path) -> None:
    # The fixture: 1000 units a credit, $5 a credit, so 1 unit is $0.005.
    rows = re.findall(r"<tr data-episode=\"([^\"]+)\" data-minute=\"([^\"]+)\"><td>([^<]+)</td>.*?<td class=\"pf-total\">([^<]+)</td>",
                      (site / "pricing.html").read_text())
    assert rows == [
        ("10", "10", "Real robot: Franka DROID", "$30"),
        ("10", "10", "Real robot: two-arm YAM", "$30"),
        ("0.02", "0.5", "RoboLab simulator", "$1.02"),
        ("0.01", "0.1", "MolmoSpaces simulator, model on your server", "$0.21"),
    ]


def test_pricing_offers_a_volume_discount_with_no_commitment_word_beside_it(site: Path) -> None:
    html = (site / "pricing.html").read_text()
    head = _block(html, r'<section class="page-head">.*?</section>')
    assert ("with no sales call and no upfront commitment. "
            "For large volumes, talk to us about a discount.</p>") in head
    assert '<a class="act act-ghost" href="/contact">Talk to us</a>' in head
    assert "committed spend" not in html


def test_pricing_does_not_name_the_credit_price(site: Path) -> None:
    html = (site / "pricing.html").read_text()
    assert "One credit is" not in html
    assert "{CREDIT_PRICE}" not in html


def test_pricing_shows_the_episode_total_in_the_accent_colour() -> None:
    css = (ROOT / "theme/positronic/static/css/platform.css").read_text()
    assert ".platform .pf-rates .pf-total { font-weight: 600; color: var(--accent, #b1e74f); }" in css


def test_pricing_keeps_each_figure_and_length_on_one_line() -> None:
    css = (ROOT / "theme/positronic/static/css/platform.css").read_text()
    assert ".platform .pf-rates td + td { white-space: nowrap; font-variant-numeric: tabular-nums; }" in css


def test_pricing_columns_have_fixed_widths(site: Path) -> None:
    html = (site / "pricing.html").read_text()
    cols = re.findall(r"<col(?: class=\"([^\"]+)\")?>", _block(html, r"<colgroup>.*?</colgroup>"))
    assert cols == ["", "pf-c-figure", "pf-c-op", "pf-c-figure", "pf-c-op", "pf-c-length", "pf-c-op", "pf-c-figure"]
    assert len(cols) == len(re.findall(r"<th[ >]", _block(html, r"<thead>.*?</thead>")))
    css = (ROOT / "theme/positronic/static/css/platform.css").read_text()
    assert ".platform .pf-rates { table-layout: fixed; }" in css


def test_pricing_writes_the_length_in_minutes_with_one_decimal(site: Path) -> None:
    html = (site / "pricing.html").read_text()
    lengths = re.findall(r'class="pf-length-value">([^<]+)<', html)
    assert lengths and set(lengths) == {"2.0 min"}
    script = (ROOT / "theme/positronic/static/js/pricing.js").read_text()
    assert 'return (seconds / 60).toFixed(1) + " min";' in script


def test_a_simulator_with_no_display_name_fails_the_build(tmp_path: Path) -> None:
    price_list = json.loads(PRICE_LIST.read_text())
    price_list["sim"][0]["simulator"] = "newsim"
    source = tmp_path / "pricing.json"
    source.write_text(json.dumps(price_list))
    result = build_site(tmp_path / "out", source)
    assert result.returncode != 0
    assert "newsim" in result.stderr + result.stdout


def test_an_unreadable_price_list_fails_the_build(tmp_path: Path) -> None:
    assert build_site(tmp_path / "out", tmp_path / "missing.json").returncode != 0


def test_pricing_works_out_a_real_robot_run_from_the_live_rates(site: Path) -> None:
    # The fixture's real-robot rates: $10 a run and $10 a minute.
    html = (site / "pricing.html").read_text()
    rates = _block(html, r'<section class="band close" id="rates">.*?</section>')
    assert rates.index("</table>") < rates.index('<p class="pf-example">')
    assert (
        '<p class="pf-example">On a real robot, each run costs a fixed $10, plus $10 for each minute the robot works. '
        "A 2-minute run costs $30, a 3-minute run $40.</p>" in rates
    )
    assert "{PRICE_EXAMPLE}" not in html


def test_pricing_offers_welcome_credits_with_no_amount(site: Path) -> None:
    html = (site / "pricing.html").read_text()
    credits = _block(html, r'<section class="band" id="welcome-credits">.*?</section>')
    assert "<h2>Welcome credits: apply</h2>" in credits
    assert "A person reviews each request and replies from hi@positronic.ro." in credits
    assert '<a class="act act-primary" href="/contact?topic=welcome-credits">Apply for welcome credits</a>' in credits
    assert "$" not in credits


# A name keeps its capitals: the leaderboard, the competition, a partner's product.
PHYSICAL_AI_NAMES = re.compile(r"Physical AI\s+(Leaderboard|Competition|Workbench)")


def test_physical_ai_is_lower_case_inside_a_sentence(site: Path) -> None:
    """The site's own pages; a blog post keeps the title case of its headline."""
    for page in ["index.html", "contact.html", "pricing.html", "docs.html", "about.html", "physical-ai-evaluation.html", "privacy.html", "terms.html"]:
        # Inline tags join their words; a block tag ends a line, so a heading can start with a capital.
        html = re.sub(r"</?(?:em|a|b|strong|span|s)\b[^>]*>", "", (site / page).read_text())
        text = PHYSICAL_AI_NAMES.sub("", re.sub(r"<[^>]+>", "\n", html))
        assert not re.search(r"[a-z,][ \t]+Physical AI", text), page
