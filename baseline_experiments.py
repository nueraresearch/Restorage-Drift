#!/usr/bin/env python3
"""Deterministic matched ablations for the Section 5 recursion.

Run:
    python baseline_experiments.py
    python baseline_experiments.py --check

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


def simulate(*, theta: float, retention: tuple[float, ...],
             floor_enabled: bool, horizon: int = HORIZON) -> dict[str, Any]:
    """Run one deterministic trajectory and retain event provenance."""
    if not (len(PRIOR) == len(INITIAL_STATE) == len(retention)):
        raise ValueError("prior, state and retention vectors must have equal length")
    if any(v <= 0 for v in PRIOR) or any(v <= 0 for v in INITIAL_STATE):
        raise ValueError("this experiment requires positive prior and initial state")
    if abs(sum(PRIOR) - 1.0) > 1e-12 or abs(sum(INITIAL_STATE) - 1.0) > 1e-12:
        raise ValueError("prior and initial state must each sum to one")
    if any(not (0.0 < r <= 1.0) for r in retention):
        raise ValueError("retention factors must lie in (0, 1]")
    if not (0.0 < theta < 1.0):
        raise ValueError("theta must lie in (0, 1)")
    if horizon < 1:
        raise ValueError("horizon must be positive")

    k = set(range(len(NAMES)))
    evidence = list(INITIAL_EVIDENCE)
    state = list(INITIAL_STATE)
    first_direct: dict[str, int] = {}
    first_evidence: dict[str, int] = {}
    trajectory: list[dict[str, Any]] = []

    for n in range(horizon + 1):
        active = [i for i in range(len(NAMES)) if i in k and evidence[i] > EPSILON]
        if not active:
            break

        leader_mass = max(state[i] for i in active)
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
            i: (state[i] ** ALPHA) * (PRIOR[i] ** BETA)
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
            "state": [round(v, 12) for v in state],
            "evidence": [round(v, 12) for v in evidence],
        })

    terminal = [
        NAMES[i] for i in range(len(NAMES))
        if i in k and evidence[i] > EPSILON
    ]
    return {
        "theta": theta,
        "floor_enabled": floor_enabled,
        "retention": list(retention),
        "alpha": ALPHA,
        "beta": BETA,
        "epsilon": EPSILON,
        "horizon": horizon,
        "first_direct_removal_cycle": first_direct,
        "first_evidence_unavailability_cycle": first_evidence,
        "terminal_active_set": terminal,
        "terminal_state": [round(v, 12) for v in state],
        "terminal_evidence": [round(v, 12) for v in evidence],
        "trajectory": trajectory,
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
    }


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
        return 0
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
