"""Exact rational checks for signed-mixture norms, role allocation, regeneration, parity, and cut repair."""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial, prod
import math


def int_partitions(n: int, top: int | None = None):
    if n == 0:
        yield ()
        return
    for first in range(min(n, top or n), 0, -1):
        for rest in int_partitions(n - first, first):
            yield (first,) + rest


def kappa_exact(n: int) -> F:
    return F(sum(comb(n, q) * (q ** n) for q in range(1, n + 1)), factorial(n))


def study() -> dict:
    # 1. Exact diagonal signed-mixture norm kappa_n and dual witness check for n = 2..8 (and n = 10 value).
    kappa_table = {}
    for n in range(2, 9):
        kap = kappa_exact(n)
        # Solve triangular system for F(p) = sum_{j=1}^n c_j j! e_j(p) taking (-1)^(n-q) at uniform q-point laws.
        coeffs: list[F] = []
        for q in range(1, n + 1):
            vals = [F(factorial(q), factorial(q - j) * (q ** j)) for j in range(1, q + 1)]
            rem = F((-1) ** (n - q)) - sum(c * y for c, y in zip(coeffs, vals))
            coeffs.append(rem / vals[-1])
        # Verify E_{chi_n}[T] = sum_j c_j = kappa_n and inclusion-exclusion reproduces chi_n on every tuple type r=1..n.
        assert sum(coeffs) == kap
        for r in range(1, n + 1):
            # Mass assigned by inclusion-exclusion signed measure to any ordered tuple with r distinct labels.
            mass = F(0)
            for q in range(r, n + 1):
                # Number of q-subsets containing a fixed r-set is C(n-r, q-r).
                mass += F(((-1) ** (n - q)) * comb(n - r, q - r), factorial(n))
            expected = F(1, factorial(n)) if r == n else F(0)
            assert mass == expected
        kappa_table[str(n)] = {
            "n": n,
            "kappa_exact": str(kap),
            "kappa": float(kap),
            "negative_mass_exact": str((kap - 1) / 2),
            "negative_mass": float((kap - 1) / 2),
        }
    kap10 = kappa_exact(10)
    kappa_table["10"] = {
        "n": 10,
        "kappa_exact": str(kap10),
        "kappa": float(kap10),
        "negative_mass_exact": str((kap10 - 1) / 2),
        "negative_mass": float((kap10 - 1) / 2),
    }

    # 2. Role-allocation split verification: 2,465 proper block-size partitions for n=2..14 across 5 times.
    split_cases = 0
    for n in range(2, 15):
        beta = F(factorial(n), n ** n)
        for t in (0, 1, 2, 4, 9):
            a_t = 1 - (1 - beta) ** t
            g_t = a_t + (1 - a_t) * beta
            assert g_t == 1 - (1 - beta) ** (t + 1)
            proper_masses = []
            for pi in int_partitions(n):
                if len(pi) == 1:
                    continue
                mass = factorial(n) * prod((1 - a_t) / (n ** k) + a_t * F(factorial(n - k), factorial(n)) for k in pi)
                proper_masses.append(mass)
                split_cases += 1
            assert g_t - max(proper_masses) == a_t * F(n - 1, n)

    # Worked n = 4 role-allocation summary.
    beta4 = F(factorial(4), 4 ** 4)  # 3/32
    a0_4 = (1 + beta4) / 2  # 35/64
    assert beta4 == F(3, 32) and a0_4 == F(35, 64)

    # 3. Functional regeneration vs historical continuity: 79,438 cases through n=8 + n=10 table.
    erasure_cases = 0
    for n in range(2, 9):
        for r in range(1, n + 1):
            endings: dict[tuple[int, ...], set[tuple[int, ...]]] = defaultdict(set)
            for perm in permutations(range(n)):
                endings[perm[r:]].add(perm[:r])
            missing_sets = set()
            for survivors, old_prefixes in endings.items():
                assert len(old_prefixes) == factorial(r)
                missing = tuple(sorted(set(range(n)) - set(survivors)))
                assert all(tuple(sorted(prefix)) == missing for prefix in old_prefixes)
                missing_sets.add(missing)
                erasure_cases += 1
            assert len(missing_sets) == comb(n, r)

    regen_n10 = {}
    for r in range(1, 11):
        subsets_count = comb(10, r)
        bits = (subsets_count - 1).bit_length()
        old_odds = F(1, factorial(r))
        regen_n10[str(r)] = {
            "r": r,
            "possible_sets": subsets_count,
            "bits_for_sure_repair": bits,
            "old_order_denom": factorial(r),
            "old_order_prob_exact": str(old_odds),
            "old_order_prob": float(old_odds),
        }

    # 4. Even-n parity convention: all one-site deletions uniform, pooled uniform, exact C(P_h) = 1 + 2^(n-1) rho.
    parity_checks = 0
    parity_examples = {}
    for n in (2, 4, 6, 8):
        for rho in (F(0), F(1, 3), F(3, 5), F(1)):
            laws = []
            for h in (-1, 1):
                dist: dict[tuple[int, ...], F] = defaultdict(F)
                for x in product((-1, 1), repeat=n):
                    for noise in (-1, 1):
                        out = (h * noise * prod(x[1:]),) + x[1:]
                        dist[out] += (1 + rho * noise) / (2 ** (n + 1))
                assert all(dist[x] == (1 + rho * h * prod(x)) / (2 ** n) for x in dist)
                for i in range(n):
                    marg: dict[tuple[int, ...], F] = defaultdict(F)
                    for x, mass in dist.items():
                        marg[x[:i] + x[i + 1 :]] += mass
                    assert set(marg.values()) == {F(1, 2 ** (n - 1))}
                laws.append(dist)
                parity_checks += 1
            assert all(laws[0][x] + laws[1][x] == F(2, 2 ** n) for x in laws[0])
            tv = sum(abs(laws[0][x] - laws[1][x]) for x in laws[0]) / 2
            assert tv == rho
        parity_examples[str(n)] = {
            "n": n,
            "max_cost_rho06": float(1 + (2 ** (n - 1)) * F(3, 5)),
            "max_cost_rho1": int(1 + 2 ** (n - 1)),
            "gain_rho06": float(F(3, 10)),
        }

    # 5. Three-track internal repair across cuts: exhaustive 256^2 = 65,536 deterministic rule pairs x 5 reliabilities.
    triples = list(product((-1, 1), repeat=3))
    rules = list(product((-1, 1), repeat=8))
    rule_pairs_per_rho = len(rules) * len(rules)
    assert rule_pairs_per_rho == 65536
    cut_results = {}
    for rho in (F(0), F(1, 5), F(3, 5), F(9, 10), F(1)):
        den = 16 * ((2 * rho.denominator) ** 3)
        matrix = [[0] * 8 for _ in range(8)]
        full = 0
        for h in (-1, 1):
            for i, u in enumerate(triples):
                for e in triples:
                    v = tuple(h * a * b for a, b in zip(u, e))
                    j = triples.index(v)
                    w = prod(rho.denominator + rho.numerator * b for b in e)
                    matrix[i][j] += w * h
                    maj = 1 if sum(a * b for a, b in zip(u, v)) > 0 else -1
                    full += w * h * maj
        limit = 0
        for f_rule in rules:
            y = [sum(f_rule[i] * matrix[i][j] for i in range(8)) for j in range(8)]
            for g_rule in rules:
                val = abs(sum(a * b for a, b in zip(y, g_rule)))
                if val > limit:
                    limit = val
        cut_rel = F(limit, den)
        conn_rel = F(full, den)
        assert cut_rel == rho
        assert conn_rel == (3 * rho - rho ** 3) / 2
        cut_acc = (1 + cut_rel) / 2
        conn_acc = (1 + conn_rel) / 2
        key = str(rho).replace("/", "_")
        cut_results[key] = {
            "rho_exact": str(rho),
            "rho": float(rho),
            "cut_reliability_exact": str(cut_rel),
            "cut_reliability": float(cut_rel),
            "connected_reliability_exact": str(conn_rel),
            "connected_reliability": float(conn_rel),
            "cut_accuracy_exact": str(cut_acc),
            "cut_accuracy": float(cut_acc),
            "connected_accuracy_exact": str(conn_acc),
            "connected_accuracy": float(conn_acc),
            "accuracy_advantage": float(conn_acc - cut_acc),
        }

    # Exact peak accuracy advantage of connected majority over any cut: (rho - rho^3)/4 maximized at 1/sqrt(3).
    peak_rho = 1.0 / math.sqrt(3.0)
    peak_adv = (peak_rho - peak_rho ** 3) / 4.0  # 1 / (6 sqrt(3))

    return {
        "kappa_table": kappa_table,
        "role_allocation": {
            "split_cases_checked": split_cases,
            "n_range": [2, 14],
            "times_checked": [0, 1, 2, 4, 9],
            "n4_example": {
                "beta_exact": str(beta4),
                "beta": float(beta4),
                "initial_accuracy_exact": str(a0_4),
                "initial_accuracy": float(a0_4),
                "final_accuracy": 1.0,
                "final_kappa_exact": str(kappa_exact(4)),
                "final_kappa": float(kappa_exact(4)),
            },
        },
        "regeneration": {
            "erasure_cases_checked": erasure_cases,
            "max_n_exhausted": 8,
            "n10_table": regen_n10,
        },
        "parity": {
            "conditional_laws_checked": parity_checks,
            "even_n_checked": [2, 4, 6, 8],
            "examples": parity_examples,
        },
        "internal_repair_cut": {
            "rule_pairs_per_rho": rule_pairs_per_rho,
            "reliabilities_checked": len(cut_results),
            "total_rule_pair_evaluations": rule_pairs_per_rho * len(cut_results),
            "results": cut_results,
            "peak_advantage_rho": peak_rho,
            "peak_accuracy_advantage": peak_adv,
        },
    }
