"""Finance export: invoices booked in a month."""
from ..documents import DocumentStore
from ..ledger.journal import Journal
from ..periods import period_of


def monthly_export(store: DocumentStore, journal: Journal, month: str) -> list:
    numbers = []
    for entry in journal.entries.values():
        document = store.get(entry.document_key)
        if document.state == "void":
            continue
        if period_of(entry.ledger, entry.booked_at) == month:
            numbers.append(document.number)
    return sorted(numbers)
