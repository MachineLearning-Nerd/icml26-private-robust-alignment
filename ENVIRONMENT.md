# Reproduction environment

The committed evidence records the following environment:

- Fixed command: `uv run --frozen python -m reproduction.runner`
- Python: `>=3.12,<3.13`
- Dependencies: [`pyproject.toml`](pyproject.toml) and [`uv.lock`](uv.lock)
- Deterministic symbolic/finite runs: no seeds required for the certificate suite
- Compute: one required core for local certificates; no GPU
- Claims 5–6 named-algorithm suite: Hugging Face `cpu-upgrade`, with 64 visible logical CPUs, an 8-core cgroup quota, and recorded runtime metadata
- Recorded cumulative runner wall times: `0.10` and `0.30` seconds for local runs; the successful external suite used `0.418512719` runner wall seconds and `0.041141898` process CPU seconds

The release package records a 13-path historical manifest, fresh-clone subset check, evaluator-blind red-team traversal, visibility matrix, upload allowlist, and SHA-256 manifest. These gates validate evidence packaging; they do not turn finite fixtures into universal proof or a reproduction into author endorsement.

The original scientific runner remains [`reproduction/runner.py`](reproduction/runner.py). The cleanup verifier is [`verify_final.py`](verify_final.py).
