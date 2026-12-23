"""The `preview_text` template filter: the text of a post in a search result, a link preview and llms.txt.

It is the post's Description field, else the first whole sentences of the Summary that fit together, and at least one.
A text cut in the middle of a sentence loses its point.
"""

from __future__ import annotations

import re

from markupsafe import Markup
from pelican import signals
from pelican.contents import Article

# A period inside a name or a number ("GPT-6.3", "83.9 %") has no space after it.
_SENTENCE_END = re.compile(r"(?<=[.!?])\s+")


def whole_sentences(text: str, limit: int) -> str:
    kept, *rest = _SENTENCE_END.split(text.strip())
    for sentence in rest:
        if len(kept) + 1 + len(sentence) > limit:
            break
        kept += f" {sentence}"
    return kept


def _preview_text(article: Article, limit: int) -> str:
    return article.metadata.get("description") or whole_sentences(Markup(article.summary).striptags(), limit)


def _add_filter(generator) -> None:
    generator.env.filters["preview_text"] = _preview_text


def register() -> None:
    signals.generator_init.connect(_add_filter)
