import tempfile
import unittest
from pathlib import Path

from zsdrs import experiment

ROOT = Path(__file__).resolve().parents[1]


class ExperimentTest(unittest.TestCase):
    def test_example_spec(self):
        spec = experiment.load_spec(ROOT / "experiments" / "spec.example.json", per_task=2)
        self.assertEqual((spec["per_task"], len(spec["tasks"])), (2, 8))
        with self.assertRaises(ValueError):
            experiment.load_spec(tasks=["nope"])

    def test_manifest_blocks_mixed_settings(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "r.jsonl"
            experiment.check_manifest(out, experiment.load_spec(seed=1), "u")
            experiment.check_manifest(out, experiment.load_spec(seed=1), "u")
            with self.assertRaises(ValueError):
                experiment.check_manifest(out, experiment.load_spec(seed=2), "u")

    def test_comparison_and_leaderboard(self):
        self.assertEqual(experiment.mcnemar(0, 0), 1.0)
        self.assertAlmostEqual(experiment.mcnemar(0, 10), 2 / 1024)
        rows = [{"model": m, "lang": "en", "id": str(i), "gold": "1", "reply": "1" if m == "a" else "0"}
                for m in "ab" for i in range(10)]
        pairs = experiment.compare(rows)
        self.assertEqual((pairs[0]["only_a"], pairs[0]["only_b"]), (10, 0))
        with tempfile.TemporaryDirectory() as tmp:
            page = experiment.leaderboard({"accuracy": {"<a>/en": [1, 0.7, 1]}}, pairs, Path(tmp) / "r.jsonl")
            self.assertIn("&lt;a&gt;", page.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
