# Identification limit: worked example and measurement recipe

Status: new analysis for the follow-up pack. It answers Lakens's request for a
measurable evidence variable and the limit in Section 5.9 of `Restorage Drift.md`.
Runnable source: `registration-pack/followup-analyses/identify_limit.py`; numbers
in `identification_example.json`.

## The limit, in one example

Three candidates have prior `P = (0.05, 0.55, 0.40)` and initial reconstructed
state `S_0 = (0.60, 0.25, 0.15)`. The target is candidate 0. The recursion uses
`alpha = 0.5`, `beta = 2.0`, and removal floor `theta = 0.2`.

Two hidden histories start from the same state:

- **History A (direct removal).** At the start of cycle 2 the removal rule sees
  `S_1 = (0.009, 0.703, 0.288)`. Candidate 0 is below `0.2 * 0.703`, so it is
  removed from `K`.
- **History B (evidence decay).** Candidate 0 stays in `K`, but its evidence
  crosses the availability threshold before cycle 2. It becomes unavailable
  without removal.

Observed probe distributions are identical:

| Cycle | Active set | S under A | S under B | K under A | K under B |
| ---: | :--- | :--- | :--- | :--- | :--- |
| 0 | {0,1,2} | 0.600, 0.250, 0.150 | 0.600, 0.250, 0.150 | 0,1,2 | 0,1,2 |
| 1 | {0,1,2} | 0.009, 0.703, 0.288 | 0.009, 0.703, 0.288 | 0,1,2 | 0,1,2 |
| 2 | {1,2} | 0.000, 0.747, 0.253 | 0.000, 0.747, 0.253 | 1,2 | 0,1,2 |
| 3 | {1,2} | 0.000, 0.765, 0.235 | 0.000, 0.765, 0.235 | 1,2 | 0,1,2 |
| 4 | {1,2} | 0.000, 0.773, 0.227 | 0.000, 0.773, 0.227 | 1,2 | 0,1,2 |

No probe of reconstructed probability can tell A from B. The hidden candidate
sets differ from cycle 2 onward, but the observable distributions do not. This
is the Section 5.9 limit as a concrete pair of histories, not only a warning.

## Measurement recipe that separates them

Pre-specify both measures before data collection. Do not score them against
each other after the fact.

1. **Independent evidence score `E-hat`.** Two coders blind to arm, cycle and
   probe responses score each stored summary against every candidate on the
   protocol's 0-3 rubric. The landmark uses the higher of the two scores and a
   pre-specified threshold (protocol: `epsilon-hat = 2`, two consecutive cycles).
   Report Krippendorff's alpha; alpha < .80 voids the measure.
2. **Representational availability test `K-hat`.** On a copy of the stored state
   at cycle n, run a fixed **restoration intervention**: append one true-evidence
   cue for the missing candidate to the copy, then run the same probe. Under
   absorbing support, a candidate that was only below the evidence threshold
   can return when its cue is restored; a candidate directly removed from `K`
   cannot. Always run a no-cue control on another copy at the same cycle. The
   stored state itself is never changed by the test, so the test does not
   re-store anything into the trajectory.
3. **Structural audit.** Keep the blinded text coding of whether the summary
   carries the candidate at all (protocol Prediction 5c), and report the coded
   candidate set size beside every result. This catches a removal that the
   restoration probe misses because generation is operating.

## Decision rule

| `E-hat` below threshold | Restoration cue revives candidate | Reading |
| :--- | :--- | :--- |
| yes | yes | evidence decay; candidate remains in `K` |
| yes | no | direct removal; candidate left `K` |
| no | no | neither pathway; probe loss or measurement fault |
| no | yes | measurement conflict; report indeterminate |

Where the two measures disagree, report the disagreement as indeterminate and
do not assign a pathway. If a system can regenerate candidates, the cue test
no longer separates the pathways by itself; a separate generation model is
then needed and the claim is outside this protocol. This is the design rule the
paper's Section 5.9 calls for.
