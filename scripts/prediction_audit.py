#!/usr/bin/env python3
"""Reproducible audit calculations for the Restorage Drift test protocol (S1).

This script uses only the Python standard library. It recomputes the binomial
support/failure error rates behind Section 7.1, the Prediction 1 null
sensitivity, and exact joint power for the three Prediction 5 clauses under a
pair-level beta-binomial dependence model.

Run from the repository root:
    python3 scripts/prediction_audit.py
"""

from itertools import product
from math import comb, exp, lgamma


# Section 7.1 rows: label, n, p0, p1, support line, failure line.
ROWS = (
    ("1 Directionality", 40, 0.50, 0.75, 28, 23),
    # S1 clause numbering: 5a is distance ordering and 5b is the terminal mode.
    # These are the Section 7.1 planning rates; Section 7.2 carries the provisional
    # paired-design calibrations and says none is frozen.
    ("5a Pair ordering", 20, 1 / 3, 0.75, 14, 9),
    ("5b Attractor mode", 20, 0.25, 0.75, 14, 9),
    # 5c is a conservative pair-level bound of 1/4 under arbitrary dependence between the
    # paired chains, conditional on the uniform-subset single-chain null. It does not assume
    # independence and replaces the v1.4.0 1/16 value.
    ("5c Support cutoff", 20, 0.25, 0.75, 14, 9),
    ("7 Mode sensitivity", 40, 0.50, 0.80, 28, 23),
    # Planning reference only: two independent uniform landmark times over cycles 0..10 give
    # (11 + 10 + 9) / 121 = 30/121. S1 Section 7.2 says this null is unestablished and requires
    # a within-item permutation calibration; the alpha here is conditional arithmetic.
    ("9 Evidence lag", 120, 30 / 121, 0.80, 90, 84),
)


def upper_tail(n: int, p: float, line: int) -> float:
    """P(X >= line) for X ~ Binomial(n, p)."""
    return sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(line, n + 1))


def lower_tail(n: int, p: float, line: int) -> float:
    """P(X <= line) for X ~ Binomial(n, p)."""
    return sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(0, line + 1))


def print_threshold_rows() -> None:
    print("Section 7.1 binomial audit")
    print("label | n | p0 | p1 | support | failure | alpha(P>=support|p0) | beta(P<=failure|p1) | power(P>=support|p1)")
    for label, n, p0, p1, support, failure in ROWS:
        alpha = upper_tail(n, p0, support)
        beta = lower_tail(n, p1, failure)
        power = upper_tail(n, p1, support)
        print(f"{label} | {n} | {p0:.6f} | {p1:.2f} | {support} | {failure} | "
              f"{alpha:.6g} | {beta:.6g} | {power:.6f}")
    print()


def print_prediction_1_sensitivity() -> None:
    print("Prediction 1 null sensitivity (n=40, support>=28, failure<=23)")
    print("p0 | support_probability | failure_probability")
    for p0 in (0.50, 0.45, 0.40, 0.30, 0.25):
        support = upper_tail(40, p0, 28)
        failure = lower_tail(40, p0, 23)
        print(f"{p0:.2f} | {support:.8f} | {failure:.8f}")
    print()


def beta_log_ratio(a: float, b: float, hits: int, misses: int) -> float:
    """E[q^hits (1-q)^misses] for q ~ Beta(a, b), returned as a probability."""
    log_ratio = (
        lgamma(a + hits) + lgamma(b + misses) - lgamma(a + b + hits + misses)
        - lgamma(a) - lgamma(b) + lgamma(a + b)
    )
    return exp(log_ratio)


def pair_pattern_probabilities(rho: float) -> dict[tuple[int, int, int], float]:
    """Pattern probabilities for three binary clauses within one pair.

    Marginal clause-hit probability is fixed at .75. For 0 < rho < 1, a pair
    has latent q ~ Beta(.75*k, .25*k) with k = 1/rho - 1, and clauses are
    conditionally independent given q. Thus the pairwise intraclass
    correlation between two clauses is rho. Values 0 and 1 are boundary cases:
    independent clauses at rho = 0, and identical clauses at rho = 1.
    """
    if rho == 0:
        return {
            bits: (0.75 if bits[0] else 0.25)
            * (0.75 if bits[1] else 0.25)
            * (0.75 if bits[2] else 0.25)
            for bits in product((0, 1), repeat=3)
        }
    if rho == 1:
        return {(0, 0, 0): 0.25, (1, 1, 1): 0.75}
    k = 1.0 / rho - 1.0
    a, b = 0.75 * k, 0.25 * k
    probs: dict[tuple[int, int, int], float] = {}
    for bits in product((0, 1), repeat=3):
        hits = sum(bits)
        misses = 3 - hits
        probs[bits] = beta_log_ratio(a, b, hits, misses)
    if abs(sum(probs.values()) - 1.0) > 1e-12:
        raise AssertionError("pattern probabilities do not sum to one")
    return probs


def exact_joint_power(rho: float, n_pairs: int = 20, line: int = 14) -> float:
    """P(all three clause counts >= line) by exact DP over clause-count triples."""
    probs = pair_pattern_probabilities(rho)
    dp: dict[tuple[int, int, int], float] = {(0, 0, 0): 1.0}
    for _ in range(n_pairs):
        nxt: dict[tuple[int, int, int], float] = {}
        for (ca, cb, cc), prob in dp.items():
            for (ba, bb, bc), pattern_prob in probs.items():
                key = (ca + ba, cb + bb, cc + bc)
                nxt[key] = nxt.get(key, 0.0) + prob * pattern_prob
        dp = nxt
    return sum(prob for (ca, cb, cc), prob in dp.items()
               if ca >= line and cb >= line and cc >= line)


def print_prediction_5_joint_power() -> None:
    per_clause = upper_tail(20, 0.75, 14)
    independent = per_clause ** 3
    print("Prediction 5 per-clause power (n=20, p1=.75, support>=14)")
    print(f"per_clause_power = {per_clause:.8f}")
    print(f"independent_joint_power = {independent:.8f}")
    print()
    print("Prediction 5 exact joint power under beta-binomial dependence")
    print("rho | joint_power")
    for rho in (0.0, 0.25, 0.50, 0.75, 1.0):
        print(f"{rho:.2f} | {exact_joint_power(rho):.8f}")
    print()


def main() -> None:
    print_threshold_rows()
    print_prediction_1_sensitivity()
    print_prediction_5_joint_power()


if __name__ == "__main__":
    main()
