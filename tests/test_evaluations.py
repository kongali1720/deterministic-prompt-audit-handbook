import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE_DIR = ROOT / "evaluations" / "fixtures"


class EvaluationFixtureTests(unittest.TestCase):

    def test_exactly_25_fixture_files_exist(self):
        self.assertEqual(len(list(FIXTURE_DIR.glob("*.json"))), 25)

    def test_all_fixtures_are_valid_json_objects(self):
        for path in FIXTURE_DIR.glob("*.json"):
            with self.subTest(fixture=path.name):
                data = json.loads(path.read_text(encoding="utf-8"))
                self.assertIsInstance(data, dict)

    def test_fixture_ids_are_unique(self):
        ids = [
            json.loads(p.read_text(encoding="utf-8"))["fixture_id"]
            for p in FIXTURE_DIR.glob("*.json")
        ]
        self.assertEqual(len(ids), len(set(ids)))

    def test_prompt_ids_are_unique(self):
        ids = [
            json.loads(p.read_text(encoding="utf-8"))["prompt_id"]
            for p in FIXTURE_DIR.glob("*.json")
        ]
        self.assertEqual(len(ids), len(set(ids)))

    def test_evaluation_validator_passes(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/validate_evaluations.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
