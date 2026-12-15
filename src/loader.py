import json
from typing import Iterator

def load_documents(filepath: str) -> Iterator[tuple[int, str, str]]:
    with open(filepath, "r", encoding="utf-8") as f:
        for doc_id, line in enumerate(f):
            record = json.loads(line)
            title = record.get("title", "")
            text = record.get("text", "")
            yield doc_id, title, f"{title} {text}"