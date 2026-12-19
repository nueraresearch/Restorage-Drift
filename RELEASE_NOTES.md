# Restorage Drift v1.4.1

Theory paper and its companion proposed direct-validation protocol, with a documented empirical research programme archived separately. The direct protocol has not been run. This patch revision answers an independent audit of v1.4.0's S1 statistical calibration and construction record, including provisional paired-design null calibrations; no new empirical data were collected.

## Contents

- `Restorage Drift.md` — the theory paper, source text, 9,949 words.
- `Restorage Drift.pdf` `.docx` — the paper as built at `v1.4.1`, 22 pp (19 pp in the v1.3.1 preprint record 25386527).
- `Iterative-Summarization Protocol.md` — Supplementary Material S1, source text.
- `Item-Construction Standard.md` — auditable construction rules for item sets, included from the audit revision.
- `Iterative-Summarization Protocol.pdf` `.docx` — S1 as built at `v1.4.1`, 21 pp (16 pp in the v1.3.1 preprint record 25386527).
- `scripts/null_calibration.py` — reproducible provisional paired-design null calibrations for Predictions 1, 5a, 5b, 7 and 9.
- `RESEARCH-HISTORY.md` — archive checks, chronology, evidence classification and traceability.
- `EVIDENCE-MAP.md` — claim-to-evidence map and correction history.
- `PREDICTION-AUDIT.md` and `scripts/prediction_audit.py` — prediction audit, validation levels and reproducible power calculations.
- `REPRODUCING.md` — offline verification and rebuild commands.
- `submission/` — venue-neutral cover letter, checklist, abstract, keywords and declarations.
- `review-packs/` — erratum and follow-up outside-review packs.
- `registration-pack/pairs-v3-replication/` — frozen qwen replication code, inputs, draws and report.
- Both figures, and the scripts that produce all of it.

The paper's `.pdf` and `.docx` are the `v1.4.1` builds, made from the Markdown in this tree: they carry the 1.4.1 version line and keep the theoretical-scope strengthening, the direct-validation standard and the corrected empirical-status statement. S1's pair is the `v1.4.1` build with the audit corrections. `python build.py` and `python make_docx.py` reproduce both pairs byte for byte from the source.

## What changed in 1.4.1

- Adds `Item-Construction Standard.md` to the tree and records the construction rules for target selection, rival shares, B2 strata, pairing and record validity. The two legacy eight-item pilot sets fail the current `[1/2, 5/8)` bound and are labelled construction fixtures only.
- Changes Prediction 5c's pair-level null from `1/16` to the conservative `1/4` bound. The pair event is a subset of the first chain's upper-set event, so no independence between paired chains is assumed; alpha is `3.0e-5`.
- Adds **provisional paired-design calibrations** for Predictions 1, 5a, 5b, 7 and 9 in S1 Section 7.2 and `PREDICTION-AUDIT.md`, reproduced by `scripts/null_calibration.py`. **None is frozen or established.** Prediction 1 uses the exact discordant-item sign/McNemar null; 5a a strict no-drift matched-start simulation (`p0 = .016` working bound); 5b the conservative dependence-free pair bound `1/4`; 7 the paired shared-paraphrase null `p0 = 2/3` (the current 28/40 line has alpha `.397`; candidate 34/28 has alpha `.0079` but low power at `p1 = .80`); 9 a within-item permutation null with no fixed `p0`. Corrects the crossed 5a/5b labels and planning rates. Section 7.1 rates remain planning arithmetic, and the execution gate stays closed until the new calibration is frozen.
- States explicitly that the forty-item confirmatory set does not exist yet, has not been measured, screened, paired or registered, and that S1 is not ready for confirmatory execution. Corrects the same wording in the submission package and evidence map.
- Records the published v1.4.0 record (25395765), tag, release and archive verification in `RESEARCH-HISTORY.md`.
- Rebuilds both PDFs and DOCX files; S1 is 13,022 words / 21 pp, the paper remains 9,949 words / 22 pp.

## What changed in 1.4.0

This release prepares the theory paper for journal submission and records the Phase 1–5 strengthening. No new empirical data were collected; the direct multi-cycle protocol remains proposed and unrun.

### Theory paper

- Marks each proposition and corollary as a theoretical claim, defines every central construct, states seven scope limits, and gives local assumptions, readings and limits for each result.
- Adds a narrow novelty statement relative to iterated learning, a direct-validation standard, an empirical-status summary and a corrected Data availability statement.
- Reports the follow-up reuse structure: 1,600 cut draws and 180 kept draws reused, 620 new kept draws added, and confirmatory status only for the frozen one-step contrast.
- Restricts the closed-form removal-cycle corollary to the strongest rival above the initial floor and updates `closed_form_T_A()` and its checker fixture.

