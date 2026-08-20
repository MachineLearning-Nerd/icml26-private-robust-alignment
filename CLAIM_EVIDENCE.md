# Claim-to-evidence ledger

This ledger separates universal certificates, finite conformance fixtures, and novelty scope instead of treating every evaluator-facing statement as one undifferentiated result.

| Claim | Paper anchor | How the result is produced | Evidence and controls | Verdict |
| --- | --- | --- | --- | --- |
| C1 — ordinary private MLE log loss has the `c(epsilon)^2` cost | Lemma 3.1 | [`log_loss_reduction.py`](reproduction/claims/log_loss_reduction.py) reconstructs the likelihood-ratio supermartingale and randomized-response contraction | Exact fixture has `c(epsilon)=2`, clean TV `1/2`, private TV `1/4`; independent checker and wrong-private-density control pass | `VERIFIED_SCOPED_HIGH` |
| C2 — corruption terms improve from `alpha` to `alpha^2` | Lemma 3.3 | [`corruption_order.py`](reproduction/claims/corruption_order.py) derives CTL/LTC conditional means and checks the time-uniform square-loss certificate | 1,600 exact rational cases, prior-square-chi comparison, and swapped-order controls pass | `VERIFIED_SCOPED_HIGH` |
| C3 — `c(epsilon)` is privacy-optimal | Lemma 3.1 / privacy lower-bound statement | [`privacy_factor.py`](reproduction/claims/privacy_factor.py) checks exact contraction, attainable variance, and the two-point Le Cam lower bound | At `n=64`, estimator and Cramér–Rao variance are `63/1024`; two-point output probabilities are `33/64` and `31/64` | `VERIFIED_SCOPED_HIGH` |
| C4 — corruption order changes conditional-mean bias | Theorem 4.4 / CTL-LTC definitions | [`corruption_order.py`](reproduction/claims/corruption_order.py) enumerates both orderings and endpoint adversaries | With `epsilon` fixture `c=2` and `alpha=1/5`, tight CTL bias `2/5`, tight LTC bias `3/5`, and LTC/CTL squared bound ratio `4` | `VERIFIED_SCOPED_HIGH` |
| C5 — PrivXPO/SquareXPO are first online private/robust algorithms with the displayed rate | Theorem 5.2 and online algorithms | [`alignment_algorithms.py`](reproduction/claims/alignment_algorithms.py) checks finite-policy objectives and rate substitution; [`novelty_search.json`](space/evidence/claim_5/novelty_search.json) records the dated primary-source search | PrivXPO rate verifies; POKL-RLHF Algorithm 2 in arXiv:2510.13512 is online, locally private, and has a logarithmic-regret guarantee, falsifying the broad first-private clause | `RATE_VERIFIED_BROAD_NOVELTY_FALSIFIED_NARROW_NOVELTY_UNCONTRADICTED` |
| C6 — offline Priv-chi-PO/Square-chi-PO rates | Theorems 5.2–5.3 / offline objectives | [`alignment_algorithms.py`](reproduction/claims/alignment_algorithms.py) checks named finite-policy objectives and theorem-to-suboptimality substitutions | PrivChiPO and SquareChiPO fixtures select the expected policies; rates retain `kappa(pi*)` and the CTL/LTC alpha terms; negative control fails | `VERIFIED_SCOPED_HIGH` |

The common production path is:

`paper anchor → exact contract → symbolic or finite producer → independent checker → negative control → raw JSON → release gate → report`

The evaluator-facing copies are under [`space`](space), protected internal artifacts are under [`.openresearch`](.openresearch), and the historical 0/12 baseline is explicitly preserved rather than presented as a current score.
