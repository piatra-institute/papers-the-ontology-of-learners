"""Exact partition-lattice boundary checks, three-role convention, relay, and persistence bifurcation."""
from __future__ import annotations

from fractions import Fraction as F
from itertools import product
import math


def canonical_labels(seq: tuple) -> tuple[int, ...]:
    mapping: dict = {}
    return tuple(mapping.setdefault(item, len(mapping)) for item in seq)


def set_partitions(n: int):
    """Yield canonical restricted-growth tuples for all partitions of [n]."""
    if n == 0:
        yield ()
        return
    for prefix in set_partitions(n - 1):
        upper = max(prefix, default=-1) + 2
        for block in range(upper):
            yield prefix + (block,)


def num_blocks(pi: tuple[int, ...]) -> int:
    return len(set(pi))


def rank(pi: tuple[int, ...]) -> int:
    return len(pi) - num_blocks(pi)


def refines(sigma: tuple[int, ...], pi: tuple[int, ...]) -> bool:
    """True iff every block of sigma is contained in a single block of pi."""
    return len(set(zip(sigma, pi))) == num_blocks(sigma)


def meet(pi: tuple[int, ...], rho: tuple[int, ...]) -> tuple[int, ...]:
    return canonical_labels(tuple(zip(pi, rho)))


def join(pi: tuple[int, ...], rho: tuple[int, ...]) -> tuple[int, ...]:
    """Transitive closure of the union of block equivalences."""
    n = len(pi)
    parent = list(range(n))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(i: int, j: int) -> None:
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[rj] = ri

    for part in (pi, rho):
        first: dict[int, int] = {}
        for idx, blk in enumerate(part):
            if blk in first:
                union(first[blk], idx)
            else:
                first[blk] = idx
    return canonical_labels(tuple(find(i) for i in range(n)))


def mobius_coefficients(partitions: list[tuple[int, ...]], v: dict[tuple[int, ...], F]) -> dict[tuple[int, ...], F]:
    """Unique triangular expansion v(rho) = sum_{sigma <= rho} a_sigma."""
    ordered = sorted(partitions, key=rank)
    a: dict[tuple[int, ...], F] = {}
    for sigma in ordered:
        a[sigma] = v[sigma] - sum(coeff for tau, coeff in a.items() if refines(tau, sigma))
    return a


def history_boundary(a: dict[tuple[int, ...], F], n: int) -> tuple[int, ...]:
    bound = tuple(range(n))
    for sigma, coeff in a.items():
        if coeff != 0:
            bound = join(bound, sigma)
    return bound


def split_cost(partitions: list[tuple[int, ...]], v: dict[tuple[int, ...], F], pi: tuple[int, ...]) -> F:
    return max(abs(v[rho] - v[meet(rho, pi)]) for rho in partitions)


def format_partition_abc(pi: tuple[int, ...]) -> str:
    names = "ABC"
    groups: dict[int, list[str]] = {}
    for idx, blk in enumerate(pi):
        groups.setdefault(blk, []).append(names[idx])
    return "|".join("".join(g) for g in groups.values())


