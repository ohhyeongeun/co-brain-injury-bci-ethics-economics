"""Reproducible quantitative toy model and verification tests for:
'Multidisciplinary Care, Brain-Computer Interfaces, and Corporate Ethics Economics
in Carbon Monoxide-Induced Brain Injury' (Hyeon-Geun Oh, Cheongju University).

NOTE: All parameters are illustrative, transparent scenario values constructed for
theoretical threshold exploration (not patient-level clinical or actuarial estimates).

Usage:
    python3 simulations/verify_model.py        # Generate figures and print summary table
    python3 simulations/verify_model.py --zh   # Also draw the Chinese figures
    pytest simulations/verify_model.py         # Run analytical verification assertions
"""

from __future__ import annotations

import sys
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


# ---------------------------------------------------------------------------
# Part A: Cost-Effectiveness Model with Caregiver-Time Savings
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class AssistiveTechParams:
    name: str
    upfront_cost_usd: float          # Hardware + clinical setup / surgery
    annual_maint_cost_usd: float     # Calibration, consumables, support
    horizon_years: int               # Evaluation horizon
    discount_rate: float             # Annual discount rate (e.g., 0.03)
    annual_qaly_gain_patient: float  # Incremental patient QALY per year
    annual_qaly_gain_caregiver: float  # Incremental caregiver QALY per year
    caregiver_hours_saved_per_day: float
    caregiver_hourly_shadow_wage_usd: float


def pv_factor(rate: float, years: int) -> float:
    """Present-value annuity factor for end-of-year cash flows / QALYs."""
    if rate == 0.0:
        return float(years)
    return (1.0 - (1.0 + rate) ** (-years)) / rate


def evaluate_cea(
    params: AssistiveTechParams,
    wtp_per_qaly: float = 50_000.0,
    include_caregiver: bool = True,
) -> dict[str, float]:
    """Compute discounted incremental cost, QALYs, ICER, and INMB."""
    af = pv_factor(params.discount_rate, params.horizon_years)
    gross_cost = params.upfront_cost_usd + params.annual_maint_cost_usd * af
    annual_cg_savings = (
        params.caregiver_hours_saved_per_day * 365.0 * params.caregiver_hourly_shadow_wage_usd
        if include_caregiver
        else 0.0
    )
    net_cost = gross_cost - annual_cg_savings * af
    total_qaly = (
        params.annual_qaly_gain_patient
        + (params.annual_qaly_gain_caregiver if include_caregiver else 0.0)
    ) * af
    icer = net_cost / total_qaly if total_qaly > 0 else float("inf")
    inmb = wtp_per_qaly * total_qaly - net_cost
    return {
        "gross_cost_usd": gross_cost,
        "cg_savings_usd": annual_cg_savings * af,
        "net_cost_usd": net_cost,
        "total_qaly": total_qaly,
        "icer_usd_per_qaly": icer,
        "inmb_usd": inmb,
    }


def breakeven_upfront_cost(
    params: AssistiveTechParams,
    wtp_per_qaly: float = 50_000.0,
    include_caregiver: bool = True,
) -> float:
    """Maximum upfront cost C_0* such that INMB >= 0."""
    af = pv_factor(params.discount_rate, params.horizon_years)
    annual_cg_savings = (
        params.caregiver_hours_saved_per_day * 365.0 * params.caregiver_hourly_shadow_wage_usd
        if include_caregiver
        else 0.0
    )
    total_qaly = (
        params.annual_qaly_gain_patient
        + (params.annual_qaly_gain_caregiver if include_caregiver else 0.0)
    ) * af
    return wtp_per_qaly * total_qaly + (annual_cg_savings - params.annual_maint_cost_usd) * af


