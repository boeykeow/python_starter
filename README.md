# AIAP Python Starter Repo — WhatsApp Knowledge Organizer

This repo is a minimal, **production-flavoured** Python starter that demonstrates:
- **Functions** (small, testable utilities)
- **Classes** (dataclasses to model domain entities)
- **Modules & packages** (clean structure under `src/`)
- **Coding conventions** (PEP8, type hints, docstrings)
- **Tests** (pytest)
- **A small CLI demo** (`python -m wa_organizer`)

It loosely maps to the *WhatsApp Knowledge Organizer* concept used in your student project.

## Structure
```
aiap_python_starter_repo/
├─ src/
│  └─ wa_organizer/
│     ├─ __init__.py
│     ├─ models.py          # dataclasses for Message, FileRef, Tag
│     ├─ ingestion.py       # functions to load/export sample chat data
│     ├─ categorize.py      # simple classifiers (keyword/topic/sender/type)
│     ├─ storage.py         # in-memory "store" abstraction (+ stub for cloud)
│     └─ __main__.py        # CLI entry to run a demo pipeline
├─ tests/
│  └─ test_basic.py
├─ requirements.txt
└─ README.md
```

## Quickstart
```bash
# (optional) create a venv
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate

# install test dependencies
pip install -r requirements.txt

# run tests
pytest -q

# run demo
PYTHONPATH=src python -m wa_organizer
# (Windows PowerShell)
# $env:PYTHONPATH="src"; python -m wa_organizer
```

## What the demo does
1) Loads sample chat-like records (simulated)
2) Categorizes by content type, sender, and simple keywords
3) Creates "tags" and stores results in an in-memory store
4) Prints a tiny searchable index (simulating a dashboard export)

## Extend ideas
- Replace `ingestion.load_sample()` with a WhatsApp export parser (.txt)
- Add a `policies.py` with access control & retention rules
- Swap `InMemoryStore` for cloud storage (e.g., Google Drive API)
- Add an embedding model + RAG later for smarter retrieval
