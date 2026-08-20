# Reproduction report

## Result

Claims 1–4 and 6 are supported within the repository’s symbolic and finite-policy scopes. Claim 5 is mixed: its PrivXPO rate and objective checks pass, but its broad novelty wording is falsified by a dated locally private online RLHF result. The narrower private-and-robust novelty interpretation remains uncontradicted in the audited pre-target corpus.

## What the paper does

The paper studies language-model alignment when binary preferences are both locally differentially private and adversarially corrupted. It compares privacy-first and corruption-first orderings, derives improved log-loss and square-loss bounds, and gives offline/online alignment algorithms with privacy and robustness terms.

## Evidence highlights

- C1 reconstructs the likelihood-ratio privacy contraction and near-optimal `c(epsilon)^2` cost.
- C2 verifies CTL/LTC corruption-order improvements over 1,600 exact rational cases.
- C3 matches the privacy factor with both an attainable estimator variance and a two-point lower bound.
- C4 enumerates corruption orderings and endpoint adversaries over the stated scalar domain.
- C5 verifies the PrivXPO rate but finds POKL-RLHF Algorithm 2 as prior online local-private alignment work.
- C6 verifies the offline Priv-chi-PO and Square-chi-PO objectives and rate substitutions.

## Reproduction boundary

The historical live score is `0/12`; the `8/12–12/12` values are forecasts only. No current judge score is asserted, and the repository does not claim author endorsement.
