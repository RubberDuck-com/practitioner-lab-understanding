from dataclasses import dataclass

from .audit import AuditTrail
from .broker import ReplayBroker
from .documents import DocumentStore
from .ledger.adjustments import Adjustments
from .ledger.corrections import CorrectionHandler
from .ledger.journal import Journal
from .wiring import connect


@dataclass
class Workbench:
    store: DocumentStore
    journal: Journal
    audit: AuditTrail


def build_workbench(capture: dict) -> Workbench:
    store = DocumentStore.from_rows(capture["documents"])
    journal = Journal(store)
    audit = AuditTrail(store)
    broker = ReplayBroker()
    connect(broker, journal, CorrectionHandler(journal), Adjustments(journal), audit)
    broker.replay(capture["envelopes"])
    return Workbench(store, journal, audit)
