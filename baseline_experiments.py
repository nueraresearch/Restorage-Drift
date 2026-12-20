#!/usr/bin/env python3
"""Deterministic matched ablations for the Section 5 recursion.

Run:
    python baseline_experiments.py
    python baseline_experiments.py --check

The script keeps the legacy pathway contrasts and adds a five-configuration
matched ablation: full model, power update without the floor, fixed-k removal,
evidence-threshold removal without the floor, and the full model with varied
starting records that share the same post-initial-removal support.

This is a transparent implementation of the manuscript's stated update order:
(1) compute A_n from K_n and E_n;
(2) apply the relative-mass deletion rule to S_n on A_n;
(3) update evidence for candidates retained in K_{n+1};
(4) form A_{n+1} using the strict E > epsilon rule;
(5) reconstruct S_{n+1} on A_{n+1}.

The cases are deliberately constructed demonstrations, not fitted parameters,
empirical estimates, stochastic replications, or evidence for the model's
psychological adequacy.
"""
from __future__ import annotations

import argparse
import json
from typing import Any

NAMES = ("A", "B", "C", "D")
PRIOR = (0.25, 0.30, 0.25, 0.20)
INITIAL_STATE = (0.60, 0.16, 0.14, 0.10)
INITIAL_EVIDENCE = (1.0, 1.0, 1.0, 1.0)
ALPHA = 0.5
BETA = 0.3
EPSILON = 0.2
HORIZON = 40

# Five-configuration matched ablation settings.
ABLATION_THETA = 0.80
ABLATION_INITIAL_STATE = (0.27, 0.26, 0.25, 0.22)
ABLATION_VARIED_STATE = (0.25, 0.25, 0.25, 0.25)
FIXED_K = 3
EVIDENCE_RETENTION = (1.0, 0.80, 1.0, 1.0)

# Small parameter grid for the five-configuration matched ablation.
GRID_PRIOR = (0.22, 0.40, 0.23, 0.15)
GRID_THETAS = (0.65, 0.68)
GRID_ALPHAS = (0.45, 0.50)
GRID_BETAS = (0.25, 0.30)


