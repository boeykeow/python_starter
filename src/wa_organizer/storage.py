from __future__ import annotations
from typing import Dict, List
from .models import Message

class InMemoryStore:
    def __init__(self) -> None:
        self.index: Dict[str, List[Message]] = {}

    def add(self, msg: Message) -> None:
        for tag in msg.tags:
            key = f"{tag.key}:{tag.value}"
            self.index.setdefault(key, []).append(msg)

    def bulk_add(self, messages):
        for m in messages:
            self.add(m)

    def search(self, key: str, value: str) -> List[Message]:
        return self.index.get(f"{key}:{value}", [])

    def export_summary(self) -> Dict[str, int]:
        return {k: len(v) for k, v in self.index.items()}
