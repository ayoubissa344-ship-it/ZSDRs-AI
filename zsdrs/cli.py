"""Command line interface."""
import argparse
import json
import sys
from pathlib import Path

from . import __version__
from . import bench, experiment
from .analysis import analyze
from .config import Config
from .consensus import evaluate
from .ensemble import load, score_pair, score_text
from .providers import ProviderError, chat
from .report import write_report
from .stress import DEPTHS, LANGUAGES, build_prompts


def make_parser():
    parser = argparse.ArgumentParser(prog="zsdrs", description="Measure the reliability of AI answers.")
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="perturb a question and test one or more models")
    source = run.add_mutually_exclusive_group(required=True)
    source.add_argument("-q", "--question")
    source.add_argument("--question-file", help='JSON such as {"en": "...", "ar": "..."}')
    run.add_argument("--lang", choices=LANGUAGES, default="en")
    run.add_argument("--depth", type=int, choices=DEPTHS, default=5)
    run.add_argument("--out", default="zsdrs_reports")
    off = sub.add_parser("analyze", help="analyse saved answers offline")
    off.add_argument("file")
    off.add_argument("--out", default="zsdrs_reports")
    check = sub.add_parser("check", help="score one answer, or compare two, offline")
    check.add_argument("text")
    check.add_argument("other", nargs="?")
    cons = sub.add_parser("consensus", help="grade model disagreement against known answers")
    cons.add_argument("file")
    b = sub.add_parser("bench", help="bilingual benchmark over ZSDRS_MODELS")
    b.add_argument("--out", default="runs/bench.jsonl")
    b.add_argument("--per-task", type=int, default=None)
    b.add_argument("--seed", type=int, default=None)
    b.add_argument("--spec", help="JSON experiment file")
    b.add_argument("--workers", type=int, default=None)
    sub.add_parser("models", help="list committee members")
    return parser


def collect(config, model, questions, depth):
    responses = []
    for lang, question in questions.items():
        for item in build_prompts(question, depth, lang):
            record = {"variant": item["variant"], "lang": lang}
            try:
                record |= {"status": "ok", "answer": chat(config, model, item["prompt"])}
            except ProviderError as exc:
                record |= {"status": "error", "error": str(exc)}
            print(f"  {model} [{lang}] {item['variant']}: {record['status']}", file=sys.stderr)
            responses.append(record)
    return responses


def finish(question, runs, out):
    json_path, html_path = write_report(question, runs, out)
    for run in runs:
        m = run["metrics"]
        print(f"{run['model']}: {m['responses_successful']}/{m['responses_total']} answers, "
              f"{len(m['contradiction_flags'])} contradiction flags")
    print(f"Reports: {json_path}  {html_path}")
    return 0 if any(r["metrics"]["responses_successful"] for r in runs) else 1


def main(argv=None):
    args = make_parser().parse_args(argv)
    if args.command == "models":
        for task, members in load()["tasks"].items():
            print(f"{task}: {', '.join(m['name'] for m in members)}")
        return 0
    if args.command == "consensus":
        print(json.dumps(evaluate(json.loads(Path(args.file).read_text(encoding="utf-8"))), indent=2))
        return 0
    if args.command == "check":
        result = score_pair(args.text, args.other) if args.other else score_text(args.text)
        print(json.dumps(result, indent=2))
        return 0
    if args.command == "analyze":
        data = json.loads(Path(args.file).read_text(encoding="utf-8"))
        runs = [{"model": run["model"], "responses": run["responses"], "metrics": analyze(run["responses"])}
                for run in data["runs"]]
        return finish(data["question"], runs, args.out)

    config = Config.from_env()
    if args.command == "bench":
        spec = experiment.load_spec(args.spec, per_task=args.per_task, seed=args.seed, workers=args.workers)
        config.models = tuple(spec["models"]) or config.models
        config.temperature = spec["temperature"]
        if not config.models:
            print("Name models in the spec or in ZSDRS_MODELS", file=sys.stderr)
            return 2
        experiment.check_manifest(args.out, spec, config.base_url)
        rows = bench.run(config, args.out, spec["per_task"], spec["seed"], workers=spec["workers"], names=spec["tasks"])
        rows = [r for r in rows if r["model"] in config.models]
        if not rows:
            return 1
        report = bench.score(rows)
        pairs = experiment.compare(rows)
        print(json.dumps(report | {"comparisons": pairs}, indent=2))
        print(f"Leaderboard: {experiment.leaderboard(report, pairs, args.out)}", file=sys.stderr)
        return 0
    if not config.models:
        print("Set ZSDRS_MODELS, e.g. ZSDRS_MODELS=qwen2.5:0.5b,llama3.2:1b", file=sys.stderr)
        return 2
    questions = (json.loads(Path(args.question_file).read_text(encoding="utf-8"))
                 if args.question_file else {args.lang: args.question})
    calls = len(config.models) * len(questions) * (args.depth + 1)
    print(f"{calls} model calls to {config.base_url}", file=sys.stderr)
    runs = []
    for model in config.models:
        responses = collect(config, model, questions, args.depth)
        runs.append({"model": model, "responses": responses, "metrics": analyze(responses)})
    return finish(" | ".join(questions.values()), runs, args.out)
