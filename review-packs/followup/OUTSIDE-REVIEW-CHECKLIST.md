# Outside-review checklist: completed pairs-v3-followup report

Use this checklist with the completed report, the frozen follow-up pack, and
the earlier records. Please do not edit files. Send comments by email.

## 1. Label rule

- The target label is the label of the candidate whose text equals
  `target.text`.
- The fixed builder corrected 40 B2-outside labels.
- Check that the item set and analysis use this rule everywhere.
- Check that no item still uses the old label.

## 2. Frozen pairs

- The 20 pairs were frozen before any new kept draw.
- Each pair has one B2-inside item and one B2-outside item.
- Both items in each pair pass the true cut screen.
- Pairing used the greedy rule on the L1 distance between cut-text answer
  distributions, with ties on item IDs.
- Check the pair list, the freeze file, and the freeze hashes.

## 3. Reused draws

- The cut screen reuses saved cut draws from record 25252400 for all 80 items
  (1,600 draws). No new cut draw was made.
- Kept draws reuse saved draws for 9 paired items (180 draws).
- The other 31 paired items needed 620 new kept draws (20 each).
- Total draws after completion: 2,400 (1,600 cut + 800 kept).
- Check that no condition was added, replaced, dropped, or padded after the
  freeze.
- Check that all 120 conditions have 20 draws and no condition is missing.

## 4. Sign test

- The primary test is the exact two-sided sign test at p = 1/2 on the 40 item
  differences (kept minus cut), with one B2-inside and one B2-outside item per
  pair.
- Zero differences are excluded from the test count, as fixed in the freeze.
- Check the positive, negative, and zero difference counts.
- Check the mean difference, kept and cut shares, and by-position results.
- Check that the test count and p value match the reported counts.

## 5. Claims

- Check that the summary, interpretation, and metadata match the data.
- Check that the report does not overclaim beyond the frozen 20 pairs.
- Check that the report states that the 35 true-passing unpaired items are not
  part of the paired test.
- Check that the report does not claim to repair the withdrawn numbers in
  record 25252400.
- Check that the report states that records 25257889, 25252400, 25254730, and
  25101790 remain unchanged.

## 6. Data, code, and files

- Check that `pairs.followup.report.json` has status `complete`.
- Check that the work and raw files match the report counts and model.
- Check that the frozen item set, paired set, manifest, freeze, and scripts
  match their SHA-256 values.
- Check that the final report and metadata carry the fresh report hashes and no
  placeholders.

## 7. Reply

Please send:
- A short overall view: publish as is, publish with a note, or do not publish.
- Any blocking issue, with the file and line or field.
- Any should-fix issue or optional comment.
- Which checklist items you checked.
