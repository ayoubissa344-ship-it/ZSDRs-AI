"""Use disagreement between models as an error signal, graded against known answers."""
from collections import Counter


def evaluate(data):
    gold, models = data["gold"], data["answers"]
    if any(len(a) != len(gold) for a in models.values()):
        raise ValueError("every model needs one answer per question")
    columns = list(zip(*models.values()))
    flags = [len(set(c)) > 1 for c in columns]
    wrong = [any(x != g for x in c) for c, g in zip(columns, gold)]
    majority = [Counter(c).most_common(1)[0] for c in columns]
    return {
        "questions": len(gold),
        "correct_per_model": {m: sum(x == g for x, g in zip(a, gold)) for m, a in models.items()},
        "majority_correct": sum(v == g and n > len(models) / 2 for (v, n), g in zip(majority, gold)),
        "flagged": sum(flags),
        "errors_flagged": sum(f and w for f, w in zip(flags, wrong)),
        "errors_missed": sum(w and not f for f, w in zip(flags, wrong)),
    }
