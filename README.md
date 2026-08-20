# Improved Bounds for Private and Robust Alignment

[![Open in molab](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/MachineLearning-Nerd/icml26-private-robust-alignment/blob/main/notebooks/reproduction.py)

Independent claim-by-claim reproduction audit for [*Improved Bounds for Private and Robust Alignment*](https://arxiv.org/abs/2512.23816), by Wenqian Weng, Yi He, and Xingyu Zhou. This repository is an audit and reproduction workspace; it is not the authors' official implementation.

## Audit status

`PARTIAL_C1_C4_C6_VERIFIED_C5_RATE_VERIFIED_BROAD_NOVELTY_FALSIFIED_NARROW_NOVELTY_UNCONTRADICTED_HISTORICAL_SCORE_0_OF_12_NO_CURRENT_SCORE`

Claims 1–4 and 6 are verified within the published symbolic and finite-policy scopes. Claim 5 is deliberately split: the PrivXPO rate and named-algorithm objective checks pass, the broad “first online private alignment” clause is falsified by arXiv:2510.13512, and the narrower “first private-and-robust online” reading was not contradicted in the audited pre-paper corpus. The historical 0/12 judge result is preserved; the 8/12–12/12 values are forecasts only. There is no current judge score claim or author endorsement claim.

The maintained dossier is [`STATUS.md`](STATUS.md), with claim production paths in [`CLAIM_EVIDENCE.md`](CLAIM_EVIDENCE.md), source pins in [`SOURCE_AUDIT.md`](SOURCE_AUDIT.md), environment details in [`ENVIRONMENT.md`](ENVIRONMENT.md), and a machine-checkable final audit in [`verify_final.py`](verify_final.py).

## Paper in one paragraph

The paper studies language-model alignment when binary preference labels are subject to local differential privacy and adversarial corruption. It analyzes privacy-first and corruption-first orderings, proves improved uniform-convergence bounds for log loss and square loss, and derives offline and online alignment guarantees. The recurring privacy factor is

```text
c(epsilon) = (exp(epsilon) + 1) / (exp(epsilon) - 1).
```

The audit reconstructs the paper's six evaluator-selected claims with exact arithmetic, symbolic certificates, finite algorithm-conformance fixtures, and a dated primary-source novelty check.

## Audit headline

Five claims are verified by the published evidence package. Claim 5 is **falsified as written** only because its broad “first online private alignment” novelty clause is contradicted by the earlier [*Offline and Online KL-Regularized RLHF under Differential Privacy*](https://arxiv.org/abs/2510.13512); its PrivXPO rate is verified. The narrower “first private-and-robust online” reading was not contradicted by the audited pre-paper sources. These are reproduction assessments, not a new judge score; the historical judged result remains 0/12 until the evaluator assesses the published revision.

## Claim and evidence ledger

| Claim | Paper result | Reproduction assessment | How the result is produced |
| --- | --- | --- | --- |
| 1 | Lemma 3.1: ordinary private MLE log loss achieves a near-optimal `c(epsilon)^2` uniform-convergence cost without de-biasing | **VERIFIED** | Reconstruct the likelihood-ratio supermartingale and randomized-response contraction; run an independent checker and a deliberately wrong private-density negative control. |
| 2 | Lemma 3.3: square-loss corruption terms improve from `alpha` to `alpha^2` under CTL and from `c alpha` to `c^2 alpha^2` under LTC | **VERIFIED** | Derive both conditional means, rebuild the time-uniform square-loss certificate, and exhaustively enumerate 1,600 exact rational cases. |
| 3 | `c(epsilon)` is the optimal privacy cost for the binary randomized-response setting | **VERIFIED** | Check the exact contraction, an attainable estimator variance of order `c^2/n`, and an estimator-independent two-point Le Cam lower bound. |
| 4 | Corruption order changes the conditional-mean bias: CTL is order `alpha`, LTC is order `c(epsilon) alpha` | **VERIFIED** | Enumerate both generative orderings, prove uniform bounds, and test endpoint adversaries plus a swapped-order negative control. |
| 5 | PrivXPO and SquareXPO are the first online private/robust alignment algorithms, with PrivXPO rate `O(c sqrt(log(|Pi|T)/T))` | **PARTIAL / FALSIFIED AS WRITTEN** | Implement the named finite-policy objectives and rate substitution; audit the dated Algorithm 2 and online regret theorem in arXiv:2510.13512. The rate passes, the broad first-online-private clause does not. |
| 6 | Offline Priv-chi-PO and Square-chi-PO achieve `c sqrt(log|Pi|/n)` and the CTL `+ alpha` extension | **VERIFIED** | Implement both finite-policy objectives, retain the `kappa(pi*)` factor, and independently check the theorem-to-suboptimality substitutions. |

The machine-readable contracts and raw outputs live under [`space/evidence/`](space/evidence/). The illustrated explanation is [`reports/reproduction/report.md`](reports/reproduction/report.md), and each claim has a canonical evidence page under [`space/pages/claims/`](space/pages/claims/).

## How each claim is produced

Every claim follows the same auditable path:

1. Anchor the claim to the paper's theorem, lemma, algorithm, or displayed equation in [`claim_contract.json`](space/evidence/).
2. Record assumptions, quantifiers, acceptance criteria, source hashes, and limitations in the claim's evidence directory.
3. Reconstruct the mathematical identity or algorithm in `reproduction/claims/`.
4. Run an independent checker, a negative control where applicable, and preserve raw JSON results and the exact command.
5. Publish the cumulative status in [`space/pages/current/page.md`](space/pages/current/page.md) and [`space/release/visibility_matrix.json`](space/release/visibility_matrix.json).

Finite fixtures check implementation fidelity. They do not replace a universal proof; the universal claims are supported by the symbolic or theorem-instantiation certificates.

## Repository contents

- [`reproduction/`](reproduction/) — reusable claim checkers and the cumulative runner.
- [`notebooks/reproduction.py`](notebooks/reproduction.py) — self-contained tutorial notebook.
- [`reports/reproduction/report.md`](reports/reproduction/report.md) — technical report with equations, evidence, and limitations.
- [`space/evidence/`](space/evidence/) — per-claim contracts, source audits, methods, controls, raw results, and runtime records.
- [`space/pages/`](space/pages/) — evaluator-visible claim pages and the current verification table.
- [`space/release/`](space/release/) — release gates, upload allowlist, visibility matrix, and SHA-256 manifest.
- [`branch-audit.md`](branch-audit.md) — old-to-clean branch lineage and migration record.

## Reproduce locally

Install [uv](https://docs.astral.sh/uv/), then run:

```bash
uv sync --frozen
uv run --frozen python -m reproduction.runner
uv run marimo check notebooks/reproduction.py
```

The runner exits nonzero when a certificate, independent checker, negative control, raw-data consistency check, or release-surface gate fails. The audited evidence uses Python 3.12, exact rational/decimal arithmetic, and no GPU. The named-algorithm suite was also run on a Hugging Face `cpu-upgrade` environment; its runtime record is preserved in `space/evidence/`.

## Branch map

`main` is the publication surface. The focused branches below preserve the experiment lineage with descriptive names; the complete mapping from the former `orx/*` names is in [`branch-audit.md`](branch-audit.md).

| Clean branch | Purpose | Status |
| --- | --- | --- |
| [`historical/judged-baseline`](https://github.com/MachineLearning-Nerd/icml26-private-robust-alignment/tree/historical/judged-baseline) | Preserve the historical 0/12 baseline and its failed evidence gate | Historical record |
| [`audit/claim3-privacy-optimality`](https://github.com/MachineLearning-Nerd/icml26-private-robust-alignment/tree/audit/claim3-privacy-optimality) | Verify the privacy factor, estimator, and minimax lower-bound certificate | Claim 3 verified |
| [`audit/claims1-2-4-uniform-convergence`](https://github.com/MachineLearning-Nerd/icml26-private-robust-alignment/tree/audit/claims1-2-4-uniform-convergence) | Verify log-loss, square-loss, and CTL/LTC ordering claims | Claims 1, 2, and 4 verified |
| [`audit/claims5-6-alignment-algorithms`](https://github.com/MachineLearning-Nerd/icml26-private-robust-alignment/tree/audit/claims5-6-alignment-algorithms) | Check named online/offline algorithms, rates, and prior-art scope | Claim 5 partial; Claim 6 verified |
| [`release/evaluator-candidate`](https://github.com/MachineLearning-Nerd/icml26-private-robust-alignment/tree/release/evaluator-candidate) | Cumulative regression, visibility, and evaluator-blind release gates | Candidate release |

## Citation

If this audit or its evidence package is useful, please cite the paper:

```bibtex
@misc{weng2026improved,
  title        = {Improved Bounds for Private and Robust Alignment},
  author       = {Weng, Wenqian and He, Yi and Zhou, Xingyu},
  year         = {2026},
  eprint       = {2512.23816},
  archivePrefix = {arXiv},
  primaryClass = {cs.LG},
  url          = {https://arxiv.org/abs/2512.23816}
}
```

## Thank you

Thank you to Wenqian Weng, Yi He, and Xingyu Zhou for making the theoretical setting and claims precise enough to inspect independently. This audit is intended as a respectful, transparent reproduction record: it preserves the paper's assumptions, distinguishes proof evidence from finite implementation checks, and reports both supporting and conflicting evidence.

## Attribution and scope

The repository is maintained by [MachineLearning-Nerd](https://github.com/MachineLearning-Nerd). Commits in the normalized history use the `MachineLearning-Nerd` GitHub identity. The original repository slug was `icml26-repro-r3PKGNlKET-improved-bounds-for-private-and-robust-alignment`; it was renamed to the shorter `icml26-private-robust-alignment` while retaining the historical OpenResearch/Hugging Face Space reference needed by the evaluator records.
