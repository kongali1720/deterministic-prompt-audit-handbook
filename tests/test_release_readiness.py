import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check_release_readiness.py"

spec = importlib.util.spec_from_file_location(
    "release_readiness",
    SCRIPT,
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ReleaseReadinessTests(unittest.TestCase):

    def test_required_files_are_defined(self):
        self.assertIn("README.md", module.REQUIRED_FILES)
        self.assertIn("LICENSE", module.REQUIRED_FILES)
        self.assertIn(
            "docs/release/RELEASE-CHECKLIST.md",
            module.REQUIRED_FILES,
        )

    def test_repository_checks_return_list(self):
        result = module.check_repository()
        self.assertIsInstance(result, list)
        self.assertTrue(result)

    def test_each_check_has_name_and_boolean(self):
        for item in module.check_repository():
            self.assertIn("name", item)
            self.assertIsInstance(item["passed"], bool)

    def test_external_review_is_not_assumed(self):
        checks = module.check_repository()
        review = next(
            item for item in checks
            if item["name"] == "Independent review evidence record exists"
        )
        self.assertIsInstance(review["passed"], bool)


if __name__ == "__main__":
    unittest.main()
