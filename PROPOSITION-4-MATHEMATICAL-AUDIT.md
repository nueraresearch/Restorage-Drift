# Independent Mathematical Audit — Proposition 4 and Removal-Cycle Corollary

**Audit target:** *Restorage Drift*, v1.4.1, §5.5 Proposition 4 and its removal-cycle corollary; §5.2 and §5.4 update order; `simulation.py` helper functions.

**Audit status:** algebraic review completed; no counterexample found to Proposition 4 under its stated assumptions. This is an independent reasoning audit, not a formal proof certificate or external peer review. The finite-state numerical checks described below are supplementary, not a substitute for the proof.

## 1. Exact update order

The paper defines the cycle in this order:

1. At the start of cycle (n), compute (D_n) from (S_n), using the strict rule (S_n(x)<\theta\max_{y\in A_n}S_n(y)).
2. Remove (D_n) from (K_n), giving (K_{n+1}).
3. Recompute (A_{n+1}) from (K_{n+1}) and evidence.
4. Reconstruct (S_{n+1}\propto S_n^\alpha P^\beta) on (A_{n+1}).

This means a candidate removed by the comparison made at cycle (n) is absent from (A_{n+1}). Thus a removal at cycle (n) produces (T_A=n+1), not (n). The manuscript's distinction between the removal cycle and the first index at which the candidate is absent is correct, provided it is maintained consistently.

The strict inequality matters: a candidate exactly at the floor survives that cycle.

## 2. Proposition 4 — proof audit

Let (B=A_N^+) denote the candidates that survive the first removal comparison at cycle (N). For (x,y\in B), while both remain active, normalization cancels in the ratio update:

[
r_{n+1}(x,y)=\log\frac{S_{n+1}(x)}{S_{n+1}(y)}
=\alpha r_n(x,y)+\beta\log\frac{P(x)}{P(y)}.
]

Its fixed point is

[
r_\infty(x,y)=\frac{\beta}{1-\alpha}\log\frac{P(x)}{P(y)},
]

and the exact finite-cycle solution is

[
r_n=r_\infty+\alpha^{n-N}(r_N-r_\infty).
]

The derivation is correct for fixed positive prior weights, fixed parameters, (0<\alpha<1), and while both candidates remain active.

### 2.1 Sufficiency: candidates above the cutoff survive

Let (P^*=\max_{y\in B}P(y)), attained because (X) is finite. Suppose

[
P(x)\ge \theta^{(1-\alpha)/\beta}P^*.
]

For every (y\in B), the definition of (B) gives (S_N(x)\ge\theta\max_{z\in A_N}S_N(z)\ge\theta S_N(y)), hence (r_N(x,y)\ge\log\theta).

The prior condition gives

[
r_\infty(x,y)
=\frac{\beta}{1-\alpha}\log\frac{P(x)}{P(y)}
\ge\log\theta.
]

Since (r_n) is a convex combination of (r_N) and (r_\infty), it remains at least (\log\theta) at every finite cycle while both candidates remain active. Therefore (S_n(x)\ge\theta S_n(y)) for every remaining (y). In particular, (x) is at least (\theta) times the current maximum and cannot be removed.

**Finding:** valid. Equality at the prior cutoff is handled correctly: the limiting ratio equals the floor, but the removal rule is strict, so the candidate is never removed at a finite cycle.

### 2.2 Necessity: candidates below the cutoff are removed

Suppose

[
P(x)<\theta^{(1-\alpha)/\beta}P^*.
]

Choose (m^*\in B) with (P(m^*)=P^*). The sufficiency result applies to (m^*), so (m^*) survives. Because both (x) and (m^*) were in (B), (r_N(x,m^*)\ge\log\theta). But the prior condition gives (r_\infty(x,m^*)<\log\theta).

The ratio therefore converges to a value strictly below the floor. Since (0<\alpha<1), it crosses the floor after finitely many cycles. At the first such cycle,

[
S_n(x)<\theta S_n(m^*)\le\theta\max_{y\in A_n}S_n(y),
]

so the actual removal rule removes (x).

**Finding:** valid. The proof does not require (m^*) to be the instantaneous leader; its survival is enough because it supplies a lower bound on the current maximum.

### 2.3 Terminal-support result

Combining the two directions gives

[
A_\infty=\{x\in B:P(x)\ge\theta^{(1-\alpha)/\beta}P^*\}.
]

The proposition's terminal-support formula is correct under the stated assumptions.

## 3. Boundary-case audit

| Case | Correct outcome | Audit result |
|---|---|---|
| (S_N(x)=\theta\max S_N) | Candidate survives the first comparison. | Correctly represented by (\ge\) in (A_N^+). |
| (P(x)=\theta^{(1-\alpha)/\beta}P^*) | Candidate survives at every finite cycle; ratio approaches the floor from above or equals it. | Correctly represented by (\ge\) in terminal support. |
| (P(x)<\theta^{(1-\alpha)/\beta}P^*), with (x\in B) | Candidate is removed in finite time. | Proof valid. |
| (x\notin B) | Candidate is removed at the first comparison, regardless of its prior. | Correctly excluded from the terminal cutoff set. |
| Several candidates attain (P^*) | All such candidates satisfy the survival condition. | Correct; uniqueness is unnecessary. |
| Several candidates tie for the instantaneous lead | The floor is unchanged; any tied leader survives. | Proposition 4 does not require a unique leader. |
| A candidate has (P(x)=0) | Reconstruction is not defined for it under the stated power update with positive exponents. | Must remain excluded by the paper's positivity condition. |
| Evidence crosses (\varepsilon) after (N) | Support can change through another pathway; the proof's fixed-support-after-(N) premise fails. | Explicitly outside scope. |
| (\alpha=1), (\alpha>1), or changing (P,\alpha,\beta,\theta) | Contraction/cutoff derivation no longer applies as stated. | Explicitly outside scope. |

