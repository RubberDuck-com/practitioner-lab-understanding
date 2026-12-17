"""Connects the consumers to the bus. Called once per process by the bootstrap."""
from . import topics
from .audit import AuditTrail
from .broker import ReplayBroker
from .ledger.adjustments import Adjustments
from .ledger.corrections import CorrectionHandler
from .ledger.journal import Journal


def connect(broker: ReplayBroker, journal: Journal, corrections: CorrectionHandler,
            adjustments: Adjustments, audit: AuditTrail) -> None:
    broker.subscribe(topics.POSTED, journal.record)
    broker.subscribe(topics.ADJUSTED, adjustments.apply)
    broker.subscribe(topics.LEDGER_CORRECTION, corrections.apply)
    broker.subscribe(topics.MAIL_SENT, audit.record)
