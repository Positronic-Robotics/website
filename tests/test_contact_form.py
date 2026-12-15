"""The contact form asks where the visitor heard of us, and the browser posts the lead with the answer to phail.ai."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from conftest import build_site

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "theme" / "positronic" / "static" / "js" / "contact.js"

# Must equal HEARD_FROM_CHANNELS in phail.ai's phail/interest.py, which stores the lead.
CHANNELS = [
    "ai",
    "social",
    "search",
    "referral",
    "phail",
    "event",
    "other",
]


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def _form(html: str) -> str:
    match = re.search(r'<form class="contact" id="contact-form">.*?</form>', html, re.S)
    assert match, "no contact form"
    return match.group(0)


def _block(html: str) -> str:
    match = re.search(r'<div class="contact-block">.*?</form><div class="contact-direct">.*?</div></div>', html, re.S)
    assert match, "no contact block"
    return match.group(0)


def test_the_contact_page_is_the_one_page_with_the_form(site: Path) -> None:
    with_form = sorted(page.relative_to(site).as_posix() for page in site.rglob("*.html") if 'id="contact-form"' in page.read_text())
    assert with_form == ["contact.html"]
    html = (site / "contact.html").read_text()
    assert html.count('<div class="contact-block">') == 1
    assert "contact.js" in html


def test_the_block_puts_the_email_and_a_call_link_next_to_the_form(site: Path) -> None:
    html = (site / "contact.html").read_text()
    direct = re.search(r'<div class="contact-direct">(.*?)</div>', _block(html), re.S).group(1)
    assert '<a class="contact-mail" href="mailto:hi@positronic.ro">hi@positronic.ro</a>' in direct
    assert re.search(r'<a class="contact-call" href="https://calendar\.notion\.so/[^"]+">Book a call</a>', direct)
    assert "act" not in re.findall(r'class="([^"]+)"', direct)
    assert "contact-alt" not in html


def test_the_email_comes_first_next_to_the_form_then_discord_then_the_updates_form(site: Path) -> None:
    html = (site / "contact.html").read_text()
    direct = re.search(r'<div class="contact-direct">(.*?)</div>', _block(html), re.S).group(1)
    links = re.findall(r'<a class="(contact-[a-z]+)"', direct)
    assert links == ["contact-mail", "contact-call", "contact-discord", "contact-news"]
    assert '<a class="contact-discord" href="https://discord.gg/PXvBy4NBgv">Join Discord</a>' in direct
    assert '<a class="contact-news" href="#updates-form">Subscribe to updates</a>' in direct
    assert 'id="updates-form"' in html
    # Discord shows once on the page, next to the form, and the page names no "users".
    assert html.split("<footer")[0].count("discord.gg/PXvBy4NBgv") == 1
    assert "users" not in _block(html)


# The topics the page head names, in its order, and the form's topic list with them.
TOPICS = [
    ("evaluations", "Custom or large-volume evaluations"),
    ("deployment", "Robot deployment"),
    ("partnerships", "Partnerships"),
    ("research", "Research with universities"),
    ("press", "Press and media"),
    ("welcome-credits", "Welcome credits"),
    ("other", "Other"),
]


def test_the_contact_page_lists_what_we_talk_about(site: Path) -> None:
    html = (site / "contact.html").read_text()
    assert "<title>Contact Positronic Robotics: evaluations, partnerships, press</title>" in html
    head = re.search(r'<section class="page-head">.*?</section>', html, re.S).group(0)
    assert "<h1>Contact</h1>" in head
    assert (
        "Say hi! Ask about custom or high-volume evaluations, partnerships, research or press." in head
    )
    assert "advice" not in head.lower() and "discord" not in head.lower()
    assert "custom requests" not in html
    assert "https://positronic.ro/contact" in re.findall(r"<loc>([^<]+)</loc>", (site / "sitemap.xml").read_text())


def test_the_script_counts_clicks_on_the_book_a_call_link_the_page_shows(site: Path) -> None:
    target = re.search(r"\.([\w-]+) a\[href\*='calendar\.notion\.so'\]", SCRIPT.read_text())
    assert target, "the script counts no call link"
    holder = re.search(rf'<div class="{target.group(1)}">(.*?)</div>', (site / "contact.html").read_text(), re.S)
    assert holder and 'href="https://calendar.notion.so/' in holder.group(1)


def test_the_form_opens_with_the_topic_list(site: Path) -> None:
    form = _form((site / "contact.html").read_text())
    select = re.search(r'<select id="contact-topic" name="topic">(.*?)</select>', form, re.S)
    assert select, "no topic list"
    assert "required" not in select.group(0).split(">")[0]
    options = re.findall(r'<option value="([^"]*)">([^<]+)</option>', select.group(1))
    assert options == [("", "What is it about?"), *TOPICS]
    assert form.index('name="topic"') < form.index("contact-heard") < form.index('name="email"')


def test_welcome_credits_ask_what_the_team_builds_and_on_which_robot(site: Path) -> None:
    form = _form((site / "contact.html").read_text())
    credits = re.search(r'<div class="contact-credits" hidden>(.*?)</div>', form, re.S)
    assert credits, "no hidden welcome-credits fields"
    assert re.findall(r'<input [^>]*name="([^"]+)"', credits.group(1)) == ["builds", "robot"]
    assert 'placeholder="What does your team build?"' in credits.group(1)
    assert 'placeholder="Which robot or simulator?"' in credits.group(1)
    script = SCRIPT.read_text()
    assert 'var WELCOME_CREDITS = "welcome-credits";' in script
    assert "form.elements.builds.required = asked;" in script
    assert "form.elements.robot.required = asked;" in script


def test_a_topic_link_opens_the_form_on_that_topic() -> None:
    script = SCRIPT.read_text()
    assert 'new URLSearchParams(window.location.search).get("topic")' in script
    assert "body.note = noteWithTopic();" in script
    assert 'lines.push("Topic: " + topic.options[topic.selectedIndex].text);' in script


@pytest.mark.parametrize("page", ["pricing.html", "physical-ai-evaluation.html"])
def test_welcome_credit_links_open_the_form_on_that_topic(site: Path, page: str) -> None:
    html = (site / page).read_text()
    assert re.search(r'<a (?:class="act act-(?:ghost|primary)" )?href="/contact\?topic=welcome-credits">Apply for (?:welcome )?credits</a>', html)
    assert "welcome-credits" in dict(TOPICS)


def test_the_form_asks_the_channel_as_an_optional_list_of_ticks_above_the_fields(site: Path) -> None:
    form = _form((site / "contact.html").read_text())
    heard = re.search(r'<fieldset class="contact-heard">(.*?)</fieldset>', form, re.S)
    assert heard, "no channel ticks"
    assert "<select" not in heard.group(1)
    assert '<span class="contact-optional">(optional)</span>' in heard.group(1)
    assert re.findall(r'<input type="checkbox" name="heard_from" value="([^"]*)"', heard.group(1)) == CHANNELS
    detail = re.search(r'<input [^>]*name="heard_from_detail"[^>]*>', heard.group(1))
    assert detail, "no detail field for Other"
    assert "required" not in detail.group(0)
    assert form.index("contact-heard") < form.index('name="email"')



def test_the_browser_posts_the_lead_straight_to_phail_with_its_source_and_page() -> None:
    script = SCRIPT.read_text()
    assert 'var LEADS_URL = "https://phail.ai/api/interest";' in script
    assert "fetch(LEADS_URL," in script
    assert 'body.source = "positronic-home";' in script
    assert "body.page = window.location.pathname;" in script


def test_the_browser_sends_the_form_with_no_channel_ticked() -> None:
    script = SCRIPT.read_text()
    assert "if (!heard.length)" not in script
    assert "body.heard_from = heard;" in script


def test_a_sent_lead_reports_the_topic_it_was_sent_with_though_the_form_resets() -> None:
    script = SCRIPT.read_text()
    sent = script.index("var sentTopic = topic.value;")
    assert sent < script.index("fetch(LEADS_URL,") < script.index("form.reset();") < script.index('lead("contact_form", sentTopic, heard);')
    body = script[script.index("function lead("):script.index("var booking")]
    assert "topic.value" not in body


def test_no_function_stands_between_the_form_and_phail() -> None:
    assert not (ROOT / "functions" / "api" / "contact.js").exists()


def test_the_contact_page_shows_the_two_founders_their_backing_and_the_lab(site: Path) -> None:
    html = (site / "contact.html").read_text()
    row = re.search(r'<div class="contact-founders" id="founders">.*?</div>', html, re.DOTALL)
    assert row, "no founders row"
    assert '<p class="contact-direct-label">You talk to the founders</p>' in row.group(0)
    assert re.findall(r"<b>([^<]+)</b>", row.group(0)) == ["Sergey Arkhangelskiy", "Vladimir Yakunin"]
    assert ('<p class="contact-founders-note">Our pre-seed round is led by 33East, with RTP, Davidovs Venture Collective, '
            "Orion VC and angels. Our lab is in the EU.</p>") in row.group(0)
    for face in ("founder-sergey.jpg", "founder-vladimir.jpg"):
        assert f'src="/theme/positronic/static/img/{face}"' in row.group(0)
        assert (Path(__file__).parents[1] / "theme/positronic/static/img" / face).is_file(), face
    assert html.index('id="contact-form"') < html.index('class="contact-founders"')


def test_the_contact_page_ends_at_the_founders_and_the_closing_band_follows_with_a_short_gap(site: Path) -> None:
    html = (site / "contact.html").read_text()
    main = html[html.index('<main id="main">'):html.index("</main>")]
    assert 'class="footer-links"' not in main
    css = (ROOT / "theme" / "positronic" / "static" / "css" / "home.css").read_text()
    assert "main:has(+ .page-cta) .home { padding-bottom: 40px; }" in css


def test_every_page_ends_a_short_gap_above_the_footer() -> None:
    # Up to 250 px of empty space sat under the last line of a post, and 140 px under the last button on Home.
    css_dir = ROOT / "theme" / "positronic" / "static" / "css"
    home = (css_dir / "home.css").read_text()
    assert "  width: 100%;\n  padding: 0 0 40px;\n}" in home
    assert "main:has(+ .page-cta) .page-inner { padding-bottom: 48px; }" in (css_dir / "style.css").read_text()
