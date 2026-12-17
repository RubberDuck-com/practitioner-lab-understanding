from dataclasses import dataclass
from typing import Dict, Iterable, Optional


@dataclass(frozen=True)
class Document:
    key: str
    number: str
    legacy_ref: str
    issued_at: str
    state: str


class DocumentStore:
    """Documents by internal key, with lookups by customer-facing number and legacy reference."""

    def __init__(self, documents: Iterable[Document]) -> None:
        self._by_key: Dict[str, Document] = {doc.key: doc for doc in documents}

    @classmethod
    def from_rows(cls, rows) -> "DocumentStore":
        return cls(Document(**row) for row in rows)

    def get(self, key: str) -> Document:
        return self._by_key[key]

    def all(self):
        return list(self._by_key.values())

    def by_number(self, number: str) -> Optional[Document]:
        return next((doc for doc in self._by_key.values() if doc.number == number), None)

    def by_legacy_ref(self, ref: str) -> Optional[Document]:
        return next((doc for doc in self._by_key.values() if doc.legacy_ref == ref), None)
