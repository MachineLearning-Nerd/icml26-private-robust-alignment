# Source audit

The paper source and historical evaluator record are pinned below. The source pin anchors theorem and algorithm references; it is not an author endorsement.

| Field | Value |
| --- | --- |
| Paper | *Improved Bounds for Private and Robust Alignment* |
| arXiv | `2512.23816` |
| Source URL | <https://ar5iv.labs.arxiv.org/html/2512.23816> |
| Retrieved | `2026-07-28T17:44:34Z` |
| Paper HTML SHA-256 | `a6f601022be169cb0651f4d4e389e233cae827109c611f79adfb7dd67fddcc0b` |
| Pin record | [`.openresearch/artifacts/baseline/paper_source.json`](.openresearch/artifacts/baseline/paper_source.json) |

Claim anchors in the pin:

- C1: CTL/LTC setup and Lemma 3.1.
- C2: Lemma 3.3.
- C3: privacy-factor optimality and Theorem 4.4 context.
- C4: CTL/LTC corruption-order theorem.
- C5: Theorems 5.2–5.3 and the named online algorithms.
- C6: offline theorem and alignment objectives.

Novelty scope is audited against pre-target sources only. The qualifying counterexample is [arXiv:2510.13512](https://arxiv.org/abs/2510.13512), published 2025-10-15: POKL-RLHF Algorithm 2 uses randomized response before disclosure in online KL-regularized RLHF and Theorem 5.2 gives an online logarithmic-regret guarantee. That contradicts “first online private alignment” as written. The audit did not find a contradiction to the narrower combined private-and-adversarially-robust novelty reading in the pre-target corpus.

Historical evaluator provenance is pinned in [`.openresearch/artifacts/baseline/live_verdict_filtered.json`](.openresearch/artifacts/baseline/live_verdict_filtered.json): Space `DineshAI/r3PKGNlKET`, revision `340d714e1848fb38fa63552937f6a1467560c61c`, score `0/12`.
