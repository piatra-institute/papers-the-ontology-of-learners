"""Exact rational reconstruction checks and independent primal/dual LP checks for finite-donor designs."""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from math import comb, factorial, lcm, prod
import numpy as np
from scipy.optimize import linprog

from boundaries import num_blocks, rank, refines, set_partitions


def falling(n: int, r: int) -> int:
    return prod(n - i for i in range(r))


def lagrange_weights(nodes: list[int], t: F) -> list[F]:
    """Lagrange weights at point t for reciprocal nodes {1/q : q in nodes}."""
    out = []
    for q in nodes:
        w = F(1)
        for j in nodes:
            if j != q:
                w *= (t - F(1, j)) / (F(1, q) - F(1, j))
        out.append(w)
    return out


def a_k_exact(k: int, t: F) -> F:
    return sum(abs(w) for w in lagrange_weights(list(range(1, k + 1)), t))


def solve_incidence_lp(b: int, k: int) -> dict:
    """Solve primal and dual incidence LPs independently using full partition matrices."""
    all_parts = list(set_partitions(b))
    rows = [p for p in all_parts if num_blocks(p) <= k]
    cols = [p for p in all_parts if rank(p) < k]
    A = np.array([[1.0 if refines(s, p) else 0.0 for s in cols] for p in rows], dtype=float)
    c = np.array([1.0 if num_blocks(s) == b else 0.0 for s in cols], dtype=float)

    dual = linprog(
        -c,
        A_ub=np.vstack((A, -A)),
        b_ub=np.ones(2 * len(rows)),
        bounds=(None, None),
        method="highs",
    )
    primal = linprog(
        np.ones(2 * len(rows)),
        A_eq=np.column_stack((A.T, -A.T)),
        b_eq=c,
        bounds=(0.0, None),
        method="highs",
    )
    assert dual.success and primal.success
    duality_gap = abs(float(primal.fun) + float(dual.fun))
    assert duality_gap < 1e-8

    m_k = lcm(*range(1, k + 1))
    B = m_k * ((b + m_k - 1) // m_k)
    lower = a_k_exact(k, F(1, b))
    upper = a_k_exact(k, F(1, B))
    iid_cap = a_k_exact(k, F(0))
    opt_val = float(primal.fun)

    assert float(lower) - 1e-7 <= opt_val <= float(upper) + 1e-7
    assert (abs(opt_val - float(lower)) < 1e-7) == (b % m_k == 0)
    if k == 2:
        exact_k2 = F(3) - F(4, b if b % 2 == 0 else b + 1)
        assert abs(opt_val - float(exact_k2)) < 1e-7
        assert exact_k2 == upper

    return {
        "b": b,
        "k": k,
        "rows": len(rows),
        "cols": len(cols),
        "lcm_k": m_k,
        "padded_B": B,
        "divisible": (b % m_k == 0),
        "lower_exact": str(lower),
        "lower": float(lower),
        "optimal": opt_val,
        "upper_exact": str(upper),
        "upper": float(upper),
        "iid_factor_exact": str(iid_cap),
        "iid_factor": float(iid_cap),
        "duality_gap": duality_gap,
    }


def study() -> dict:
    # 1. Exhaustive exact rational verification of 12,943 basis-target cases.
    basis_target_checks = 0
    balanced_checks = 0
    for n in range(2, 7):
        P = list(set_partitions(n))
        for k in range(2, min(n, 4) + 1):
            Q = list(range(1, k + 1))
            wi = lagrange_weights(Q, F(0))
            for rho in P:
                b = num_blocks(rho)
                if b <= k:
                    continue
                wb = lagrange_weights(Q, F(1, b))
                is_balanced = all(b % q == 0 for q in Q)
                rows = []
                for x in set_partitions(b):
                    r = num_blocks(x)
                    if r > k:
                        continue
                    a_wt = sum(w * F(falling(q, r), q ** b) for w, q in zip(wi, Q))
                    if is_balanced and len(set(Counter(x).values())) == 1:
                        b_wt = wb[r - 1] * F(factorial(r) * (factorial(b // r) ** r), factorial(b))
                    else:
                        b_wt = F(0)
                    lifted = tuple(x[y] for y in rho)
                    rows.append((lifted, a_wt, b_wt))
                for s in P:
                    if rank(s) >= k:
                        continue
                    ans = F(1 if refines(s, rho) else 0)
                    subset = [(a_wt, b_wt) for lifted, a_wt, b_wt in rows if refines(s, lifted)]
                    assert sum(a_wt for a_wt, _ in subset) == ans
                    basis_target_checks += 1
                    if is_balanced:
                        assert sum(b_wt for _, b_wt in subset) == ans
                        balanced_checks += 1

    # 2. Balanced design exact table for canonical (b, k) pairs.
    balanced_table = {}
    for b, k in [(6, 2), (6, 3), (12, 3), (12, 4), (60, 5), (60, 6)]:
        Q = list(range(1, k + 1))
        w = lagrange_weights(Q, F(1, b))
        norm = sum(abs(x) for x in w)
        iid_norm = a_k_exact(k, F(0))
        # Verify Janson diagonal formula A_k(0) = (1/k!) sum_{q=1}^k C(k,q) q^k.
        janson_k = F(sum(comb(k, q) * (q ** k) for q in Q), factorial(k))
        assert iid_norm == janson_k
        balanced_table[f"b{b}_k{k}"] = {
            "b": b,
            "k": k,
            "weights_exact": [str(x) for x in w],
            "weights": [float(x) for x in w],
            "optimal_factor_exact": str(norm),
            "optimal_factor": float(norm),
            "iid_factor_exact": str(iid_norm),
            "iid_factor": float(iid_norm),
        }

    # 3. Independent primal/dual LPs across 3 <= b <= 7, 2 <= k <= min(4, b-1).
    lp_cases = {}
    for b in range(3, 8):
        for k in range(2, min(5, b)):
            lp_cases[f"b{b}_k{k}"] = solve_incidence_lp(b, k)

    # 4. Exact envelopes A_k(1/b) and A_k(1/B) for plotting across b <= 24.
    curves = {}
    for k in (2, 3, 4):
        m_k = lcm(*range(1, k + 1))
        pts = []
        for b in range(k + 1, 25):
            B = m_k * ((b + m_k - 1) // m_k)
            pts.append({
                "b": b,
                "lower": float(a_k_exact(k, F(1, b))),
                "upper": float(a_k_exact(k, F(1, B))),
                "divisible": (b % m_k == 0),
            })
        curves[f"k{k}"] = {
            "k": k,
            "lcm_k": m_k,
            "iid_ceiling": float(a_k_exact(k, F(0))),
            "iid_ceiling_exact": str(a_k_exact(k, F(0))),
            "points": pts,
        }

    # 5. Worked example b=6, k=3 at input error eps = 0.01.
    eps_demo = F(1, 100)
    worst_err_b6_k3 = a_k_exact(3, F(1, 6)) * eps_demo  # 13/300

    return {
        "basis_target_checks": basis_target_checks,
        "balanced_basis_target_checks": balanced_checks,
        "balanced_table": balanced_table,
        "lp_cases": lp_cases,
        "curves": curves,
        "demo_b6_k3_eps001": {
            "input_error": float(eps_demo),
            "worst_case_error_exact": str(worst_err_b6_k3),
            "worst_case_error": float(worst_err_b6_k3),
        },
    }
