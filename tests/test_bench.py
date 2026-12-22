import tempfile
import unittest
from pathlib import Path

from zsdrs import bench
from zsdrs.config import Config
from zsdrs.tasks import generate


class BenchTest(unittest.TestCase):
    def test_extract(self):
        self.assertEqual(bench.extract("Result:\n**1,234,567**"), "1234567")
        self.assertEqual(bench.extract("الناتج: ١٢٣"), "123")

    def test_run_resume_and_score(self):
        items = generate(3)
        gold = {bench.PROMPTS[lang].format(i[lang]): i["gold"] for i in items for lang in bench.PROMPTS}
        first = items[0]
        calls = []

        def fake(config, model, prompt):
            calls.append(prompt)
            wrong = model == "b" and prompt.startswith(first["en"])
            return "0" if wrong else gold[prompt]

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "r.jsonl"
            rows = bench.run(Config(models=("a", "b")), out, 3, ask=fake)
            bench.run(Config(models=("a", "b")), out, 3, ask=fake)
        self.assertEqual(len(calls), len(items) * 4)
        result = bench.score(rows)
        self.assertEqual((result["consensus"]["with_error"], result["consensus"]["silent_errors"]), (1, 0))
        self.assertEqual(result["accuracy"]["a/en"][0], 1.0)


if __name__ == "__main__":
    unittest.main()