### Protocol S1

- Adds Prediction 1 null-sensitivity values.
- Replaces the independent-only joint-power remark for Prediction 5 with exact values under a stated beta-binomial dependence model.
- Specifies failure and indeterminate bands for Predictions 6 and 7 median effects, B1 censoring under Prediction 9, and Prediction 9 counting and censoring.
- States that the closed-form expression for `T_A` is restricted to its stated conditions.

### Audit, evidence and submission

- Adds `PREDICTION-AUDIT.md` with the nine-prediction audit table, three validation levels, operationalization hierarchy and outcome logic; `scripts/prediction_audit.py` reproduces the arithmetic.
- Adds `EVIDENCE-MAP.md` mapping claims to records, data, scripts, reports and limits, with correction history and follow-up reuse counts.
- Adds `REPRODUCING.md` with offline verification, rebuild and archived-analysis commands.
- Reconciles the published erratum status: record 25254730 is published; the archived note's pre-publication wording is preserved only in the byte-exact archived copy.
- Adds the venue-neutral `submission/` package; no journal is selected and no portal submission is made.
- Version labels move to `1.4.0`; all four binaries are rebuilt and the deposit inventory is regenerated.

## What changed in 1.3.1

- Synced the tree with the published v1.3.1 preprint (record 25386527): paper header, PDF and DOCX rebuilt.
- Version lines and release labels moved to `1.3.1`; the quoted paper count was 8,963 words.
- Added the frozen qwen replication folder to the tree.

## What changed in 1.3.0

The amendments made after `v1.2.12` ship, the word limit rises to 10,000, and the probe rules are written where the design needs them.

### Paper

- Abstract rewritten: Proposition 4's prior-mass cutoff and closed-form removal cycle are stated with their conditions, the latent status of $E_n$ is named, the Mandela Effect appositive is dropped, and the closing is tightened.
- §2's re-storage requirement and Resource Constraint Principle restated shorter; §3's examples reframed so the attractor is the mode of the surviving support and no scholarly claim rests on a popular website; §4's cultural-attraction bullet tightened.
- Proposition 4 recast as prior-determined terminal support without a fixed-leader assumption: candidates that clear the relative floor at cycle $N$ survive exactly when $P(x) \ge \theta^{(1-\alpha)/\beta}P^*$, where $P^*$ is the largest prior among them. The closed-form removal cycle becomes a corollary with the leader condition stated explicitly, and §5.6 updates its reference to that corollary.
- §5.9 adds an identification paragraph: $S_n$ alone cannot separate direct removal from evidence decay, so an independent, pre-specified measure of $E_n$ is required; the protocol's text score is a proxy, not $E_n$ itself. It also notes that for $\alpha \ge 1$ the recursion does not contract and that candidate generation would need its own operator.
- §5.10 is retitled and rewritten as exclusions internal to the stated model, not model-independent claims.
- §7 adds four discriminating contrasts against single-pass prior dominance, fixed-support reweighting, undirected noise and spontaneous recovery; the reviewer-sample remark is removed.
- The Broome (2009) website reference is removed; Prasad & Bainbridge (2022) carries the scholarly claim and the popular examples are labelled illustrations.
- Word limit raised to 10,000 words (was 8,000); the paper stands at 8,693 words, 19 pp.

### S1

- §2, §6, §8 and §9 state the parsed-denominator policy: an unparsed reply is recorded as `none` and excluded from the denominator of $m_n$ and every derived measure, which now use the parsed count.
- A measurement with fewer than 60% parsed draws (12 of 20, 36 of 60) is void and its chain is recorded as failed.
- Each probe draw is persisted as an audit row per chain and cycle; a run-level refusal monitor halts a run at more than 10% unparsed over its first 300 measurements or a 5-point arm spread when a further arm reaches 40 measurements, recording the rates and the decision with the run.
- §8 states the three measurement facts the count lines inherit (equal chain weights, ties scored against support, sampling error carried) and the two stopping rules.
- Prediction 5c now states Proposition 4 with $P^*$, the largest prior among candidates that clear the floor when removal first reads the record, and notes that this need not be the record's initial leader.

### Record and release

