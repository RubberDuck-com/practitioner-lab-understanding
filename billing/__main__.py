import argparse
import json
from pathlib import Path

from .bootstrap import build_workbench
from .capture import load_capture
from .documents import DocumentStore
from .reports.vat import vat_summary
from .surfaces.export import monthly_export
from .surfaces.panel import support_panel


def main() -> None:
    parser = argparse.ArgumentParser(description="Replay a North Quay support capture.")
    parser.add_argument("--fixture", type=Path, default=Path("fixtures/march.json"))
    parser.add_argument("surface", choices=["panel", "export", "vat"])
    parser.add_argument("month", help="month in YYYY-MM format")
    args = parser.parse_args()
    capture = load_capture(args.fixture)
    if args.surface == "panel":
        result = support_panel(DocumentStore.from_rows(capture["documents"]), args.month)
    else:
        workbench = build_workbench(capture)
        if args.surface == "export":
            result = monthly_export(workbench.store, workbench.journal, args.month)
        else:
            result = vat_summary(workbench.store, workbench.journal, args.month)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
