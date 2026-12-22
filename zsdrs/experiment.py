"""Experiment spec, run manifest, paired model comparison and leaderboard."""
import hashlib
import html
import itertools
import json
import math
from pathlib import Path

from . import __version__
from .bench import extract
from .tasks import TASKS

DEFAULTS = {"models": [], "tasks": sorted(TASKS), "per_task": 25, "seed": 0, "workers": 4, "temperature": 0.0}


def load_spec(path=None, **overrides):
    spec = dict(DEFAULTS)
    if path:
        given = json.loads(Path(path).read_text(encoding="utf-8"))
        unknown = set(given) - set(DEFAULTS)
        if unknown:
            raise ValueError(f"unknown spec keys: {sorted(unknown)}")
        spec |= given
    spec |= {k: v for k, v in overrides.items() if v is not None}
    missing = set(spec["tasks"]) - set(TASKS)
    if missing or not spec["tasks"] or spec["per_task"] < 1 or spec["workers"] < 1:
        raise ValueError(f"invalid spec (unknown tasks: {sorted(missing)})")
    return spec


def check_manifest(out, spec, base_url):
    """Refuse to resume a log that was produced under different settings."""
    fixed = {k: spec[k] for k in ("tasks", "per_task", "seed", "temperature")} | {"base_url": base_url}
    digest = hashlib.sha256(json.dumps(fixed, sort_keys=True).encode()).hexdigest()[:16]
    path = Path(out).with_suffix(".manifest.json")
    if path.exists():
        if json.loads(path.read_text())["digest"] != digest:
            raise ValueError(f"{out} was produced with other settings; choose a new --out")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"digest": digest, "version": __version__, **fixed}, indent=2))
    return digest


def mcnemar(b, c):
    """Exact two-sided McNemar p-value from the two discordant counts."""
    n = b + c
    if not n:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(min(b, c) + 1)) / 2 ** n)


def compare(rows):
    """Paired comparison of every model pair, with Holm correction."""
    hits = {}
    for r in rows:
        hits.setdefault(r["model"], {})[(r["id"], r["lang"])] = extract(r["reply"]) == r["gold"]
    result = []
    for a, b in itertools.combinations(sorted(hits), 2):
        shared = hits[a].keys() & hits[b].keys()
        only_a = sum(hits[a][k] and not hits[b][k] for k in shared)
        only_b = sum(hits[b][k] and not hits[a][k] for k in shared)
        result.append({"a": a, "b": b, "shared": len(shared), "only_a": only_a, "only_b": only_b,
                       "p": mcnemar(only_a, only_b)})
    running = 0.0
    for rank, item in enumerate(sorted(result, key=lambda x: x["p"])):
        running = max(running, min(1.0, (len(result) - rank) * item["p"]))
        item["p_holm"] = running
    return result


def leaderboard(report, comparisons, out):
    e = html.escape
    acc = "".join(f"<tr><td>{e(k)}</td><td>{v[0]:.3f}</td><td>{v[1]:.3f}–{v[2]:.3f}</td></tr>"
                  for k, v in sorted(report["accuracy"].items(), key=lambda kv: -kv[1][0]))
    pairs = "".join(f"<tr><td>{e(c['a'])} / {e(c['b'])}</td><td>{c['only_a']} / {c['only_b']}</td>"
                    f"<td>{c['p_holm']:.4f}</td></tr>" for c in comparisons)
    signals = e(json.dumps({k: v for k, v in report.items() if k != "accuracy"}, indent=2, ensure_ascii=False))
    path = Path(out).with_suffix(".html")
    path.write_text(
        "<!doctype html><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
        "<title>ZSDRs leaderboard</title><style>:root{color-scheme:light dark}body{font:16px system-ui;padding:16px}"
        "table{border-collapse:collapse}td,th{border:1px solid #8886;padding:6px 10px}pre{overflow:auto}</style>"
        f"<h1>Accuracy</h1><table><tr><th>model / language</th><th>accuracy</th><th>95% CI</th></tr>{acc}</table>"
        f"<h2>Paired comparisons</h2><table><tr><th>pair</th><th>only first / only second right</th>"
        f"<th>p (Holm)</th></tr>{pairs}</table><h2>Signals</h2><pre>{signals}</pre>", encoding="utf-8")
    return path
