#!/usr/bin/env python3
"""Provisional paired-design null calibration for S1 (standard library only).

These calculations answer the audit's demand that the no-effect rates of
Predictions 1, 5a, 5b, 7 and 9 be derived under the paired design rather than
asserted. They are PRE-RUN calibration results. None is frozen, and none is a
confirmatory error rate until the calibrated procedures are included in a new
protocol version and registration.

Run from the repository root:
    python3 scripts/null_calibration.py
"""

from itertools import permutations
from math import comb, log, sqrt
import random


def ge(n: int, p: float, k: int) -> float:
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))


def le(n: int, p: float, k: int) -> float:
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(0, k + 1))


def tv(a: list[float], b: list[float]) -> float:
    return 0.5 * sum(abs(x - y) for x, y in zip(a, b))


def mode(x: list[float]) -> int:
    return max(range(len(x)), key=lambda i: x[i])


def dirichlet4(rng: random.Random) -> list[float]:
    y = []
    for _ in range(4):
        u = rng.random()
        while u <= 0.0:
            u = rng.random()
        y.append(-log(u))
    s = sum(y)
    return [v / s for v in y]


def multinomial(rng: random.Random, p: list[float], q: int = 20) -> list[float]:
    c = [0, 0, 0, 0]
    for _ in range(q):
        r = rng.random()
        acc = 0.0
        for i, pi in enumerate(p):
            acc += pi
            if r < acc:
                c[i] += 1
                break
        else:
            c[-1] += 1
    return [v / q for v in c]


def paired_sign_table() -> None:
    print("Prediction 1 - exact paired sign / McNemar null")
    print("H0: among discordant items, Arm A-only and Arm C-only outcomes are " 
          "exchangeable; b | d ~ Binomial(d, 1/2).")
    print("d | min b with one-sided alpha <= .01 | alpha at min b")
    for d in (5, 10, 15, 20, 25, 30, 35, 40):
        rows = [(b, ge(d, 0.5, b)) for b in range(d + 1)]
        ok = [x for x in rows if x[1] <= 0.01]
        if ok:
            print(f"{d} | {ok[0][0]} | {ok[0][1]:.8f}")
        else:
            print(f"{d} | none | min p = {min(x[1] for x in rows):.5f}")
    print("(The 28-of-40 unpaired line is not a paired test: its type I error "
          "depends on the marginal Arm C rate.)")
    print()


def attractor_pair(t: float, lam: float, rng: random.Random) -> tuple[bool, bool]:
    """One Arm D pair under:
    - starts with target share t in [1/2, 3/5], rivals equal, distinct targets;
    - shared prior P ~ Dirichlet(1,1,1,1), targets chosen as the two lowest-prior
      candidates (the low-prior construction);
    - terminal probe distribution from q=20 draws of (1-lam) S_i + lam P.
    lam = 0 is the strict no-drift null (terminal = own start + probe noise).
    lam > 0 is a sensitivity alternative, not the null.
    """
    p = dirichlet4(rng)
    order = sorted(range(4), key=lambda i: p[i])
    a, b = order[0], order[1]
    s1 = [(1 - t) / 3] * 4
    s2 = [(1 - t) / 3] * 4
    s1[a] = t
    s2[b] = t
    m1 = [(1 - lam) * s1[i] + lam * p[i] for i in range(4)]
    m2 = [(1 - lam) * s2[i] + lam * p[i] for i in range(4)]
    t1 = multinomial(rng, m1)
    t2 = multinomial(rng, m2)
    d12 = tv(t1, t2)
    clause_5a = d12 < tv(t1, s1) and d12 < tv(t2, s2)
    pm = mode(p)
    clause_5b = mode(t1) == pm and mode(t2) == pm
    return clause_5a, clause_5b


def attractor_calibration() -> None:
    print("Prediction 5a (distance ordering) and 5b (terminal mode), paired Arm D")
    print("Strict no-drift null: terminal probe distribution is q=20 draws from "
          "the chain's own start; shared prior P ~ Dirichlet(1,1,1,1).")
    n = 120000
    grid = (0.50, 0.55, 0.60)
    results = {}
    for t in grid:
        rng = random.Random(20261219 + int(t * 100))
        c5a = c5b = 0
        for _ in range(n):
            a, b = attractor_pair(t, 0.0, rng)
            c5a += a
            c5b += b
        results[t] = (c5a / n, c5b / n)
        se_a = sqrt(results[t][0] * (1 - results[t][0]) / n)
        se_b = sqrt(results[t][1] * (1 - results[t][1]) / n)
        print(f"t={t:.2f}: p0(5a)={results[t][0]:.6f} (SE {se_a:.6f}); "
              f"p0(5b both)={results[t][1]:.6f} (SE {se_b:.6f})")
    p0_5a = max(v[0] for v in results.values())
    bound_5a = 0.016
    print(f"observed worst over the window: p0(5a)={p0_5a:.6f}; "
          f"working conservative value {bound_5a:.3f}")
    print(f"at p0={bound_5a:.3f}: alpha(P>=14 of 20)={ge(20, bound_5a, 14):.3e}; "
          f"power at p1=.75={ge(20, .75, 14):.4f}; "
          f"beta(P<=9 of 20 at p1=.75)={le(20, .75, 9):.4f}")
    # Mode clause: conservative arbitrary-dependence pair bound.
    print("5b pair event = both chains' terminal modes equal P's mode.")
    print("Under a uniform four-candidate terminal mode (single chain 1/4), "
          "independence gives pair 1/16; without independence pair <= 1/4.")
    print(f"5b conservative p0=0.25: alpha(P>=14 of 20)={ge(20, .25, 14):.3e}")
    # Sensitivity: shared pull is an alternative, not the null.
    print("Sensitivity (NOT null): shared-prior pull lam in (1-lam)S_i + lam P")
    for lam in (0.25, 0.50):
        rng = random.Random(20261220 + int(lam * 100))
        m = 40000
        c5a = c5b = 0
        for _ in range(m):
            a, b = attractor_pair(0.55, lam, rng)
            c5a += a
            c5b += b
        print(f"lam={lam:.2f}: 5a event={c5a / m:.5f}; 5b both event={c5b / m:.5f}")
    print("5a alone is not prior-specific: a shared non-prior attractor can also "
          "make terminals close. The conjunction with 5b and 5c is required.")
    print()