No equality error was found in Proposition 4 itself. The distinction between weak survival ((\ge\)) and strict removal ((<)) is mathematically essential and is correctly used in the proposition.

## 4. Removal-cycle corollary

Under the additional condition that one candidate (m) is the leader at every comparison from cycle (N) until (x) is removed, the same ratio recurrence applies to (r_n(x,m)). Put (r_*=\frac{\beta}{1-\alpha}\log(P(x)/P(m))).

For a candidate initially above the floor, (r_N\ge\log\theta). It is removed at the first integer (k\ge0) satisfying

[
\alpha^k(r_N-r_*)<\log\theta-r_*.
]

If (r_*\ge\log\theta), no finite crossing occurs. If (r_*<\log\theta), then

[
k=\left\lfloor
\frac{\log\left((\log\theta-r_*)/(r_N-r_*)\right)}
{\log\alpha}
\right\rfloor+1.
]

The floor-plus-one is correct because the inequality is strict. If the initial ratio is exactly on the floor, (r_N=\log\theta), then (k=1), not (0): equality survives the first comparison, and the next comparison is the earliest possible removal.

The paper's conversion from removal cycle to (T_A) is also correct: if the first comparison is at (N), removal at (N+k) makes the candidate absent at (N+k+1).

### Condition that must remain explicit

The corollary is not a general removal-time formula. It is exact only while the same (m) sets the floor. A change in leader changes the comparison reference. The manuscript and `simulation.py` correctly acknowledge this restriction and provide a leader-trace guard. The function `closed_form_applies` checks the condition over a finite replay horizon (default 60 cycles); it should not be described as a proof for an unbounded trajectory. For a proposed finite removal cycle, the horizon must extend through that cycle.

## 5. Code-level observations

### 5.1 Correct design choices

- `simulation.py::run` applies the removal rule before reconstruction, consistent with §5.2–§5.4.
- The rule uses a strict comparison, so equality at the floor is retained.
- `closed_form_T_A` chooses the highest-prior rival among those that clear the initial floor, rather than the highest-prior candidate in the entire universe. That distinction is necessary: a higher-prior rival removed at cycle zero cannot later set the floor.
- `closed_form_applies` checks the leader trace rather than assuming the strongest-prior rival is always the leader.
- The manuscript correctly separates terminal support from transient removal timing.

### 5.2 A misleading unreachable branch

In `closed_form_T_A`, the check `if r0 <= theta: return 1` is unreachable under the function's earlier guard `if record[0] < max(record): return None` and the selection of a positive rival (m). The function requires the target to be a record leader, so (r_0=S_0(x)/S_0(m)\ge1>\theta). This branch does not create a numerical error in accepted inputs, but it suggests that the helper handles an initially sub-floor target when it actually rejects non-leading targets earlier.

**Recommended cleanup:** remove the unreachable branch and state in the docstring that the helper only handles a target that leads at cycle zero. If support for initially sub-floor targets is desired, implement it as a separate case that does not conflict with the helper's target-leader precondition.

### 5.3 Test gap

The existing guards and mutation checks appear to protect the helper's leader condition, but the reviewed source does not establish a dedicated test suite for all Proposition 4 boundary cases. In particular, tests should explicitly cover:
- initial equality at the removal floor;
- equality at the prior cutoff;
- strict inequality just below the prior cutoff;
- multiple prior maximizers;
- a highest-prior rival removed at cycle zero;
- a leader change before the predicted removal;
- a leader change after the predicted removal (which should not invalidate an already reached removal);
- a predicted removal beyond the replay horizon.

The mathematical proof is the primary justification. Regression tests should protect the implementation from drifting away from it.

## 6. Required changes before calling Proposition 4 release-audited

1. Remove or explain the unreachable `r0 <= theta` branch in `closed_form_T_A`.
2. Add exact boundary tests for the strict floor and weak terminal cutoff.
3. Add tests for multiple maximizers and the initial-floor rival selection.
4. Test leader changes on both sides of the removal cycle and test the finite replay-horizon limitation.
5. Keep the proposition's assumptions adjacent to the result; do not abbreviate them in the abstract or public summary.
6. Have a second mathematically competent reader independently derive the cutoff from the recurrence before calling the proposition externally verified.

## 7. Verdict

**Proposition 4: mathematically sound under its stated assumptions, based on this audit.**

**Removal-cycle corollary: mathematically sound under its additional fixed-leader condition, with the stated strict-inequality cycle count.**

**Implementation: the simulation's update order and leader guard align with the manuscript. One unreachable branch and a boundary-test coverage gap should be cleaned up.**

This is a positive mathematical audit, not a validation of the model's empirical relevance, the resource-budget mapping, the latent evidence construct, or the novelty claim. The theorem establishes a property of the specified recursion. It does not establish that a real information-processing system follows that recursion.
