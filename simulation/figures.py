"""Publication-grade Palatino serif vector figures (6.5 in width) for The Ontology of Learners."""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

TEAL, RUST, BLUE, INK, MUTED, GRID, SOFT_TEAL = (
    "#00685f",
    "#b8431b",
    "#225ea8",
    "#191919",
    "#5c5c5c",
    "#e2e2e2",
    "#e6f4f1",
)

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Palatino", "Palatino Linotype", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "font.size": 8.5,
    "axes.titlesize": 9.0,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 8.0,
    "ytick.labelsize": 8.0,
    "text.color": INK,
    "axes.edgecolor": MUTED,
    "axes.linewidth": 0.7,
    "pdf.fonttype": 42,
    "savefig.dpi": 300,
})


def _style(ax) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, color=GRID, linewidth=0.55)
    ax.set_axisbelow(True)


def _save(fig, folder: Path, name: str) -> str:
    folder.mkdir(parents=True, exist_ok=True)
    out = folder / name
    fig.savefig(out, metadata={"CreationDate": None})
    plt.close(fig)
    return str(out.name)


def draw_relay_persistence(folder: Path, bdata: dict) -> str:
    """Figure 1: 4-link relay collective gain acceleration and mean-field persistence bifurcation."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 2.75))
    fig.subplots_adjust(left=0.095, right=0.985, top=0.88, bottom=0.19, wspace=0.30)

    t = np.linspace(0.0, 5.0, 400)
    inflect = math.log(4.0)
    gain_intact = 0.5 * (1.0 - np.exp(-t)) ** 4

    _style(ax1)
    ax1.axvspan(0.0, inflect, color=SOFT_TEAL, zorder=0)
    ax1.axvline(inflect, color=TEAL, ls=":", lw=1.0, zorder=1)
    ax1.plot(t, np.full_like(t, 0.5), color=INK, ls="--", lw=1.3)
    ax1.plot(t, gain_intact, color=TEAL, lw=1.8)
    ax1.plot(t, np.zeros_like(t), color=RUST, lw=1.6)
    ax1.text(0.14, 0.42, "Positive\ncurvature", fontsize=7.6, color=TEAL, va="top")
    ax1.text(3.2, 0.515, "Direct local example", ha="center", color=INK, fontsize=7.6)
    ax1.text(3.45, 0.30, "Intact relay", color=TEAL, fontsize=8.0, ha="center",
             bbox=dict(fc="white", ec="none", pad=1.0))
    ax1.text(4.85, 0.025, "Any proper split", color=RUST, fontsize=7.6, ha="right")
    ax1.set_xlim(0.0, 5.0)
    ax1.set_ylim(-0.025, 0.555)
    ax1.set_xticks([0, 1, 2, 3, 4, 5])
    ax1.set_yticks([0.0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax1.set_xlabel(r"practice time $\lambda t$")
    ax1.set_ylabel("accuracy gain")
    ax1.set_title("A. Collective acceleration in a 4-link relay", loc="left")

    p = np.linspace(0.0, 1.0, 400)
    r_lo = 0.08
    r_hi = 0.13
    r_crit = 27.0 / 256.0
    dp_lo = (1.0 - p) * (p ** 4) - r_lo * p
    dp_hi = (1.0 - p) * (p ** 4) - r_hi * p
    dp_cr = (1.0 - p) * (p ** 4) - r_crit * p

    _style(ax2)
    ax2.axhline(0.0, color=INK, lw=0.75)
    ax2.plot(p, dp_lo, color=TEAL, lw=1.7, label=r"$\delta/\alpha = 0.08$")
    ax2.plot(p, dp_cr, color=MUTED, ls=":", lw=1.15, label=r"$\delta/\alpha = 27/256$")
    ax2.plot(p, dp_hi, color=RUST, ls="--", lw=1.5, label=r"$\delta/\alpha = 0.13$")
    u_root = bdata["persistence"]["ratio_008"]["unstable_root"]
    s_root = bdata["persistence"]["ratio_008"]["stable_root"]
    ax2.plot([u_root], [0.0], marker="o", ms=5.0, mfc="white", mec=TEAL, mew=1.2, zorder=5)
    ax2.plot([s_root], [0.0], marker="o", ms=5.0, mfc=TEAL, mec=TEAL, zorder=5)
    ax2.annotate(
        "Unstable",
        xy=(u_root, 0.0),
        xytext=(0.14, 0.017),
        fontsize=7.6,
        color=TEAL,
        arrowprops=dict(arrowstyle="->", lw=0.7, color=TEAL),
    )
    ax2.annotate(
        "Stable",
        xy=(s_root, 0.0),
        xytext=(0.74, -0.052),
        fontsize=7.6,
        color=TEAL,
        arrowprops=dict(arrowstyle="->", lw=0.7, color=TEAL),
    )
    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(-0.14, 0.036)
    ax2.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax2.set_yticks([-0.12, -0.08, -0.04, 0.0])
    ax2.set_xlabel("link synchronization $p$")
    ax2.set_ylabel(r"drift $(\mathrm{d}p/\mathrm{d}t)/\alpha$")
    ax2.set_title("B. Mean-field persistence threshold ($m=4$)", loc="left")
    ax2.legend(frameon=False, loc="lower left", fontsize=7.4)

    return _save(fig, folder, "relay_persistence.pdf")


def draw_donor_predictability(folder: Path, fdata: dict, pdata: dict) -> str:
    """Figure 2: Finite-donor amplification bounds + divisibility minima and sharp binary predictability envelope."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 2.8))
    fig.subplots_adjust(left=0.095, right=0.985, top=0.88, bottom=0.19, wspace=0.30)

    # Panel A: k = 3 error amplification across target blocks b = 4..18.
    pts = [pt for pt in fdata["curves"]["k3"]["points"] if pt["b"] <= 18]
    bs = [pt["b"] for pt in pts]
    lows = [pt["lower"] for pt in pts]
    upps = [pt["upper"] for pt in pts]
    divs = [pt["b"] for pt in pts if pt["divisible"]]
    div_vals = [pt["lower"] for pt in pts if pt["divisible"]]
    lp_bs = [4, 5, 6, 7]
    lp_opts = [fdata["lp_cases"][f"b{b}_k3"]["optimal"] for b in lp_bs]

    _style(ax1)
    ax1.axhline(9.0, color=MUTED, ls=":", lw=1.1, label=r"iid ceiling $A_3(0)=9$")
    ax1.step(bs, upps, where="post", color=RUST, ls="--", lw=1.35, label=r"padded upper $A_3(1/B)$")
    ax1.plot(bs, lows, color=TEAL, lw=1.6, label=r"lower bound $A_3(1/b)$")
    ax1.plot(lp_bs, lp_opts, "s", color=BLUE, ms=4.5, zorder=5, label=r"exact LP $K(\rho,3)$")
    ax1.plot(divs, div_vals, "o", color=TEAL, mfc="white", mec=TEAL, mew=1.3, ms=6.2, zorder=6,
             label=r"exact hit ($6 \mid b$)")
    ax1.set_xlim(3.5, 18.5)
    ax1.set_ylim(2.0, 9.6)
    ax1.set_xticks([4, 6, 8, 10, 12, 14, 16, 18])
    ax1.set_yticks([2, 4, 6, 8, 9])
    ax1.set_xlabel("target blocks $b$ ($k=3$ donors)")
    ax1.set_ylabel("error factor")
    ax1.set_title("A. Finite-donor amplification ($M_3 = 6$)", loc="left")
    ax1.legend(frameon=False, loc="lower right", fontsize=7.0, ncol=1)

    # Panel B: Sharp binary predictability envelope vs uniform-reference line.
    e_grid = np.linspace(0.0, 0.5, 400)
    env = np.where(e_grid <= 1.0 / 3.0, e_grid - 0.5 * e_grid**2, 0.5 - 2.0 * e_grid + 4.0 * e_grid**2)
    unif_bound = 2.0 * (math.sqrt(2.0) - 1.0) * e_grid
    rioul_line = e_grid
    e_star = pdata["binary_sharp_e"]
    v_star = pdata["binary_sharp_envelope"]

    _style(ax2)
    ax2.fill_between(e_grid, env, 0.52, color=SOFT_TEAL, alpha=0.6, zorder=0)
    ax2.plot(e_grid, rioul_line, color=MUTED, ls=":", lw=1.2, label=r"uniform-prior line $e$")
    ax2.plot(e_grid, env, color=TEAL, lw=1.75, label="exact binary envelope")
    ax2.plot(e_grid, unif_bound, color=RUST, ls="--", lw=1.45, label=r"sharp linear $2(\sqrt{2}-1)e$")
    ax2.plot([e_star], [v_star], "o", color=RUST, ms=4.8, zorder=6)
    ax2.annotate(
        r"$e_* = 1/(2\sqrt{2})$",
        xy=(e_star, v_star),
        xytext=(0.24, 0.13),
        fontsize=7.4,
        color=RUST,
        arrowprops=dict(arrowstyle="->", lw=0.7, color=RUST),
    )
    ax2.set_xlim(0.0, 0.5)
    ax2.set_ylim(0.0, 0.52)
    ax2.set_xticks([0.0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax2.set_yticks([0.0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax2.set_xlabel("minimum prediction error $e$")
    ax2.set_ylabel(r"split-penalty deficit $1/2 - g$")
    ax2.set_title("B. Binary predictability envelope ($r=2$)", loc="left")
    ax2.legend(frameon=False, loc="upper left", fontsize=7.0)

    return _save(fig, folder, "donor_predictability.pdf")


def draw_regeneration_parity(folder: Path, cdata: dict) -> str:
    """Figure 3: Functional regeneration vs historical continuity (n=10) and even-n parity collective norm."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 2.8))
    fig.subplots_adjust(left=0.085, right=0.985, top=0.88, bottom=0.19, wspace=0.58)

    # Panel A: n=10 regeneration bits (left axis) vs historical identity cap 1/r! (right log axis).
    rs = list(range(1, 11))
    bits = [cdata["regeneration"]["n10_table"][str(r)]["bits_for_sure_repair"] for r in rs]
    odds = [cdata["regeneration"]["n10_table"][str(r)]["old_order_prob"] for r in rs]

    _style(ax1)
    ax1.bar(rs, bits, width=0.58, color=SOFT_TEAL, edgecolor=TEAL, linewidth=1.0, zorder=2, label="repair bits")
    ax1.set_xlim(0.3, 10.7)
    ax1.set_ylim(0, 9.8)
    ax1.set_xticks(rs)
    ax1.set_yticks([0, 2, 4, 6, 8])
    ax1.set_xlabel("erased roles $r$ (out of $n=10$)")
    ax1.set_ylabel("fixed-length repair bits", color=TEAL)
    ax1.tick_params(axis="y", colors=TEAL)
    ax1.set_title("A. Functional repair vs. prior identity", loc="left")

    ax1_r = ax1.twinx()
    ax1_r.spines["top"].set_visible(False)
    ax1_r.spines["right"].set_color(RUST)
    ax1_r.spines["right"].set_linewidth(0.7)
    ax1_r.semilogy(rs, odds, color=RUST, lw=1.6, marker="o", ms=3.8, zorder=5)
    ax1_r.set_ylim(1e-7, 2.0)
    ax1_r.set_yticks([1e-6, 1e-4, 1e-2, 1.0])
    ax1_r.set_ylabel("old-order cap $1/r!$", color=RUST, labelpad=3)
    ax1_r.tick_params(axis="y", colors=RUST)
    ax1.annotate(
        "8 bits,\n1/120 odds",
        xy=(5, 8.0),
        xytext=(6.2, 8.2),
        fontsize=7.2,
        color=INK,
        arrowprops=dict(arrowstyle="->", lw=0.7, color=INK),
    )

    # Panel B: Even-n parity collective signed norm max_h C(P_h) = 1 + 2^(n-1) rho.
    ns = np.array([2, 4, 6, 8, 10])
    _style(ax2)
    for rho, col, ls, lab in [
        (1.0, TEAL, "-", r"$\rho = 1.0$"),
        (0.6, BLUE, "--", r"$\rho = 0.6$"),
        (0.2, RUST, "-.", r"$\rho = 0.2$"),
    ]:
        vals = 1.0 + (2.0 ** (ns - 1)) * rho
        ax2.semilogy(ns, vals, color=col, ls=ls, lw=1.6, marker="o", ms=4.0, label=lab)
    ax2.axhline(1.0, color=MUTED, ls=":", lw=1.0, label="proper subgroup / pooled")
    ax2.set_xlim(1.5, 10.5)
    ax2.set_ylim(0.75, 2500.0)
    ax2.set_xticks([2, 4, 6, 8, 10])
    ax2.set_xlabel("collective size $n$ (even)")
    ax2.set_ylabel(r"signed norm $\max_h \mathcal{C}(P_h)$")
    ax2.set_title("B. Subgroup-invisible parity norm", loc="left")
    ax2.legend(frameon=True, facecolor="white", edgecolor="none", framealpha=0.85, loc="upper left", fontsize=6.9)

    return _save(fig, folder, "regeneration_parity.pdf")


def draw_internal_repair_cut(folder: Path, cdata: dict) -> str:
    """Figure 4: Three-track connected majority repair vs. sharp cut ceiling across reliability rho."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 2.75))
    fig.subplots_adjust(left=0.095, right=0.985, top=0.88, bottom=0.19, wspace=0.30)

    rhos = np.linspace(0.0, 1.0, 300)
    cut_acc = 0.5 * (1.0 + rhos) * 100.0
    conn_acc = 0.5 * (1.0 + 0.5 * (3.0 * rhos - rhos**3)) * 100.0
    adv = conn_acc - cut_acc

    cut_res = cdata["internal_repair_cut"]["results"]
    v_rhos = [v["rho"] for v in cut_res.values()]
    v_cut = [v["cut_accuracy"] * 100.0 for v in cut_res.values()]
    v_conn = [v["connected_accuracy"] * 100.0 for v in cut_res.values()]
    v_adv = [v["accuracy_advantage"] * 100.0 for v in cut_res.values()]

    _style(ax1)
    ax1.fill_between(rhos, cut_acc, conn_acc, color=SOFT_TEAL, zorder=0)
    ax1.plot(rhos, conn_acc, color=TEAL, lw=1.8, label="connected majority repair")
    ax1.plot(rhos, cut_acc, color=RUST, ls="--", lw=1.5, label="best separated cut")
    ax1.plot(v_rhos, v_conn, "o", color=TEAL, ms=4.5, zorder=5)
    ax1.plot(v_rhos, v_cut, "s", color=RUST, ms=4.2, zorder=5)
    ax1.annotate(
        "89.6% vs. 80.0%\n($\\rho=0.6$)",
        xy=(0.6, 89.6),
        xytext=(0.17, 90.0),
        fontsize=7.3,
        color=INK,
        bbox=dict(fc="white", ec="none", pad=1.0),
        arrowprops=dict(arrowstyle="->", lw=0.7, color=INK),
    )
    ax1.set_xlim(0.0, 1.0)
    ax1.set_ylim(48.0, 102.0)
    ax1.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax1.set_yticks([50, 60, 70, 80, 90, 100])
    ax1.set_xlabel(r"single-track reliability $\rho$")
    ax1.set_ylabel("delayed accuracy (%)")
    ax1.set_title("A. Connected repair vs. cut ceiling", loc="left")
    ax1.legend(frameon=False, loc="lower right", fontsize=7.2)

    _style(ax2)
    ax2.plot(rhos, adv, color=BLUE, lw=1.8)
    ax2.plot(v_rhos, v_adv, "o", color=BLUE, ms=4.4, zorder=5)
    peak_rho = cdata["internal_repair_cut"]["peak_advantage_rho"]
    peak_adv = cdata["internal_repair_cut"]["peak_accuracy_advantage"] * 100.0
    ax2.plot([peak_rho], [peak_adv], marker="D", color=RUST, ms=4.6, zorder=6)
    ax2.annotate(
        f"peak {peak_adv:.2f} pp\nat $\\rho = 1/\\sqrt{{3}}$",
        xy=(peak_rho, peak_adv),
        xytext=(0.08, 8.7),
        fontsize=7.3,
        color=RUST,
        bbox=dict(fc="white", ec="none", pad=1.0),
        arrowprops=dict(arrowstyle="->", lw=0.7, color=RUST),
    )
    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(-0.3, 11.2)
    ax2.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax2.set_yticks([0, 2, 4, 6, 8, 10])
    ax2.set_xlabel(r"single-track reliability $\rho$")
    ax2.set_ylabel("accuracy advantage (percentage points)")
    ax2.set_title(r"B. Gain above any cut: $(\rho-\rho^3)/4$", loc="left")

    return _save(fig, folder, "internal_repair_cut.pdf")


def draw_all(folder: Path, bdata: dict, fdata: dict, pdata: dict, cdata: dict) -> dict:
    return {
        "relay_persistence": draw_relay_persistence(folder, bdata),
        "donor_predictability": draw_donor_predictability(folder, fdata, pdata),
        "regeneration_parity": draw_regeneration_parity(folder, cdata),
        "internal_repair_cut": draw_internal_repair_cut(folder, cdata),
    }
