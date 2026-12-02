import argparse
import json
from pathlib import Path

from .broker import ReplayBroker
from .ingest import load_documents
from .ledger import Journal
from .surfaces import monthly_export, support_panel


def main() -> None:
    parser = argparse.ArgumentParser(description="Replay a North Quay support capture.")
    parser.add_argument("--fixture", type=Path, default=Path("fixtures/march.json"))
    parser.add_argument("surface", choices=["panel", "export"])
    parser.add_argument("month", help="UTC month in YYYY-MM format")
    args = parser.parse_args()
    capture = json.loads(args.fixture.read_text(encoding="utf-8"))
    documents = load_documents(capture["documents"])
    if args.surface == "panel":
        numbers = support_panel(documents, args.month)
    else:
        broker = ReplayBroker()
        journal = Journal()
        journal.bind(broker)
        broker.replay(capture["envelopes"])
        numbers = monthly_export(documents, journal, args.month)
    print(json.dumps(numbers))


if __name__ == "__main__":
    main()
