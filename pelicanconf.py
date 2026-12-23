from __future__ import annotations

import os
from pathlib import Path

# Core site settings
AUTHOR = "Positronic Robotics"
SITENAME = "Positronic Robotics"
SITESUBTITLE = "The new standard of physical AI evaluation"
PRODUCTION_ORIGIN = "https://positronic.ro"
SITEURL = os.getenv("SITEURL", PRODUCTION_ORIGIN).rstrip("/")

# A search result shows about 155 characters of the description and cuts the rest.
DESCRIPTION_LIMIT = 155
SITEDESCRIPTION = (
    "Evaluate your robot model on real robots and in simulation: a video and a score "
    "for every episode. Pay as you go: no sales call, no upfront commitment."
)
BLOG_TITLE = "Robot benchmark results and evaluation notes — Positronic blog"
BLOG_DESCRIPTION = (
    "Notes from Positronic Robotics on evaluating physical AI: how we measure robot "
    "policies, what the numbers mean, and what the leaderboard shows."
)

# A post by one of these authors names the company as its author in the BlogPosting JSON-LD. Any other author is a person.
ORGANIZATION_AUTHORS = ("Positronic Team", AUTHOR)

# RELATIVE_URLS rewrites SITEURL per page, so every absolute URL a crawler reads — the
# canonical, the og:url, the sitemap, robots.txt — needs its own base.
ABSOLUTE_BASE_URL = os.getenv("ABSOLUTE_BASE_URL", PRODUCTION_ORIGIN).rstrip("/")

# The address that every page names for custom requests.
CONTACT_EMAIL = "hi@positronic.ro"

# The platform web app, where a customer reads the prices, signs in and buys credits.
APP_URL = os.getenv("APP_URL", "").strip().rstrip("/") or "https://console.positronic.ro"

# The company's own accounts: the Organization JSON-LD lists them all in sameAs.
COMPANY_ACCOUNTS = (
    ("LinkedIn", "https://www.linkedin.com/company/positronic-robotics"),
    ("X", "https://x.com/positronic_ro"),
    ("YouTube", "https://www.youtube.com/@positronic-robotics"),
    ("GitHub", "https://github.com/Positronic-Robotics"),
    ("Discord", "https://discord.gg/PXvBy4NBgv"),
)

# The footer shows these as icons (theme/positronic/templates/icons/<icon>.svg). GitHub opens the toolkit, not the
# organization page, and YouTube stays out of the footer.
FOOTER_ACCOUNTS = (
    ("GitHub", "https://github.com/Positronic-Robotics/positronic", "github"),
    *((name, url, name.lower()) for name, url in COMPANY_ACCOUNTS if name in ("LinkedIn", "X", "Discord")),
)

# The Pricing page reads the console's public price list at build time (plugins/pricing.py).
# The Docs page reads the console's coding-agent prompt at build time (plugins/agent_prompt.py).
PLUGIN_PATHS = ["plugins"]
PLUGINS = ["pricing", "agent_prompt", "preview_text"]
PRICING_SOURCE = os.getenv("PRICING_SOURCE", "").strip()
AGENT_PROMPT_SOURCE = os.getenv("AGENT_PROMPT_SOURCE", "").strip()

# The bar at the top of the home page. None shows the newest blog post there.
HOME_NEWS: dict[str, str] | None = {"text": "pay-as-you-go evaluation is live", "url": "/pricing", "more": "See pricing"}

# Content paths
PATH = "content"
PAGE_PATHS = ["pages"]
PAGE_EXCLUDES: list[str] = []
ARTICLE_PATHS: list[str] = ["blog"]
STATIC_PATHS: list[str] = ["neapolis_deck", "nebius-berlin-0426", "robo-house-0926", "extra", "media"]

# Files a browser, a phone or the host looks for at the site root, by name.
ROOT_FILES = [
    "_redirects",
    "_headers",
    "favicon.ico",
    "icon-192.png",
    "icon-512.png",
    "apple-touch-icon.png",
    "site.webmanifest",
]
EXTRA_PATH_METADATA = {f"extra/{name}": {"path": name} for name in ROOT_FILES}

# Theme
THEME = "theme/positronic"

# Output
OUTPUT_PATH = "output"
DELETE_OUTPUT_DIRECTORY = False

# URLs
HOME_SLUG = "index"
# The host serves each `<name>.html` at `/<name>` and answers 308 on the .html address, so
# every link, canonical and sitemap entry names the address without the extension.
PAGE_URL = "{slug}"
PAGE_SAVE_AS = "{slug}.html"
ARTICLE_URL = "{slug}"
ARTICLE_SAVE_AS = "{slug}.html"
INDEX_SAVE_AS = "blog.html"
INDEX_URL = "blog"

TIMEZONE = "Europe/Nicosia"
DEFAULT_LANG = "en"
DEFAULT_PAGINATION = False
RELATIVE_URLS = True

# Clean unused Pelican pages we don't need for a single-page site
DIRECT_TEMPLATES: list[str] = ["index", "sitemap", "robots", "llms"]
SITEMAP_SAVE_AS = "sitemap.xml"
ROBOTS_SAVE_AS = "robots.txt"
# A short guide to the site for AI assistants (https://llmstxt.org).
LLMS_SAVE_AS = "llms.txt"
# A direct template is looked up by name plus each of these, so a template keeps the
# extension of the file it writes.
TEMPLATE_EXTENSIONS: list[str] = [".html", ".xml", ".txt"]
TAGS_SAVE_AS = ""
CATEGORY_SAVE_AS = ""
AUTHORS_SAVE_AS = ""
ARCHIVES_SAVE_AS = ""
CATEGORIES_SAVE_AS = ""

# Disable feed generation for this single-page site
FEED_ALL_ATOM = None
FEED_ALL_RSS = None
CATEGORY_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
FEED_MAX_ITEMS = 0

# Markdown settings
MARKDOWN = {
    "extensions": ["markdown.extensions.extra", "markdown.extensions.codehilite", "markdown.extensions.toc"],
}

# Convenience helpers
BASE_DIR = Path(__file__).parent.resolve()
THEME_STATIC_DIR = Path(THEME) / "static"
if not THEME_STATIC_DIR.exists():
    THEME_STATIC_DIR.mkdir(parents=True, exist_ok=True)
