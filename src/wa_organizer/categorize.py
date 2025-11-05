from __future__ import annotations
from typing import Iterable
from .models import Message

KEYWORDS = {
    "admin": ["agenda", "timesheet", "deadline", "schedule", "timetable"],
    "project": ["project", "update", "phoenix", "milestone"],
    "reference": ["link:", "http", "https", "drive.google.com"]
}

def by_type(msg: Message) -> str:
    if msg.is_file_drop:
        return "file"
    if "http" in msg.text.lower() or "link:" in msg.text.lower():
        return "link"
    return "text"

def by_topic(msg: Message) -> str:
    text = msg.text.lower()
    for topic, kws in KEYWORDS.items():
        if any(kw in text for kw in kws):
            return topic
    return "other"

def tag_message(msg: Message) -> Message:
    msg.add_tag("type", by_type(msg))
    msg.add_tag("topic", by_topic(msg))
    msg.add_tag("sender", msg.sender.lower())
    return msg

def tag_all(messages):
    return [tag_message(m) for m in messages]
