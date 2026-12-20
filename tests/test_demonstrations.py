import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class DemonstrationTests(unittest.TestCase):
    def test_demonstration_validator(self):
        result = subprocess.run(
            [sys.executable, "scripts/validate_demonstrations.py"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(
            result.returncode,
            0,
            result.stdout + result.stderr,
        )
        self.assertIn("PASSED", result.stdout)


if __name__ == "__main__":
    unittest.main()
