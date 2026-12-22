"""JSON and self-contained HTML reports."""
import html
import json
from datetime import datetime, timezone
from pathlib import Path

from . import __version__

CSS = """body{font:16px system-ui,sans-serif;background:#0f141d;color:#e8edf5;max-width:900px;margin:auto;padding:24px}
section{background:#19212e;border:1px solid #2e3a4d;border-radius:14px;padding:14px;margin:12px 0}
pre{white-space:pre-wrap;overflow-wrap:anywhere}bdi{display:block}
.bar{background:#2e3a4d;border-radius:8px;height:10px}.bar i{display:block;height:10px;border-radius:8px;background:#5eead4}"""


def _bar(name, ci):
    if not ci:
        return f"<p>{name}: n/a</p>"
    return (f"<p>{name}: {ci['mean']:.2f} (95% CI {ci['low']:.2f}–{ci['high']:.2f}, n={ci['n']})</p>"
            f"<div class='bar'><i style='width:{ci['mean'] * 100:.1f}%'></i></div>")


def render_html(data):
    e = html.escape
    blocks = []
    for run in data["runs"]:
        m = run["metrics"]
        bars = [_bar("Lexical stability", m["lexical_stability"]),
                _bar("Committee agreement", m["committee_agreement"]),
                _bar("Cross-language numeric consistency", m["cross_language_numeric_consistency"])]
        bars += [_bar(t.title(), ci) for t, ci in m["signals"].items()]
        answers = "".join(
            f"<details><summary>{e(r['variant'])} [{e(r.get('lang', ''))}] {e(r['status'])}</summary>"
            f"<pre><bdi dir='auto'>{e(r.get('answer') or r.get('error', ''))}</bdi></pre></details>"
            for r in run["responses"])
        blocks.append(f"<section><h2>{e(run['model'])}</h2>{''.join(bars)}"
                      f"<p>Contradiction flags: {len(m['contradiction_flags'])}</p>{answers}</section>")
    notes = "".join(f"<li>{e(x)}</li>" for x in data["runs"][0]["metrics"]["limitations"])
    return (f"<!doctype html><html lang='en'><meta charset='utf-8'>"
            f"<meta name='viewport' content='width=device-width,initial-scale=1'><title>ZSDRs report</title>"
            f"<style>{CSS}</style><h1>ZSDRs report</h1><p><bdi dir='auto'>{e(data['question'])}</bdi></p>"
            f"{''.join(blocks)}<ul>{notes}</ul></html>")


def write_report(question, runs, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc)
    data = {"project": "ZSDRs", "version": __version__, "created_utc": now.isoformat(),
            "question": question, "runs": runs}
    stem = out / f"zsdrs-{now:%Y%m%dT%H%M%S%fZ}"
    paths = stem.with_suffix(".json"), stem.with_suffix(".html")
    paths[0].write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    paths[1].write_text(render_html(data), encoding="utf-8")
    return paths
