"""The menu of every page, and the Pricing and Docs pages that it opens on the website."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from conftest import CONSOLE_SCRIPT, PRICE_LIST, build_site

ROOT = Path(__file__).resolve().parent.parent
APP = "https://console.positronic.ro"
PAGES = ["index.html", "contact.html", "pricing.html", "docs.html", "physical-ai-evaluation.html", "blog.html", "privacy.html", "terms.html", "introducing-phail.html"]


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
    block = re.sub(r'<span class="visually-hidden">.*?</span>|<svg.*?</svg>', "", block, flags=re.S)
    return [(text.strip(), href) for href, text in re.findall(r'<a href="([^"]+)"[^>]*>([^<]*)</a>', block)]


def test_every_page_has_the_same_menu(site: Path) -> None:
    for page in PAGES:
        html = (site / page).read_text()
        site_nav = _block(html, r'<nav aria-label="Site".*?</nav>')
        app_nav = _block(html, r'<nav class="navbar-app".*?</nav>')
        assert _links(site_nav) == [
            ("For labs", "https://positronic.ro/physical-ai-evaluation"),
            ("For industry", "https://positronic.ro/robot-deployment"),
            ("Pricing", "https://positronic.ro/pricing"),
            ("Docs", "https://positronic.ro/docs"),
            ("Leaderboard", "https://phail.ai"),
            ("Contact", "https://positronic.ro/contact"),
            ("Log in / Sign up", f"{APP}/signin"),
        ], page
        evaluate = f"{APP}/start"
        assert _links(app_nav) == [("Log in / Sign up", f"{APP}/signin"), ("Evaluate my model", evaluate)], page
        assert f'<a href="{APP}/signin" class="navbar-login">Log in / Sign up</a>' in app_nav, page
        assert f'<a href="{evaluate}" class="navbar-start">Evaluate my model</a>' in app_nav, page


def test_the_leaderboard_item_leaves_for_phail_ai_in_a_new_tab_with_an_arrow(site: Path) -> None:
    for page in PAGES:
        site_nav = _block((site / page).read_text(), r'<nav aria-label="Site".*?</nav>')
        item = _block(site_nav, r'<a href="https://phail\.ai".*?</a>')
        assert 'class="navbar-ext" target="_blank" rel="noopener"' in item, page
        assert '<svg class="ext-icon"' in item and "opens in a new tab" in item, page


def test_a_narrow_screen_folds_the_menu_into_one_button(site: Path) -> None:
    html = (site / "index.html").read_text()
    header = _block(html, r'<header class="navbar">.*?</header>')
    assert '<button type="button" class="navbar-toggle" aria-controls="site-menu" aria-expanded="false" aria-label="Menu">' in header
    assert '<nav aria-label="Site" id="site-menu">' in header
    assert '<html lang="en" class="no-js">' in html and 'classList.replace("no-js", "js")' in html
    assert "/theme/positronic/static/js/menu.js" in html
    css = (Path(__file__).parent.parent / "theme/positronic/static/css/style.css").read_text()
    fold = _block(css, r"@media \(max-width: 1099px\) \{.*?\n\}\n")
    # Without scripts the links stay reachable on their own row; with scripts they open from the button.
    assert ".no-js .navbar nav[aria-label=\"Site\"]" in fold and ".js .menu-open nav[aria-label=\"Site\"]" in fold


def test_the_menu_button_comes_right_before_the_links_it_opens_in_the_tab_order(site: Path) -> None:
    header = _block((site / "index.html").read_text(), r'<header class="navbar">.*?</header>')
    assert header.index('class="navbar-brand"') < header.index('class="navbar-toggle"') < header.index('id="site-menu"') < header.index('class="navbar-app"')
    css = (ROOT / "theme/positronic/static/css/style.css").read_text()
    fold = _block(css, r"@media \(max-width: 1099px\) \{.*?\n\}\n")
    # The button still sits at the right end of the bar.
    assert re.search(r"\.js \.navbar-toggle \{[^}]*order: 1;", fold)


def test_the_menu_closes_when_the_focus_leaves_the_bar() -> None:
    js = (ROOT / "theme/positronic/static/js/menu.js").read_text()
    assert 'header.addEventListener("focusout"' in js and "header.contains(event.relatedTarget)" in js


def test_the_menu_script_opens_closes_and_closes_on_escape() -> None:
    js = (Path(__file__).parent.parent / "theme/positronic/static/js/menu.js").read_text()
    assert 'toggle.setAttribute("aria-expanded"' in js and '"menu-open"' in js and 'event.key === "Escape"' in js


def test_labs_industry_and_contact_are_current_only_on_their_own_pages(site: Path) -> None:
    for page in PAGES:
        site_nav = _block((site / page).read_text(), r'<nav aria-label="Site".*?</nav>')
        current = re.findall(r'<a href="[^"]+" class="is-current" aria-current="page">([^<]+)</a>', site_nav)
        assert ("For labs" in current) == (page == "physical-ai-evaluation.html"), page
        assert ("Contact" in current) == (page == "contact.html"), page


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
        assert '<a href="https://github.com/Positronic-Robotics/positronic" class="site-footer-account" aria-label="GitHub"' in footer, page
        assert "github.com" not in _block(html, r'<header class="navbar">.*?</header>'), page


def test_every_footer_links_the_community_on_discord_and_the_blog(site: Path) -> None:
    for page in PAGES:
        footer = _block((site / page).read_text(), r'<footer class="site-footer">.*?</footer>')
        assert '<a href="https://discord.gg/PXvBy4NBgv" class="site-footer-account" aria-label="Discord"' in footer, page
        assert '<a href="https://positronic.ro/blog" class="site-footer-link">Blog</a>' in footer, page


def test_every_footer_lists_its_text_links_then_the_account_icons(site: Path) -> None:
    for page in PAGES:
        footer = _block((site / page).read_text(), r'<footer class="site-footer">.*?</footer>')
        links = re.findall(r'class="site-footer-link"(?: [^>]*)?>([^<]+)<', footer)
        icons = re.findall(r'class="site-footer-account" aria-label="([^"]+)"', footer)
        # The text links first, then the accounts as icons at the end of the row.
        assert links == ["Blog", "Methodology paper", "Contact", "Privacy policy", "Cookie settings"], page
        assert icons == ["GitHub", "LinkedIn", "X", "Discord"], page
        assert footer.index("Cookie settings") < footer.index('class="site-footer-account"'), page
        assert '<a href="https://positronic.ro/contact" class="site-footer-link">Contact</a>' in footer, page


def test_every_footer_puts_the_subscribe_form_first_and_all_links_in_one_row_under_it(site: Path) -> None:
    for page in PAGES:
        footer = _block((site / page).read_text(), r'<footer class="site-footer">.*?</footer>')
        form, row = footer.index('<form class="updates-form"'), footer.index('<div class="site-footer-links">')
        assert form < row, page
        assert footer.count('class="site-footer-link"') == footer[row:].count('class="site-footer-link"') == 5, page
    css = (Path(__file__).parent.parent / "theme/positronic/static/css/style.css").read_text()
    rule = _block(css, r"\.site-footer \{[^}]*\}")
    assert "flex-direction: column;" in rule
    assert "flex-wrap: wrap;" in _block(css, r"\.site-footer-links \{[^}]*\}")


def test_no_page_links_the_removed_about_page(site: Path) -> None:
    """The founders, the backing and the lab are on Contact; /about answers with a 301 there."""
    for page in PAGES:
        assert "/about" not in (site / page).read_text().replace("phail.ai/about", ""), page


def test_the_logo_goes_home(site: Path) -> None:
    header = _block((site / "index.html").read_text(), r'<header class="navbar">.*?</header>')
    assert '<a href="https://positronic.ro/" class="navbar-brand">' in header


def test_the_header_carries_only_the_logo_and_the_menu(site: Path) -> None:
    for page in PAGES:
        header = _block((site / page).read_text(), r'<header class="navbar">.*?</header>')
        assert "brand-tag" not in header and "PhAIL" not in header, page


def test_only_sign_in_start_account_and_docs_links_leave_for_the_console(site: Path) -> None:
    # The terms define the console's pricing page by its address, so they keep that link.
    for page in (page for page in PAGES if page != "terms.html"):
        html = (site / page).read_text()
        assert "{APP_URL}" not in html, page
        console = set(re.findall(rf'href="{APP}(/[^"]*)"', html))
        assert console <= {"/signin", "/start", "/account"}, (page, console)


def test_pricing_offers_two_ways_to_start_side_by_side(site: Path) -> None:
    plans = _block((site / "pricing.html").read_text(), r'<section class="plans" id="plans".*?</section>')
    cards = re.findall(r'<div class="plan[^"]*"><h2>([^<]+)</h2><p>[^<]+</p><a class="act (act-\w+)" href="([^"]+)">([^<]+)</a></div>', plans)
    assert cards == [
        ("Pay as you go", "act-primary", f"{APP}/signin", "Create an account"),
        ("Large volumes", "act-ghost", "/contact", "Talk to us"),
    ]
    assert "Welcome credits" not in plans
    assert "Sign up" not in plans and "$" not in plans
    css = (ROOT / "theme/positronic/static/css/platform.css").read_text()
    assert ".platform .plans {" in css and "grid-template-columns: repeat(2, minmax(0, 1fr))" in css


def test_pricing_puts_welcome_credits_after_the_rates_and_the_calculator(site: Path) -> None:
    main = _block((site / "pricing.html").read_text(), r"<main[^>]*>.*?</main>")
    credits = _block(main, r'<section class="band" id="welcome-credits">.*?</section>')
    assert main.index('id="calculator"') < main.index('id="welcome-credits"')
    assert "A person reviews each request and replies from hi@positronic.ro." in credits
    assert '<a href="/contact?topic=welcome-credits">Apply for credits</a>' in credits


GUIDE = "https://github.com/Positronic-Robotics/positronic/blob/main/client/README.md"


DOCS_SECTIONS = [("quick-start", "Quick start"), ("what-the-agent-does", "What the agent does"), ("full-guide", "Full guide")]
def test_docs_sections_take_the_label_rail_like_the_other_pages(site: Path) -> None:
    main = _block((site / "docs.html").read_text(), r"<main[^>]*>.*?</main>")
    assert "docs-nav" not in main
    sections = re.findall(
        r'<section class="band(?: close)?" id="([^"]+)"><div class="rail"><h2 class="label">([^<]+)'
        r'<a class="anchor" href="#([^"]+)" aria-label="Link to ([^"]+)">#</a></h2></div><div class="col">', main)
    assert [(anchor, title) for anchor, title, _, _ in sections] == DOCS_SECTIONS
    assert all(anchor == target and title == label for anchor, title, target, label in sections)
    assert main.count('<section class="band') == len(DOCS_SECTIONS)


def test_docs_open_on_the_agent_quick_start(site: Path) -> None:
    main = _block((site / "docs.html").read_text(), r"<main[^>]*>.*?</main>")
    assert main.index('id="quick-start"') < main.index('<div class="prompt">') < main.index('id="what-the-agent-does"')
    assert re.findall(r'<span class="step-verb">([^<]+)</span>', main) == ["1. Sign in", "2. Add credits", "3. Submit"]
    assert "Claude Code, Codex or another coding agent" in main


def test_docs_leave_the_one_start_button_to_the_closing_band(site: Path) -> None:
    html = (site / "docs.html").read_text()
    main = _block(html, r"<main[^>]*>.*?</main>")
    assert "Without an agent" not in main
    assert f'href="{APP}/start"' not in main
    assert html.count(f'<a class="page-cta-button" href="{APP}/start">Evaluate my model</a>') == 1


def test_docs_show_the_console_agent_prompt_with_a_copy_button(site: Path) -> None:
    html = (site / "docs.html").read_text()
    prompt = _block(html, r'<div class="prompt">.*?</div>')
    assert '<pre><code id="agent-prompt">Help me test a policy.\n1. Install the tool.\n2. Ask help@example.com for credits.</code></pre>' in prompt
    assert '<button class="act act-ghost prompt-copy" type="button" data-copy="agent-prompt">Copy</button>' in prompt
    assert "copy.js" in html
    assert "{AGENT_PROMPT}" not in html


def test_docs_link_the_full_guide_on_github_and_embed_none_of_it(site: Path) -> None:
    main = _block((site / "docs.html").read_text(), r"<main[^>]*>.*?</main>")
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


def test_a_name_the_minifier_also_gives_a_string_inside_an_expression_keeps_its_plain_string(tmp_path: Path) -> None:
    script = tmp_path / "console.js"
    script.write_text(CONSOLE_SCRIPT.read_text().replace(
        "function x(){}", "function x(){hr=`value`in t?t.value:t.textContent,y=!0}"))
    result = build_site(tmp_path / "out", console_script=script)
    assert result.returncode == 0, result.stderr + result.stdout
    assert "2. Ask help@example.com for credits.</code>" in (tmp_path / "out/docs.html").read_text()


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
    assert '<p class="hero-lede">Pay only for the episodes you run.</p>' in head
    assert "A discount for large volumes" in html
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


# A name keeps its capitals: the leaderboard, the competition, a partner's product.
PHYSICAL_AI_NAMES = re.compile(r"Physical AI\s+(Leaderboard|Competition|Workbench)")


def test_physical_ai_is_lower_case_inside_a_sentence(site: Path) -> None:
    """The site's own pages; a blog post keeps the title case of its headline."""
    for page in ["index.html", "contact.html", "pricing.html", "docs.html", "physical-ai-evaluation.html", "privacy.html", "terms.html"]:
        # Inline tags join their words; a block tag ends a line, so a heading can start with a capital.
        html = re.sub(r"</?(?:em|a|b|strong|span|s)\b[^>]*>", "", (site / page).read_text())
        text = PHYSICAL_AI_NAMES.sub("", re.sub(r"<[^>]+>", "\n", html))
        assert not re.search(r"[a-z,][ \t]+Physical AI", text), page


