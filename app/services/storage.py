import json
import os

class Storage:
    def __init__(self, base_dir: str = "reports"):
        self.base_dir = base_dir
        os.makedirs(self.base_dir, exist_ok=True)

    def save_report(self, repo_name: str, data: dict):
        path = os.path.join(self.base_dir, f"{repo_name}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_report(self, repo_name: str) -> dict | None:
        path = os.path.join(self.base_dir, f"{repo_name}.json")
        if not os.path.exists(path):
            return None
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
