"""The shared media-item link key a broadcast session carries (SCION-SOURCE-INGEST-R926.15).

The ``media-library-link`` contract keys a media item by the SHA-256 of
``kind|title|year``. This module only assembles that raw string from a titled
broadcast; the contract's own normalizer folds the title and mints the key, so
no key rule is repeated here. Owncast serves no archive file, so a broadcast is
keyed by its stream title and the year it started.
"""

from __future__ import annotations

from datetime import datetime

#: The history entry field the declared stream history source reads the key from.
LINK_KEY_FIELD = "MediaLinkKey"


def media_link_key(title: str, start: str) -> str | None:
    """``stream|title|year`` for a titled broadcast with a readable start, else ``None``."""
    try:
        year = datetime.fromisoformat(start).year
    except (TypeError, ValueError):
        return None
    if not title.strip():
        return None
    return f"stream|{title.strip()}|{year}"
