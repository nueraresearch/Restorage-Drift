#!/usr/bin/env python3
"""Regression suite for Proposition 4 and the closed-form removal cycle.

    python tests/proposition4_regression.py

Each case pins one boundary or condition from the Proposition 4 audit:

- equality at the removal floor survives (the removal rule is strict);
- equality at the prior cutoff survives (the terminal cutoff is weak);
- a candidate strictly below the prior cutoff is removed in finite time;
- several prior maximizers all survive;
- a higher-prior rival removed at cycle 0 does not set the floor;
- a leader change before the predicted removal makes the form inapplicable;
- a leader change after the removal cycle does not invalidate the removal;
- the replay horizon must extend through the proposed removal cycle;
- a non-leading target is rejected by the closed form;
- seeded draws inside both conditions match the rule.

Exit status is 0 only if every case passes.
"""
from __future__ import annotations

import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import simulation as sim  # noqa: E402

FAILURES: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    if ok:
        print(f"  pass: {name}")
    else:
        FAILURES.append(name if not detail else f"{name} ({detail})")
        print(f"  FAIL: {name}" + (f" - {detail}" if detail else ""))


def test_floor_equality_survives() -> None:
    """A candidate exactly at theta times the leader must survive the comparison."""
    prior = (0.40, 0.30, 0.20, 0.10)
    # leader mass 0.50, floor 0.10; candidate 1 sits exactly on the floor.
    state = (0.50, 0.10, 0.25, 0.15)
    got = sim.run(prior, state, alpha=0.5, beta=1.0, theta=0.2, cycles=1)
    check("floor equality survives the comparison", 1 in got["support"],
          f"support {got['support']}")
    # One step below the floor must be removed at the same comparison.
    state_below = (0.50, 0.099999, 0.25, 0.150001)
    got_below = sim.run(prior, state_below, alpha=0.5, beta=1.0, theta=0.2, cycles=1)
    check("strictly below the floor is removed", 1 not in got_below["support"],
          f"support {got_below['support']}")


def test_prior_cutoff_equality_survives() -> None:
    """P(x) equal to the cutoff is kept at every finite cycle."""
    # alpha=0.5, beta=0.5, theta=0.25 -> exponent (1-alpha)/beta = 1.
    prior = (0.40, 0.10, 0.30, 0.20)
    state = (0.50, 0.15, 0.20, 0.15)
    got = sim.run(prior, state, alpha=0.5, beta=0.5, theta=0.25, cycles=200)
    check("prior-cutoff equality survives", 1 in got["support"] and got["T_A"] is None,
          f"support {got['support']}, T_A {got['T_A']}")


def test_below_prior_cutoff_removed() -> None:
    """P(x) strictly below the cutoff is removed, and the cycle matches the form."""
    # Target leads at cycle 0; prior 0.099 is strictly below the 0.25 * 0.40 = 0.10 cutoff.
    prior = (0.099, 0.40, 0.301, 0.20)
    state = (0.50, 0.20, 0.15, 0.15)
    got = sim.run(prior, state, alpha=0.5, beta=0.5, theta=0.25, cycles=200, x=0)
    check("below-cutoff candidate is removed", 0 not in got["support"],
          f"support {got['support']}")
    form = sim.closed_form_T_A(prior, state, 0.25, 0.5, 0.5)
    check("below-cutoff removal cycle matches the form",
          form is not None and form == got["T_A"],
          f"form {form}, rule {got['T_A']}")


def test_multiple_prior_maximizers() -> None:
    """Two candidates tied at P* both survive when both clear the floor."""
    prior = (0.40, 0.40, 0.15, 0.05)
    state = (0.30, 0.30, 0.25, 0.15)
    got = sim.run(prior, state, alpha=0.5, beta=0.5, theta=0.25, cycles=200)
    check("multiple prior maximizers survive", 0 in got["support"] and 1 in got["support"],
          f"support {got['support']}")
    check("below-cutoff rival removed with tied maximizers",
          2 in got["support"] and 3 not in got["support"], f"support {got['support']}")


def test_high_prior_rival_below_floor() -> None:
    """The highest-prior rival below the floor leaves at cycle 0 and sets no floor."""
    prior = (0.20, 0.75, 0.05)
    state = (0.55, 0.05, 0.40)
    # theta=0.3: floor 0.165 removes index 1 (0.05); index 2 stays and is m.
    # With m=2, r* = (0.20/0.05)^1 = 4 >= theta, so the target is never removed.
    # Using index 1 instead would give r* = 0.2/0.75 < theta and a false removal.
    got = sim.run(prior, state, alpha=0.5, beta=0.5, theta=0.3, cycles=200)
    form = sim.closed_form_T_A(prior, state, 0.3, 0.5, 0.5)
    check("rival below the floor leaves at cycle 0", 1 not in got["support"],
          f"support {got['support']}")
    check("rival below the floor does not set the floor",
          got["T_A"] is None and form is None,
          f"T_A {got['T_A']}, form {form}")


