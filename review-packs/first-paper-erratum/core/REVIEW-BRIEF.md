# Outside-review brief: pairs-v3 paper and erratum

Scope: corrected original paper record 25252400 (`pairs-v3`) and erratum record 25254730 (`pairs-v3-erratum`). The frozen follow-up record 25257889 is separate and is not part of this review.

## The label error

The original builder rotated the four candidate answers, then set the target label with the rotation index. For an odd rotation, the target answer moved to another label. `B` and `D` swapped.

This gave 40 of 80 items the wrong target label. All 40 were B2-outside items: 20 were B to D, and 20 were D to B. The 40 B2-inside items were correct.

The original scorer counted the letter in `target.label`. For the 40 outside items, that letter pointed to a distractor, not the target answer.

## The correction

The target label must be the label of the candidate whose text equals `target.text`. The fixed builder sets the label from the matching text and rejects a mismatch.

The erratum rescored the saved reply letters with the true labels. It made no new model call. The original record and its files remain unchanged. The erratum withholds the wrong published numbers.

Key changed counts:
- Cut screen: 57 pass and 23 fail became 75 pass and 5 fail. Inside stayed 39 pass and 1 fail. Outside became 36 pass and 4 fail.
- Saved 18 pairs: kept recovery went from 360 / 720 to 720 / 720. Cut recovery went from 38 / 720 to 105 / 720. Mean difference went from 8.9444 to 17.0833.
- Sign test: the published descriptive value was p = 0.122078, with 18 positive, 9 negative, and 9 zero differences. Under true labels all 36 differences are positive, with descriptive p about 2.91e-11.
- Pair status: only 14 of the 18 saved pairs have both items passing the true cut screen.

The corrected counts are a descriptive rescore. They are not the registered confirmatory result, because the old cut screen and pair selection used the wrong labels. The separate frozen follow-up was made to test the corrected rule on frozen pairs.

## What I want reviewers to answer

1. Is the label error described correctly? Does it explain why only outside items were affected?
2. Does the fixed builder set the target label from the candidate text, and does its check reject a mismatch?
3. Does the erratum rescore use only the saved replies and the true labels, with no new draws or changed items?
4. Do the reported counts and difference counts match the corrected report and the saved data?
5. Is the status clear? The correction note should not call the published erratum a draft.
6. Does the erratum state clearly that record 25252400 was not edited and that its wrong numbers are withdrawn?
7. Are the claims limited correctly? The corrected rescore must not be presented as the registered confirmatory result.
8. Is the follow-up record 25257889 kept separate from this paper and erratum?

## Start with these files

- `core/OUTSIDE-REVIEW-INVITATION.md`
- `core/OUTSIDE-REVIEW-CHECKLIST.md`
- `core/CORRECTION-NOTE.md`
- `core/pairs.v3.corrected.report.json`
- `core/pairs.v3.report.json` (original report, for comparison)
- `reference/` only if you want to check hashes or source files

Please send comments by email. Do not edit files. A short check of one or two questions is useful.
