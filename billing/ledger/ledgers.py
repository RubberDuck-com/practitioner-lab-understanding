"""Accounting ledgers. A ledger that closes on local time books by its own calendar."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Ledger:
    code: str
    utc_offset: str
    closes_on_local_time: bool


LEDGERS = {
    "nq-ie": Ledger("nq-ie", "+00:00", closes_on_local_time=False),
    "nq-dxb": Ledger("nq-dxb", "+04:00", closes_on_local_time=True),
    "nq-sg": Ledger("nq-sg", "+08:00", closes_on_local_time=True),
}


def ledger(code: str) -> Ledger:
    return LEDGERS[code]
