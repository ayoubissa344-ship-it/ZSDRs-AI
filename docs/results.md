# Cross-model disagreement as an error signal

Date: 2026-12-21. One message per model, default settings, as reported by the author. Raw data: `experiments/`.
Model names are recorded as shown to the author.

| Round | Questions | GPT-6 (Reasoning) | Gemini Helium | DeepSeek-V3.2 | Majority vote | With an error | Flagged | Missed |
|---|---|---|---|---|---|---|---|---|
| 1: products | 30 | 30 | 29 | 19 | 30 | 12 | 12 | 0 |
| 2: mixed | 20 | 18 | 10 | 5 | 10 | 15 | 15 | 0 |

**Findings.** Disagreement flagged all 27 questions on which at least one model erred, with no false flags.
Voting did not repair errors reliably: in round 2 the majority (10/20) was far below the best model (18/20).

**Limits.** 50 questions, computable tasks only, one run per model, batched prompts, no control over provider-side
settings or tool use. Models that share a mistake would not be flagged.

## Related work (the idea is not new)

- Manakul et al., 2023, SelfCheckGPT: consistency across samples of one model.
- Zhang et al., 2023, SAC3: adds cross-model consistency. https://arxiv.org/abs/2311.01740
- Study of self-consistent errors: https://arxiv.org/abs/2505.17656

## Reproduce

    python -m zsdrs consensus experiments/round1_arithmetic.json
    python -m zsdrs consensus experiments/round2_mixed.json

## Automated consistency study (ready, not yet run)

`experiments/consistency.html`: 200 computed questions, 2 English and 2 Arabic prompts, one model
(claude-sonnet-4-6), 10 questions per request. It runs inside an environment that provides access to that API.
It measures self-consistency of one model, not disagreement between models.

Hypotheses recorded before any run:

1. Inconsistency separates wrong from correct questions (AUROC above 0.7).
2. Some errors are identical in all four prompts and go undetected.
3. Accuracy differs between Arabic and English (direction not predicted).

## Future work

Because of limited resources for running models, large-scale automated evaluation of large models is deferred
until it can be tested. Current evidence on large models is limited to the two manual rounds above.
Round 3 (`experiments/round3_prompt.txt`) is planned and has not been run.
