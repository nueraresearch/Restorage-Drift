#!/usr/bin/env python3
"""Finite-state repeated semantic-compression surrogate (encoder-decoder operator).

This is a constructed operator-level surrogate, NOT a reproduction of
Nagy, Török & Orbán (2020), their trained VAEs, datasets, or results.

Stochastic policy: sample z ~ q(z|x), then x' ~ p(x|z).
The induced kernel is T[x,x'] = sum_z q(z|x) p(x'|z).
Deterministic policy: posterior-MAP z followed by decoder-MAP x'.

Run:
    python semantic_compression_comparator.py --check
    python semantic_compression_comparator.py --json
"""
import argparse
import json

X = ("A", "B", "C", "D")
Z = ("z1", "z2")
Q = {"A": (0.90, 0.10), "B": (0.70, 0.30),
     "C": (0.30, 0.70), "D": (0.10, 0.90)}
G = {"z1": (0.75, 0.20, 0.04, 0.01),
     "z2": (0.01, 0.04, 0.20, 0.75)}
INITIAL = (0.60, 0.16, 0.14, 0.10)
PRIOR = (0.25, 0.30, 0.25, 0.20)
DRIFT_INITIAL = (0.27, 0.26, 0.25, 0.22)


def transition():
    return [[sum(Q[x][k] * G[z][j] for k, z in enumerate(Z))
             for j in range(len(X))] for x in X]


def map_map(x):
    k = max(range(len(Z)), key=lambda i: Q[x][i])
    z = Z[k]
    j = max(range(len(X)), key=lambda i: G[z][i])
    return X[j]


def stochastic(cycles=40):
    t, mu, rows = transition(), list(INITIAL), [list(INITIAL)]
    for _ in range(cycles):
        mu = [sum(mu[i] * t[i][j] for i in range(len(X)))
              for j in range(len(X))]
        rows.append(mu)
    return rows


def proposition4_support(initial_state, prior, theta, alpha, beta):
    """Proposition 4 terminal support from the initial-floor support B."""
    leader = max(initial_state)
    support_b = [i for i, value in enumerate(initial_state)
                 if value >= theta * leader]
    p_star = max(prior[i] for i in support_b)
    cutoff = theta ** ((1.0 - alpha) / beta) * p_star
    return [X[i] for i in support_b if prior[i] >= cutoff]


def restorage_drift(cycles=40, theta=0.80, alpha=0.50,
                    beta=0.30, epsilon=0.20, initial_state=DRIFT_INITIAL):
    """Delayed-removal example reusing the matched ablation configuration."""
    s, e, k = list(initial_state), [1.0] * len(X), set(range(len(X)))
    removals, history = [], []
    for n in range(cycles + 1):
        active = [i for i in k if e[i] > epsilon]
        if not active:
            break
        floor = theta * max(s[i] for i in active)
        removed = [i for i in active if s[i] < floor]
        for i in removed:
            k.remove(i)
            removals.append({"candidate": X[i], "cycle": n})
        active = [i for i in k if e[i] > epsilon]
        history.append({"cycle": n, "active": [X[i] for i in active],
                        "removed": [X[i] for i in removed]})
        if n == cycles or not active:
            break
        w = [(s[i] ** alpha) * (PRIOR[i] ** beta)
             if i in active else 0.0 for i in range(len(X))]
        total = sum(w)
        s = [v / total for v in w]
    leader = max(initial_state)
    b_support = [X[i] for i, value in enumerate(initial_state)
                 if value >= theta * leader]
    return {
        "initial_state": list(initial_state),
        "prior": list(PRIOR),
        "B_post_initial_removal_support": b_support,
        "theta": theta,
        "alpha": alpha,
        "beta": beta,
        "epsilon": epsilon,
        "history": history,
        "direct_removals": removals,
        "terminal_support": history[-1]["active"] if history else [],
        "analytic_terminal_support": proposition4_support(
            initial_state, PRIOR, theta, alpha, beta),
    }


def result():
    t, rows = transition(), stochastic()
    mapping = {x: map_map(x) for x in X}
    return {
        "status": "constructed surrogate; not a reproduction",
        "encoder_q_z_given_x": Q,
        "decoder_p_x_given_z": G,
        "induced_transition_T": {x: [round(v, 12) for v in t[i]]
                                 for i, x in enumerate(X)},
        "stochastic_policy": {
            "support_each_cycle": [[X[i] for i, p in enumerate(row) if p > 0]
                                   for row in rows],
            "cycle_1": [round(v, 12) for v in rows[1]],
            "cycle_40": [round(v, 12) for v in rows[-1]],
            "minimum_transition_probability": min(min(row) for row in t)},
        "deterministic_map_map": {
            "mapping": mapping,
            "image_after_one_cycle": sorted(set(mapping.values()))},
        "restorage_drift_example": restorage_drift()
    }


def check():
    t, r = transition(), result()
    assert all(abs(sum(Q[x]) - 1) < 1e-12 for x in X)
    assert all(abs(sum(G[z]) - 1) < 1e-12 for z in Z)
    assert min(min(row) for row in t) > 0
    assert all(set(s) == set(X)
               for s in r["stochastic_policy"]["support_each_cycle"])
    assert r["deterministic_map_map"]["mapping"] == {
        "A": "A", "B": "A", "C": "D", "D": "D"}
    drift = r["restorage_drift_example"]
    assert drift["direct_removals"] == [{"candidate": "D", "cycle": 2}]
    assert drift["history"][0]["removed"] == []
    assert drift["history"][2]["removed"] == ["D"]
    assert drift["terminal_support"] == ["A", "B", "C"]
    assert drift["analytic_terminal_support"] == ["A", "B", "C"]
    print("semantic-compression comparator checks passed")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    if a.check:
        check()
    elif a.json:
        print(json.dumps(result(), indent=2, sort_keys=True))
    else:
        p.print_help()
