# One-page theory brief: Restorage Drift

## Claim

Repeated compression, reconstruction, and re-storage can move an information
state toward a prior-dominated attractor. Re-storage closes the loop, so
reconstruction error becomes the new record.

## Core objects

- K: candidates still representable.
- E: surviving evidence for each candidate.
- A: candidates with evidence above a threshold.
- S: reconstructed probability over A.
- P: prior.
- Td: first cycle where the original candidate's probability falls below one
  half.

## Main results

- Active support is nested and stabilizes in finite time.
- After stabilization, the distribution converges to a prior-weighted form on
  the surviving candidates.
- With a relative removal floor, the terminal support is a prior-mass cutoff.
- Removal and evidence decay are separate mechanisms.

## Landmarks

- TA: the original candidate becomes unavailable.
- Td: the original candidate loses majority probability.
- To: a rival first exceeds the original candidate's probability.
- For a normalized distribution, Td <= To.

## Limits

- The evidence variable is latent. A study with only reconstructed probability
  cannot test pathway claims.
- Td is a majority-loss convention. It is not a measure of prior influence.
- Results are conditional on the stated assumptions.

## Two questions for review

1. Is the falsifiability claim stated as a quantity with direction and size?
2. Is Td kept separate from prior influence and checked across thresholds?