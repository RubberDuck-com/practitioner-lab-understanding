"""Upstream systems still address documents by their pre-2025 legacy reference."""
from .documents import DocumentStore


class UnknownReference(LookupError):
    pass


def key_for_ref(store: DocumentStore, ref: str) -> str:
    document = store.by_legacy_ref(ref)
    if document is None:
        raise UnknownReference(ref)
    return document.key
