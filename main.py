"""
trend-tracker - Track trending topics across platforms
"""
import json
import csv
from collections import Counter, defaultdict
from typing import List, Dict, Any

class TrendTracker:
    def __init__(self):
        self.data: List[Dict] = []
        self.summary: Dict[str, Any] = {}

    def load_json(self, filepath: str):
        with open(filepath) as f:
            self.data = json.load(f)
        print(f"Loaded {len(self.data)} records")

    def load_csv(self, filepath: str):
        with open(filepath, newline="") as f:
            reader = csv.DictReader(f)
            self.data = list(reader)
        print(f"Loaded {len(self.data)} records")

    def analyze(self):
        if not self.data:
            print("No data loaded")
            return
        keys = list(self.data[0].keys()) if self.data else []
        self.summary["fields"] = keys
        self.summary["count"] = len(self.data)
        if "price" in keys:
            prices = [float(r["price"]) for r in self.data if r.get("price")]
            self.summary["avg_price"] = sum(prices) / len(prices) if prices else 0
            self.summary["max_price"] = max(prices) if prices else 0
            self.summary["min_price"] = min(prices) if prices else 0
        if "category" in keys:
            cats = Counter(r.get("category", "") for r in self.data)
            self.summary["by_category"] = dict(cats.most_common(10))
        if "volume" in keys:
            vols = [int(r["volume"]) for r in self.data if r.get("volume")]
            self.summary["total_volume"] = sum(vols) if vols else 0
        if "score" in keys:
            scores = [int(r["score"]) for r in self.data if r.get("score")]
            self.summary["avg_score"] = sum(scores) / len(scores) if scores else 0
        return self.summary

    def report(self, output: str = "report.json"):
        with open(output, "w") as f:
            json.dump(self.summary, f, indent=2)
        print(f"Report saved to {output}")

if __name__ == "__main__":
    analyzer = TrendTracker()
    print(f"{name} ready. Use load_json() or load_csv() to import data.")
