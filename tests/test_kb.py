"""Knowledge-base contract for the neighbor dog agent. Facts stay in the file."""
import json
import unittest
from pathlib import Path

KB = Path(__file__).resolve().parents[1] / "kb" / "knowledge.json"
REQUIRED = ("id", "title", "content", "neighbor_tip", "source")


class KnowledgeTests(unittest.TestCase):
    def test_entries_keep_the_neighbor_contract(self):
        data = json.loads(KB.read_text(encoding="utf8"))
        entries = data["entries"]
        self.assertGreaterEqual(len(entries), 1)
        ids = [entry["id"] for entry in entries]
        self.assertEqual(len(ids), len(set(ids)))
        for entry in entries:
            for key in REQUIRED:
                self.assertTrue(entry.get(key), entry.get("id"))
            self.assertTrue(entry["source"][0].get("name"))
            self.assertTrue(entry["source"][0].get("url"))


if __name__ == "__main__":
    unittest.main()
