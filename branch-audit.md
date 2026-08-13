# Branch audit

This repository was migrated from opaque OpenResearch-generated branch names to descriptive branches. The migration preserves each branch's experiment purpose while making the public history readable.

## Mapping

| Former branch | Clean branch | Purpose |
| --- | --- | --- |
| `orx/historical-judged-baseline-audit` | `historical/judged-baseline` | Preserve the historical judged 0/12 baseline and its failed evidence gate. |
| `orx/exact-privacy-factor-and-lower-bound-certificate` | `audit/claim3-privacy-optimality` | Reconstruct the randomized-response factor, estimator variance, and minimax lower bound. |
| `orx/exact-uniform-convergence-and-corruption-order-c` | `audit/claims1-2-4-uniform-convergence` | Reconstruct Claims 1, 2, and 4 with symbolic certificates and independent controls. |
| `orx/named-offline-and-online-alignment-algorithm-cer` | `audit/claims5-6-alignment-algorithms` | Check named online/offline objectives, rate substitutions, and novelty scope. |
| `orx/evaluator-visible-release-candidate-and-red-team` | `release/evaluator-candidate` | Hold the cumulative evaluator-visible release and red-team gates. |
| `main` | `main` | Publication surface containing the cumulative audit. |

## Migration guarantees

- All former `orx/*` remote branches were deleted after their clean replacements were pushed.
- Every live branch contains this file and the claim-focused README.
- Branch tips and historical commits were normalized to `MachineLearning-Nerd <37579156+MachineLearning-Nerd@users.noreply.github.com>`.
- The renamed repository is [`MachineLearning-Nerd/icml26-private-robust-alignment`](https://github.com/MachineLearning-Nerd/icml26-private-robust-alignment).
- The evaluator's historical Space identifier `DineshAI/r3PKGNlKET` is intentionally retained in the release metadata; it is not a GitHub username or branch name.

## Verification checklist

For each clean branch, verify:

```bash
git show-ref --verify "refs/heads/<branch>"
git show "<branch>:README.md" >/dev/null
git show "<branch>:branch-audit.md" >/dev/null
git log "<branch>" --format='%an <%ae>' | sort -u
```

The expected identity is `MachineLearning-Nerd <37579156+MachineLearning-Nerd@users.noreply.github.com>`. Scientific status and limitations are documented in the claim ledger rather than inferred from branch names.
