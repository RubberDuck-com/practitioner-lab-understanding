"""Read a support capture: the document snapshot plus the delivered envelopes."""
import json
from pathlib import Path


def load_capture(path) -> dict:
    capture = json.loads(Path(path).read_text(encoding="utf-8"))
    for key in ("documents", "envelopes"):
        if key not in capture:
            raise ValueError(f"capture has no {key}")
    return capture
