"""Receivables aging buckets for the collections dashboard (UTC, by issue date)."""
from ..clock import parse_instant
from ..documents import DocumentStore


def aging_buckets(store: DocumentStore, as_of: str) -> dict:
    now = parse_instant(as_of)
    buckets = {"0-30": [], "31-60": [], "61+": []}
    for doc in store.all():
        if doc.state == "void":
            continue
        days = (now - parse_instant(doc.issued_at)).days
        bucket = "0-30" if days <= 30 else "31-60" if days <= 60 else "61+"
        buckets[bucket].append(doc.number)
    return {name: sorted(numbers) for name, numbers in buckets.items()}
