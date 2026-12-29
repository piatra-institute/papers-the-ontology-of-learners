# Audit

Dated log of editorial passes and verification runs. Newest first.

## 2026-12-29 · visual layout pass and final local verification

Scope: fix layout defects identified during full 41-page visual inspection, recompute figures and receipts, regenerate claims and citation metadata, rebuild `PAPER.pdf`, and inspect all 40 final pages.

Changes:

- Simplified the proof of $\psi_-(u) = 1 - (1 - u)^\alpha$ in Proposition 1(b) and moved grouped counts `(1,326, 3,003, 3,060)` out of inline math mode to eliminate thin math-mode spacing after commas.
- Adjusted pipe-table separator widths in Tables 1, 2, and 7 so `Individuation`, `Type I`–`Stage VII`, and percentage cells sit cleanly without colliding or unnecessary wrapping.
- Fixed two figure collisions in `simulation/figures.py`: increased horizontal spacing (`wspace=0.58`) and shortened the twin-axis label in `paper/figures/regeneration_parity.pdf` to eliminate Panel A/B y-axis collision, and moved the peak callout in `paper/figures/internal_repair_cut.pdf` into clear upper-left white space with a white background box.
- Re-ran `pytest` (4 passed), recorded `papers run` (`verification/analysis.json`, PASS), regenerated `claims.yaml` (483 claims; 0 unbound numerals, 0 structural problems across 1,888 numeral tokens), confirmed `metadata.yaml` and `CITATION.cff` current, and rebuilt `paper/PAPER.pdf` (`status: published`).

Verification:

- build: clean, 40 pages (eliminated single-reference orphan page 41), empty `PAPER.build.log` (zero missing-character warnings, zero citation warnings).
- visual: all 40 pages rendered at 100 dpi with `pdftoppm` and inspected via `read_file`; zero overlapping labels, zero clipped equations, balanced final reference page.
- standards: PASS (no collection self-references, 248 abstract words).
- voice: 0 editorial candidates, voice OK.
- refs: 48 cited, 0 unused; 38 of 38 DOIs PASS live against Crossref and DataCite (0 mismatches, 0 unverified DOIs); 10 non-DOI entries recorded with stable publisher/author URLs (`NOT_APPLICABLE`).
- claims: 483 claims (265 computation tokens bound to `simulation/output/results.json`), 0 FAIL; 49 external source claims carry `verified: false` awaiting independent referee inspection.
- check `--stage local`: 0 FAIL (`metadata`, `build`, `references`, `run:analysis`, `standards`, all 38 DOI reference records, and all 434 non-source claims PASS); `NEEDS_REVIEW` remains only for unperformed independent cross-family editorial/visual referee records and source full-text verification.

## 2026-12-29 · first unified manuscript, independent verification suite, and live DOI audit

Scope: authored unified manuscript merging the expanded operational ontology of learner types with history boundaries, finite-donor amplification, predictability, signed independent-mixture variation, functional regeneration, and active internal repair; built independent Python 3.12 verification suite; verified all DOIs live; built and visually inspected the first 41-page PDF.

Changes:

- Built `simulation/` (`uv.lock`, Python 3.12, `numpy==2.0.2`, `scipy==1.14.1`, `matplotlib==3.9.2`, `pytest==9.0.2`): recomputed all 32 binary $\Pi_3$ profiles (160 sufficiency and 800 subadditivity checks), three-role convention enumeration, 4-link relay inflection and detection delays, mean-field persistence roots, 12,943 finite-donor basis-target reconstructions, full-matrix HiGHS primal/dual LPs up to $b=7, k=4$ (715 rows, 512 columns), 7,389 predictability posterior mixtures, exact diagonal $\kappa_n$ witnesses, 2,465 role-allocation splits, 79,438 erasure configurations, even-$n$ parity one-site deletions, 327,680 cut-rule evaluations, and 4 Palatino vector PDF figures.
- Verified 38 of 38 DOIs live via `papers refs --verify --refresh` (`verification/references.json`, PASS), including all 2025–2026 works (`abel2025`, `acevedo2025`, `amir2026`, `cortespoza2026`, `lovden2026`, `pigozzi2025`, `pigozzi2026corr`, `pigozzi2026rl`), and polished Crossref volume/issue/page metadata.
- Wrote `paper/PAPER.md` (100% self-contained, zero sibling references, 248 abstract words, 0 voice warnings), `brief.md`, `research.md`, `sources.md`, `README.md`, `scripts/make_claims.py`, `scripts/claims_content.py`, and `scripts/audit_numerals.py`.
- Built first `PAPER.pdf` (41 pages) and inspected all 41 pages at 100 dpi, catching the Table 1/2/7 column-width issues, Figure 3 axis collision, Figure 4 curve overlap, and page-41 orphan resolved in the layout pass above.