- `DECISIONS.md` gains the 10,000-word limit (superseding 8,000) and three decisions: unparsed replies renormalised over parsed, the probe audit trail with a 60% minimum parsed count, and the run-level refusal monitor.
- `release.py check` now fails when a deposit newer than the cited one has not been folded into the citation; `RELEASING.md` records the audit.
- `check_thresholds.py` gains `check_prop4_support()`: it holds Proposition 4's terminal-support cutoff to `simulation.py` on a fixture whose leader changes at cycle 1 and on 240 seeded draws. `tests/mutation_check.py` breaks both the stated cutoff and the checker's cutoff computation.
- Version lines `1.3.0`; the post-deposit update moves the citation to `v1.3.0` (record 25247102). Both `.pdf`/`.docx` pairs are rebuilt at `1.3.0`; no claim or threshold moves.

## What changed in 1.2.12

The release ritual is one command, and the two stale lines it used to leave behind are fixed.

`release.py` bumps the version labels, runs the build, regenerates the inventory from the
index (`git write-tree`, so no provisional tag, no amend and no tag move), rewrites the four
artifact rows, tags, and then verifies the served archive by hashing every member against the
tag. `RELEASING.md` is the runbook: the four commands, what each audit reads, and what to do
when verification fails. `check` also audits two things no clause read before — the artifact
table's version label, and the tags named in command-shaped prose — which is how the two
stale lines below were found.

- `DEPOSIT.md` said "25 members" in two places; the inventory has 26 files.
- Its inventory examples said `--inventory v1.2.1` and printed `match v1.2.1`, two releases
  behind. That passage now points at `release.py` instead of the provisional-tag ritual.
- The tree gains `release.py` and `RELEASING.md`, so it is 28 files.
- Version lines `1.2.12`; the paper's text, references and page count do not move in the deposited
  tree, and neither does S1's page count. S1's text is amended after the tag: §2, §6 and §8 now
  state the parsed-denominator policy, the 60% parsed floor and the run-level refusal monitor, which
  takes S1 to 10,634 words and is not in the `v1.2.12` record.

## What changed in 1.2.10

The record now cites the deposit that exists. Nothing in the paper or S1 moves.

`v1.2.9` was deposited on 4 December 2026 as record 24825293 (DOI 10.5281/zenodo.24825293),
and its archive — `nueraresearch/Restorage-Drift-v1.2.9.zip`, 1,677,601 bytes, 26 members —
is byte-identical to tag `v1.2.9`. The README, `DEPOSIT.md` and this file named `v1.2.1`
instead — the deposit from before Section 5.6's conditions — so a reader holding the tree that
named it cited a version eight releases behind.

Publishing a release deposits it, so a tree's own version DOI exists only after the release
that mints it, and the file that describes a tree can only name the deposit before it. Both
files now say which deposit they name and how to reach the one for this tree: the newest
version under the concept DOI 10.5281/zenodo.24655062.

- Version lines `1.2.10`; the paper and S1 text, references, word counts and page counts do
  not move.

## What changed in 1.2.9

The word limit now has a decision record of its own, and reading the built paper found nothing
to correct.

- `DECISIONS.md` is new. It records the 8,000-word limit as the author's own for this series
  rather than an external journal's, states that it covers the theory paper and not S1, says that
  nothing in the tree enforces it as a ceiling, and says that 8,500 needs the author's express
  permission, which nothing here grants or implies.
- `README.md` links that decision from the sentence that states the limit.
- The built paper was read at 1.2.8 — every reference, and the sentence §4 gives each of the
  five citations. They read cleanly. The two apparent joins in §4's extracted text come from
  text extraction collapsing a bold run, not from the build: the Markdown source has the spaces.
- Version lines `1.2.9`; the paper and S1 text, references, word counts and page counts do not
  move.

## What changed in 1.2.8

Each of the five citations now has a sentence saying what it supports, in the paper's own voice,
instead of standing in a bare parenthetical. The paper stands at 8,000 words, 0 under the 8,000
limit, and now 18 pp.

- Alemohammad et al. (2024) support the autophagous-loop claim: without enough fresh real data,
  each generation loses quality or diversity.
- Dohmatob et al. (2024) support the reading of collapse as a change of scaling laws, with the
  distribution's tails lost.
- Bertrand et al. (2024) support the stable-versus-collapsing retraining distinction, set by the
  initial fit and the proportion of clean data.
- Shumailov et al. (2024) support the empirical report of degradation itself, and now carry the
  empirical claim in a sentence rather than a parenthetical.
- Suchow, Bourgin & Griffiths (2017) support treating one system's repeated updating as a population
  process, which is the no-learner-teacher-boundary claim of Section 4.
