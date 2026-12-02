from dataclasses import dataclass
from datetime import datetime, timezone


def utc_month(instant: str) -> str:
    parsed = datetime.fromisoformat(instant.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("An explicit offset is required")
    return parsed.astimezone(timezone.utc).strftime("%Y-%m")


@dataclass(frozen=True)
class Document:
    key: str
    number: str
    issued_at: str
    state: str


def load_documents(rows: list[dict]) -> dict[str, Document]:
    documents = (Document(**row) for row in rows)
    return {doc.key: doc for doc in documents}
