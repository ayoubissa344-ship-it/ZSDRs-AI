"""Does the committee beat its own members? Usage: python -m training.experiment"""
import subprocess
from pathlib import Path

from training import benchmark, blind
from zsdrs.ensemble import score_text

ROOT = Path(__file__).resolve().parents[1]


def main():
    exe = ROOT / "cpp" / "paired"
    subprocess.run(["g++", "-std=c++17", "-O2", str(ROOT / "cpp" / "paired.cpp"), "-o", str(exe)], check=True)
    report = ["# Committee vs. single members",
              ("Text tasks pooled. `dev` informed model changes; `blind` did not. Both were written by the "
              "project author and are small. p-values are not corrected for multiple comparisons.")]
    for label, data in (("blind", blind), ("dev", benchmark)):
        rows = []
        for task, y, sentence in data.TEXT:
            result = score_text(sentence)[task]
            committee = int((result["probability"] >= 0.5) == y)
            rows += [f"{name} {committee} {int((p >= 0.5) == y)}" for name, p in result["members"].items()]
        out = subprocess.run([str(exe)], input="\n".join(rows), capture_output=True, text=True, check=True)
        report += [f"## {label}", out.stdout]
    (ROOT / "docs" / "experiment.md").write_text("\n\n".join(report), encoding="utf-8")
    print("\n\n".join(report))


if __name__ == "__main__":
    main()
