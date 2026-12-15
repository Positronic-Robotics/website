"""The For industry page at /robot-deployment: the Hype → Evidence head, what we do, the founders' note and one way to talk to us."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from conftest import build_site

ROOT = Path(__file__).resolve().parent.parent
ADDRESS = "https://positronic.ro/robot-deployment"
TALK = '<a class="act act-primary" href="/contact?topic=deployment">Talk to us</a>'


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("output")
    build_site(out).check_returncode()
    return out


def _page(site: Path) -> str:
    return (site / "robot-deployment.html").read_text()


def _main(html: str) -> str:
    match = re.search(r"<main[^>]*>(.*?)</main>", html, re.DOTALL)
    assert match, "no main"
    return match.group(1)


def _sections(site: Path) -> list[str]:
    return re.findall(r"<section\b.*?</section>", _main(_page(site)), re.DOTALL)


def test_the_page_runs_head_what_we_do_evidence_and_one_close(site: Path) -> None:
    ids = [re.search(r'id="([^"]+)"', s).group(1) for s in _sections(site)]
    assert ids == ["top", "what-we-do", "why", "deploy-talk"]
    assert 'class="page-cta"' not in _page(site)


def test_the_head_opens_on_hype_to_evidence_and_offers_a_talk(site: Path) -> None:
    head = _sections(site)[0]
    assert '<h1 aria-label="From hype to evidence"><s>Hype</s> <em>Evidence</em></h1>' in head
    assert ('<p class="hero-lede">Physical AI moves fast: every week brings a new model, a new demo and a new claim. '
            "How well a solution will work on your robots is often a guess. "
            "Don’t deploy on a guess: know which solution works on your own tasks first.</p>") in head
    assert head.endswith(f'<div class="actions">{TALK}</div></section>')


def test_what_we_do_answers_the_three_questions_a_buyer_asks(site: Path) -> None:
    items = re.findall(r"<li><b>([^<]+)</b>", _sections(site)[1])
    assert items == ["Which solution should you deploy?", "Can you trust the result?", "What can you show your team?"]
    assert "Your tasks and results stay confidential." in _sections(site)[1] and "alone" not in _sections(site)[1]


def test_the_founders_note_follows_what_we_do(site: Path) -> None:
    why = _sections(site)[2]
    assert "<h2>Why we built Positronic</h2>" in why
    assert '<figure class="quote quote-home quote-founders"><blockquote>We met at Google, where we both worked on Search.' in why
    assert "Hype" not in why
    assert re.findall(r'<a href="([^"]+)">', why) == [
        "https://arxiv.org/abs/2612.16633", "https://github.com/Positronic-Robotics/positronic", "/contact#founders"]
    assert '<figcaption>Sergey Arkhangelskiy and Vladimir Yakunin, <a href="/contact#founders">founders</a></figcaption></figure>' in why


def test_the_close_opens_the_contact_form_on_the_deployment_topic(site: Path) -> None:
    assert _main(_page(site)).count(TALK) == 2
    contact = (site / "contact.html").read_text()
    assert '<option value="deployment">Robot deployment</option>' in contact


def test_the_page_has_its_own_title_description_canonical_sitemap_entry_and_service_data(site: Path) -> None:
    html = _page(site)
    assert "<title>Robot deployment: choose your robot solution on evidence — Positronic Robotics</title>" in html \
        or "<title>Robot deployment: choose your robot solution on evidence</title>" in html
    assert re.search(r'<meta name="description" content="For companies that deploy robots: custom evaluations', html)
    assert f'<link rel="canonical" href="{ADDRESS}"' in html
    assert ADDRESS in re.findall(r"<loc>([^<]+)</loc>", (site / "sitemap.xml").read_text())
    data = [json.loads(block) for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]
    services = [d for d in data if d.get("@type") == "Service"]
    assert len(services) == 1 and services[0]["url"] == ADDRESS
    assert services[0]["description"].startswith("For companies that deploy robots")


def test_the_page_pitches_no_leaderboard(site: Path) -> None:
    main = _main(_page(site)).lower()
    assert "submit" not in main and "leaderboard" not in main and "phail.ai" not in main
