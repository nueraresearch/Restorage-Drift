# Extensions: candidate regeneration and non-geometric evidence decay

Status: new model-level analysis, not data. Script:
`registration-pack/followup-analyses/relax_assumptions.py`; output:
`relaxations.json`.

Baseline: `P = (0.10, 0.45, 0.25, 0.20)`, `S0 = (0.60, 0.20, 0.12, 0.08)`,
`alpha = 0.8`, `beta = 1.5`, `theta = 0.2`, 40 cycles. Baseline gives
`T_d = 1`, `T_o = 1`, `T_A = 3`, terminal support `{1}`.

## 1. Candidate regeneration

A removed candidate returns after each removal with mass `g * P(x)`. Results:

| g | T_d | T_o | T_A | support at T_d | terminal support | regeneration events | T_d <= T_o |
| ---: | ---: | ---: | ---: | ---: | :--- | ---: | :--- |
| 0.00 | 1 | 1 | 3 | 3 | {1} | 0 | yes |
| 0.02 | 1 | 1 | never | 4 | {0,1,2,3} | 116 | yes |
| 0.05 | 1 | 1 | never | 4 | {0,1,2,3} | 116 | yes |
| 0.10 | 1 | 1 | never | 4 | {0,1,2,3} | 116 | yes |
| 0.20 | 1 | 1 | never | 4 | {0,1,2,3} | 116 | yes |
| 0.35 | 1 | 1 | never | 4 | {0,1,2,3} | 116 | yes |

What survives:

- `T_d <= T_o` holds for every `g`. It is a property of any normalized
  distribution, so it does not depend on absorbing support.
- The auxiliary plurality interval is unchanged at `T_d = T_o = 1`.

What breaks as soon as `g > 0`:

- Nested active support fails. Removed candidates re-enter, and `T_A` is never
  finite in this sweep because the target does not stay removed.
- Terminal support includes all four candidates, so the stabilized prior-mass
  cutoff of Proposition 4 no longer describes a terminal set. The cutoff claim
  is conditional on the absorbing-support assumption, as Section 5.4 says.
- The terminal mode can remain the prior mode, but the attractor is now an
  open set that depends on the regeneration law, so mode evidence alone would
  not test the cutoff.

## 2. Non-geometric evidence decay

Linear `E_n = max(0, 1 - n*d)` and power `E_n = (1+n)^(-kappa)` decay were
calibrated to first cross `epsilon = 0.05` at the same cycles as the geometric
baseline (`rho^n`) across target cycles 2 to 20. Results of the shape sweep:

- Nested support and finite stabilization do not depend on the shape of decay:
  any non-increasing evidence trajectory gives both.
- Convergence on a fixed support (Proposition 3) does not use the decay law at
  all. It uses `S` and `P` on a stabilized set.
- The availability cycle `T_A` does depend on the decay shape only through the
  first crossing time. Once crossing cycles are matched, the observable
  transitions are the same.
- `T_d <= T_A` is guaranteed for the removal rule when `theta <= 1/2` (Section
  5.5), because removal cannot precede majority loss. It is not guaranteed when
  evidence decay, rather than removal, sets `T_A`: evidence can cross the
  threshold while the candidate still holds a plurality. This is why the
  protocol measures `T_E` and `T_d` separately.

Practical consequence for the theory: the geometric-decay assumption is used
for the closed-form crossing cycle `n_x`, not for the support-nesting,
stabilization or prior-cutoff results. Candidate regeneration is the stronger
assumption; every support-cutoff claim must stay conditional on it.
