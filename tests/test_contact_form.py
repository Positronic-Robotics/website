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


def test_the_contact_page_names_custom_requests_and_large_volumes(site: Path) -> None:
    html = (site / "contact.html").read_text()
    assert "<title>Contact Positronic Robotics: evaluations, partnerships, press</title>" in html
    head = re.search(r'<section class="page-head">.*?</section>', html, re.S).group(0)
    assert "<h1>Contact</h1>" in head
    assert "For custom requests, large volumes or other questions" in head
    assert "https://positronic.ro/contact" in re.findall(r"<loc>([^<]+)</loc>", (site / "sitemap.xml").read_text())


def test_the_script_counts_clicks_on_the_book_a_call_link_the_page_shows(site: Path) -> None:
    target = re.search(r"\.([\w-]+) a\[href\*='calendar\.notion\.so'\]", SCRIPT.read_text())
    assert target, "the script counts no call link"
    holder = re.search(rf'<div class="{target.group(1)}">(.*?)</div>', (site / "contact.html").read_text(), re.S)
    assert holder and 'href="https://calendar.notion.so/' in holder.group(1)


def test_the_form_asks_the_channel_as_a_list_of_ticks_above_the_fields(site: Path) -> None:
    form = _form((site / "contact.html").read_text())
    heard = re.search(r'<fieldset class="contact-heard">(.*?)</fieldset>', form, re.S)
    assert heard, "no channel ticks"
    assert "<select" not in form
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


def test_the_browser_sends_nothing_until_a_channel_is_ticked() -> None:
    script = SCRIPT.read_text()
    assert script.index("if (!heard.length)") < script.index("fetch(LEADS_URL,")


def test_no_function_stands_between_the_form_and_phail() -> None:
    assert not (ROOT / "functions" / "api" / "contact.js").exists()
