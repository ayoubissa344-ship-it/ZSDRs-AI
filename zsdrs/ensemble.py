"""Pure-Python inference for the committee of small models (no dependencies)."""
import json
import math
from functools import lru_cache
from pathlib import Path

from .text import features, pair_features

MODEL_FILE = Path(__file__).parent / "models" / "committee.json"
TEXT_TASKS = ("hedging", "evidence", "refusal", "overclaim")
PAIR_TASKS = ("contradiction", "agreement")


def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-max(-35.0, min(35.0, z))))


@lru_cache(maxsize=1)
def load():
    return json.loads(MODEL_FILE.read_text(encoding="utf-8"))


def predict_one(model, x):
    """Probability from one member. `x` maps feature index to value."""
    kind = model["kind"]
    if kind == "linear":
        z = model["b"] + sum(model["w"][i] * v for i, v in x.items())
        return sigmoid(model["a"] * z + model["c"])
    if kind == "mlp":
        out = model["b2"]
        for weights, bias, w2 in zip(model["w1"], model["b1"], model["w2"]):
            out += max(0.0, bias + sum(weights[i] * v for i, v in x.items())) * w2
        return sigmoid(out)
    total = 0.0
    for tree in model["trees"]:
        node = tree
        while isinstance(node, list):  # [feature, threshold, left, right]
            node = node[2] if x[node[0]] <= node[1] else node[3]
        total += node
    return total / len(model["trees"])


def vote(task, x, binary_x=None):
    members = load()["tasks"][task]
    probs = {m["name"]: predict_one(m, binary_x if m.get("binary") else x) for m in members}
    values = list(probs.values())
    mean = sum(values) / len(values)
    spread = math.sqrt(sum((p - mean) ** 2 for p in values) / len(values))
    return {
        "probability": round(mean, 4),
        "disagreement": round(spread, 4),
        "agreeing_members": round(sum((p >= 0.5) == (mean >= 0.5) for p in values) / len(values), 3),
        "members": {k: round(v, 4) for k, v in probs.items()},
    }


def score_text(text):
    idx = features(text)
    norm = 1.0 / math.sqrt(len(idx)) if idx else 0.0
    x = {i: norm for i in idx}
    binary = {i: 1.0 for i in idx}
    return {task: vote(task, x, binary) for task in TEXT_TASKS}


def score_pair(a, b):
    x = dict(enumerate(pair_features(a, b)))
    return {task: vote(task, x) for task in PAIR_TASKS}
