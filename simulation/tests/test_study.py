"""Unit and theorem-verification tests for The Ontology of Learners."""
from __future__ import annotations

from fractions import Fraction as F
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import boundaries
import collective_repair
import finite_donor
import predictability


def test_boundaries_and_relay():
    res = boundaries.study()
    assert res["binary_profiles_checked"] == 32
    assert res["sufficiency_checks"] == 160
    assert res["subadditivity_checks"] == 800
    assert res["three_role"]["boundary"] == "ABC"
    assert res["three_role"]["a_top"] == 0.0
    assert res["three_role"]["whole_team_advantage_D_exact"] == "1/4"
    assert res["persistence"]["critical_ratio_exact"] == "27/256"
    assert abs(res["relay"]["inflection_lambda_t"] - math.log(4.0)) < 1e-12


def test_finite_donor_and_lp():
    res = finite_donor.study()
    assert res["basis_target_checks"] == 12943
    assert res["balanced_table"]["b6_k3"]["optimal_factor_exact"] == "13/3"
    assert res["balanced_table"]["b6_k3"]["weights_exact"] == ["1/6", "-5/3", "5/2"]
    assert res["balanced_table"]["b12_k4"]["optimal_factor_exact"] == "134/9"
    assert res["balanced_table"]["b12_k4"]["iid_factor_exact"] == "85/3"
    lp74 = res["lp_cases"]["b7_k4"]
    assert lp74["rows"] == 715 and lp74["cols"] == 512
    assert abs(lp74["optimal"] - 10.08333333) < 1e-5
    assert res["lp_cases"]["b6_k3"]["divisible"] is True
    assert abs(res["lp_cases"]["b6_k3"]["optimal"] - 13 / 3) < 1e-7


def test_predictability_envelope():
    res = predictability.study()
    assert res["total_mixtures_checked"] == 7389
    assert abs(res["universal_constant"] - 4 * (math.sqrt(2) - 1)) < 1e-12
    assert abs(res["demo_r2_g049"]["e_upper_uniform_bound"] - 0.0120710678) < 1e-6


def test_collective_repair_and_cut():
    res = collective_repair.study()
    assert res["kappa_table"]["4"]["kappa_exact"] == "85/3"
    assert res["role_allocation"]["split_cases_checked"] == 2465
    assert res["regeneration"]["erasure_cases_checked"] == 79438
    assert res["regeneration"]["n10_table"]["5"]["possible_sets"] == 252
    assert res["regeneration"]["n10_table"]["5"]["bits_for_sure_repair"] == 8
    assert res["regeneration"]["n10_table"]["5"]["old_order_prob_exact"] == "1/120"
    assert res["internal_repair_cut"]["rule_pairs_per_rho"] == 65536
    assert res["internal_repair_cut"]["results"]["3_5"]["cut_accuracy_exact"] == "4/5"
    assert res["internal_repair_cut"]["results"]["3_5"]["connected_accuracy_exact"] == "112/125"
