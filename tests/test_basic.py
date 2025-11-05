from wa_organizer.ingestion import load_sample
from wa_organizer.categorize import tag_all
from wa_organizer.storage import InMemoryStore

def test_pipeline_runs():
    data = load_sample()
    tagged = tag_all(data)
    store = InMemoryStore()
    store.bulk_add(tagged)
    summary = store.export_summary()
    assert "type:file" in summary
    assert any(k.startswith("topic:") for k in summary.keys())
