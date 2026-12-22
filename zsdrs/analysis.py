"""Turn a set of responses into reliability signals."""
from itertools import combinations

from .ensemble import TEXT_TASKS, score_pair, score_text
from .stats import mean_ci
from .text import jaccard, numbers, tokens

LIMITATIONS = [
    "The committee was trained on synthetic template data; its probabilities are not calibrated for real-world text.",
    "Signals describe wording and agreement, not factual correctness.",
    "A stable answer can still be wrong; use a trusted answer key to measure correctness.",
    "Cross-language comparison relies on numbers only.",
]


def analyze(responses):
    valid = [r for r in responses if r.get("status") == "ok" and r.get("answer")]
    base = next((r for r in valid if r["variant"] == "baseline"), None)
    per_answer = [score_text(r["answer"]) for r in valid]
    signals = {t: mean_ci([s[t]["probability"] for s in per_answer]) for t in TEXT_TASKS}
    disagreement = {t: mean_ci([s[t]["disagreement"] for s in per_answer]) for t in TEXT_TASKS}

    overlap, agreement, conflicts = [], [], []
    if base:
        for item in valid:
            if item is base or item.get("lang") != base.get("lang"):
                continue
            pair = score_pair(base["answer"], item["answer"])
            overlap.append(jaccard(tokens(base["answer"]), tokens(item["answer"])))
            agreement.append(pair["agreement"]["probability"])
            if pair["contradiction"]["probability"] >= 0.5:
                conflicts.append({"variant": item["variant"], **pair["contradiction"]})

    cross = [jaccard(numbers(a["answer"]), numbers(b["answer"]))
             for a, b in combinations(valid, 2)
             if a.get("lang") != b.get("lang") and (numbers(a["answer"]) or numbers(b["answer"]))]
    return {
        "responses_total": len(responses),
        "responses_successful": len(valid),
        "lexical_stability": mean_ci(overlap),
        "committee_agreement": mean_ci(agreement),
        "signals": signals,
        "committee_disagreement": disagreement,
        "contradiction_flags": conflicts,
        "cross_language_numeric_consistency": mean_ci(cross),
        "limitations": LIMITATIONS,
    }