def test_leader_change_before_removal() -> None:
    """A leader change before the removal makes the closed form inapplicable."""
    prior = (0.0389105463722782, 0.0938067513936931, 0.794438839112643,
             0.9280715923965158)
    state = (0.3655678281544575, 0.16810505619941107, 0.35577584928535355,
             0.11055126636077793)
    theta, alpha, beta = 0.25, 0.5, 0.5
    form = sim.closed_form_T_A(prior, state, theta, alpha, beta)
    rule = sim.run(prior, state, alpha, beta, theta, cycles=60)["T_A"]
    check("leader-change fixture separates form from rule",
          form is not None and rule is not None and form != rule,
          f"form {form}, rule {rule}")
    check("leader change before removal is rejected",
          not sim.closed_form_applies(prior, state, theta, alpha, beta, cycles=60))


def test_leader_change_after_removal() -> None:
    """The guard checks only cycles up to the removal, and stays true if short of it."""
    # Synthetic trace: cycle 0 target leads, cycle 1 m leads, cycle 2 another leads
    # after the target has gone. Target T_A = 2 must be accepted.
    trace = [([0, 1, 2], 0), ([0, 1, 2], 1), ([1, 2], 2)]
    check("leader change after removal does not invalidate it",
          sim._leaders_hold(trace, 1, 2))
    # A change at the removal cycle itself (cycle 1, T_A = 2 means comparison cycle 1)
    # must be rejected.
    bad_trace = [([0, 1, 2], 0), ([0, 1, 2], 2), ([1, 2], 1)]
    check("leader change before removal is rejected by the guard",
          not sim._leaders_hold(bad_trace, 1, 2))
    # The trace must cover every cycle up to the proposed removal.
    check("short trace cannot confirm a removal beyond it",
          not sim._leaders_hold(trace[:1], 1, 2))
    # A candidate that already left before the proposed removal invalidates the guard.
    absent = [([0, 1], 0), ([1, 2], 1)]
    check("absent target invalidates the guard", not sim._leaders_hold(absent, 1, 2))


def test_replay_horizon() -> None:
    """A horizon shorter than the predicted removal must not report applicability."""
    prior = (0.1519452829365675, 0.034784751425624205, 0.6167001831805176,
             0.5162479487166513)
    state = (0.3108125338187409, 0.2246132450989405, 0.25315870765446347,
             0.21141551342785514)
    theta, alpha, beta = 0.25, 0.5, 0.5
    target = sim.closed_form_T_A(prior, state, theta, alpha, beta)
    check("horizon fixture has a finite removal", target is not None, f"target {target}")
    if target is None:
        return
    check("horizon below the removal is rejected",
          not sim.closed_form_applies(prior, state, theta, alpha, beta, cycles=target - 1))
    check("horizon through the removal is accepted",
          sim.closed_form_applies(prior, state, theta, alpha, beta, cycles=target))
    rule = sim.run(prior, state, alpha, beta, theta, cycles=target)["T_A"]
    check("horizon fixture form matches the rule", rule == target,
          f"rule {rule}, form {target}")


def test_non_leading_target() -> None:
    """The closed form only handles a target that leads at cycle 0."""
    check("non-leading target is rejected",
          sim.closed_form_T_A((0.5, 0.5), (0.3, 0.7), 0.25, 0.5, 1.0) is None)
    # A tie for the lead is allowed. Target prior 0.2, rival 0.8; theta 0.5 -> removed.
    form = sim.closed_form_T_A((0.2, 0.8), (0.5, 0.5), 0.5, 0.5, 1.0)
    rule = sim.run((0.2, 0.8), (0.5, 0.5), 0.5, 1.0, 0.5, cycles=20)["T_A"]
    check("tied lead is accepted and matches the rule",
          form is not None and form == rule, f"form {form}, rule {rule}")


def test_seeded_draws() -> None:
    """Every seeded draw inside both conditions matches the stepped rule."""
    rng = random.Random(20261219)
    inside = 0
    mismatches = 0
    for _ in range(120):
        n = rng.choice((2, 3, 4, 5))
        prior = [rng.gammavariate(1.5, 1.0) for _ in range(n)]
        total = sum(prior)
        prior = [v / total for v in prior]
        record = [rng.gammavariate(1.5, 1.0) for _ in range(n)]
        total = sum(record)
        record = [v / total for v in record]
        alpha = rng.uniform(0.1, 0.95)
        beta = rng.uniform(0.2, 3.0)
        theta = rng.uniform(0.05, 0.95)
        if not sim.closed_form_applies(prior, record, theta, alpha, beta, cycles=60):
            continue
        inside += 1
        form = sim.closed_form_T_A(prior, record, theta, alpha, beta)
        rule = sim.run(prior, record, alpha, beta, theta, cycles=60)["T_A"]
        if form != rule:
            mismatches += 1
    check("seeded draws exercise the form", inside > 0, f"inside {inside}")
    check("seeded draws inside the conditions match the rule", mismatches == 0,
          f"{mismatches} mismatches of {inside}")


def main() -> int:
    tests = (
        test_floor_equality_survives,
        test_prior_cutoff_equality_survives,
        test_below_prior_cutoff_removed,
        test_multiple_prior_maximizers,
        test_high_prior_rival_below_floor,
        test_leader_change_before_removal,
        test_leader_change_after_removal,
        test_replay_horizon,
        test_non_leading_target,
        test_seeded_draws,
    )
    for test in tests:
        print(test.__name__)
        test()
    if FAILURES:
        print(f"proposition 4 regression: {len(FAILURES)} failure(s)")
        return 1
    print("proposition 4 regression: all cases pass")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