def sensitivity(params: AssistiveTechParams, wtp_per_qaly: float = 50_000.0) -> dict[str, float]:
    """Societal INMB when one assumed benefit is removed or halved, and break-even hours."""
    def inmb(**changes: float) -> float:
        return evaluate_cea(replace(params, **changes), wtp_per_qaly=wtp_per_qaly)["inmb_usd"]

    base = inmb()
    af = pv_factor(params.discount_rate, params.horizon_years)
    per_hour = af * 365.0 * params.caregiver_hourly_shadow_wage_usd
    return {
        "base": base,
        "no_caregiver_qaly": inmb(annual_qaly_gain_caregiver=0.0),
        "no_caregiver_hours": inmb(caregiver_hours_saved_per_day=0.0),
        "half_patient_qaly": inmb(annual_qaly_gain_patient=params.annual_qaly_gain_patient / 2.0),
        "breakeven_hours": params.caregiver_hours_saved_per_day - base / per_hour,
    }


DEFAULT_SCENARIOS: Tuple[AssistiveTechParams, ...] = (
    AssistiveTechParams(
        name="Open-Source AAC + IoT",
        upfront_cost_usd=1_800.0,
        annual_maint_cost_usd=400.0,
        horizon_years=5,
        discount_rate=0.03,
        annual_qaly_gain_patient=0.10,
        annual_qaly_gain_caregiver=0.04,
        caregiver_hours_saved_per_day=0.8,
        caregiver_hourly_shadow_wage_usd=15.0,
    ),
    AssistiveTechParams(
        name="Hybrid EEG + Eye-Track BCI",
        upfront_cost_usd=12_000.0,
        annual_maint_cost_usd=2_500.0,
        horizon_years=5,
        discount_rate=0.03,
        annual_qaly_gain_patient=0.15,
        annual_qaly_gain_caregiver=0.05,
        caregiver_hours_saved_per_day=1.2,
        caregiver_hourly_shadow_wage_usd=15.0,
    ),
    AssistiveTechParams(
        name="Endovascular BCI (e.g., Stentrode-class)",
        upfront_cost_usd=95_000.0,
        annual_maint_cost_usd=6_000.0,
        horizon_years=5,
        discount_rate=0.03,
        annual_qaly_gain_patient=0.26,
        annual_qaly_gain_caregiver=0.08,
        caregiver_hours_saved_per_day=2.0,
        caregiver_hourly_shadow_wage_usd=15.0,
    ),
    AssistiveTechParams(
        name="Intracortical Speech/Motor BCI",
        upfront_cost_usd=160_000.0,
        annual_maint_cost_usd=12_000.0,
        horizon_years=5,
        discount_rate=0.03,
        annual_qaly_gain_patient=0.32,
        annual_qaly_gain_caregiver=0.10,
        caregiver_hours_saved_per_day=2.4,
        caregiver_hourly_shadow_wage_usd=15.0,
    ),
)


# ---------------------------------------------------------------------------
# Part B: Spence-Style CSR Signaling Game Threshold Model
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class SignalingParams:
    reputational_gain_high: float = 10.0  # Brand, talent, ESG investor premium (B)
    audit_detection_prob: float = 0.65    # Probability ethics-washing is exposed (p)
    backlash_penalty: float = 9.0         # Penalty upon exposed ethics-washing (F)
    cost_genuine_type: float = 3.0        # Effective cost for genuinely capable firm (c_H)
    cost_opportunistic_type: float = 5.5  # Higher execution cost for low-type firm (c_L)
    cheap_talk_cost: float = 0.8          # Marketing-only "ethics-washing" cost (c_w)


def separating_signal_bounds(p: SignalingParams) -> tuple[float, float]:
    """Return (s_min, s_max) for a separating equilibrium."""
    s_min = max(0.0, (p.reputational_gain_high - p.audit_detection_prob * p.backlash_penalty) / p.cost_opportunistic_type)
    s_max = p.reputational_gain_high / p.cost_genuine_type
    return s_min, s_max