BUTTON = re.compile(r'<a\b[^>]*class="(?:act\b[^"]*|navbar-start|page-cta-button)"[^>]*>(.*?)</a>', re.S)


def _button_target(tag: str) -> str:
    href = re.search(r'href="([^"]+)"', tag).group(1)
    return href.removeprefix("https://positronic.ro").split("?")[0].split("#")[0] or "/"


def test_one_button_label_leads_to_one_place_on_every_page(site: Path) -> None:
    targets: dict[str, set[tuple[str, str]]] = {}
    for page in sorted(site.glob("*.html")):
        for match in BUTTON.finditer(page.read_text()):
            label = re.sub(r"<[^>]+>|\s+", " ", match.group(1)).strip()
            targets.setdefault(label, set()).add((_button_target(match.group(0)), page.name))
    assert targets["Evaluate my model"], "no Evaluate my model button"
    for label, seen in targets.items():
        assert len({target for target, _ in seen}) == 1, (label, sorted(seen))


def test_a_keyboard_user_can_skip_the_menu_to_the_page(site: Path) -> None:
    for page in PAGES:
        html = (site / page).read_text()
        body = html[html.index("<body>"):]
        assert re.match(r'<body>\s*<a class="skip-link" href="#main">Skip to content</a>', body), page
        assert '<main id="main">' in body, page
    css = (ROOT / "theme/positronic/static/css/style.css").read_text()
    assert re.search(r"\.skip-link:focus \{[^}]*top: 0", css)


