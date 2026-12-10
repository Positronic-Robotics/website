"""The For industry page at /robot-deployment: for a company that deploys robots, what we do, the founders' Evidence block and one way to talk to us."""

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


def test_the_head_asks_the_deploying_company_and_offers_a_talk(site: Path) -> None:
    head = _sections(site)[0]
    assert "<h1>Deploying robots? Choose the model on <em>evidence</em>.</h1>" in head
    assert '<p class="hero-lede">We evaluate physical AI models on real robots and advise companies on deployments.</p>' in head
    assert head.endswith(f'<div class="actions">{TALK}</div></section>')


def test_what_we_do_lists_only_the_offers_we_make(site: Path) -> None:
    items = re.findall(r"<li><b>([^<]+)</b>", _sections(site)[1])
    assert items == ["Custom evaluations", "Advice on which model to deploy", "An independent third party", "Evidence you can show"]


def test_the_founders_evidence_block_moved_here_unchanged(site: Path) -> None:
    why = _sections(site)[2]
    assert '<h2 aria-label="From hype to evidence"><s>Hype</s> Evidence</h2>' in why
    assert "This slows down model improvement and makes it hard for the industry to plan deployments.</p>" in why
    assert re.findall(r'<a href="([^"]+)">', why) == [
        "https://arxiv.org/abs/2605.29710", "https://github.com/Positronic-Robotics/positronic", "/contact#founders"]
    assert '<p class="why-sign">Sergey Arkhangelskiy and Vladimir Yakunin, <a href="/contact#founders">founders</a></p>' in why


def test_the_close_opens_the_contact_form_on_the_deployment_topic(site: Path) -> None:
    assert _main(_page(site)).count(TALK) == 2
    contact = (site / "contact.html").read_text()
    assert '<option value="deployment">Robot deployment</option>' in contact


def test_the_page_has_its_own_title_description_canonical_sitemap_entry_and_service_data(site: Path) -> None:
    html = _page(site)
    assert "<title>Robot deployment: choose the physical AI model on evidence — Positronic Robotics</title>" in html \
        or "<title>Robot deployment: choose the physical AI model on evidence</title>" in html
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
