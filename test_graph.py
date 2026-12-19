import json
from pathlib import Path
import unittest

from check_graph import unique_keys, validate


class GraphChecks(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).parent / "examples" / "graph.json"
        self.graph = json.loads(path.read_text(encoding="utf8"))

    def reject(self, group, key, value, reason):
        self.graph[group][0][key] = value
        with self.assertRaisesRegex(ValueError, reason):
            validate(self.graph)

    def test_bilingual(self):
        self.assertIn("קטלוג", self.graph["nodes"][0]["label"])
        self.assertEqual(validate(self.graph), "PASS 2 nodes, 1 sources, 1 edges")

    def test_bad_id(self):
        self.reject("nodes", "id", "../a", "invalid ID")

    def test_duplicate(self):
        self.reject("sources", "id", "cover", "duplicate ID")

    def test_dangling(self):
        self.reject("edges", "to", "other", "missing node")

    def test_missing_source(self):
        self.reject("edges", "source", "other", "missing source")

    def test_provenance(self):
        self.reject("sources", "locator", " ", "missing locator")

    def test_revision(self):
        self.reject("sources", "revision", "", "missing revision")

    def test_unapproved(self):
        self.reject("sources", "status", "draft", "unapproved evidence")

    def test_approval(self):
        self.reject("sources", "approval", "", "missing approval")

    def test_ambiguous_status(self):
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            json.loads('{"status":"draft","status":"approved"}', object_pairs_hook=unique_keys)


if __name__ == "__main__":
    unittest.main()
