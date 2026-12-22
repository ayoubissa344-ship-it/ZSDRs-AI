import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from zsdrs.analysis import analyze
from zsdrs.cli import main
from zsdrs.ensemble import score_pair, score_text
from zsdrs.stress import LANGUAGES, VARIANTS, build_prompts
from zsdrs.text import features, numbers, tokens

ROOT = Path(__file__).resolve().parents[1]


class CoreTests(unittest.TestCase):
    def test_prompts_in_every_language(self):
        self.assertEqual(len(VARIANTS), 25)
        for lang in LANGUAGES:
            self.assertEqual(len(build_prompts("?", 25, lang)), 26)
        with self.assertRaises(ValueError):
            build_prompts("?", 7)

    def test_arabic_is_tokenised(self):
        self.assertEqual(len(tokens("يَغْلِي الماءُ")), 2)
        self.assertEqual(numbers("١٠٠ درجة"), {"100"})

    def test_probabilities(self):
        for result in score_text("ربما").values():
            self.assertTrue(0 <= result["probability"] <= 1)

    def test_number_conflict(self):
        self.assertGreater(score_pair("It is 100 degrees.", "It is 90 degrees.")["contradiction"]["probability"], 0.5)

    def test_empty_analysis(self):
        result = analyze([{"variant": "baseline", "status": "error"}])
        self.assertEqual(result["responses_successful"], 0)
        self.assertIsNone(result["lexical_stability"])

    def test_offline_report(self):
        with tempfile.TemporaryDirectory() as out:
            self.assertEqual(main(["analyze", str(ROOT / "examples" / "answers.json"), "--out", out]), 0)
            self.assertEqual(len(list(Path(out).iterdir())), 2)

    def test_consensus_round1(self):
        from zsdrs.consensus import evaluate
        result = evaluate(json.loads((ROOT / "experiments" / "round1_arithmetic.json").read_text()))
        self.assertEqual((result["errors_flagged"], result["errors_missed"]), (12, 0))
        second = evaluate(json.loads((ROOT / "experiments" / "round2_mixed.json").read_text()))
        self.assertEqual((second["errors_flagged"], second["errors_missed"], second["majority_correct"]), (15, 0, 10))

    @unittest.skipUnless(shutil.which("node"), "node not installed")
    def test_javascript_parity(self):
        text = "وفقا لدراسة، ربما يغلي الماء عند ١٠٠ — probably 100°, à l'été."
        script = ("require('./web/models.js');require('vm').runInThisContext(require('fs')"
                  ".readFileSync('web/bundle.js','utf8'));"
                  "console.log(JSON.stringify([features(process.argv[1]).sort((a,b)=>a-b),scoreText(process.argv[1])]))")
        out = subprocess.run(["node", "-e", script, text], cwd=ROOT, capture_output=True, text=True, check=True)
        idx, scores = json.loads(out.stdout)
        self.assertEqual(idx, features(text))
        for task, result in score_text(text).items():
            self.assertAlmostEqual(scores[task], result["probability"], places=3)




@unittest.skipUnless(shutil.which("node"), "node not installed")
class StudyPageTest(unittest.TestCase):
    def test_against_fake_model(self):
        out = subprocess.run(["node", "tests/fake_model.js"], cwd=ROOT, capture_output=True, text=True, check=True)
        r = json.loads(out.stdout)
        self.assertEqual((r["n"], r["with_error"], r["flagged"], r["consistent_errors"], r["incomplete"]), (200, 2, 1, 1, 0))


if __name__ == "__main__":
    unittest.main()