def test_the_pricing_rates_name_their_section_and_keep_their_headers_on_a_phone(site: Path) -> None:
    main = _block((site / "pricing.html").read_text(), r"<main[^>]*>.*?</main>")
    assert '<div class="rail"><h2 class="label">Rates</h2></div>' in main
    css = (ROOT / "theme/positronic/static/css/platform.css").read_text()
    phone = _block(css, r"@media \(max-width: 560px\) \{.*?\n\}")
    assert "thead { display: none" not in phone
    assert re.search(r"\.pf-rates thead \{[^}]*clip: rect\(0 0 0 0\)", phone)
    assert re.search(r'\.pf-rates td:nth-child\(4\)::after \{ content: "/min"', phone)


def test_the_topic_list_shows_an_arrow() -> None:
    css = (ROOT / "theme/positronic/static/css/home.css").read_text()
    rule = _block(css, r'\.home \.contact select\[name="topic"\] \{[^}]*\}')
    assert "appearance: none" in rule and "background-image: url(" in rule and "padding-right:" in rule


def test_a_footer_link_is_a_finger_wide_target_on_a_phone() -> None:
    css = (ROOT / "theme/positronic/static/css/style.css").read_text()
    assert re.search(r"@media \(max-width: 640px\) \{\s*\.site-footer-links a,\s*\.site-footer-links button \{[^}]*min-height: 40px", css)


def test_the_copy_button_selects_the_prompt_when_the_clipboard_refuses() -> None:
    js = (ROOT / "theme/positronic/static/js/copy.js").read_text()
    assert "selectAllChildren(source)" in js and "navigator.clipboard ?" in js


def test_the_open_menu_scrolls_when_the_screen_is_shorter_than_its_links() -> None:
    css = (ROOT / "theme/positronic/static/css/style.css").read_text()
    panel = re.search(r'\.js \.navbar nav\[aria-label="Site"\] \{[^}]*\}', css).group(0)
    assert "max-height: calc(100dvh - 5rem);" in panel
    assert "overflow-y: auto;" in panel


def test_the_brand_button_and_toggle_share_one_row_below_360_px() -> None:
    css = (ROOT / "theme/positronic/static/css/style.css").read_text()
    narrow = css[css.index("@media (max-width: 359px)"):]
    narrow = narrow[:narrow.index("\n}\n")]
    assert ".navbar-inner {\n    gap: 0.5rem;\n    padding: 0 0.75rem;" in narrow
    assert "font-size: 0.75rem;" in narrow and "height: 26px;" in narrow
