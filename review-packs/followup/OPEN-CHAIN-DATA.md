# Exploratory test on existing open transmission-chain data

Dataset: Acerbi & Stubbersfield, *LLM Transmission Chains*, GitHub
`pg2455/LLM-Transmission-Chains` (MIT), Study 1 file
`study-data/analysis/study1/study1.csv`. It has 5 chains, 3 steps and 8 coded
content types (proposition counts). Script:
`registration-pack/followup-analyses/open_chain_data.py`; output:
`open_chain_study1.json`.

## What the data show

| Check | Result |
| :--- | :--- |
| Support shrinks across cycles | yes, mean number of content types with nonzero share: step 1 = 5.2, step 2 = 4.6, step 3 = 4.0 |
| High-prior candidates survive more | descriptive: rank correlation between initial and final share across content types = 0.855; the two largest initial types (PMC, PFI) keep their shares, several smaller types fall |
| Majority loss before overtaking | not testable from these data: only content counts per chain step are present, with no candidate-level answer distribution per cycle, so `T_d` and `T_o` cannot be measured |

The 3-step horizon is also short: none of the 5 chains reaches a clean
reordering of top content types that would let `T_d` and `T_o` be separated.

## What this means for the project

The direction is consistent with the theory's support-narrowing claim, but this
is a descriptive check on one small dataset, not a confirmatory test. The data
support feasibility of open-data reuse and set a realistic expectation: existing
transmission-chain corpora usually code content categories, not repeated
candidate distributions, so a full landmark test needs either raw repeated
generations with candidate coding (for example TelephoneGameLLM) or the new
protocol. No new data were collected for this analysis.