def simulate(*, theta: float, retention: tuple[float, ...],
             floor_enabled: bool, horizon: int = HORIZON,
             initial_state: tuple[float, ...] | None = None,
             fixed_k: int | None = None,
             prior: tuple[float, ...] | None = None,
             alpha: float | None = None,
             beta: float | None = None) -> dict[str, Any]:
    """Run one deterministic trajectory and retain event provenance."""
    base_prior = PRIOR if prior is None else prior
    base_state = INITIAL_STATE if initial_state is None else initial_state
    base_alpha = ALPHA if alpha is None else alpha
    base_beta = BETA if beta is None else beta
    if not (len(base_prior) == len(base_state) == len(retention)):
        raise ValueError("prior, state and retention vectors must have equal length")
    if any(v <= 0 for v in base_prior) or any(v <= 0 for v in base_state):
        raise ValueError("this experiment requires positive prior and initial state")
    if abs(sum(base_prior) - 1.0) > 1e-12 or abs(sum(base_state) - 1.0) > 1e-12:
        raise ValueError("prior and initial state must each sum to one")
    if any(not (0.0 < r <= 1.0) for r in retention):
        raise ValueError("retention factors must lie in (0, 1]")
    if not (0.0 < theta < 1.0):
        raise ValueError("theta must lie in (0, 1)")
    if not (0.0 < base_alpha < 1.0):
        raise ValueError("alpha must lie in (0, 1)")
    if base_beta <= 0:
        raise ValueError("beta must be positive")
    if horizon < 1:
        raise ValueError("horizon must be positive")
    if fixed_k is not None:
        if floor_enabled:
            raise ValueError("fixed_k and floor_enabled are alternative removal rules")
        if not (1 <= fixed_k < len(NAMES)):
            raise ValueError("fixed_k must lie between 1 and the number of candidates minus one")

    k = set(range(len(NAMES)))
    evidence = list(INITIAL_EVIDENCE)
    state = list(base_state)
    first_direct: dict[str, int] = {}
    first_evidence: dict[str, int] = {}
    b_support: list[str] | None = None
    trajectory: list[dict[str, Any]] = []

    for n in range(horizon):
        active = [i for i in range(len(NAMES)) if i in k and evidence[i] > EPSILON]
        if not active:
            break

        leader_mass = max(state[i] for i in active)
        if n == 0 and floor_enabled:
            # B = A_N^+: candidates that clear the relative floor when removal
            # first reads the state. The record can change B; comparisons of
            # terminal membership hold B fixed.
            b_support = [
                NAMES[i] for i in active
                if state[i] >= theta * leader_mass
            ]
        if fixed_k is not None:
            ranked = sorted(active, key=lambda i: (-state[i], i))
            keep = set(ranked[:fixed_k])
            removed = [i for i in active if n == 0 and i not in keep]
        else:
            removed = [
                i for i in active
                if floor_enabled and state[i] < theta * leader_mass
            ]
        for i in removed:
            first_direct.setdefault(NAMES[i], n)
        k.difference_update(removed)

        evidence_before = list(evidence)
        for i in k:
            evidence[i] *= retention[i]

        next_active = [
            i for i in range(len(NAMES)) if i in k and evidence[i] > EPSILON
        ]
        for i in k:
            if evidence_before[i] > EPSILON and evidence[i] <= EPSILON:
                first_evidence.setdefault(NAMES[i], n + 1)

        if not next_active:
            trajectory.append({
                "cycle": n + 1,
                "active": [],
                "directly_removed_this_transition": [NAMES[i] for i in removed],
                "state": [0.0] * len(NAMES),
                "evidence": evidence[:],
            })
            break

        weights = {
            i: (state[i] ** base_alpha) * (base_prior[i] ** base_beta)
            for i in next_active
        }
        normalizer = sum(weights.values())
        next_state = [
            weights[i] / normalizer if i in weights else 0.0
            for i in range(len(NAMES))
        ]
        state = next_state
        trajectory.append({
            "cycle": n + 1,
            "active": [NAMES[i] for i in next_active],
            "directly_removed_this_transition": [NAMES[i] for i in removed],
            "state": state[:],
            "evidence": evidence[:],
        })

    terminal = [
        NAMES[i] for i in range(len(NAMES))
        if i in k and evidence[i] > EPSILON
    ]
    exponent = base_beta / (1.0 - base_alpha)
    limit_weights = {
        i: base_prior[i] ** exponent
        for i in range(len(NAMES))
        if i in k and evidence[i] > EPSILON
    }
    limit_sum = sum(limit_weights.values())
    analytic_limit = [
        limit_weights[i] / limit_sum if i in limit_weights else 0.0
        for i in range(len(NAMES))
    ]
    return {
        "theta": theta,
        "floor_enabled": floor_enabled,
        "fixed_k": fixed_k,
        "initial_state": list(base_state),
        "B_post_initial_removal_support": b_support,
        "prior": list(base_prior),
        "retention": list(retention),
        "alpha": base_alpha,
        "beta": base_beta,
        "epsilon": EPSILON,
        "horizon": horizon,
        "first_direct_removal_cycle": first_direct,
        "first_evidence_unavailability_cycle": first_evidence,
        "terminal_active_set": terminal,
        "terminal_state": state[:],
        "analytic_limit": analytic_limit,
        "terminal_evidence": evidence[:],
        "trajectory": trajectory,
    }


def summary(result: dict[str, Any]) -> dict[str, Any]:
    """Report terminal support separately from the cycles that removed candidates."""
    terminal = result["terminal_state"]
    limit = result["analytic_limit"]
    return {
        "B_post_initial_removal_support": result["B_post_initial_removal_support"],
        "terminal_support": result["terminal_active_set"],
        "direct_removal_cycles": result["first_direct_removal_cycle"],
        "evidence_unavailability_cycles": result["first_evidence_unavailability_cycle"],
        "horizon": result["horizon"],
        "terminal_state": terminal,
        "analytic_limit": limit,
        "terminal_vs_limit_tv": 0.5 * sum(abs(a - b) for a, b in zip(terminal, limit)),
        "terminal_vs_limit_max_abs": max(abs(a - b) for a, b in zip(terminal, limit)),
    }


