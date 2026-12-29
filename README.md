# The Ontology of Learners: Types of Learning, History Boundaries and Collective Repair

A formal analysis and operational taxonomy asking when interacting components form a distinct type of learner, which components must share a training history to acquire a fresh task, how accurately that boundary can be reconstructed under finite-donor limits or inferred from split losses, and what separates historical dependence from functional regeneration and active internal repair.

[Read the paper](https://piatra.institute/papers/the-ontology-of-learners.pdf)

## Contents

- `paper/PAPER.md` — full manuscript with complete proofs, four vector figures (`paper/figures/`), and seven tables.
- `simulation/` — self-contained Python 3.12 verification suite (`uv.lock`, `pytest` tests, `run_all.py`) recomputing all 32 binary $\Pi_3$ profiles, 12,943 finite-donor basis-target reconstructions, full-matrix primal/dual linear programs up to $b = 7, k = 4$, 7,389 predictability posterior mixtures, 2,465 role-allocation splits, 79,438 erasure configurations, even-$n$ parity checks, and 327,680 cut-rule evaluations.
- `references.yaml` & `verification/references.json` — 48 CSL references with live Crossref/DataCite DOI verification cache.
- `claims.yaml` & `scripts/` — schema-1 bound claim ledger and exhaustive zero-allowlist numeral audit (`scripts/audit_numerals.py`).
- `brief.md`, `research.md`, `sources.md`, `editorial.md`, `audit.md` — research trail, attribution limits, and audit log.

## Build & Verify

```bash
uv run build.py                           # -> paper/PAPER.pdf (vendored canonical recipe)
cd simulation && uv sync && uv run pytest -q && uv run python run_all.py
python3 scripts/make_claims.py && python3 scripts/audit_numerals.py
```

Requires `pandoc` and `xelatex` on `PATH` for PDF rendering. From the archive root you can also run `python3 tooling/papers.py check the-ontology-of-learners --stage local`.

Part of [piatra-papers](https://github.com/piatra-institute). See the workspace docs for the research and writing pipelines.
