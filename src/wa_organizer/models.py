from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class FileRef:
    name: str
    url: Optional[str] = None
    mime: Optional[str] = None

@dataclass
class Tag:
    key: str
    value: str

@dataclass
class Message:
    id: str
    sender: str
    text: str
    ts: datetime
    files: List[FileRef] = field(default_factory=list)
    tags: List[Tag] = field(default_factory=list)

    def add_tag(self, key: str, value: str) -> None:
        self.tags.append(Tag(key=key, value=value))

    @property
    def is_file_drop(self) -> bool:
        return len(self.files) > 0