def rounded(value: Any, digits: int = 12) -> Any:
    """Round floats only for JSON display; keep internal calculations unrounded."""
    if isinstance(value, float):
        if value != 0.0 and abs(value) < 10 ** (-digits):
            return float(f"{value:.6e}")
        return round(value, digits)
    if isinstance(value, dict):
        return {key: rounded(item, digits) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [rounded(item, digits) for item in value]
    return value


def analytic_terminal_support(support_B: list[str] | None,
                              prior: tuple[float, ...],
                              theta: float, alpha: float, beta: float) -> list[str]:
    """Compute the Proposition 4 terminal support from B, prior and parameters."""
    if not support_B:
        return []
    p_star = max(prior[NAMES.index(name)] for name in support_B)
    cutoff = theta ** ((1.0 - alpha) / beta) * p_star
    return [
        name for name in NAMES
        if name in support_B and prior[NAMES.index(name)] >= cutoff
    ]


def five_configuration_summaries(theta: float, alpha: float, beta: float,
                                 prior: tuple[float, ...] | None = None,
                                 full_state: tuple[float, ...] = ABLATION_INITIAL_STATE,
                                 varied_state: tuple[float, ...] = ABLATION_VARIED_STATE) -> dict[str, Any]:
    """Run the five matched configurations and return their summaries."""
    p = GRID_PRIOR if prior is None else prior
    common = {"theta": theta, "alpha": alpha, "beta": beta, "prior": p}
    full_model = simulate(retention=(1.0, 1.0, 1.0, 1.0),
                          floor_enabled=True, initial_state=full_state, **common)
    power_no_floor = simulate(retention=(1.0, 1.0, 1.0, 1.0),
                              floor_enabled=False, initial_state=full_state, **common)
    fixed_k = simulate(retention=(1.0, 1.0, 1.0, 1.0),
                       floor_enabled=False, initial_state=full_state,
                       fixed_k=FIXED_K, **common)
    evidence_no_floor = simulate(retention=EVIDENCE_RETENTION,
                                 floor_enabled=False, initial_state=full_state,
                                 **common)
    varied_record = simulate(retention=(1.0, 1.0, 1.0, 1.0),
                             floor_enabled=True, initial_state=varied_state, **common)
    return {
        "1_full_model": summary(full_model),
        "2_power_without_floor": summary(power_no_floor),
        "3_fixed_k_removal": summary(fixed_k),
        "4_evidence_without_floor": summary(evidence_no_floor),
        "5_full_varied_record": summary(varied_record),
    }


def experiments() -> dict[str, Any]:
    # Contrast 1: evidence pathway. theta is deliberately low enough that the
    # direct-removal rule does not delete any candidate in this trajectory.
    evidence_full = simulate(
        theta=0.10, retention=(1.0, 0.80, 1.0, 1.0), floor_enabled=True
    )
    evidence_held = simulate(
        theta=0.10, retention=(1.0, 1.0, 1.0, 1.0), floor_enabled=True
    )
    evidence_no_floor = simulate(
        theta=0.10, retention=(1.0, 0.80, 1.0, 1.0), floor_enabled=False
    )

    # Contrast 2: relative-mass floor. Evidence is held constant so any
    # availability loss in the floor-enabled arm is attributable to D_n.
    floor_full = simulate(
        theta=0.20, retention=(1.0, 1.0, 1.0, 1.0), floor_enabled=True
    )
    floor_disabled = simulate(
        theta=0.20, retention=(1.0, 1.0, 1.0, 1.0), floor_enabled=False
    )

    # Five-configuration matched ablation. Configurations 1-3 and 5 hold
    # evidence constant to isolate the removal rule; configuration 4 varies
    # only evidence retention with the floor disabled.
    full_model = simulate(
        theta=ABLATION_THETA, retention=(1.0, 1.0, 1.0, 1.0),
        floor_enabled=True, initial_state=ABLATION_INITIAL_STATE,
    )
    power_no_floor = simulate(
        theta=ABLATION_THETA, retention=(1.0, 1.0, 1.0, 1.0),
        floor_enabled=False, initial_state=ABLATION_INITIAL_STATE,
    )
    fixed_k = simulate(
        theta=ABLATION_THETA, retention=(1.0, 1.0, 1.0, 1.0),
        floor_enabled=False, initial_state=ABLATION_INITIAL_STATE,
        fixed_k=FIXED_K,
    )
    evidence_no_floor = simulate(
        theta=ABLATION_THETA, retention=EVIDENCE_RETENTION,
        floor_enabled=False, initial_state=ABLATION_INITIAL_STATE,
    )
    varied_record = simulate(
        theta=ABLATION_THETA, retention=(1.0, 1.0, 1.0, 1.0),
        floor_enabled=True, initial_state=ABLATION_VARIED_STATE,
    )
    ablation_configs = {
        "1_full_model": {
            "description": "Relative-mass floor plus power update; evidence held constant.",
            "summary": summary(full_model), "result": full_model,
        },
        "2_power_without_floor": {
            "description": "Power update with no removal floor and evidence held constant.",
            "summary": summary(power_no_floor), "result": power_no_floor,
        },
        "3_fixed_k_removal": {
            "description": "Outcome-matched illustrative comparator: one top-k selection at cycle 0 followed by the power update; evidence held constant.",
            "summary": summary(fixed_k), "result": fixed_k,
        },
        "4_evidence_without_floor": {
            "description": "Evidence-threshold removal only, with the relative floor disabled.",
            "summary": summary(evidence_no_floor), "result": evidence_no_floor,
        },
        "5_full_varied_record": {
            "description": "Full model with a different starting record that clears the same initial floor support.",
            "summary": summary(varied_record), "result": varied_record,
        },
    }
    return {
        "design": {
            "candidate_names": list(NAMES),
            "prior": list(PRIOR),
            "initial_state": list(INITIAL_STATE),
            "initial_evidence": list(INITIAL_EVIDENCE),
            "alpha": ALPHA,
            "beta": BETA,
            "epsilon": EPSILON,
            "horizon": HORIZON,
            "stochasticity": "none",
            "parameter_status": "illustrative, deliberately selected",
        },
        "evidence_pathway_contrast": {
            "full_model": evidence_full,
            "evidence_held_ablation": evidence_held,
            "no_floor_control": evidence_no_floor,
        },
        "removal_floor_contrast": {
            "full_model": floor_full,
            "floor_disabled_ablation": floor_disabled,
        },
        "matched_five_configuration_ablation": {
            "settings": {
                "theta": ABLATION_THETA,
                "initial_state_full": list(ABLATION_INITIAL_STATE),
                "initial_state_varied": list(ABLATION_VARIED_STATE),
                "fixed_k": FIXED_K,
                "evidence_retention": list(EVIDENCE_RETENTION),
            },
            "configurations": ablation_configs,
        },
        "matched_five_configuration_grid": {
            "settings": {
                "prior": list(GRID_PRIOR),
                "theta_values": list(GRID_THETAS),
                "alpha_values": list(GRID_ALPHAS),
                "beta_values": list(GRID_BETAS),
                "initial_state_full": list(ABLATION_INITIAL_STATE),
                "initial_state_varied": list(ABLATION_VARIED_STATE),
                "fixed_k": FIXED_K,
                "evidence_retention": list(EVIDENCE_RETENTION),
            },
            "points": [
                {
                    "theta": theta,
                    "alpha": alpha,
                    "beta": beta,
                    "configurations": five_configuration_summaries(theta, alpha, beta),
                }
                for theta in GRID_THETAS
                for alpha in GRID_ALPHAS
                for beta in GRID_BETAS
            ],
        },
    }


def check_terminal_distribution(tag: str, s: dict[str, Any], errors: list[str]) -> None:
    """Check normalization and agreement with the analytic Proposition 3 limit."""
    terminal = s["terminal_state"]
    limit = s["analytic_limit"]
    if len(terminal) != len(NAMES) or len(limit) != len(NAMES):
        errors.append(f"{tag}: terminal vector length mismatch")
        return
    if any(v < 0 for v in terminal) or any(v < 0 for v in limit):
        errors.append(f"{tag}: negative terminal mass")
    if abs(sum(terminal) - 1.0) > 1e-9:
        errors.append(f"{tag}: terminal state is not normalized")
    if abs(sum(limit) - 1.0) > 1e-9:
        errors.append(f"{tag}: analytic limit is not normalized")
    if max(abs(a - b) for a, b in zip(terminal, limit)) > 1e-9:
        errors.append(f"{tag}: terminal state differs from analytic limit")


def check(results: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    ev = results["evidence_pathway_contrast"]
    full = ev["full_model"]
    held = ev["evidence_held_ablation"]
    no_floor = ev["no_floor_control"]

    if full["first_evidence_unavailability_cycle"] != {"B": 8}:
        errors.append("evidence arm must make B unavailable at cycle 8")
    if full["first_direct_removal_cycle"]:
        errors.append("evidence demonstration must have no direct removals")
    if held["first_evidence_unavailability_cycle"]:
        errors.append("held-evidence ablation must have no evidence crossing")
    if full["terminal_active_set"] != ["A", "C", "D"]:
        errors.append("full evidence arm terminal support mismatch")
    if held["terminal_active_set"] != ["A", "B", "C", "D"]:
        errors.append("held-evidence terminal support mismatch")
    if no_floor["terminal_active_set"] != full["terminal_active_set"]:
        errors.append("with floor inactive in this contrast, evidence result should match")

    fl = results["removal_floor_contrast"]
    floor = fl["full_model"]
    disabled = fl["floor_disabled_ablation"]
    if floor["first_direct_removal_cycle"] != {"D": 0}:
        errors.append("floor arm must directly remove D at cycle 0")
    if floor["first_evidence_unavailability_cycle"]:
        errors.append("floor contrast must have no evidence crossings")
    if floor["terminal_active_set"] != ["A", "B", "C"]:
        errors.append("floor-enabled terminal support mismatch")
    if disabled["terminal_active_set"] != ["A", "B", "C", "D"]:
        errors.append("floor-disabled support must retain all candidates")
    if disabled["first_direct_removal_cycle"]:
        errors.append("floor-disabled ablation must have no direct removals")

    ab = results["matched_five_configuration_ablation"]["configurations"]
    expected = {
        "1_full_model": (["A", "B", "C"], {"D": 2}, {}, ["A", "B", "C", "D"]),
        "2_power_without_floor": (["A", "B", "C", "D"], {}, {}, None),
        "3_fixed_k_removal": (["A", "B", "C"], {"D": 0}, {}, None),
        "4_evidence_without_floor": (["A", "C", "D"], {}, {"B": 8}, None),
        "5_full_varied_record": (["A", "B", "C"], {"D": 4}, {}, ["A", "B", "C", "D"]),
    }
    for name, (terminal, direct, evidence_cycle, b_support) in expected.items():
        got = ab[name]["summary"]
        if got["terminal_support"] != terminal:
            errors.append(f"{name}: terminal support mismatch")
        if got["direct_removal_cycles"] != direct:
            errors.append(f"{name}: direct removal cycles mismatch")
        if got["evidence_unavailability_cycles"] != evidence_cycle:
            errors.append(f"{name}: evidence unavailability cycles mismatch")
        if got["B_post_initial_removal_support"] != b_support:
            errors.append(f"{name}: post-initial-removal support mismatch")
        check_terminal_distribution(f"ablation {name}", got, errors)
    full_summary = ab["1_full_model"]["summary"]
    fixed_summary = ab["3_fixed_k_removal"]["summary"]
    varied_summary = ab["5_full_varied_record"]["summary"]
    if full_summary["terminal_support"] != fixed_summary["terminal_support"]:
        errors.append("full and fixed-k configurations should share terminal support")
    if full_summary["direct_removal_cycles"] == fixed_summary["direct_removal_cycles"]:
        errors.append("full and fixed-k configurations should differ in removal cycle")
    if full_summary["terminal_support"] != varied_summary["terminal_support"]:
        errors.append("varied starting record should preserve terminal support")
    if full_summary["direct_removal_cycles"] == varied_summary["direct_removal_cycles"]:
        errors.append("varied starting record should change removal timing")
    if full_summary["B_post_initial_removal_support"] != varied_summary["B_post_initial_removal_support"]:
        errors.append("varied starting record should share the post-initial-removal support")
    if max(abs(a - b) for a, b in zip(full_summary["terminal_state"],
                                      varied_summary["terminal_state"])) > 1e-9:
        errors.append("varied starting record should converge to the same terminal state")
    for label, config_summary in (("1_full_model", full_summary),
                                  ("5_full_varied_record", varied_summary)):
        predicted = analytic_terminal_support(
            config_summary["B_post_initial_removal_support"],
            PRIOR, ABLATION_THETA, ALPHA, BETA)
        if config_summary["terminal_support"] != predicted:
            errors.append(f"ablation {label}: terminal support differs from analytic cutoff")

    grid = results["matched_five_configuration_grid"]
    expected_points = len(GRID_THETAS) * len(GRID_ALPHAS) * len(GRID_BETAS)
    if len(grid["points"]) != expected_points:
        errors.append(f"grid should contain {expected_points} points")
    for point in grid["points"]:
        tag = f"grid theta={point['theta']}, alpha={point['alpha']}, beta={point['beta']}"
        cfg = point["configurations"]
        for name, config_summary in cfg.items():
            check_terminal_distribution(f"{tag} {name}", config_summary, errors)
        for name in ("1_full_model", "5_full_varied_record"):
            config_summary = cfg[name]
            predicted = analytic_terminal_support(
                config_summary["B_post_initial_removal_support"],
                GRID_PRIOR, point["theta"], point["alpha"], point["beta"])
            if config_summary["terminal_support"] != predicted:
                errors.append(f"{tag} {name}: terminal support differs from analytic cutoff")
        full_s = cfg["1_full_model"]
        no_floor_s = cfg["2_power_without_floor"]
        fixed_s = cfg["3_fixed_k_removal"]
        evidence_s = cfg["4_evidence_without_floor"]
        varied_s = cfg["5_full_varied_record"]
        if full_s["terminal_support"] != ["A", "B", "C"]:
            errors.append(f"{tag}: full terminal support mismatch")
        if set(full_s["direct_removal_cycles"]) != {"D"} or full_s["direct_removal_cycles"]["D"] <= 0:
            errors.append(f"{tag}: full model should remove D after cycle 0")
        if full_s["B_post_initial_removal_support"] != ["A", "B", "C", "D"]:
            errors.append(f"{tag}: full post-initial-removal support mismatch")
        if no_floor_s["terminal_support"] != ["A", "B", "C", "D"] or no_floor_s["direct_removal_cycles"]:
            errors.append(f"{tag}: no-floor configuration should retain all candidates without direct removal")
        if fixed_s["terminal_support"] != ["A", "B", "C"] or fixed_s["direct_removal_cycles"] != {"D": 0}:
            errors.append(f"{tag}: fixed-k configuration should remove D at cycle 0 and end at A, B, C")
        if (evidence_s["terminal_support"] != ["A", "C", "D"]
                or evidence_s["direct_removal_cycles"]
                or evidence_s["evidence_unavailability_cycles"] != {"B": 8}):
            errors.append(f"{tag}: evidence-only configuration mismatch")
        if varied_s["terminal_support"] != ["A", "B", "C"]:
            errors.append(f"{tag}: varied-record terminal support mismatch")
        if varied_s["B_post_initial_removal_support"] != ["A", "B", "C", "D"]:
            errors.append(f"{tag}: varied record should share post-initial-removal support")
        if set(varied_s["direct_removal_cycles"]) != {"D"} or varied_s["direct_removal_cycles"]["D"] <= 0:
            errors.append(f"{tag}: varied record should remove D after cycle 0")
        if max(abs(a - b) for a, b in zip(varied_s["terminal_state"],
                                          full_s["terminal_state"])) > 1e-9:
            errors.append(f"{tag}: varied record should reach the same terminal state")
        if full_s["terminal_support"] != fixed_s["terminal_support"]:
            errors.append(f"{tag}: full and fixed-k should share terminal support")
        if full_s["direct_removal_cycles"] == fixed_s["direct_removal_cycles"]:
            errors.append(f"{tag}: full and fixed-k should differ in removal cycle")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = experiments()
    if args.check:
        errors = check(result)
        if errors:
            print("\n".join("FAIL: " + error for error in errors))
            return 1
        print("PASS: matched evidence and removal-floor ablations")
        print("PASS: evidence threshold crossing and direct removal are separately attributed")
        print("PASS: five-configuration matched ablation preserves terminal-support and removal-cycle separation")
        print(f"PASS: five-configuration parameter grid ({len(result['matched_five_configuration_grid']['points'])} settings) preserves terminal-support and removal-cycle separation")
        print("PASS: terminal distributions normalize and match Proposition 3 analytic limits")
        print("PASS: observed terminal supports match the Proposition 4 analytic cutoff")
        return 0
    print(json.dumps(rounded(result), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
