from typing import Dict, List

from ..identity import key_for_ref
from .journal import Journal


class Adjustments:
    """Amount adjustments from accounting. They never move an entry between periods."""

    def __init__(self, journal: Journal) -> None:
        self.journal = journal
        self.by_document: Dict[str, List[dict]] = {}

    def apply(self, payload: dict) -> None:
        key = key_for_ref(self.journal.store, payload["ref"])
        self.by_document.setdefault(key, []).append(payload)
