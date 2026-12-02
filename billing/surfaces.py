from .ingest import Document, utc_month
from .ledger import Journal


def support_panel(documents: dict[str, Document], month: str) -> list[str]:
    return sorted(
        doc.number for doc in documents.values() if utc_month(doc.issued_at) == month
    )


def monthly_export(documents: dict[str, Document], journal: Journal, month: str) -> list[str]:
    result = []
    for entry in journal.entries.values():
        doc = documents[entry.document_key]
        if doc.state == "void":
            continue
        if utc_month(entry.booked_at) == month:
            result.append(doc.number)
    return sorted(result)
