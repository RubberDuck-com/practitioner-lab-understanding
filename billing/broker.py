from typing import Callable, Dict, List

Handler = Callable[[dict], None]


class ReplayBroker:
    """Replay delivered envelopes from a bounded capture of the billing topics, in order."""

    def __init__(self) -> None:
        self.subscribers: Dict[str, List[Handler]] = {}

    def subscribe(self, topic: str, handler: Handler) -> None:
        self.subscribers.setdefault(topic, []).append(handler)

    def replay(self, envelopes: List[dict]) -> None:
        for envelope in envelopes:
            for handler in self.subscribers.get(envelope["kind"], []):
                handler(envelope["body"])