def washing_vs_credible_payoff(p: SignalingParams, audit_prob_grid: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Expected net payoff of cheap ethics-washing vs. credible open-source CSR (s*)."""
    s_star = 1.2
    payoff_washing = p.reputational_gain_high - audit_prob_grid * p.backlash_penalty - p.cheap_talk_cost
    payoff_credible_high = np.full_like(audit_prob_grid, p.reputational_gain_high - p.cost_genuine_type * s_star, dtype=float)
    return payoff_washing, payoff_credible_high


def critical_audit_probability(p: SignalingParams, s_star: float = 1.2) -> float:
    """Minimum detection probability p* where credible commitment beats ethics-washing."""
    return (p.cost_genuine_type * s_star - p.cheap_talk_cost) / p.backlash_penalty


def washing_payoff(p: SignalingParams) -> float:
    """Expected net payoff of ethics-washing at the baseline exposure probability."""
    return p.reputational_gain_high - p.audit_detection_prob * p.backlash_penalty - p.cheap_talk_cost


def washing_deterrence_probability(p: SignalingParams) -> float:
    """Exposure probability at which washing stops beating abstention (may exceed 1)."""
    return (p.reputational_gain_high - p.cheap_talk_cost) / p.backlash_penalty


def washing_deterrence_penalty(p: SignalingParams) -> float:
    """Penalty F at which washing stops beating abstention at the baseline probability."""
    return (p.reputational_gain_high - p.cheap_talk_cost) / p.audit_detection_prob


def less_capable_commitment_payoff(p: SignalingParams, s_star: float = 1.2) -> float:
    """Verifiable-commitment payoff of a less capable firm at the fixed signal."""
    return p.reputational_gain_high - p.cost_opportunistic_type * s_star


def washing_suboptimal_probability(p: SignalingParams, s_star: float = 1.2) -> float:
    """Exposure probability above which washing is worse than commitment for a less capable firm."""
    return (p.cost_opportunistic_type * s_star - p.cheap_talk_cost) / p.backlash_penalty


# ---------------------------------------------------------------------------
# Figure Generation
# ---------------------------------------------------------------------------

ZH = {
    "Open-Source AAC + IoT": "开源 AAC + 物联网",
    "Hybrid EEG + Eye-Track BCI": "混合 EEG + 眼动追踪 BCI",
    "Endovascular BCI": "血管内 BCI",
    "Intracortical Speech/Motor BCI": "皮层内言语/运动 BCI",
    "Payer Perspective (Patient QALYs only)": "支付方视角（仅患者 QALY）",
    "Societal Perspective (+ Caregiver Time & QALYs)": "社会视角（+ 照护时间与照护者 QALY）",
    "5-Year Incremental Net Monetary Benefit (USD thousands)": "五年期增量净货币效益（千美元）",
    "Illustrative 5-Year INMB at WTP = $50,000 / QALY (3% Discount Rate)": "五年期示意性 INMB（阈值 5 万美元/QALY，贴现率 3%）",
    "Cheap Ethics-Washing (low verifiable cost)": "廉价伦理洗白（可验证成本低）",
    "Credible Commitment (open-source + audited)": "可信承诺（开源 + 审计）",
    "Critical Audit Prob. p* = 0.31": "临界审计概率 p* = 0.31",
    "Third-Party Verification / Exposure Probability (p)": "第三方验证/暴露概率（p）",
    "Expected Firm Net Payoff (normalized units)": "企业期望净收益（标准化单位）",
    "CSR Signaling Game: Credible Assistive-Tech Investment vs. Ethics-Washing": "CSR 信号博弈：可信辅助技术投入与伦理洗白",
}


def generate_figures(output_dir: Path, lang: str = "en") -> None:
    """Draw both figures; lang="zh" writes *.zh.png and needs the Noto Sans CJK SC font."""
    tr = (lambda text: ZH[text]) if lang == "zh" else (lambda text: text)
    suffix = ".zh.png" if lang == "zh" else ".png"
    if lang == "zh":
        plt.rcParams["font.family"] = ["Noto Sans CJK SC", "Noto Sans CJK JP"]
        plt.rcParams["axes.unicode_minus"] = False
    output_dir.mkdir(parents=True, exist_ok=True)

    # Figure 1: Cost-Effectiveness INMB Comparison
    labels = [tr(s.name.replace(" (e.g., Stentrode-class)", "")) for s in DEFAULT_SCENARIOS]
    inmb_payer = [evaluate_cea(s, wtp_per_qaly=50_000.0, include_caregiver=False)["inmb_usd"] / 1_000.0 for s in DEFAULT_SCENARIOS]
    inmb_societal = [evaluate_cea(s, wtp_per_qaly=50_000.0, include_caregiver=True)["inmb_usd"] / 1_000.0 for s in DEFAULT_SCENARIOS]

    x = np.arange(len(labels))
    width = 0.36
    fig, ax = plt.subplots(figsize=(9.2, 4.8), dpi=200)
    ax.bar(x - width / 2, inmb_payer, width, label=tr("Payer Perspective (Patient QALYs only)"), color="#5B7C99")
    ax.bar(x + width / 2, inmb_societal, width, label=tr("Societal Perspective (+ Caregiver Time & QALYs)"), color="#2E7D6F")
    ax.axhline(0, color="#333333", linewidth=0.9, linestyle="--")
    ax.set_ylabel(tr("5-Year Incremental Net Monetary Benefit (USD thousands)"))
    ax.set_title(tr("Illustrative 5-Year INMB at WTP = $50,000 / QALY (3% Discount Rate)"))
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=12, ha="right", fontsize=9)
    ax.legend(frameon=False, loc="best")
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(output_dir / ("fig1_cea_inmb" + suffix))
    plt.close(fig)

    # Figure 2: CSR Signaling Equilibrium
    sp = SignalingParams()
    p_grid = np.linspace(0.0, 1.0, 200)
    payoff_wash, payoff_cred = washing_vs_credible_payoff(sp, p_grid)
    p_star = critical_audit_probability(sp, s_star=1.2)

    fig, ax = plt.subplots(figsize=(8.6, 4.6), dpi=200)
    ax.plot(p_grid, payoff_wash, label=tr("Cheap Ethics-Washing (low verifiable cost)"), color="#B85042", linewidth=2.2)
    ax.plot(p_grid, payoff_cred, label=tr("Credible Commitment (open-source + audited)"), color="#2E7D6F", linewidth=2.2)
    ax.axvline(p_star, color="#444444", linestyle=":", linewidth=1.4, label=tr(f"Critical Audit Prob. p* = {p_star:.2f}"))
    ax.fill_between(p_grid, payoff_wash, payoff_cred, where=(p_grid >= p_star), color="#2E7D6F", alpha=0.10)
    ax.fill_between(p_grid, payoff_wash, payoff_cred, where=(p_grid < p_star), color="#B85042", alpha=0.10)
    ax.set_xlabel(tr("Third-Party Verification / Exposure Probability (p)"))
    ax.set_ylabel(tr("Expected Firm Net Payoff (normalized units)"))
    ax.set_title(tr("CSR Signaling Game: Credible Assistive-Tech Investment vs. Ethics-Washing"))
    ax.legend(frameon=False, loc="lower left", fontsize=8.8)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(output_dir / ("fig2_signaling_equilibrium" + suffix))
    plt.close(fig)


# ---------------------------------------------------------------------------
# Pytest Assertions
# ---------------------------------------------------------------------------

def test_pv_factor_zero_rate() -> None:
    assert np.isclose(pv_factor(0.0, 5), 5.0)


def test_caregiver_inclusion_improves_inmb() -> None:
    for scenario in DEFAULT_SCENARIOS:
        payer = evaluate_cea(scenario, include_caregiver=False)
        societal = evaluate_cea(scenario, include_caregiver=True)
        assert societal["inmb_usd"] > payer["inmb_usd"]
        assert societal["total_qaly"] > payer["total_qaly"]
        assert societal["cg_savings_usd"] > 0.0


def test_opensource_aac_is_cost_effective_societal() -> None:
    aac = DEFAULT_SCENARIOS[0]
    res = evaluate_cea(aac, wtp_per_qaly=50_000.0, include_caregiver=True)
    assert res["inmb_usd"] > 0.0
    assert res["net_cost_usd"] < 0.0


def test_breakeven_cost_zero_inmb() -> None:
    for scenario in DEFAULT_SCENARIOS:
        c_star = breakeven_upfront_cost(scenario, wtp_per_qaly=50_000.0, include_caregiver=True)
        modified = AssistiveTechParams(**{**scenario.__dict__, "upfront_cost_usd": c_star})
        assert np.isclose(evaluate_cea(modified, wtp_per_qaly=50_000.0, include_caregiver=True)["inmb_usd"], 0.0, atol=1e-6)


def test_separating_equilibrium_exists() -> None:
    sp = SignalingParams()
    s_min, s_max = separating_signal_bounds(sp)
    assert s_min < s_max
    p_star = critical_audit_probability(sp, s_star=1.2)
    assert 0.0 < p_star < 1.0


def test_high_audit_probability_deters_ethics_washing() -> None:
    sp = SignalingParams()
    p_grid = np.array([0.1, 0.8])
    wash, cred = washing_vs_credible_payoff(sp, p_grid)
    assert wash[0] > cred[0]
    assert cred[1] > wash[1]


def test_endovascular_result_is_fragile() -> None:
    s = sensitivity(DEFAULT_SCENARIOS[2])
    assert s["base"] > 0.0
    assert s["no_caregiver_qaly"] < 0.0
    assert s["no_caregiver_hours"] < 0.0
    assert s["half_patient_qaly"] < 0.0
    at_breakeven = replace(DEFAULT_SCENARIOS[2], caregiver_hours_saved_per_day=s["breakeven_hours"])
    assert np.isclose(evaluate_cea(at_breakeven)["inmb_usd"], 0.0, atol=1e-6)


def test_less_capable_firm_prefers_commitment_at_baseline() -> None:
    sp = SignalingParams()
    # Three-way comparison: commitment 3.40 > washing 3.35 > abstention 0.
    assert np.isclose(less_capable_commitment_payoff(sp), 3.40)
    assert np.isclose(washing_payoff(sp), 3.35)
    assert less_capable_commitment_payoff(sp) > washing_payoff(sp) > 0.0
    # Washing becomes the worse option above p = 0.644..., already cleared at baseline.
    assert np.isclose(washing_suboptimal_probability(sp), 5.8 / 9.0)
    assert sp.audit_detection_prob > washing_suboptimal_probability(sp)
    # p >= 1.02 would only make washing loss-making outright; it is not
    # needed to change the firm's choice.
    assert washing_deterrence_probability(sp) > 1.0
    f_min = washing_deterrence_penalty(sp)
    assert np.isclose(washing_payoff(replace(sp, backlash_penalty=f_min)), 0.0, atol=1e-9)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "figures"
    generate_figures(out)
    if "--zh" in sys.argv:
        generate_figures(out, lang="zh")
    print("=== Illustrative 5-Year CEA Results (WTP = $50,000 / QALY, 3% discount) ===")
    for s in DEFAULT_SCENARIOS:
        p = evaluate_cea(s, include_caregiver=False)
        soc = evaluate_cea(s, include_caregiver=True)
        c_star = breakeven_upfront_cost(s, include_caregiver=True)
        print(
            f"- {s.name:40s} | Payer INMB: ${p['inmb_usd']:>10,.0f} | "
            f"Societal INMB: ${soc['inmb_usd']:>10,.0f} | "
            f"Societal ICER: ${soc['icer_usd_per_qaly']:>9,.0f}/QALY | "
            f"Break-even C0*: ${c_star:>10,.0f}"
        )
    sp = SignalingParams()
    s_min, s_max = separating_signal_bounds(sp)
    p_star = critical_audit_probability(sp, s_star=1.2)
    print(f"\n=== CSR Signaling Equilibrium ===")
    print(f"Costly-signal incentive interval [s_min, s_max]: [{s_min:.3f}, {s_max:.3f}]")
    print(f"Critical audit probability p*: {p_star:.3f}")
    print(f"Washing payoff at baseline p: {washing_payoff(sp):.2f}")
    print(f"Less capable firm commitment payoff: {less_capable_commitment_payoff(sp):.2f}")
    print(f"Probability above which washing is suboptimal for it: {washing_suboptimal_probability(sp):.3f}")
    print(f"Probability needed to make washing loss-making outright: {washing_deterrence_probability(sp):.3f}")
    print(f"Penalty needed to make washing loss-making at baseline p: {washing_deterrence_penalty(sp):.2f}")
    print("\n=== One-way sensitivity of societal INMB ===")
    for s in DEFAULT_SCENARIOS:
        r = sensitivity(s)
        print(f"- {s.name:40s} | " + " | ".join(f"{k}: {v:,.2f}" for k, v in r.items()))
    print(f"Saved figures to: {out}")