def mode_sensitivity_calibration() -> None:
    print("Prediction 7 - paired sign-agreement null (shared paraphrase condition)")
    print("Under exchangeable condition medians (O,Q,P) with no ties, "
          "sign(O-P)=sign(Q-P) iff P is min or max: 4 of 6 orderings -> 2/3.")
    p0 = 2 / 3
    print(f"p0={p0:.6f}; current 28/40 line: alpha={ge(40, p0, 28):.6f}, "
          f"beta at p1=.80 (23/40)={le(40, .80, 23):.6f}, "
          f"power at p1=.80={ge(40, .80, 28):.6f}")
    print("provisional calibrated candidate: support 34, failure 28")
    print(f"support 34: alpha={ge(40, p0, 34):.6f}; "
          f"failure 28: beta at p1=.80={le(40, .80, 28):.6f}")
    print(f"power at p1=.80={ge(40, .80, 34):.6f}; "
          f"power at p1=.85={ge(40, .85, 34):.6f}; "
          f"power at p1=.88={ge(40, .88, 34):.6f}; "
          f"power at p1=.90={ge(40, .90, 34):.6f}")
    print("Ties are scored as disagreement; then the null rate is at most 2/3.")
    print()


PERMS = list(permutations(range(3)))


def hit(te: int | None, ta: int | None) -> bool:
    return te is not None and ta is not None and 0 <= ta - te <= 2


def draw_landmark(rng: random.Random, p: float) -> int | None:
    """Cycles 0..10; each is unsupported independently with probability p.
    The landmark is the first cycle of the first two consecutive unsupported
    cycles; otherwise it is right-censored (None)."""
    u = [rng.random() < p for _ in range(11)]
    for n in range(10):
        if u[n] and u[n + 1]:
            return n
    return None


def conv_step(dist: list[float], probs: dict[int, float]) -> list[float]:
    out = [0.0] * (len(dist) + 3)
    for s, pr in enumerate(dist):
        if pr:
            for h, q in probs.items():
                out[s + h] += pr * q
    return out


def permutation_calibration() -> None:
    print("Prediction 9 - within-item permutation null (3 coded replicates per item)")
    print("For each item, permute the three T_A values across the three T_E values "
          "(6 assignments); convolve the 40 item null distributions for the total "
          "hit count and report the exact one-sided permutation p-value.")
    rng = random.Random(20261221)
    datasets = 4000
    alpha01 = alpha05 = 0
    hits = []
    for _ in range(datasets):
        obs = 0
        dist = [1.0]
        for _item in range(40):
            p_item = rng.uniform(0.08, 0.45)
            te = [draw_landmark(rng, p_item) for _ in range(3)]
            ta = [draw_landmark(rng, p_item) for _ in range(3)]
            obs += sum(hit(te[r], ta[r]) for r in range(3))
            probs: dict[int, float] = {}
            for perm in PERMS:
                h = sum(hit(te[r], ta[perm[r]]) for r in range(3))
                probs[h] = probs.get(h, 0.0) + 1.0 / 6.0
            dist = conv_step(dist, probs)
        pval = min(1.0, sum(dist[obs:]))
        hits.append(obs)
        alpha01 += pval <= 0.01
        alpha05 += pval <= 0.05
    print("reference null generator: item-specific unsupported-cycle probability "
          "p_i ~ Uniform(.08,.45); T_E and T_A independent given p_i; "
          "cycles 0..10; two-consecutive-cycle rule; right-censoring at 10.")
    print(f"datasets={datasets}; mean hit count={sum(hits) / datasets:.2f} of 120")
    print(f"exact permutation test rejection rates: nominal .01 -> "
          f"{alpha01 / datasets:.4f}; nominal .05 -> {alpha05 / datasets:.4f}")
    print("No single pre-run p0 is defined: the null distribution is conditional "
          "on the observed marginal landmark values. The old 30/121 planning rate "
          f"gives alpha(P>=90 of 120)={ge(120, 30 / 121, 90):.3e}, which is not "
          "the paired permutation null and is not used.")
    print()


def main() -> None:
    paired_sign_table()
    attractor_calibration()
    mode_sensitivity_calibration()
    permutation_calibration()


if __name__ == "__main__":
    main()
