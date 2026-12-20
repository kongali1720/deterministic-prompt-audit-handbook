import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]

class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(
            (ROOT / "schemas/prompt.schema.json").read_text()
        )
        cls.validator = Draft202012Validator(cls.schema)
        cls.files = sorted((ROOT / "prompts").glob("*.json"))

    def test_three_catalogs_exist(self):
        self.assertEqual(len(self.files), 3)

    def test_total_prompt_count(self):
        total = sum(
            len(json.loads(path.read_text()))
            for path in self.files
        )
        self.assertEqual(total, 25)

    def test_all_catalogs_match_schema(self):
        for path in self.files:
            with self.subTest(path=path.name):
                data = json.loads(path.read_text())
                self.validator.validate(data)

    def test_identifiers_are_unique(self):
        identifiers = []
        for path in self.files:
            for item in json.loads(path.read_text()):
                identifiers.append(item["id"])
        self.assertEqual(len(identifiers), len(set(identifiers)))

    def test_examples_are_clean(self):
        sample = ROOT / "examples/ledger-reconciliation/sample-output.md"
        workpaper = ROOT / "examples/intercompany-elim/workpaper.md"
        self.assertTrue(sample.is_file())
        self.assertTrue(workpaper.is_file())
        self.assertNotIn("cat <<'EOF'", sample.read_text())

if __name__ == "__main__":
    unittest.main()
