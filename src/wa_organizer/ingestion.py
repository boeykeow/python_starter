from __future__ import annotations
from typing import List
from datetime import datetime, timedelta
from .models import Message, FileRef

def load_sample() -> List[Message]:
    """Return a small set of chat-like records for demo/testing."""
    now = datetime.now()
    return [
        Message(id="m1", sender="Alice",
                text="Agenda for week 2 meeting",
                ts=now - timedelta(days=7),
                files=[FileRef(name="agenda_week2.pdf", mime="application/pdf")]),
        Message(id="m2", sender="Bob",
                text="Link: https://drive.google.com/some-deck",
                ts=now - timedelta(days=6)),
        Message(id="m3", sender="Alice",
                text="Reminder: submit timesheet by Friday",
                ts=now - timedelta(days=5)),
        Message(id="m4", sender="Cara",
                text="Project Phoenix updates attached",
                ts=now - timedelta(days=4),
                files=[FileRef(name="phoenix_update.png", mime="image/png")]),
        Message(id="m5", sender="Bob",
                text="FYI contact: rachel@example.com",
                ts=now - timedelta(days=3)),
    ]
