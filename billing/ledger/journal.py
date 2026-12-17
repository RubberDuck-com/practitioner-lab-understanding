from dataclasses import dataclass, replace
from typing import Dict

from ..documents import DocumentStore
from ..identity import key_for_ref


@dataclass(frozen=True)
class Entry:
    document_key: str
    ledger: str
    booked_at: str
    source_event: str


class Journal:
    """Booked entries, one per document: the accounting view the finance export reads."""

    def __init__(self, store: DocumentStore) -> None:
        self.store = store
        self.entries: Dict[str, Entry] = {}

    def record(self, payload: dict) -> None:
        key = key_for_ref(self.store, payload["ref"])
        self.entries[key] = Entry(key, payload["ledger"], payload["effective_at"], "posted")

    def rebook(self, key: str, booked_at: str, reason: str) -> None:
        self.entries[key] = replace(self.entries[key], booked_at=booked_at, source_event=reason)