- Mahowald et al. (2024) support the separation of formal from functional linguistic competence,
  which is why an emitted answer is not evidence of functional use in Section 5.9.

The limit's provenance is now recorded where the limit is stated: `README.md` says it is the
author's own for this series, first stated at 1.2.7, and takes effect from `CHANGELOG.md`, and that
it may rise to 8,500 only with the author's express permission. No such permission is recorded in
this tree, so 8,000 remains the limit in force.

## What changed in 1.2.7

The limit is raised to 8,000 words, and the twelve passages that 1.2.6 trimmed to pay for
its citations are back. The paper stands at 7,673 words: the 7,499 of 1.2.5 plus the 174
words of the restored passages. Nothing is added beyond them, so the extra 327 words of
headroom are unused for now. The limit line in `README.md` now says which limit it is — this
series' own — rather than leaving it to an unnamed journal.

## What changed in 1.2.6

Five citations a reviewer asked for are now in the paper, and the text was tightened to pay for
them without moving the word count. Section 4's model-collapse bullet now cites Alemohammad et
al. (2024) on the self-consuming loop, Dohmatob et al. (2024) on collapse as a change of scaling
laws, and Bertrand et al. (2024) on when iterative retraining is stable; its iterated-learning
bullet cites Suchow, Bourgin & Griffiths (2017) on the same recursion describing learning within
one mind and transmission between minds; and Section 5.9 cites Mahowald et al. (2024) where it
warns that an emitted probability or answer is not itself evidence.

The entries cost 154 words and the parentheticals 20. Twelve passages paid for them: the
duplicated restatement of the Resource Constraint Principle in Section 2, two compressed
formulations in Section 4, the closing sentences of Sections 5.7, 5.8 and 5.9, the cross-layer
caution and organizational example in Section 6, and two sentences in Section 7. Nothing
theoretical is removed and no claim changes; the count is 7,499 words before and after.

## What changed in 1.2.5

The README's byline read `Nuera RDL, Monte Vista, Colorado` while the paper's author block and
`.zenodo.json` both give `Independent Researcher`. The README now gives `Independent Researcher`
as well, so the three agree. No paper or protocol text moves: the two sources differ from
`1.2.4` only in the version line they carry, so their word counts, page counts and every number
in them are unchanged. The inventory moves with `README.md`, and `DEPOSIT.md` records the new
tree.

## What changed in 1.2.4

Section 5.6's closed form for `$T_A$` was quoted unconditionally and is not exact
unconditionally. The form tracks the ratio to `$m$`, the strongest rival above the floor, while
the removal rule compares every candidate with the leader, so the form holds only while the
record leads at cycle 0 and `$m$` still leads at removal. Where a third candidate takes the
lead, it sets the floor the target is measured against and the form reports the removal a cycle
late: 4 where the rule gives 3, for a draw a reader can reconstruct from the stated priors and
shares.

The paper now states both conditions and says the form fails when another candidate leads
first. `simulation.py` gains `closed_form_applies()`, which re-plays a draw under the rule and
rejects it unless both hold, so the form is quoted only where it is exact;
`check_closed_form_conditions()` runs the lead-change draw and 240 seeded draws, rejects the
one and holds the form to the rule across the other, and `tests/mutation_check.py` disables the
guard and expects the checker to name the draw. The paper's word count is unchanged at 7,499;
no threshold, count or other result moves.

## What changed in 1.2.3

No text, result, threshold or claim moves. `--archive` now holds the served archive to the
`DEPOSIT.md` inside it — every member against the row beside it, its self row against its own
size, and its `Total` against the sum of its rows — and only then compares that manifest with
this tree's. A member whose row differs is newer than the deposit and passes; a member whose
bytes differ while its row does not is a contradiction and fails. The hand-maintained list is
gone, so a post-deposit edit costs its row and nothing else. `tests/mutation_check.py` gains a
seeded fault for the contradiction case: it edits a file the deposit holds unchanged, without
touching its row.

## What changed in 1.2.2

No text, result, threshold or claim moves. `v1.2.1` was deposited on 4 December 2026 as
record 24821322; this patch moves the version lines and every DOI and citation reference to
that record, so the tree a reader holds names the deposit it came from. `DEPOSIT.md` now
inventories this tree and records the served archive's MD5.

## What changed in 1.2.1

