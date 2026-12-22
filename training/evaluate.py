"""Score the committee on the fixed benchmark. Usage: python -m training.evaluate"""
import json

from zsdrs.ensemble import PAIR_TASKS, TEXT_TASKS, score_pair, score_text
from training import benchmark, blind


def run(data):
    out = {}
    for task in TEXT_TASKS:
        cases = [(y, score_text(s)[task]["probability"]) for t, y, s in data.TEXT if t == task]
        out[task] = {"n": len(cases), "accuracy": round(sum((p >= 0.5) == y for y, p in cases) / len(cases), 3)}
    for i, task in enumerate(PAIR_TASKS):
        hits = [(score_pair(a, b)[task]["probability"] >= 0.5) == (c, g)[i] for a, b, c, g in data.PAIRS]
        out[task] = {"n": len(hits), "accuracy": round(sum(hits) / len(hits), 3)}
    return out


if __name__ == "__main__":
    print(json.dumps({"development": run(benchmark), "blind": run(blind)}, indent=1))
