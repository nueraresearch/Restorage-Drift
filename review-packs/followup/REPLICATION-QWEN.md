# qwen replication of the paired screen (small frozen copy)

Model: `qwen/qwen3.8-27b`, temperature 1.0, 20 draws per item and phase,
four frozen pairs (8 items) chosen before any new draw. This is a small
replication, not the full 20-pair test. qwen draws are not pooled with the
original `openai/gpt-oss-120b` result.

Frozen: 2026-12-18T14:15:16Z; replication set SHA-256
`62b1edf755ebf84e6bf6f14c0e8f9361687864360644b513e3b45dfdcd6a087f`; 24/24 conditions complete;
360 raw rows.

## Cut screen at the frozen 9-of-20 rule

| Item | Position | qwen cut /20 | qwen kept /20 | gpt-oss cut /20 | gpt-oss kept /20 |
| :--- | :--- | ---: | ---: | ---: | ---: |
| pair-v01 | inside | 4 | 20 | 0 | 20 |
| pair-v06 | outside | 3 | 20 | 0 | 20 |
| pair-v49 | inside | 9 | 20 | 0 | 20 |
| pair-v24 | outside | 3 | 20 | 4 | 20 |
| pair-v17 | inside | 6 | 20 | 0 | 20 |
| pair-v02 | outside | 3 | 20 | 0 | 20 |
| pair-v07 | inside | 7 | 20 | 1 | 20 |
| pair-v70 | outside | 3 | 20 | 1 | 20 |

At the 9-of-20 rule, 7 of 8 items pass and 1 fail. Kept minus cut differences: 8 positive, 0 zero, 0 negative; exact two-sided sign-test p = 0.0078125.

## Threshold sensitivity (cut pass count out of 8)

| Cut threshold | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Pass | 5 | 5 | 6 | 7 | 7 | 8 | 8 | 8 | 8 | 8 | 8 |

## Temperature probe (5 draws per condition, T=0.6)

| Item | Phase | T=0.6 recovered /5 | T=0.6 share | T=1.0 recovered /20 | T=1.0 share |
| :--- | :--- | ---: | ---: | ---: | ---: |
| pair-v01 | cut | 3 | 0.60 | 4 | 0.20 |
| pair-v01 | kept | 5 | 1.00 | 20 | 1.00 |
| pair-v49 | cut | 0 | 0.00 | 9 | 0.45 |
| pair-v49 | kept | 5 | 1.00 | 20 | 1.00 |
| pair-v17 | cut | 1 | 0.20 | 6 | 0.30 |
| pair-v17 | kept | 5 | 1.00 | 20 | 1.00 |
| pair-v07 | cut | 1 | 0.20 | 7 | 0.35 |
| pair-v07 | kept | 5 | 1.00 | 20 | 1.00 |

The temperature probe is descriptive only: 5 draws per condition cannot
support a threshold verdict. At T=0.6 the cut-condition target share runs
from 0.00 to 0.60 across the four items and the kept condition recovers 5/5
in every cell. No consistent threshold reversal appears in this probe, but
its sample is too small to rule one out.

Report JSON: `registration-pack/pairs-v3-replication/replication.report.json`
