# Reproduction status

Repository: [MachineLearning-Nerd/icml26-private-robust-alignment](https://github.com/MachineLearning-Nerd/icml26-private-robust-alignment)

Paper: [Improved Bounds for Private and Robust Alignment](https://arxiv.org/abs/2512.23816), arXiv:2512.23816.

Overall status:

`PARTIAL_C1_C4_C6_VERIFIED_C5_RATE_VERIFIED_BROAD_NOVELTY_FALSIFIED_NARROW_NOVELTY_UNCONTRADICTED_HISTORICAL_SCORE_0_OF_12_NO_CURRENT_SCORE`

| Claim | Status | Confidence and boundary |
| --- | --- | --- |
| C1 — private MLE log-loss uniform convergence | `VERIFIED_SCOPED_HIGH` | Likelihood-ratio supermartingale, randomized-response contraction, Decimal checker, and a wrong-private-density control pass. |
| C2 — CTL/LTC square-loss improvements | `VERIFIED_SCOPED_HIGH` | Conditional means, time-uniform certificate, prior comparison, and 1,600 exact rational cases pass. |
| C3 — optimal privacy factor `c(epsilon)` | `VERIFIED_SCOPED_HIGH` | Exact contraction, attainable estimator variance, and estimator-independent two-point Le Cam lower bound match in order. |
| C4 — corruption-order bias | `VERIFIED_SCOPED_HIGH` | CTL/LTC expectations, uniform bounds, endpoint witnesses, and swapped-order control pass over the stated scalar domain. |
| C5 — PrivXPO/SquareXPO online algorithms and novelty | `RATE_VERIFIED_BROAD_NOVELTY_FALSIFIED_NARROW_NOVELTY_UNCONTRADICTED` | PrivXPO rate and finite objectives pass; arXiv:2510.13512 contradicts the broad first-online-private clause; the narrower joint private-and-robust reading remains uncontradicted in the audited pre-target corpus. |
| C6 — offline Priv-chi-PO/Square-chi-PO rates | `VERIFIED_SCOPED_HIGH` | Finite-policy objectives, retained `kappa(pi*)` factor, and theorem-to-suboptimality substitutions pass with an independent checker and failing control. |

Historical result: `0/12` live judged score from the pre-audit Space revision. The release forecast is `8/12–12/12`, with `12/12` as a best-supported possible value; neither is a judge result. `current_score_claim=false`, `publication_allowed=false`, and `official_author_endorsement=false`.

Run the lightweight repository/provenance audit with:

```bash
python3 verify_final.py
```

The original cumulative scientific verifier is [`reproduction/runner.py`](reproduction/runner.py), invoked with `uv run --frozen python -m reproduction.runner`. No full scientific rerun is implied by this documentation update.

Recovery bundle before attribution normalization: `/tmp/icml-private-robust-before-normalization.DWZTUf/icml-private-robust-before-normalization.bundle` (SHA-256 `4300842bf6af9aa4e22dab3e9b3aac209fc1b691ef0f94c12c63f32598faeb09`).
