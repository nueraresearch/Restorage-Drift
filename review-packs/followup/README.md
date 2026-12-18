# Outside-review pack: completed pairs-v3-followup report

This pack is for outside review of the completed follow-up report and the
revised theory preprint.

- Completed report: `FOLLOWUP-REPORT.md`
- Report metadata: `followup.report.metadata.json`
- Analysis JSON: `pairs.followup.report.json`
- Revised preprint: https://zenodo.org/records/25386527
  (DOI `10.5281/zenodo.25386527`, version 1.3.1, posted 18 December 2026)

The frozen follow-up record is 25257889, version `pairs-v3-followup`,
DOI `10.5281/zenodo.25257889`. The completed report is published as record
25349321, version `pairs-v3-followup-report`,
DOI `10.5281/zenodo.25349321`. It is linked to 25257889, 25252400,
25254730, and 25101790.

## Core review files

1. [FOLLOWUP-REPORT.md](core/FOLLOWUP-REPORT.md)
2. [OUTSIDE-REVIEW-INVITATION.md](OUTSIDE-REVIEW-INVITATION.md)
3. [OUTSIDE-REVIEW-CHECKLIST.md](OUTSIDE-REVIEW-CHECKLIST.md)
4. [followup.report.metadata.json](core/followup.report.metadata.json)
5. [pairs.followup.report.json](core/pairs.followup.report.json)

Please do not edit files. Send comments by email.

## New analyses and notes added 18 December 2026

- [THEORY-BRIEF.md](THEORY-BRIEF.md): one-page theory brief.
- [PREPRINT.md](PREPRINT.md): revised theory preprint record and DOI.
- [IDENTIFICATION-LIMIT.md](IDENTIFICATION-LIMIT.md): worked two-history
  example and measurement recipe for the latent-evidence limit.
- [RELAX-ASSUMPTIONS.md](RELAX-ASSUMPTIONS.md): candidate regeneration and
  non-geometric evidence decay extensions.
- [OPEN-CHAIN-DATA.md](OPEN-CHAIN-DATA.md): exploratory analysis of open
  Acerbi & Stubbersfield transmission-chain data.
- [UNUSED-PAIRED-DATA.md](UNUSED-PAIRED-DATA.md): 35 unpaired passing items
  and the four pairs with cut recoveries.
- [REPLICATION-QWEN.md](REPLICATION-QWEN.md): small frozen qwen replication
  of the paired screen.
- [EMAIL-SEND-LOG.md](EMAIL-SEND-LOG.md): 29 reviewer emails sent, with IDs.
- [LATER-REVIEWER-NOTE.md](LATER-REVIEWER-NOTE.md): plan for the 8 theory
  reviewers; not sent.

## One-command rerun

From the repository root:

```sh
python3 registration-pack/pairs-v3-followup/verify_and_rerun.py
```

It checks frozen hashes, raw draws and condition counts, rebuilds the report
in a fresh temp folder, and fails unless the rebuild is byte-identical.

## New reviewer list

- [NEW-REVIEWERS-20.md](NEW-REVIEWERS-20.md): 20 new reviewers with public
  source URLs, verified institutional emails, and 1 to 2 focused questions.