No result, threshold or claim moves. S1's §3.1 probe now offers each candidate as its label and its text together (`1. A — 84 land reports`) instead of a bare label, because a label alone has no referent: the label-to-text mapping is construction data the model never receives, so a reply to labels alone measures position rather than the mass the record gives a candidate. The stored state is still withheld from the prior measurement and still never carries the options, so the probe stays a scored, discarded measurement rather than a re-storage event. The registration pack outside this deposit is amended to match: Arm A, C and E record shares are rebuilt into the survivable band [1/2, 5/8), and the record texts are materialised once into `records.jsonl`, which the loop refuses if it does not match the set digest.

## DOI

- Deposited repository record: `v1.3.0` — version DOI 10.5281/zenodo.25247102, https://doi.org/10.5281/zenodo.25247102
- Preprint record: `v1.3.1` — 10.5281/zenodo.25386527, https://doi.org/10.5281/zenodo.25386527
- Concept DOI (all versions): 10.5281/zenodo.24655062 — https://doi.org/10.5281/zenodo.24655062
- Zenodo record: https://zenodo.org/records/25247102, published 15 December 2026
- Lab page: https://nueraresearch.com/papers/restorage-drift/
- Deposited before it: `v1.2.12` — 10.5281/zenodo.24829858; `v1.2.11` — 10.5281/zenodo.24825984; `v1.2.10` — 10.5281/zenodo.24825769; `v1.2.9` — 10.5281/zenodo.24825293; `v1.2.1` — 10.5281/zenodo.24821322

This tree is `v1.4.0`; the deposit it comes from is `v1.3.0`, record 25247102, which holds
the repository at tag `v1.3.0` byte for byte: `nueraresearch/Restorage-Drift-v1.3.0.zip`,
1,718,761 bytes, MD5 `6e445d164bbddd1977c9b78754d85bad`. The v1.3.1 tag has no GitHub release
or Zenodo repository archive; its paper was posted as preprint record 25386527. Earlier deposits
stay frozen at their own DOIs; the v1.4.0 GitHub release will be archived as a new version.

## Figures

Both figures are set entirely in Latin Modern — labels, glosses, tick labels, legend and the β in Figure 2's parameter key — the same faces as the manuscript, so no figure introduces a second typeface. `figures/make_figures.py` finds those fonts through `kpsewhich`; it holds no hard-coded system font path.

## Build

Both PDFs rebuild byte-for-byte from a clean clone of the tag they were made from, `v1.4.0`: `build.py` pins the timestamp pdfTeX writes and replaces each trailer `/ID` with a digest of the file, and `make_docx.py` pins the document dates and zip timestamps.

## What is claimed

Section 5 separates three things that a single measure conflates: which candidates a system can still represent, how much evidence survives for each, and how much reconstructed probability each receives. Two compression pathways are modelled apart — irreversible candidate removal and evidence decay below an availability threshold — and the model yields three conditional results: nested active support, finite support stabilization, and convergence of the reconstruction to a power-weighted prior restricted to the survivors. Section 5.5 attributes that convergence to Griffiths & Kalish (2007) and claims only the restriction of the limit to the surviving support, which is what makes the attractor depend on which candidates survived. Drift is three outcomes rather than two: gradual probability drift, direct representational loss, and delayed evidence-mediated loss. Section 5.8 records why the fixed-*k* truncation used in earlier drafts cannot produce the latter two: with positive retained weights it selects a support once and then does nothing.

## What is not claimed

No validation of the full multi-cycle framework, and no validation in human memory, organizations, cultural transmission, or AI systems — cross-system application is stated as a hypothesis throughout. The related paired-recovery studies test a one-step kept-versus-cut contrast in language models and do not establish the complete mechanism. No independent registry preregistration exists; the protocol is a proposed direct-validation document that has not been run.

## Not part of this release

`Human Restorage Study.*` — working design document, v1.2 — and `Registration Fields Draft.md` — unreleased draft of OSF preregistration fields. Both are withheld from the archived tree, so neither is part of the DOI record; they remain local working files, untracked and untagged. Neither is cited by the paper. The draft's figures are now derived from the protocol and re-checked against it on every build made where the file exists, and the three values S1 leaves open — the model snapshot, the archive that will hold the run's output, and the share of excluded chains at which an arm is declared compromised — are settled there by value: an open-weights snapshot pinned by revision string, one OSF project holding every artifact class, and a 10% share at which a compromised arm is flagged rather than voided. The exclusion rules were already fixed: five objective clauses, three redraws, and no rule added after the first chain. The registration itself has not been filed.

## Licence

Everything here, and in the archived record, is CC BY 4.0. The build scripts are additionally available under MIT, at your option. See `LICENSE`.
