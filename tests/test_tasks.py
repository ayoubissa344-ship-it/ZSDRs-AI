import re
import unittest

from zsdrs.bench import extract
from zsdrs.tasks import TASKS, generate


class TaskTest(unittest.TestCase):
    def test_deterministic_and_extractable(self):
        items = generate(50, seed=3)
        self.assertEqual(items, generate(50, seed=3))
        self.assertEqual(len(items), 50 * len(TASKS))
        for item in items:
            self.assertEqual(extract(f"Answer: {item['gold']}"), item["gold"])

    def test_ordering_gold_by_independent_solver(self):
        for item in generate(50, names=["ordering"]):
            facts = dict(re.findall(r"(\w) is taller than (\w)", item["en"]))
            chain = [next(x for x in facts if x not in facts.values())]
            while chain[-1] in facts:
                chain.append(facts[chain[-1]])
            rank = int(re.search(r"number (\d)", item["en"]).group(1))
            self.assertEqual(chain[rank - 1].lower(), item["gold"])

    def test_tracking_gold_by_replay(self):
        for item in generate(50, names=["tracking"]):
            box = {k: int(v) for k, v in re.findall(r"Box (\w) has (\d+)", item["en"])}
            for n, src, dst in re.findall(r"Move (\d+) from (\w) to (\w)", item["en"]):
                box[src] -= int(n)
                box[dst] += int(n)
            self.assertEqual(str(box[re.search(r"are in (\w)", item["en"]).group(1)]), item["gold"])


if __name__ == "__main__":
    unittest.main()
