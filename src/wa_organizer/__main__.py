from __future__ import annotations
from pprint import pprint
from .ingestion import load_sample
from .categorize import tag_all
from .storage import InMemoryStore

def main() -> None:
    messages = load_sample()
    tagged = tag_all(messages)

    store = InMemoryStore()
    store.bulk_add(tagged)

    print("=== Index summary ===")
    pprint(store.export_summary())

    print("\n=== Sample query: topic=project ===")
    for m in store.search("topic", "project"):
        print(f"- {m.id} | {m.sender}: {m.text}")

if __name__ == "__main__":
    main()
