from collections.abc import Callable


class ReplayBroker:
    """Replay delivered records from a bounded capture of the billing topic."""

    def __init__(self) -> None:
        self.subscribers: dict[str, list[Callable[[dict], None]]] = {}

    def subscribe(self, kind: str, callback: Callable[[dict], None]) -> None:
        self.subscribers.setdefault(kind, []).append(callback)

    def replay(self, envelopes: list[dict]) -> None:
        for envelope in envelopes:
            for handler in self.subscribers.get(envelope["kind"], []):
                handler(envelope["body"])
