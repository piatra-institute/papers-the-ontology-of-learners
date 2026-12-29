# Simulation and exact verification

Recomputes every exact enumeration, rational reconstruction, primal and dual linear program, predictability envelope check, signed-mixture calculation, erasure configuration audit, parity verification, cut-rule exhaustion, and figure for *The Ontology of Learners* from scratch. No external datasets are used.

## Run

```bash
uv sync
uv run pytest -q
uv run python run_all.py
```

`run_all.py` writes `simulation/output/results.json` and four Palatino vector PDF figures under `paper/figures/`.

## Modules

- `boundaries.py`: exact partition-lattice operations, Möbius inversion, exhaustive check of all 32 binary profiles on $\Pi_3$ (160 sufficiency tests and 800 subadditivity triples), non-unique-meet counterexample, exact three-role binary convention enumeration, analytic 4-link relay inflection and detection-delay checks, and mean-field persistence bifurcation ($\delta/\alpha < 27/256$ at $m=4$).
- `finite_donor.py`: exact rational verification of 12,943 basis-target reconstruction cases ($2 \le n \le 6$, $2 \le k \le \min(n, 4)$, $b > k$) including balanced designs when $\operatorname{lcm}(1, \dots, k) \mid b$, exact balanced weights and norms for canonical $(b, k)$ pairs, and independent primal and dual linear programs (`scipy.optimize.linprog` HiGHS) across all $3 \le b \le 7$, $2 \le k \le \min(4, b-1)$ up to $b=7, k=4$ (715 rows, 512 columns).
- `predictability.py`: exact rational verification of 7,389 flat-subset posterior mixtures across $r \in \{2, 3, 4\}$ confirming $1 - 1/r - g \ge \frac{4(\sqrt{2}-1)}{r} e$ and the sharp piecewise binary envelope, plus exact sharpness point $e_* = 1/(2\sqrt{2})$ and worked $r = 2, g = 0.49$ bounds.
- `collective_repair.py`: exact diagonal signed-mixture norms $\kappa_n$ ($n=2 \dots 8, 10$) with dual witness verification, 2,465 proper block-size partitions across $n=2 \dots 14$ and five time points for the role-allocation protocol, 79,438 erasure and surviving-assignment configurations through $n=8$ plus the $n=10$ regeneration table, all one-site deletions and conditional/pooled laws for the even-$n$ parity convention ($n=2,4,6,8$), and exhaustive verification of all 65,536 deterministic cut-rule pairs at each of five reliabilities ($\rho \in \{0, 1/5, 3/5, 9/10, 1\}$).
- `figures.py`: draws `relay_persistence.pdf`, `donor_predictability.pdf`, `regeneration_parity.pdf`, and `internal_repair_cut.pdf`.
