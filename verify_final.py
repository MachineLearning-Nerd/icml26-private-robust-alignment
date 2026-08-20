#!/usr/bin/env python3
"""Verify the published documentation, evidence, and provenance contract."""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
EXPECTED_STATUS = "PARTIAL_C1_C4_C6_VERIFIED_C5_RATE_VERIFIED_BROAD_NOVELTY_FALSIFIED_NARROW_NOVELTY_UNCONTRADICTED_HISTORICAL_SCORE_0_OF_12_NO_CURRENT_SCORE"
EXPECTED_BRANCHES = {
    "audit/claim3-privacy-optimality",
    "audit/claims1-2-4-uniform-convergence",
    "audit/claims5-6-alignment-algorithms",
    "historical/judged-baseline",
    "main",
    "release/evaluator-candidate",
}
EXPECTED_COMMITS = 17
CANONICAL_IDENTITY = "MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>"


def load(path: str):
    return json.loads((ROOT / path).read_text())


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout.strip()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"verification failed: {message}")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def published_branches() -> set[str]:
    remote = {
        name.removeprefix("origin/")
        for name in git(
            "for-each-ref", "refs/remotes/origin", "--format=%(refname:short)"
        ).splitlines()
        if name.startswith("origin/") and name != "origin/HEAD"
    }
    return remote or set(git("for-each-ref", "refs/heads", "--format=%(refname:short)").splitlines())


def main() -> None:
    claims = load("claims.json")
    verdicts = load("reproduction_verdicts.json")
    manifest = load("EVIDENCE_MANIFEST.json")
    state = load("AUTONOMOUS_STATE.json")
    live = load(".openresearch/artifacts/baseline/live_verdict_filtered.json")
    source = load(".openresearch/artifacts/baseline/paper_source.json")
    c1 = load(".openresearch/artifacts/claim_1/raw_results.json")
    c2 = load(".openresearch/artifacts/claim_2/raw_results.json")
    c3 = load(".openresearch/artifacts/claim_3/raw_results.json")
    c4 = load(".openresearch/artifacts/claim_4/raw_results.json")
    c5 = load(".openresearch/artifacts/claim_5/raw_results.json")
    c6 = load(".openresearch/artifacts/claim_6/raw_results.json")
    novelty = load("space/evidence/claim_5/novelty_search.json")
    subset = load("space/release/subset_check.json")
    visibility = load("space/release/visibility_matrix.json")
    historical_visibility = load(".openresearch/artifacts/baseline/historical_visibility.json")
    readme = (ROOT / "README.md").read_text()
    citation = (ROOT / "CITATION.cff").read_text()

    expected_statuses = {
        "C1": "VERIFIED_SCOPED_HIGH",
        "C2": "VERIFIED_SCOPED_HIGH",
        "C3": "VERIFIED_SCOPED_HIGH",
        "C4": "VERIFIED_SCOPED_HIGH",
        "C5": "RATE_VERIFIED_BROAD_NOVELTY_FALSIFIED_NARROW_NOVELTY_UNCONTRADICTED",
        "C6": "VERIFIED_SCOPED_HIGH",
    }
    require(claims["overall_status"] == EXPECTED_STATUS, "claims overall status")
    require(state["overall_status"] == EXPECTED_STATUS, "state overall status")
    require(verdicts["overall_status"] == EXPECTED_STATUS, "verdict overall status")
    require(verdicts["claim_statuses"] == expected_statuses, "verdict statuses")
    require({claim["id"]: claim["status"] for claim in claims["claims"]} == expected_statuses, "claim statuses")
    require(all((ROOT / path).exists() for path in manifest["required_paths"]), "manifest paths")
    for artifact in manifest["artifacts"]:
        require(sha256(ROOT / artifact["path"]) == artifact["sha256"], f"artifact digest {artifact['path']}")

    require(live["score"] == "0/12", "historical score")
    require(source["sha256"] == manifest["source"]["html_sha256"], "paper source digest")
    require(c1["verdict"] == "VERIFIED" and c2["verdict"] == "VERIFIED" and c3["status"] == "VERIFIED" and c4["verdict"] == "VERIFIED", "claims 1-4")
    require(c5["verdict"] == "FALSIFIED", "claim 5 verdict")
    require(c5["subclaims"]["PrivXPO_rate"] == "VERIFIED" and c5["subclaims"]["first_online_private_alignment_algorithm"] == "FALSIFIED" and c5["subclaims"]["first_online_private_and_robust_alignment_algorithm"] == "not contradicted in audited pre-target corpus", "claim 5 split")
    require(c5["novelty_counterexample"]["arxiv"] == novelty["qualifying_pre_target_result"]["arxiv"] == "2510.13512", "claim 5 prior art")
    require(c6["verdict"] == "VERIFIED", "claim 6 verdict")
    require(subset["status"] == "PASS" and subset["historical_page_byte_identical"] is True and subset["missing_old_paths"] == [], "historical subset")
    require(all(row["reviewer_verdict"] in {"VERIFIED", "FALSIFIED"} and all(row[field] for field in ["code_visible", "data_inline", "raw_link", "checker", "control", "exact_claim_tested"]) for row in visibility["rows"]), "visibility matrix")
    require(all(not row["release_ready"] for row in historical_visibility["rows"]), "historical baseline visibility")
    require("https://arxiv.org/abs/2512.23816" in citation and EXPECTED_STATUS in readme and "no current judge score claim" in readme, "README and citation")
    require(verdicts["historical_external_results"]["baseline"]["current_score_claim"] is False, "current score state")
    require(verdicts["publication"]["publication_allowed"] is False and verdicts["publication"]["author_endorsement_claimed"] is False, "publication state")

    branches = published_branches()
    require(branches == EXPECTED_BRANCHES, "published branches")
    require(not any(branch.startswith("orx/") for branch in branches), "legacy orx branch")
    require(int(git("rev-list", "--all", "--count")) == EXPECTED_COMMITS, "reachable commit count")
    identities = git("log", "--all", "--format=%an <%ae>\n%cn <%ce>").splitlines()
    require(identities and all(identity == CANONICAL_IDENTITY for identity in identities), "canonical commit identity")

    print(
        "FINAL_AUDIT=VERIFIED "
        f"branches={len(branches)} commits={EXPECTED_COMMITS} "
        "claims=C1:C4_C6_verified,C5_rate_verified_broad_novelty_falsified "
        "historical_score=0/12 current_score_claim=false publication_allowed=false"
    )


if __name__ == "__main__":
    main()
