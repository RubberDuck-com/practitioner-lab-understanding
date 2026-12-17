"""Which month an accounting entry belongs to."""
from .clock import month_at_offset, utc_month
from .ledger.ledgers import ledger


class PeriodPolicy:
    def month(self, instant: str) -> str:
        raise NotImplementedError


class UtcMonth(PeriodPolicy):
    def month(self, instant: str) -> str:
        return utc_month(instant)


class LedgerLocalMonth(PeriodPolicy):
    def __init__(self, utc_offset: str) -> None:
        self.utc_offset = utc_offset

    def month(self, instant: str) -> str:
        return month_at_offset(instant, self.utc_offset)


def policy_for(ledger_code: str) -> PeriodPolicy:
    book = ledger(ledger_code)
    if book.closes_on_local_time:
        return LedgerLocalMonth(book.utc_offset)
    return UtcMonth()


def period_of(ledger_code: str, instant: str) -> str:
    policy: PeriodPolicy = policy_for(ledger_code)
    return policy.month(instant)