def study() -> dict:
    # 1. Exhaust all 2^5 = 32 binary profiles on Pi_3 (160 sufficiency checks + 800 subadditivity triples).
    P3 = sorted(set_partitions(3), key=rank)
    bot3 = (0, 1, 2)
    top3 = (0, 0, 0)
    sufficiency_checks = 0
    subadditivity_checks = 0
    binary_profiles = 0
    for bits in product([0, 1], repeat=len(P3)):
        binary_profiles += 1
        v = {p: F(b) for p, b in zip(P3, bits)}
        a = mobius_coefficients(P3, v)
        pi_star = history_boundary(a, 3)
        costs = {p: split_cost(P3, v, p) for p in P3}
        for p in P3:
            is_suff = costs[p] == 0
            expected = refines(pi_star, p)
            assert is_suff == expected
            sufficiency_checks += 1
            for lam in P3:
                assert costs[meet(p, lam)] <= costs[p] + costs[lam]
                subadditivity_checks += 1

    # 2. Non-unique meet failure when checking only v(top) == v(pi).
    v_any_pair = {p: F(1 if num_blocks(p) < 3 else 0) for p in P3}
    a_any_pair = mobius_coefficients(P3, v_any_pair)
    two_block = [p for p in P3 if num_blocks(p) == 2]
    assert all(v_any_pair[p] == v_any_pair[top3] for p in two_block)
    assert v_any_pair[meet(two_block[0], two_block[1])] == 0
    assert history_boundary(a_any_pair, 3) == top3

    # 3. Three-role binary convention task (A teacher, B and C recipients).
    three_role_table = {}
    v3: dict[tuple[int, ...], F] = {}
    for p in P3:
        informative = F(0)
        control = F(0)
        nb = num_blocks(p)
        denom = 4 * (2 ** nb)
        for mask in product([0, 1], repeat=nb):
            a_bit, b_bit, c_bit = (mask[i] for i in p)
            for target, receiver in product([0, 1], [b_bit, c_bit]):
                msg = target ^ a_bit
                informative += F(int((msg ^ receiver) == target), denom)
                for ctrl_label in (0, 1):
                    ctrl_msg = ctrl_label ^ a_bit
                    control += F(int((ctrl_msg ^ receiver) == target), 2 * denom)
        gain = informative - control
        expected_gain = F(int(p[0] == p[1]) + int(p[0] == p[2]), 4)
        assert control == F(1, 2)
        assert gain == expected_gain
        v3[p] = gain
        label = format_partition_abc(p)
        three_role_table[label] = {
            "informative_accuracy": float(informative),
            "informative_exact": str(informative),
            "control_accuracy": float(control),
            "control_exact": str(control),
            "gain": float(gain),
            "gain_exact": str(gain),
        }
    a3 = mobius_coefficients(P3, v3)
    assert a3[top3] == 0
    assert history_boundary(a3, 3) == top3
    d_three_role = v3[top3] - max(v3[p] for p in P3 if p != top3)
    assert d_three_role == F(1, 4)

    # 4. Analytic relay checks (m = 4 baseline + delay scaling).
    m = 4
    inflection_lambda_t = math.log(m)
    gain_at_inflection = 0.5 * (1.0 - math.exp(-inflection_lambda_t)) ** m
    # Exact at lambda*t = log(4): 1 - 1/4 = 3/4, so gain = 1/2 * (3/4)^4 = 81/512.
    assert abs(gain_at_inflection - 81 / 512) < 1e-15

    detection_delays = {}
    for eps in (0.05, 0.1):
        delays_m = {}
        for links in (2, 4, 8, 16):
            t_eps = -math.log(1.0 - (2.0 * eps) ** (1.0 / links))
            delays_m[str(links)] = t_eps
        detection_delays[str(eps)] = delays_m

    # 5. Mean-field persistence bifurcation: dp/dt = alpha (1 - p) p^m - delta p, m = 4.
    critical_ratio = F((m - 1) ** (m - 1), m ** m)  # 27/256
    assert critical_ratio == F(27, 256)

    def positive_roots_m4(ratio: float) -> list[float]:
        # Solve (1 - p) p^3 - ratio = 0  <=>  p^4 - p^3 + ratio = 0 on (0, 1).
        # Use pure bisection around the unique peak at p = 3/4.
        peak_p = (m - 1) / m
        peak_val = (1.0 - peak_p) * (peak_p ** (m - 1)) - ratio
        if peak_val < 0:
            return []
        roots = []
        for lo, hi, rising in [(0.0, peak_p, True), (peak_p, 1.0, False)]:
            a_pt, b_pt = lo, hi
            for _ in range(100):
                mid = 0.5 * (a_pt + b_pt)
                val = (1.0 - mid) * (mid ** (m - 1)) - ratio
                if (val < 0) == rising:
                    a_pt = mid
                else:
                    b_pt = mid
            roots.append(0.5 * (a_pt + b_pt))
        return roots

    roots_008 = positive_roots_m4(0.08)
    roots_013 = positive_roots_m4(0.13)
    assert len(roots_008) == 2 and len(roots_013) == 0

    return {
        "binary_profiles_checked": binary_profiles,
        "sufficiency_checks": sufficiency_checks,
        "subadditivity_checks": subadditivity_checks,
        "non_unique_meet_boundary": format_partition_abc(history_boundary(a_any_pair, 3)),
        "three_role": {
            "partitions": three_role_table,
            "a_top": float(a3[top3]),
            "whole_team_advantage_D": float(d_three_role),
            "whole_team_advantage_D_exact": str(d_three_role),
            "boundary": format_partition_abc(history_boundary(a3, 3)),
        },
        "relay": {
            "links": m,
            "roles": m + 1,
            "inflection_lambda_t": inflection_lambda_t,
            "gain_at_inflection": gain_at_inflection,
            "gain_at_inflection_exact": "81/512",
            "direct_example_gain": 0.5,
            "detection_delays": detection_delays,
        },
        "persistence": {
            "links": m,
            "critical_ratio": float(critical_ratio),
            "critical_ratio_exact": str(critical_ratio),
            "critical_peak_p": (m - 1) / m,
            "ratio_008": {
                "delta_over_alpha": 0.08,
                "unstable_root": roots_008[0],
                "stable_root": roots_008[1],
                "unstable_gain": 0.5 * (roots_008[0] ** m),
                "stable_gain": 0.5 * (roots_008[1] ** m),
            },
            "ratio_013": {
                "delta_over_alpha": 0.13,
                "positive_roots_count": len(roots_013),
            },
        },
    }
