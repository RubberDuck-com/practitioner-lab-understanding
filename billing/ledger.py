from dataclasses import dataclass

from .broker import ReplayBroker


@dataclass(frozen=True)
class Entry:
    document_key: str
    booked_at: str


class Journal:
    def __init__(self) -> None:
        self.entries: dict[str, Entry] = {}

    def bind(self, broker: ReplayBroker) -> None:
        broker.subscribe("accounts.posted.v1", self.record)

    def record(self, payload: dict) -> None:
        entry = Entry(payload["document"], payload["effective_at"])
        self.entries[entry.document_key] = entry
