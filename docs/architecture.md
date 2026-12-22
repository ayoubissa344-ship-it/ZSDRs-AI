# Architecture

```mermaid
flowchart LR
  T[tasks.py: generators] --> B[bench.py: runner]
  P[providers.py] --> B
  B --> L[(runs/*.jsonl)]
  L --> S[signals: self-consistency, consensus] --> R[report with Wilson 95% CI]
```

- `experiment.py`: JSON spec, manifest that blocks mixing settings, McNemar with Holm correction, HTML leaderboard.
- A rerun skips logged replies, so an interrupted benchmark resumes. Use a new `--out` when you change settings.
- `recall`: share of erroneous questions flagged. `precision`: share of flags that were real errors.
- `silent_errors`: errors with identical answers everywhere, which these signals cannot see.
- A new task is one function decorated with `@task` returning (english, arabic, answer).
