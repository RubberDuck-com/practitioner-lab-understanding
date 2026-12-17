from ..identity import key_for_ref
from .journal import Journal


class CorrectionHandler:
    """Applies ledger corrections from accounting. A correction moves an entry to a new booking time."""

    def __init__(self, journal: Journal) -> None:
        self.journal = journal

    def apply(self, payload: dict) -> None:
        key = key_for_ref(self.journal.store, payload["ref"])
        if key in self.journal.entries:
            self.journal.rebook(key, payload["effective_at"], payload.get("reason", "correction"))
