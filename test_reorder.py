import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class ReorderTests(unittest.TestCase):
    def run_cli(self, path):
        return subprocess.run(
            [sys.executable, str(ROOT / "reorder.py"), str(path)],
            capture_output=True,
            text=True,
        )

    def test_demo_and_exact_coverage(self):
        result = self.run_cli(ROOT / "demo.csv")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout,
            "sku,target_stock,order_units\nTEA-01,28,11\nMUG-02,20,0\n",
        )

    def test_duplicate_leaves_output_empty(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate.csv"
            lines = (ROOT / "demo.csv").read_text().splitlines()
            path.write_text("\n".join([*lines, lines[1]]) + "\n")
            result = self.run_cli(path)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("duplicate SKU", result.stderr)
