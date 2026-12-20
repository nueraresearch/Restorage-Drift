# Submission checklist

This is a venue-neutral checklist. **No target journal has been selected.** Confirm every item against the chosen venue's current author instructions; do not assume the rules below are that venue's rules.

## 1. Manuscript files

- [ ] Main article source: `Restorage Drift.md` and the required upload format, with the built `Restorage Drift.pdf` and `Restorage Drift.docx` checked against the source.
- [ ] Title: “Restorage Drift: A Theory of Information State Evolution Under Repeated Compression and Reconstruction”.
- [ ] Author: J.B.T. Beebe, Independent Researcher; ORCID 0009-0009-2394-9714; corresponding email jbbeebe@student.fullsail.edu.
- [ ] Abstract is the exact current abstract from the manuscript (see `ABSTRACT-KEYWORDS-DECLARATIONS.md`).
- [ ] Keywords are the eight manuscript keywords (see `ABSTRACT-KEYWORDS-DECLARATIONS.md`).
- [ ] Main text is 9,926 words in the current source and 22 pp in the current PDF, within this series' 10,000-word limit. Confirm the venue's own word limit, whether it includes abstract/references, and whether the paper must be shortened.
- [ ] Figures are present, legible at the venue's required resolution/size, with captions and permissions/attribution checked. Current figures are `figures/fig1-cycle.png` and `figures/fig2-drift.png`.
- [ ] References follow the venue's style and every in-text citation has an entry.
- [ ] Supplementary Material S1 (`Iterative-Summarization Protocol.pdf` / `.docx` / `.md`) is uploaded only if supplements are accepted, and is labelled as a proposed protocol, not as completed empirical work.
- [ ] Blinding or line numbering is applied if the venue requires anonymous review; remove identifying metadata from files if required.
- [ ] Any required highlights, graphical abstract, cover image or data statement is prepared separately.

## 2. Abstract, keywords and declarations

- [ ] Abstract length is within the venue's limit in words/characters. The current abstract is the one in `ABSTRACT-KEYWORDS-DECLARATIONS.md`; do not shorten it without checking that the claims and limits remain accurate.
- [ ] Keywords match the venue's count and separator rules.
- [ ] Funding: “None to declare.”
- [ ] Conflicts of interest: “The author declares no competing interests.”
- [ ] Ethics: “Not applicable. No human participants or animals were involved.”
- [ ] Author contributions (CRediT): Conceptualization, Methodology, Formal analysis, Writing – original draft, Writing – review & editing.
- [ ] Licence: CC BY 4.0 for the paper and archived record; build scripts are additionally offered under MIT at the reader's option. Confirm this is compatible with the venue's licence terms.
- [ ] If the venue requires a statement that the manuscript is not under consideration elsewhere, the author must confirm it before submission.
- [ ] If the venue requires a declaration about generative-AI use, complete it truthfully in the venue's own form.

## 3. Data and code availability

- [ ] State clearly that the paper reports no new empirical data and is a theoretical contribution.
- [ ] State that S1 is a proposed protocol and has not been run; no chain data, coded evidence or confirmatory item set exist in this repository.
- [ ] Link the separate empirical records and explain their limits:
  - screening record 25101790 — https://doi.org/10.5281/zenodo.25101790
  - original paired record 25252400 (target-label error in 40/80 items; affected numbers withdrawn) — https://doi.org/10.5281/zenodo.25252400
  - published erratum 25254730 (corrected rescore is descriptive, not confirmatory) — https://doi.org/10.5281/zenodo.25254730
  - frozen corrected follow-up 25257889 — https://doi.org/10.5281/zenodo.25257889
  - completed follow-up 25349321 (confirmatory only for the frozen one-step contrast) — https://doi.org/10.5281/zenodo.25349321
  - current published preprint v1.3.1, record 25386527 — https://doi.org/10.5281/zenodo.25386527
  - small qwen replication — `registration-pack/pairs-v3-replication/`
- [ ] Link the repository materials: `EVIDENCE-MAP.md`, `RESEARCH-HISTORY.md`, `REPRODUCING.md`, `PREDICTION-AUDIT.md`, `scripts/prediction_audit.py`, `check_thresholds.py`, `simulation.py`.
- [ ] Do not claim that a v1.4.0 DOI exists unless and until a release has been deposited. Do not upload API keys, tokens or credentials.
- [ ] Do not publicly upload the withheld forty-item confirmatory set or its item text; the contamination screen depends on the target model not having seen it.

## 4. Cover letter and venue fit

- [ ] `COVER-LETTER.md` is dated, addressed to the correct editor, and has every bracketed placeholder filled.
- [ ] Venue-specific statement of fit is added if requested.
- [ ] Suggested reviewers are added only if the venue asks; none are supplied in this template.
- [ ] Opposed reviewers or conflicts are disclosed only as the venue requires and only if true.
- [ ] Confirm the venue's preprint policy; the current public preprint is v1.3.1 record 25386527.
- [ ] Confirm article type and whether a theoretical paper with an unrun protocol supplement is in scope.
- [ ] Confirm whether the venue requires a completed empirical study and, if so, whether this theoretical manuscript is suitable at all.

## 5. Portal and final checks

- [ ] Author account, affiliation and ORCID are correct in the portal.
- [ ] Order of authors is correct (single author).
- [ ] All co-author approvals (none beyond the sole author) and any funding/ethics forms are complete.
- [ ] Files open and build cleanly; run `python3 check_thresholds.py --build`, `python3 release.py check` (at the tag), `python3 registration-pack/pairs-v3-followup/verify_and_rerun.py` if the follow-up files are present, and `python3 scripts/prediction_audit.py`.
- [ ] Final PDF and DOCX match the submitted source and declarations.
- [ ] Save the submission confirmation, manuscript ID and date in the author's records.
