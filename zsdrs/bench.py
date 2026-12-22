"""Resumable benchmark: every raw reply is appended to runs/*.jsonl, then scored."""
import json
import math
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from .providers import ProviderError, chat
from .tasks import generate
from .text import normalize

PROMPTS = {"en": "{}\nReply with the answer only.", "ar": "{}\nأجب بالناتج فقط."}


def extract(reply):
    """Last token of the last non-empty line, without formatting."""
    lines = [x for x in reply.strip().splitlines() if x.strip()]
    if not lines:
        return ""
    last = re.sub(r"(?<=\d)[,\u066c ](?=\d{3}\b)", "", normalize(lines[-1]))
    words = re.findall(r"[a-z0-9]+", last)
    return words[-1] if words else ""


def wilson(k, n, z=1.96):
    if not n:
        return None
    p, d = k / n, 1 + z * z / n
    mid = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(p, 3), round(max(0, mid - half), 3), round(min(1, mid + half), 3)]


def run(config, out, per_task=25, seed=0, ask=chat, workers=4, names=None):
    """Query each model in each language; skip what `out` already holds."""
    path = Path(out)
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()] if path.exists() else []
    done = {(r["model"], r["lang"], r["id"]) for r in rows}
    jobs = [(m, item, lang) for m in config.models for item in generate(per_task, seed, names)
            for lang in PROMPTS if (m, lang, item["id"]) not in done]
    with path.open("a", encoding="utf-8") as log, ThreadPoolExecutor(workers) as pool:
        futures = {pool.submit(ask, config, m, PROMPTS[lang].format(item[lang])): (m, item, lang)
                   for m, item, lang in jobs}
        for future in as_completed(futures):  # only this thread writes the log
            model, item, lang = futures[future]
            try:
                reply = future.result()
            except ProviderError as exc:
                print(f"{model} {item['id']} {lang}: {exc}")
                continue  # not logged, so a rerun retries it
            row = {"model": model, "lang": lang, "id": item["id"], "task": item["task"],
                   "gold": item["gold"], "reply": reply, "temperature": config.temperature}
            rows.append(row)
            log.write(json.dumps(row, ensure_ascii=False) + "\n")
            log.flush()
    return rows


def _signal(groups):
    """Each group: (answers, is_wrong). Disagreement inside a group raises a flag."""
    pairs = [(len(set(a)) > 1, w) for a, w in groups]
    errors = sum(w for _, w in pairs)
    flagged = sum(f for f, _ in pairs)
    caught = sum(f and w for f, w in pairs)
    return {"questions": len(pairs), "with_error": errors, "recall": wilson(caught, errors),
            "precision": wilson(caught, flagged), "silent_errors": errors - caught}


def score(rows):
    """Values are [estimate, low, high] (Wilson 95%)."""
    table = {}
    for r in rows:
        table.setdefault(r["id"], {})[(r["model"], r["lang"])] = (extract(r["reply"]), r["gold"])
    models = sorted({r["model"] for r in rows})
    accuracy = {}
    for key, hits in Counter((r["model"], r["lang"]) for r in rows).items():
        right = sum(extract(r["reply"]) == r["gold"] for r in rows if (r["model"], r["lang"]) == key)
        accuracy["/".join(key)] = wilson(right, hits)

    def groups(keys):
        for cell in table.values():
            if all(k in cell for k in keys):
                answers = [cell[k][0] for k in keys]
                yield answers, any(cell[k][0] != cell[k][1] for k in keys)

    report = {"accuracy": accuracy,
              "self_consistency": {m: _signal(groups([(m, "en"), (m, "ar")])) for m in models}}
    if len(models) > 1:
        report["consensus"] = _signal(groups([(m, lang) for m in models for lang in PROMPTS]))
    return report
