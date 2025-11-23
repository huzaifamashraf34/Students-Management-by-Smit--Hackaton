import json
from pathlib import Path
from typing import List, Dict, Any


class JSONStorage:
    def __init__(self, filepath: str = "data/students.json"):
        self.path = Path(filepath)
        # ensure parent exists
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> List[Dict[str, Any]]:
        if not self.path.exists():
            return []
        with self.path.open("r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                if isinstance(data, list):
                    return data
                return []
            except json.JSONDecodeError:
                return []

    def save(self, items: List[Dict[str, Any]]):
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(items, f, indent=2, ensure_ascii=False)
