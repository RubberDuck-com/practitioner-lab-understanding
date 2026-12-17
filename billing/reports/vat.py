"""VAT return input: booked invoices per ledger for a month, by the ledger's own period."""
from ..documents import DocumentStore
from ..ledger.journal import Journal
from ..periods import period_of


def vat_summary(store: DocumentStore, journal: Journal, month: str) -> dict:
    summary = {}
    for entry in journal.entries.values():
        document = store.get(entry.document_key)
        if document.state != "void" and period_of(entry.ledger, entry.booked_at) == month:
            summary.setdefault(entry.ledger, []).append(document.number)
    return {code: sorted(numbers) for code, numbers in sorted(summary.items())}
