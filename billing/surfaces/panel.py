"""Support panel: what a support engineer sees for a month (UTC)."""
from ..clock import utc_month
from ..documents import DocumentStore


def support_panel(store: DocumentStore, month: str) -> list:
    return sorted(doc.number for doc in store.all() if utc_month(doc.issued_at) == month)
