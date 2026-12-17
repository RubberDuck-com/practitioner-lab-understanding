from typing import List

from .documents import DocumentStore
from .identity import key_for_ref


class AuditTrail:
    """Customer-communication audit trail. Informational: no surface reads it for months."""

    def __init__(self, store: DocumentStore) -> None:
        self.store = store
        self.events: List[dict] = []

    def record(self, payload: dict) -> None:
        self.events.append({"document": key_for_ref(self.store, payload["ref"]), "at": payload["effective_at"]})
