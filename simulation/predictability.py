"""Exact rational checks for the sharp predictability-vs-split-penalty theorem."""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
import math


def binary_envelope(e: float) -> float:
    if e <= 1.0 / 3.0:
        return e - 0.5 * e * e
    return 0.5 - 2.0 * e + 4.0 * e * e


def study() -> dict:
    # Exhaustive check of 7,389 small flat-subset posterior mixtures across r in {2, 3, 4}.
    total_mixtures = 0
    by_r = {}
    min_ratio_r2 = None
    for r in (2, 3, 4):
        subsets = [s for size in range(1, r + 1) for s in combinations(range(r), size)]
        den = {2: 50, 3: 8, 4: 4}[r]
        count_r = 0
        for idxs in combinations_with_replacement(range(len(subsets)), den):
            weights = {subsets[i]: F(cnt, den) for i, cnt in Counter(idxs).items()}
            p = [sum(wt / len(s) for s, wt in weights.items() if i in s) for i in range(r)]
            e = sum(wt * (1 - F(1, len(s))) for s, wt in weights.items())
            overlap = sum(wt * sum(min(p[i], F(1, len(s))) for i in s) for s, wt in weights.items())
            gap = r * overlap - 1
            # Exact rational form of gap >= 4(sqrt(2) - 1) * e  <=>  (gap + 4e)^2 >= 32 e^2.
            assert gap >= 0
            assert (gap + 4 * e) ** 2 >= 32 * (e ** 2)
            if r == 2:
                lower = e - (e ** 2) / 2 if 3 * e <= 1 else F(1, 2) - 2 * e + 4 * (e ** 2)
                assert overlap - F(1, 2) >= lower
                if e > 0:
                    ratio = float((overlap - F(1, 2)) / e)
                    if min_ratio_r2 is None or ratio < min_ratio_r2:
                        min_ratio_r2 = ratio
            count_r += 1
            total_mixtures += 1
        by_r[str(r)] = count_r

    c_const = 4.0 * (math.sqrt(2.0) - 1.0)
    binary_slope = 2.0 * (math.sqrt(2.0) - 1.0)
    e_sharp = 1.0 / (2.0 * math.sqrt(2.0))
    p_sharp = (1.0 - e_sharp) / 2.0
    env_at_sharp = binary_envelope(e_sharp)
    assert abs(env_at_sharp / e_sharp - binary_slope) < 1e-15

    # Worked binary example: r = 2, g = 0.49 => 1/2 - g = 0.01.
    g_demo = 0.49
    e_upper_uniform = (0.5 - g_demo) / binary_slope  # ~ 0.012071
    # Exact quadratic inversion of e - e^2/2 = 0.01: e = 1 - sqrt(1 - 0.02) = 1 - sqrt(0.98).
    e_upper_exact_binary = 1.0 - math.sqrt(1.0 - 2.0 * (0.5 - g_demo))

    return {
        "total_mixtures_checked": total_mixtures,
        "mixtures_by_r": by_r,
        "universal_constant": c_const,
        "binary_slope": binary_slope,
        "uniform_reference_constant": 2.0,
        "binary_sharp_e": e_sharp,
        "binary_sharp_p": p_sharp,
        "binary_sharp_envelope": env_at_sharp,
        "grid_min_ratio_r2": min_ratio_r2,
        "demo_r2_g049": {
            "r": 2,
            "g": g_demo,
            "e_upper_uniform_bound": e_upper_uniform,
            "e_upper_exact_binary": e_upper_exact_binary,
        },
    }
