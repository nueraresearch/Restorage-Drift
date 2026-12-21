# Changelog

All notable changes to Restorage Drift are recorded here. The manuscript's own
version line is kept in step with the release tag, so a reader holding a PDF can
tell which release it came from.

## [1.0.0] — 2026-11-27

Initial release. Theory paper plus Supplementary Material S1. No empirical data.

### Paper

- Theory paper at 17 pp, 7,006 words, within a 7,500-word limit.
- Abstract, keywords, falsifiability conditions, open research questions,
  declarations, and 19 references.

### Attribution and scope

- Section 5.5 demotes the attractor result to a cited fixed point of iterated
  Bayesian learning (Griffiths & Kalish, 2007) instead of presenting it as a
  finding of this paper, and states the mapping explicitly: `β/(1−α)` is a
  temperature on the prior and `α` sets how many cycles of evidence survive.
- The claim is re-pointed at the surviving support: the limit is the prior
  restricted to the candidates that remain, so systems matched on prior and
  parameters diverge if their compressions removed different candidates.
- Section 5 separates gradual probability drift, direct representational loss,
  and delayed evidence-mediated loss, with *T*<sub>A</sub> distinguished from
  *T*<sub>d</sub> and *T*<sub>o</sub> (see the model replacement note below).
- Kirby, Dowman & Griffiths (2007) cited in Sections 4 and 5.5 for
  bottleneck-governed departure from unbiased copying; their MAP result is
  described as magnification of the prior's ordering, not as a power law.
- Sections 4 and 7 split the inherited result from the paper's own claim, so
  neither implies the convergence theorem is new.
- Abstract no longer presents convergence-on-the-prior as the framework's
  finding, and no longer describes the test as already pre-registered.

### Citations added before release

- Section 4 cites the iterated-learning treatment of model collapse directly
  (Ren et al., 2024; Guo et al., 2026) and the compression–communication
  tradeoff (Kirby et al., 2015), which was the result the model-collapse bullet
  had been relying on without naming. The bullet now separates this framework
  from that account on two points rather than by assertion: there the hypothesis
  space is fixed in advance by a frozen base model and every cycle carries a
  learning step, whereas here the retained set is produced by the trajectory and
  re-storage alone closes the loop.
- Section 7 records that the filter contrast in Guo et al. (2026) — uninformed
  filtering indistinguishable from no filter, quality-grounded filtering
  sustaining structure — is the artificial form of the paper's own prediction
  that only a check which restores state can move *T*<sub>d</sub> outward.
- The Bayesian and predictive-frameworks bullet in Section 4, which previously
  made a literature claim with no citation, now cites Clark (2013).

### Model replaced before release

- Section 5 was replaced with a model that separates three objects the previous
  version conflated: the candidate space *K*ₙ, the evidence state *E*ₙ(*x*), and
  the reconstructed distribution *S*ₙ. Section 5.8 states the reason: with fixed
  *k*, positive retained weights and a positive prior, top-*k* truncation selects
  a support once at the first compression and then does nothing, because
  reconstruction only reweights within the set it has already chosen. The
  previous version's central claim — endogenous, trajectory-dependent support
  truncation — therefore described a mechanism that fires once, and the two
  regimes built on it were not as distinct as claimed.
- The replacement models irreversible candidate removal and evidence decay below
  an availability threshold as separate pathways, and proves three conditional
  results: nested active support, finite support stabilization, and convergence
  to a power-weighted prior restricted to the surviving set.
- Drift is now three outcomes rather than two — gradual probability drift, direct
  representational loss, and delayed evidence-mediated loss — with *T*<sub>A</sub>
  (availability) separated from *T*<sub>d</sub> (majority) and *T*<sub>o</sub>
  (overtaking).
- The resource budget is demoted to a hypothesis throughout: the claim that
  total compression entails total prior capture, and the *W* → 0 limit that
  carried it, are removed rather than restated.
- The one-half threshold is no longer described as measuring how much of a
  reconstruction the prior supplied; it is a majority-loss convention.
- The Griffiths & Kalish (2007) attribution is retained in Section 5.5 and is
  stronger for the new model, since convergence is now proved locally and then
  attributed rather than asserted by analogy.

### Figures

- Figure 2's caption states that *k* = 4 against a four-candidate item, so
  candidate restriction is inactive: the figure isolates prior-weighted
  reweighting on a fixed support and is used to illustrate Proposition 3 and the
  separation of *T*<sub>d</sub> from *T*<sub>o</sub>. It carries no claim about
  dynamic candidate loss, and its budget labels are described as illustrative
  parameter settings rather than as a derived resource law.

### Supplementary

- S1: pre-registration-ready test protocol — five arms, nine predictions
  specified in advance, analysis plan, cost envelope. Two measures were added so
  that the protocol tests the mechanisms the theory separates rather than only
  the reweighting: an availability landmark *T*<sub>A</sub> estimated from
  recovery under a fixed probe procedure, and a blinded four-point evidence
  score for *E*<sub>n</sub>(*x*) coded from the stored text independently of
  response frequency. Both carry their own predictions, and the coding cost is
  stated as person-hours because it, not the API bill, limits the measure. Registration fields drafted while preparing the protocol are held outside the archived record as unreleased working material, so the released protocol carries no thresholds that have not been justified.
- S2 (`Human Restorage Study`, v1.2) is held outside the archived record: not
  cited by the paper and not part of this release package. Its version number
  is deliberately not reset to 1.0. Its header states the same, so the PDF cannot be read as a supplement, and it no longer labels itself Supplementary Material S2.

### Known open items at release

- OSF registration of S1 not yet created. The paper describes S1 as prepared
  for pre-registration, not as registered.
- Preprint not yet posted and no DOI at the time of release. Both were resolved on
  29 November 2026; see *Deposit* below, and the README citation now carries the DOI.

### Deposit (29 November 2026)

- The GitHub release `v1.0.0` was created and Zenodo archived the tag from it. Record
  https://zenodo.org/records/24655063; version DOI 10.5281/zenodo.24655063, concept DOI
  10.5281/zenodo.24655062; registered 2026-11-29T15:24:50Z; published, findable, open
  access. Zenodo serves GitHub's archive of the tag,
  `nueraresearch/Restorage-Drift-v1.0.0.zip`, 1,589,955 bytes, md5
  `abd0027d9c63f5b28450c7d51c85eaa4`.
- `README.md` now cites the version DOI, `DEPOSIT.md` records the deposit in place of the
  claim that no DOI exists, and `RELEASE_NOTES.md` carries both DOIs. The record's metadata
  deposited as written — preprint, issued 2026-11-27, CC BY 4.0, `isDerivedFrom` the tag —
  so the static metadata check in `build.py` was borne out by the live deposit rather than
  left as a prediction.
- The archived record is frozen at `v1.0.0`. Later work takes a new version under the same
  concept DOI; it does not edit this record.

### Corrections after first publication (27 November 2026, before deposit)

Five corrections were made to the tagged text after v1.0.0 was first published, and
before the release was deposited, together with two fixes to the build scripts:

- Abstract: the three drift outcomes were said to share an endpoint. Proposition 3
  takes its limit over the surviving set, so gradual drift leaves mass on the original
  while both loss pathways leave none. The abstract now reads as a prior-dominated
  terminus that differs in which candidates survive, which a terminal measurement
  alone need not distinguish.
- README: the same claim in the repository summary, corrected the same way.
- S1, Arm B2: the passage said a reappearance of a dropped candidate "is prior
  reconstruction". It now states only the absorbing-support consequence: the
  candidate leaves the active set and cannot return through reconstruction.
- S1, evidence landmark: the landmark was defined on the lower of the two codings
  while the rule required both coders to score below "compatible". It now takes the
  higher, so it fires only on coder agreement.
- S1, Prediction 4: "pure prior reconstruction" became reconstruction of the prior
  over the survivors.
- Build scripts: `make_docx.py` named a working document that is not in the release, so
  `python make_docx.py` failed with `missing source` on a fresh clone; its default list
  now covers the two released documents, and any other is built by passing its name.
  `figures/make_figures.py` hardcoded a MiKTeX directory under the author's user profile
  as a fallback for when `kpsewhich` was unavailable; that path is gone, and the faces
  resolve through `kpsewhich` or an `LM_FONT_DIR` override, failing with the names of the
  missing files. The figures regenerate byte-identically, so no artwork changed.

One item left the release notes rather than being corrected. The bullet recording that
Figure 1 had not been checked at print resolution described an earlier state of the
work, not the state of the release: the figure was rendered and inspected at print
resolution before deposit, and no change to the artwork followed. Removing the bullet
changes only this record, not the paper, the figures or the build.

The build is now reproducible. `build.py` pins `SOURCE_DATE_EPOCH` for the PDF step and
replaces each trailer `/ID` with a digest of the finished file; `make_docx.py` pins the
W3CDTF dates in `docProps/core.xml` and the timestamp on every zip entry. A clean clone
of the tag therefore rebuilds both PDFs and both DOCX companions byte-for-byte. All four
files were regenerated for this reason: their content is unchanged — identical extracted
text, identical `document.xml`, same page and table counts — and the only bytes that
differ from the first published files are the embedded dates, the `/ID` and the zip
timestamps.

That pass left the paper at 6,695 words (was 6,692) and S1 at 3,162 (was 3,142); both
PDFs and DOCX builds were regenerated, and the word count was updated wherever it was
quoted. Page counts were unchanged at 16 and 6.

### Second correction pass (27 November 2026, before deposit)

Four corrections from an external review, all of them in the released text:

- S1, Prediction 4: the arm B2 prediction said the later cycles "reconstruct the prior
  over the survivors". B2 copies the retained span character for character and never
  re-inserts the dropped candidate, so there is no reconstruction for that clause to
  describe. The prediction now says that any mass at the dropped candidate in a later
  measurement comes from the probe generating it out of the model's prior, not from the
  stored state, which is what the arm can actually show.
- S1, Section 9: the full-run coding estimate counted stored texts rather than codings.
  Two coders over 7,200 subsampled texts is 14,400 codings, so the full run is about 240
  person-hours, not 120. The minimal-slice figure already doubled for the second coder
  and was correct.
- Paper, Section 1: the attractor was defined as a "self-reinforcing" state configuration
  that "resist[s] further departure". Proposition 3 proves something narrower: convergence
  of the reconstructed distribution once the active support has stabilized, with the limit
  fixed by the prior restricted to the survivors. The definition now states that limit and
  says an attractor is a distribution over candidates, not a single state. The entry is
  renamed from "Attractor State" to "Attractor" so the label stops contradicting it.
- README: S1 is described as a proposed validation protocol rather than a
  pre-registration-ready one, since its decision rules are still directional.

That pass left the paper at 6,729 words (was 6,695) and S1 at 3,207 (was 3,162); both
PDFs and both DOCX builds were rebuilt and every quoted count updated. Page counts were
16 and 6.

### Registration pass (27 November 2026, before deposit)

S1 was directional where a registration needs numbers, and its probe budget priced the
base sampling rate rather than the adaptive rule. Both are now fixed.

- Section 7: all nine predictions carry a numeric criterion. Directionality is 30 of 40
  items with a failure line of 20; the survival claims are decided by hazard ratios with
  95% intervals excluding 1; re-storage additionally requires at least 20% of Arm C
  chains censored; compression necessity sets 95%, 10% and 90% tolerances across the
  three B conditions; the Arm D pair criterion is 75% of pairs ordered and a
  total-variation distance of 0.20 to the prior; mode sensitivity is two cycles in 60%
  of items; the availability-order check tolerates 2% violations as coding noise and
  otherwise reports a pipeline fault.
- Section 7 also states how a result becomes a verdict: support, failure, or
  indeterminate, with the count of indeterminate verdicts reported; intervals for every
  estimate; no family-wise adjustment across nine distinct claims; and any Krippendorff
  alpha below .80 voiding the evidence-based predictions before outcome is examined.
- Section 9 now prices the adaptive probe rule at 28 samples per measurement, the
  expectation at 20% of measurements in the [0.35, 0.65] band. Probe calls rise from
  48,000 and 480,000 to 67,200 and 672,000; totals to 69,600 and 696,000; tokens to about
  7.0M and 70M. The 10% and 30% band shares and the 60-draw ceiling are given so the
  planning figure is revised from the minimal slice instead of assumed twice.
- Section 9 also records that the minimal slice is not scored against these thresholds,
  since a 75% criterion over four items is three items, and that the 40-item run is what
  they are set for.

S1 is now 7 pp, 3,943 words (was 6 pp, 3,207). The paper is unchanged at 16 pp, 6,729
words.

### Threshold calibration pass (27 November 2026, before deposit)

Two numerical problems, both in S1, both visible only by reading Section 5.5 of the
theory against Section 7 of the protocol.

- The failure line for Prediction 1 sat at 20 of 40, which was the no-effect rate while
  one half was taken as chance. It fired on 56% of runs in which nothing was happening
  and on none of the runs the study is powered for: a verdict that cannot distinguish
  the null from the alternative. Every count-based line is now derived from exact
  binomial error rates against a stated no-effect rate, with support at alpha <= .01,
  failure at beta <= .10, and power reported. Prediction 1 becomes 26 of 40 against
  22 of 40 (alpha 1e-7, beta .005, power .95 at a .75 effect). Prediction 7 becomes 28
  of 40 against 23 of 40, its no-effect rate being one half (alpha .008, power .96 at
  .80). Prediction 9 becomes 90 of 120 against 84 of 120 (power .93). Prediction 5,
  which has only 20 pairs to work with, becomes 14 of 20 against 9 of 20 (power .79),
  and the table names it as the least powered claim.
- Prediction 9's chain count was wrong in that table. Section 8 codes three replicates
  per item and cell, so Arm A at W = 15 yields 120 coded chains rather than the 400 the
  arm runs, and a support line at 280 of 400 could not be reached by any outcome of the
  coded subsample. The line is re-derived at 120 by the same method, Section 7.1 states
  the coded count beside the row, and Section 8 states the subsample size: 120 chains
  per arm-cell, 720 in total. The table also lost its two error-rate columns, which
  hyphenated every row label at the page width; the bounds they carried are now stated
  in the sentence beneath it.
- Prediction 5 required terminals within total-variation distance 0.20 of the prior.
  Proposition 3's limit is the tempered prior, and at the theory's own illustrative
  settings that distance is 0.29, so the criterion was unsatisfiable by construction.
  S1 now tests mode agreement, which monotone tempering preserves, and reports distance
  against the implied exponent instead of scoring it. The theory states the same
  distinction in Section 5.5, with the 0.07 and 0.29 values.
- New Section 7.1 gives the derivation, the per-prediction table, a 200,000-run Monte
  Carlo check of the Prediction 1 rule, and the line between inferential thresholds and
  the tolerances of Predictions 4 and 8. Prediction 2's two adjacent contrasts are
  Holm-adjusted; nothing else is adjusted across predictions.
- Section 9 no longer says the thresholds come from no power calculation. The survival
  claims are the ones without one, and Section 9 says why.
- Prediction 5 scored two clauses on one line set carrying one no-effect rate, which is
  correct only for the mode clause: the ordering clause is not a Bernoulli event with a
  chance rate of one in four, so its alpha was meaningless as written. Section 7.1 now
  carries two rows, the mode clause anchored at .25 (a terminal mode among four
  candidates) and the ordering clause at 1/3 (the rate exchangeability gives the
  smallest of three pairwise distances when a pair's distributions share nothing), both
  on the 14-of-20 line: alpha 3e-5 and 9e-4, power .79 for each. Support requires both,
  so the prediction's error rate is no larger than either and nothing is adjusted
  between them; a split verdict is reported as indeterminate rather than as partial
  support.
- The note under that table claimed alpha never exceeds .008, which Prediction 7's
  .0083 line contradicts. The bound is corrected and the note now carries every row's
  alpha and beta (1: 1.1e-7 and .005; 5a: 3e-5 and .0039; 5b: 8.8e-4 and .0039; 7: .0083
  and .001; 9: 1e-27 and .0059), so a reader can still check each error rate now that
  those two columns are gone.
- That list was itself stale in two places, which the check below caught. Prediction 9's
  entry still carried the alpha and beta of the 400-chain version, and the "largest
  beta" sentence pointed at Prediction 1 when Prediction 9's is larger. Both are
  corrected: 9 reads 1.0e-27 and 5.9e-3, and the maximum is .0059 at Prediction 9.
  Rather than leave the next reader to find this, `check_thresholds.py` recomputes every
  row's alpha, beta and power from its unit count, no-effect rate and line, and compares
  them with the table, the note and the prediction text. `build.py` runs it first and
  refuses to make a PDF when they disagree. Four deliberate mutations — a table count, a
  note rate, a prediction count and a power cell — each stop the build.
- The Section 9 cost table was the last block of derived numbers without a guard, and it
  had already drifted once when the adaptive probe rule was folded in. The checker now
  recomputes it too: summarization and probe call counts, totals, token estimates, the
  10% and 30% band shares, the 60-draw ceiling, the probe share of calls and tokens, and
  the coding hours, all from the stated design (6 arm-cells, 10 replicates, 10 cycles,
  20 and 60 draws, 110 and 100 tokens, 40 or 4 items). Counts are compared exactly and
  only the rounded millions get a tolerance, which is what let two off-by-a-few-hundred
  call counts through on the first attempt. The design sentence and the 20 + 0.2 x 40 =
  28 rule are anchored as well, so changing a constant in one place fails. Twelve
  deliberate mutations, including a call count, a total, a band share and a coding hour,
  each stop the build.

- Word and page counts are now checked too, in README, CHANGELOG, RELEASE_NOTES and
  .zenodo.json, and doing it exposed a real error: the counts had been measured with
  `sed ... | wc -w` under the shell's default locale, which for multibyte text does not
  agree with a UTF-8 locale. It gave 6,848 against 6,853 for the paper and 5,142 against
  5,167 for S1, so every quoted word count was slightly low. The canonical definition is
  the checker's: strip the LaTeX blocks, split on Unicode whitespace, independent of
  locale. Pages are read from the built PDFs, which is why `build.py` runs the check
  before the build with `--skip-pages` and again after it.

- Section 5.6's landmark ordering was stated without its proof, and two reviews read it
  as false with four candidates. It is not: a rival that exceeds the original forces the
  original below one half, because the two shares sum to at most 1, so majority loss
  cannot follow overtaking. What four candidates do allow is the reverse gap, and the
  passage now says so with the (0.4, 0.2, 0.2, 0.2) case in the text, where no rival
  overtakes and the second landmark is infinite. Section 6 of S1 states the same convention. The same
  review objected that Section 3's examples are not evidence; the closing sentence said
  they "show" the pathways, and now says they illustrate them.

- S1 required the item set and prompts to be registered but never said what would be registered,
  so Section 3.1 now specifies the item record: the JSON Lines schema and its seven fields, the
  probe as a single stripped-prompt turn over the four candidate labels with unmatched replies
  kept as `none` in the denominator, and ground truth as a target label plus character span
  checked by script. The set itself is `items.jsonl` in the registration pack, identified by
  SHA-256 in the registration and released with the first analysis, for the reason the
  contamination screen exists: item text in this repository would sit in the training data of
  any model that later reads it. No item text is included here.

- Zenodo holds one licence per record, so the deposit could not honestly carry the old
  split ("text and figures CC BY 4.0; build scripts MIT"): the archive contains both, and
  the record-level field would have contradicted the LICENSE inside it. The record is now
  CC BY 4.0 in its entirety, with MIT as an additional option for the build scripts rather
  than a carve-out, and LICENSE says so instead of "two licences, by file type". While
  rewriting it: check_thresholds.py was missing from the MIT list (three of four scripts
  were named) and Human Restorage Study.md was listed although it is not in the record. A
  separate scripts record was considered and rejected, since the deposit is the tag tree
  and the scripts would stay inside the paper's archive either way.

- .zenodo.json was the last derived artifact with no guard, and two reviews reported it
  broken when it was valid. `build.py` now checks it before anything is built: it must
  parse; it must carry title, description, publication_date, access_right, license and
  upload_type, plus publication_type when upload_type is publication; the date must be
  ISO, access and type must be in Zenodo's controlled vocabularies, and every creator
  must have a name and a well-formed ORCID. Nine mutations each stop the build with the
  field named.

- The deposit dry run now has a versioned record, `DEPOSIT.md`: the 20-file inventory
  with per-file sizes and the 1,719,125-byte total measured at a4f130d, the commands
  that show S2, the registration draft and build intermediates absent from the index, and
  which schema validated the metadata and why the strict one is not the test applied.
  It names commits instead of saying "current", so each figure can be re-derived.

- The contamination screen was the last unquantified exclusion rule: it kept items whose
  stripped-prompt recoveries were "at or near chance". With four candidates and q = 20,
  chance yields 5 of 20 on average with a standard deviation of 1.94, so Section 3 now
  discards an item at 9 or more recoveries (chance alone: p = .041, one-sided at .05) and
  keeps it at 8 or fewer, fixed before any full-text run; Section 3.1 records the verdict
  in `screen`. The checker recomputes the threshold and the tail from the binomial and
  fails the build if either drifts from the text.

- Section 7 said only that the nine predictions are distinct claims and were not
  adjusted, while the predictions carry five count-based rules at .01: nine directional
  claims leave the family-wise error near .09. The five rules are now one family of four
  hypotheses (5a and 5b joined by intersection-union), Holm-Bonferroni at .05 with steps
  .0125, .0167, .025 and .05; 2, 3 and 6 stay interval estimates and 4 and 8 tolerance
  lines, outside the family. Because .01 is stricter than the first step, every power in
  the table is a lower bound, and 7.1 now says so. The checker derives the four steps and
  fails the build if the rule, its family size or that bound claim goes missing.

### Registration reconciliation pass (27 November 2026, before deposit)

- `Registration Fields Draft.md` had drifted from S1 a second time: it still set alpha at
  .05, put all nine predictions into one Holm family, and defined "a substantial share"
  of censored Arm C chains as one half where Section 7's support line is 20%. It is now
  derived from the protocol — per-row alpha at .01 with the achieved maxima .0083 and
  .0059, one family of four with the same four Holm steps, and the five count lines quoted
  as Section 7.1 states them. The four-item slice and the 40-item run were already the
  protocol's own figures and are unchanged.

- The draft is working material and stays outside the archive, so no step in the build
  ever looked at it. `check_thresholds.py` now carries `check_registration_draft()`, which
  regenerates the draft's figures from the constants that hold the protocol — the same
  rows, slice size, screen and cost model — and fails the build when one disagrees. It
  runs only when the file is present, so a clean clone still builds; a number that no rule
  claims is itself an error, which is what catches a third drift being written in rather
  than merely repeated.

- `DEPOSIT.md` records the draft's SHA-256 and byte size, so the text that would be
  registered is tied to this deposit by content even though the file is held outside the
  archive and cannot be obtained from the DOI. The same guard hashes the file, compares
  both values with that table, and fails when either disagrees; in a clean clone neither
  the file nor any way to verify it is present, and the check reports the skip it already
  reported for the rest of the draft.

- The draft gained the field S1 leaves out: where the run's output goes. Raw chains, probe
  outputs and scores are named by file, format and release point — JSON Lines with a
  manifest carrying each file's digest, released at the end of collection and again at
  coding freeze — with the archive itself marked [decision], since the protocol fixes
  where the item set lives and says nothing about anything produced from it. The draft's
  recorded digest and byte size in `DEPOSIT.md` were updated to match, and the guard
  compares them, so the two cannot drift apart.

- The paper and S1 now say what data exist and where the item set lives. The paper's
  data-availability paragraph said only that materials would be deposited "upon execution";
  it and a new Section 11 in S1 now state that no data were collected, that `items.jsonl`
  travels in the registration pack with its SHA-256 recorded there and is released when the
  first chain is analysed rather than published in the repository — since item text beside
  the theory would enter the training data of any model reading it, defeating the screen
  that makes the set usable — and that the chains, probe responses and scores are
  deposited with the analysis code when the run executes.

- `README.md` told readers the registration draft's bracketed thresholds "have not been
  justified" and not to register it. Both claims had expired: the figures are S1's own and
  are re-checked on every build made where the file exists. The bullet now says that and
  names the three values still open — the model snapshot, the output archive and the
  chain-exclusion threshold.

- `.zenodo.json` carried no `related_identifiers`, so the record named nothing it was built
  from. It now points at the repository tag, with `isDerivedFrom` and the source's type;
  `check_metadata()` validates the identifier, the relation and the resource type, and
  fails the build when the list is missing or malformed. A record cannot relate its two own
  files to each other, so S1's status as a supplement is carried by the file list and the
  description; the version relation to the DOI-bearing release belongs on v1.0.1.

### Probe-proxy and Prediction 1 null correction (27 November 2026, before deposit)

- Prediction 1's no-effect rate was the four-way floor of .25, which is Prediction 5a's
  null: there the mode contest is against all four candidates. Prediction 1 compares the
  terminal mode with x* alone, so a system that lost the detail still chooses among four
  candidates and may prefer the prior's mode for reasons that do not involve re-storage.
  The null is one half, a contest between the prior's mode and the target, and the line
  moves from 26 of 40 against 22 to 28 of 40 against 23. The old line rejected .5 at
  .040, outside the .01 ceiling; the new one rejects it at 8.3e-3, with failure at 23.
  Power falls from .95 to .82 at p1 = .75, which is what forty items buy at this null.
  Arm B1 is named as the reported empirical check rather than as the anchor, because a
  confirmatory line cannot be set from data the study has not collected.
- Section 6 now says what the probe measures. m_n is a distribution of answers under one
  fixed procedure applied to a stored text, while S_n is a distribution over candidates
  internal to the system; the two coincide only if the text is doing the work the theory
  attributes to it, which is what Prediction 9 tests. Every verdict in Section 7 is
  therefore a claim about response behaviour given the stored text, and none of them is
  a claim about the model's internal state. Prediction 1's wording is narrowed to the
  probe's modal answer for the same reason.
- The four-way floor is no longer reported as a second significance level beside the
  null. It changed no decision, and it duplicated 5a's null; a second inline alpha is a
  second number to keep in step. Section 7.1's rationale was rewritten shorter, and the
  null-behaviour and failure-line paragraphs were reworded to match the one-half rule.
- The checker gained three guards, each mutation-tested against a deliberately broken
  input. It rejects any control byte in the prose: two heredoc casualties in the same
  paragraph (`\a` arriving as 0x07 where `\alpha` was meant, and `\t` arriving as 0x09
  inside `\times`) each survived a reading of the text, and one survived a first byte
  scan that still allowed tabs. It recomputes both inline alphas in 7.1's correction
  paragraph at the .5 null, at 2% rather than the 12% used for table values, since a
  quoted 9.3e-3 would otherwise pass against a computed 8.29e-3. It also holds
  `DEPOSIT.md`'s reproduce block to the draft it prints, not just the table above it,
  where the two had drifted apart.

### Item-set naming (27 November 2026, before deposit)

- S1 Section 3.1 and Section 11 promised the item set as one file named `items.jsonl`, and
  the paper's data-availability paragraph repeated it, but the registration pack holds two
  construction sets: `items.pilot.jsonl` (eight fictional items) and `items.real.jsonl`
  (eight real-world ones), each with a manifest carrying its SHA-256, byte size and record
  count. Those are the names its own builder writes and its construction standard
  describes; the single fixed name was the outlier, and it was a promise the pack could
  not keep. Renaming one file to `items.jsonl` would have dropped a stratum, and merging
  two unmeasured sets would have registered one digest over text that was never screened,
  so the documents moved instead: S1, the paper and the registration draft now name the
  sets the pack holds, in the pack's own per-set convention, and the registration records
  the digest of each set it registers rather than of a file that does not exist.

- Nothing about the promise's substance changed. The item text is still absent from this
  repository and from the archive, still identified by digest, and still released at first
  analysis, for the reason Section 3 gives: item text beside the theory would enter the
  training data of any model that later reads it, which is the contamination the screen
  exists to detect. `DEPOSIT.md` records the registration draft by content, so its digest,
  byte count and line count moved with the draft.

- `check_thresholds.py` now holds the names together, because a name repeated in three
  documents is exactly the kind of claim that drifts. It fails the build when the
  protocol, the paper or the draft names no item-set file, when one of them still says
  `items.jsonl`, or when they name different sets; where the pack is present it also
  requires each named file and its manifest on disk, and each manifest's digest and byte
  count to match the file beside it. A rebuilt or renamed set is therefore a build error
  rather than a stale sentence in the protocol. The guard skips the pack on a clean
  clone, as the draft guard already does.

### Release housekeeping (27 November 2026, before deposit)

- The only tag, `v1.0.0`, still named an earlier commit. It was cut before the probe-proxy
  paragraph, the Prediction 1 null correction and the item-set naming, so a release
  published from it would have archived the older tree while `README.md`, `.zenodo.json`
  and this changelog called the release 1.0.0. No GitHub release was ever created from it
  and no DOI was minted, so nothing published was rewritten: the tag was re-pointed to the
  corrected tree, and its annotated message rewritten from the built artifacts — 19
  references, 17 pp at 7,006 words, an eleven-page protocol at 6,655 words — replacing
  figures that named a 16-page, 6,692-word release with a six-page protocol.

- `DEPOSIT.md`'s inventory and its reproduction command now describe that one tree, so
  `git ls-tree -r --long v1.0.0` prints the 21 files and the total the table lists, rather
  than a total measured on `main` beside a command that measures the tag. Creating the
  release, which is what mints the DOI, remains the author's step; this entry records the
  re-cut so a reader can tell the released tree from the commits that preceded it.

### The Prediction 1 null, argued (27 November 2026, before deposit)

- Prediction 1's no-effect rate was one half by assertion. The text said that a system that had
  lost the detail "still chooses among four candidates" and therefore that the null is a contest
  between the prior's mode and the target, which names the four-way floor as the rejected
  alternative without saying why one half follows. Section 7 and Section 7.1 now carry the
  argument. The prediction names the two answers it contrasts — x*, which the record asserts,
  and the prior's mode, which the model prefers when the record is absent — so
  the contest is between two named candidates and not four. The foils are not third and fourth
  contenders: they are constructed to be implausible attractors, and an item answered with one
  is scored against support rather than dropped, so a foil reduces the count instead of
  splitting it. Under a null that puts the two contenders on equal footing the per-item rate is
  one half, and no admissible null puts it higher. One quarter asserts what the construction
  rules deny — that the foils are as probable as either attractor — and belongs to Prediction
  5a, where the mode contest really is against all four.

- The strict null is the other candidate rate, and it is now rejected explicitly rather than
  passed over: if the record were intact the probe would return x* and the rate would be near
  zero, but the probe is a proxy for the state (Section 6) and its error rate is not
  bounded in advance, so at zero a single stray answer would count as evidence of drift. One
  half is therefore the least favourable rate the design can defend, which makes the 28-of-40
  threshold conservative and every quoted power a lower bound, and Arm B1 measures the rate
  rather than assuming it.

- The checker now anchors the argument and not only the arithmetic. The Prediction 1 line must
  still name the two answers it contrasts and say which prediction owns one quarter; the 7.1
  correction paragraph must still say "one half", give both count lines, recompute both inline
  alphas at the .5 null, and keep the equal-footing argument and the contrast with Prediction
  5a; and a separate check holds the paragraph that rejects a zero rate, which must still name
  the least favourable null, Arm B1 and the probe proxy.

- The argument costs S1 a page: it is 7,009 words in 12 pp, where the tag message quoted 6,655
  words in eleven. `v1.0.0` was re-cut once more so the annotated message, this summary line,
  `RELEASE_NOTES.md`, the `.zenodo.json` description and the deposit inventory all carry the
  figures the rebuilt PDFs produce.

### The pilot sets, labelled (27 November 2026, before deposit)

- The documents called the pack's two construction sets the study set. S1 3.1 said "the
  real-world set is items.real.jsonl", its Section 11 said the items travel with the
  preregistration, and the paper and the registration draft said the same. They are pilot
  material: eight fictional items and eight real-world ones, every prior count null, no
  screen applied. Registering them as the study set would have committed the preregistration
  to sixteen items.

- Sixteen cannot carry the confirmatory lines. At p0 = .5 with the .01 ceiling, eight items
  need 8 of 8 (alpha .0039, power .10) and sixteen need 14 of 16 (alpha .0021, power .20),
  against 28 of 40 at .82. The forty-item set of Section 9 is therefore the study, and S1
  now says so: the pilot sets exercise construction, offsets, strata, probe rendering and
  pairing; no outcome computed from them enters a confirmatory analysis; and they cannot
  move a threshold in Section 7, because those thresholds are fixed by the binomial
  arithmetic of 7.1 and not by pilot data.

- S1 3.1 and 11, the paper's data availability and the registration draft's item-set field
  now say that the confirmatory set does not exist yet and is built and screened before any
  chain runs. The checker holds the pack to its manifests: each manifest's record count must
  equal the file's records, and both must equal the "each of 8 items" that S1 states, so the
  pilot's size cannot drift away from the prose either.

### The chain-to-item rule, the probe's error, and the pilot boundary (27 November 2026, before deposit)

- A count line needs a unit, and Section 8 did not say how a chain-level measurement became
  an item-level outcome. It now does: an item's terminal distribution is the mean of its ten
  chains' terminal distributions, weighted equally whatever q a chain drew, and the item's
  modal answer is that average's largest share; a tie for the largest share is scored against
  support rather than broken by a rule invented after the fact. Averaging the proportions
  rather than voting on ten separate argmax decisions is the point: a per-chain modal answer
  taken on q = 20 draws is noisy, and equal weighting stops a chain extended to 60 draws from
  deciding the item by itself. An earlier version of this rule took the mode of the ten
  per-chain answers; it was replaced before deposit for exactly that reason. The checker holds
  the sentence to the replicate count the design runs.

- `README.md` and `RELEASE_NOTES.md` called the chain-exclusion threshold open while the entry
  above said the exclusion rule had gained five clauses. Both were partly right, which is the
  worst way to be right: the *rules* are now fixed — five objective clauses, three redraws,
  and no rule added after the first chain — while the *share* of excluded chains at which an
  arm is declared compromised is still a proposal. All three documents, the draft included,
  now say which is which.

- S1 3.1 referred to "the construction standard" without naming it, so a reader holding the
  registration could not resolve the reference that fixes item generation. It now names the
  pack's `Item-Construction Standard.md`, states what that document fixes — target selection,
  rival construction, the B2 strata, pairing and record validity — and says it travels with
  the preregistration beside the set's manifest.

- Probe sampling error was described but not carried into the analysis. Every measurement
  records the q actually drawn, T_d is re-derived on the 20-draw subset alone, and a T_d that
  moves under that re-derivation is reported as a boundary case rather than a stable
  crossing. Because the sequential rule varies q across cycles and chains, the survival model
  is also fitted with the per-measurement q as a covariate, and an ordering that changes
  under that fit is reported as sensitive to the sampling rule.

- Clustering was covered by the random intercept but not stated as the reason the count lines
  are unaffected by it: chains are nested in items by construction, each count line takes the
  item as its unit, and the item is the unit of every bootstrap interval.

- The pilot had no end. It now has one: the pilot ends when both sets are built, measured and
  screened; the confirmatory sample begins with the first chain run after the forty-item
  set's manifest is frozen and recorded in the registration, and no chain run before that
  moment is analysed.

- The registration draft's chain-exclusion rule was too coarse to apply without judgement.
  It now names five objective clauses - call failure or empty text, output over the stated
  limit or ending mid-sentence, an unparsable response under the frozen rule, too few usable
  samples after three redraws, and a recorded protocol violation - requires the clause that
  excluded each chain to be recorded, and forbids adding a rule after the first chain runs.

The paper is 7,015 words / 17 pp (was 6,925 / 17 pp); S1 is 7,508 words / 12 pp (was 6,061 / 10 pp).

## [1.1.0] — 2026-11-29

- Version strings and `.zenodo.json` move to 1.1.0. The recorded deposit stays frozen at
  `v1.0.0` under version DOI 10.5281/zenodo.24655063, and this tree takes a new version DOI
  under concept DOI 10.5281/zenodo.24655062 when it is deposited. `DEPOSIT.md` continues to
  describe the v1.0.0 record rather than this tree, and `README.md` cites that record.
- Prediction 5 gains a third clause from Proposition 4: within a pair sharing $\hat P$ the
  retained set must be an upper set of the prior, scored at the shared 14-of-20 line against
  a $5/16$ null in `check_thresholds.py`, which now also parses a `5c` note row. The
  conjoint power of the three clauses is about .49, so 20 pairs is the binding constraint on
  Prediction 5.
- 5.2 no longer stipulates a removal list. Removal is now a relative-mass floor, $\theta$,
  applied to the active set: a candidate is dropped when it falls a fixed factor behind the
  leading one. The rule is scale-free, it is confined to $A_n$ so that removal stays
  distinct from evidence loss, and it cannot empty the active set because the leader is
  never removed. This is the endogeneity 5.8 showed fixed-$k$ truncation could not supply:
  a relative floor does not preserve positivity, so it can fire at any cycle.
- New Proposition 4: with a fixed support and a leading candidate, the log-ratio to the
  leader converges geometrically to $\beta/(1-\alpha)$ times the prior log-ratio, so a
  candidate is removed at a finite cycle exactly when $P(x) < \theta^{(1-\alpha)/\beta}P(m)$,
  with the removal cycle given in closed form. The terminal support is therefore a
  prior-mass cutoff, while the cycles at which candidates are lost depend on the starting
  state; with $\theta \le 1/2$, $T_d \le T_A$ holds under the rule.
- 5.5, 7 and the README summary are re-pointed accordingly: systems diverge in their
  attractors when their floors differ or when an external deletion removes candidates, not
  merely because their starting states differ. 5.6 now attributes removal without a
  preceding probability decline to an external deletion, which is the only pathway left
  for it once the floor tracks relative mass.
- S1 3.1 now specifies the probe call: a three-part user turn with the stored state between
  `[state]` and `[/state]`, the question, and the numbered labels; the prior measurement
  omits the state block and changes nothing else; only `label` is rendered. Label order is
  counterbalanced by rotating the canonical array by $r \bmod 4$ across an item's ten
  replicates, the prior measurement takes five draws per rotation, and 8 fits presented
  position as a covariate.
- S1's 5c clause is re-read from the stored text rather than from recovery. Recovery at cycle
  $K$ is measured by the probe, and the probe answers from the prior as much as from the text,
  so a recovery-based retained set is prior-shaped whatever the summary holds: the clause would
  have passed on the probe's habit of supplying prior-favoured answers and would not have
  tested the stored state. Arm D's cycle-$K$ summaries are now coded against all four
  candidates by the coders blind to $\hat P$ and to the target, and the clause requires the
  same proper, non-empty upper set in both chains, with pairs that exercise no removal reported
  as unexercised. Its null is exchangeability conditional on the carried set's size: exactly
  one of the $\binom{4}{k}$ subsets of size $k$ is the prior's top $k$, so a chain lands on an
  upper set with probability at most $1/4$ and a pair on the same top $k$ with at most $1/16$.
  At 14 of 20 that puts $\alpha$ at $3.8 \times 10^{-13}$; power (.79) and the failure line are
  unchanged, and `check_thresholds.py` recomputes the new null and row.
- The four artifacts are verified against the deposit now, not only labelled as it. The
  served archive's MD5 matches the record's (`abd0027d9c63f5b28450c7d51c85eaa4`, 1,589,955
  bytes), and each of the two PDFs and two DOCX files is byte-identical to its member of that
  archive. `DEPOSIT.md` records each file's size and SHA-256 as served, and
  `check_thresholds.py` holds the four files to them whenever it runs against the released
  tree, so a rebuild cannot pass as the deposited build; `build.py`'s post-build pass is
  exempt (`--rebuilt`), since there the binaries are the ones it has just written. Power for 5c is now stated as assuming all twenty pairs exercise
  the cutoff, and that sentence is anchored in the checker.
- A clone without tag `v1.0.0` now fails the archive check instead of passing it: a shallow
  CI checkout was reporting nothing and exiting 0. `git fetch --tags` supplies the tag, and
  `--no-archive` (forwarded by `build.py`) is the explicit opt-out, which the output names.
  `tests/mutation_check.py` gains seeded faults for the inventory digest and the archive MD5,
  so the harness breaks both new guards and reports a miss if either stops being checked. The
  reproduce block is now held to its own table without the draft on the machine, which is what
  lets that seeded fault run offline, and 5c no longer repeats Section 8's tie-rule phrase — a
  second copy of the anchor let the tie-rule fault hide behind it. A fourth fault repoints the
  inventory's ref at a tag that does not exist, so the missing-tag failure is proved rather
  than assumed, and `README.md` records the requirement, the fetch and the opt-out.
- The build-version guards no longer hold the deposit's version as a literal. `check_thresholds.py`
  reads the ref from `DEPOSIT.md`'s inventory and compares all four "as built at" claims with
  it, and `tests/mutation_check.py` takes the tag for its missing-tag fault from the same line.
  Moving the tag for a release no longer means editing four strings in one module and a fifth in
  another, and no longer lets that fault drop out of the harness unnoticed.
- `DEPOSIT.md`'s own inventory row now records its byte count and no digest, because a file
  cannot contain its own SHA-256. `check_archive` verifies that row's size and requires the
  placeholder, so a self-digest cannot be slipped back in, and the count is iterated to a fixed
  point against the tag rather than guessed. The harness proves it: a seeded fault puts a digest
  back into that row and expects the refusal. The table's other rows are still generated from the
  tag, and `DEPOSIT.md` states the procedure for the next deposit.
- `python check_thresholds.py --inventory v1.1.0` prints a deposit's inventory block for a tag:
  the sentence above the table, every size and SHA-256 read from the tag, the total, and
  `DEPOSIT.md`'s own row solved to its fixed point against the file it will be pasted into, so one
  paste completes the inventory rather than a hand-run loop. It refuses a ref that is not a tag,
  and a block it cannot locate, instead of printing one that would not match the deposit, and it
  compares the block it writes with the block it measured: a `print()` newline made the two differ
  by one byte, and only a hand rehearsal caught it. `--inventory REF --verify` goes further and
  pastes that block into a copy of `DEPOSIT.md` in memory, holding the copy to the tag, so the
  paste-then-check that used to need a branch, two commits and a moved tag is a flag.
- Proposition 4's removal cycle is now stated with a floor and an increment instead of a
  ceiling. The rule removes on a strict `<`, so a candidate exactly at the floor at cycle $N$,
  or one that reaches the boundary at an integer cycle, is removed one cycle later than the
  ceiling reported; a simulation agrees on the open region and disagrees only at those
  boundaries.
- Proposition 4's cycle is now checked, not only stated: `check_thresholds.py` steps the
  removal rule and holds the formula to it over a parameter grid and at both boundaries,
  `r_N = log theta` and an exact tie at an integer cycle, and the harness puts the ceiling
  back to show the check catches it.
- That paragraph's cycle-zero clause is pinned as well: the check requires `r_N < log theta`
  and rejects the old `r_N <= rho`, and the harness reverts it to show the pin holds. The
  harness now takes its Proposition 4 fixtures from the checker instead of copying them, and
  a fault it cannot run fails the run rather than passing quietly.
  That rule checks itself on every run: the harness applies an unfindable fault through the
  same path as a real one, requires it to come back skipped, and requires the verdict on
  those counts to fail.
- Section 5.2 now states when removal reads the state: the rule is applied at the start of each
  cycle, so `D_0` acts on `S_0`, the record, before any reconstruction. Proposition 4's
  hypotheses are corrected to require `r_N` at or above the floor, and the prose around it says
  its cutoff describes candidates that survive the transient. A candidate the record ranks far
  below its leader leaves at cycle 0 whatever its prior mass, which is what `D_0` on a
  record-dominated state does and what the previous statement denied.
- Prediction 5c in S1 now carries Proposition 4's condition instead of contradicting it: the
  same-set prediction holds only for candidates above the floor when removal first reads the
  record, so the clause is scored only on pairs whose cycle-0 summary retains at least two of
  the prior's candidates, the culled share is reported beside the count, and more than a third
  culled makes it indeterminate. The floor and the record's own mass on its target are named as
  the two values the registration and the construction standard have to fix before the clause is
  scoreable at all, and 5c's coding cost doubles to 320 decisions on the full run.
- Prediction 5c's single prediction is now fixed rather than left to the run, and the floor moved
  once the consequence for the control was worked out. The floor is `theta = 1/5`: any floor above
  one third leaves no rival above it for a record that asserts its target by majority, and at `1/4`
  the window is seven points wide and puts a rival exactly on the floor at its top, where rounding
  decides the transient. Arm D's records give their asserted target between `1/2` and `3/5` of the
  candidate mass, so each rival stands at between `2/9` and one third of the leader and the
  transient culls nothing. B1 is built outside that window, at three quarters or more, because with
  rivals alive the reconstruction pulls its target toward `1/(1+3p^kappa)`, which is below one half
  whenever a rival's tempered prior exceeds a third: at a rival prior of one third and
  `kappa = 1/2`, B1's `m(x*)` falls from .55 to .37, and Prediction 4's no-crossing claim would
  fail for a reason the theory predicts. Above the survivable limit of `5/8` the rule culls every
  rival at cycle 0, so `m_K(x*) = 1` by construction, with no assumption about the prior. B2 in
  both strata and 5a/5b are unaffected in kind: 5a's convergence is easier with both records
  nearer the prior's own shape, and 5b's terminal mode is still the prior's. The checker now
  derives the floor, the window, the limit, the control's share, every rival share and 5c's 320
  coding decisions from the design rather than reading them, and seven seeded faults break each of
  them in turn.
- The arms and the item-construction section now say what the record asserts in each arm. Section 3
  makes the share of candidate mass a record gives its target an arm-level construction factor --
  Arm D at `1/2` to `3/5`, B1 at three quarters or more, the other arms unconstrained -- and
  Section 4's arm table and its Arm B and Arm D descriptions carry the same two values, so no
  reader takes the arms as sharing one record now that Prediction 4's no-crossing claim and 5c's
  cutoff clause rest on different constructions. Because Sections 3 and 4 quote the same two
  values, the window and control faults now move Section 7's own sentence, and the checker's
  control anchor is the whole clause, so a copy elsewhere cannot keep a broken claim passing.
- The statements of that construction outside Section 7 are guarded in their own right.
  `check_thresholds.py` now anchors Section 3's per-arm rule, its Arm D and B1 shares and its
  no-fixed-share clause, and Section 4's two table rows and both arm paragraphs, each as a whole
  clause built from the constants the clause itself uses rather than retyped: B1's share is
  written in words, so its spelling is pinned to `B1_TARGET` and an unknown share is reported
  instead of passing. `tests/mutation_check.py` adds a fault for each of the eight copies, so a
  reworded or moved statement fails the run rather than passing behind Section 7's intact
  sentence.
- The per-arm construction now has somewhere to live. Section 3.1's item record gains a
  `records` object keyed by arm, each entry the share of candidate mass that arm's record gives
  the asserted target, so Arm D's window and B1's control are stored rather than only described;
  a `B1` entry is valid only when `strata.length_tokens` is at or under the largest budget, which
  is what makes identity a property of the item rather than an instruction to the model. The set's
  manifest carries each arm's share range and the longest `B1` record, and `check_thresholds.py`
  holds the field, the bound and the manifest to Section 5's budget set, with a fault for each.
- The deposit is verified whole rather than by its four binaries. `DEPOSIT.md`'s inventory now
  carries each of the 22 files' SHA-256 as served, `check_thresholds.py` compares all 22 against
  tag `v1.0.0`, and `--archive` re-downloads the served file, checks its MD5 against the
  record's and hashes every member against the same rows. The four-artifact check stays,
  because it is the one that covers a working tree whose tag has not been fetched.
- The PDFs and .docx files are not rebuilt here, and the tree now says so wherever they are
  described: README, RELEASE_NOTES and `.zenodo.json` name them as the `v1.0.0` builds beside
  the 1.1.0 sources, and `check_thresholds.py` holds those labels and the page counts beside
  them to the files. Source counts are 7,499 words for the paper and 9,628 for S1; the page
  counts are those of the PDFs in the tree, and `python build.py` followed by
  `python make_docx.py` is what refreshes both.

The paper is 7,499 words / 17 pp (was 7,015 / 17 pp); S1 is 9,628 words / 15 pp (was 7,508 / 12 pp).

## [1.2.0] — 2026-12-04

Section 5's parameter sweep, and two claims about its landmarks. No empirical data.

### Paper

- Section 5.6 states the two-candidate lemma: when exactly two candidates survive at *T*<sub>d</sub>, the other holds more than one half, so *T*<sub>o</sub> = *T*<sub>d</sub> and the plurality interval is zero there. A three-way split is what makes the interval positive, so a zero interval does not imply a two-candidate support.
- Section 5.6 gives *T*<sub>A</sub> in closed form from Proposition 4's contraction: *x*<sup>*</sup> is removed at a finite cycle if and only if its prior is below `θ^((1−α)/β)` times that of the strongest rival above the floor, one cycle after Proposition 4's removal cycle, because *T*<sub>A</sub> is read from *A*<sub>n</sub> at the start of a cycle.
- Cuts in Sections 5.2, 5.5 and 5.6 offset the additions, holding the source at 7,499 words.

### S1

- Section 6 carries the twelve-row table beside the plurality-interval claim, and the claim is corrected with it: the landmarks coincide whenever two candidates survive at *T*<sub>d</sub>, not only then, and the row at `θ = 1/5`, `α = 0.9`, `β = 2` has three candidates alive and a zero gap. The pasted table is compared cell by cell on every run.

### Model

- `simulation.py` runs Section 5's recursion over `θ`, `α` and `β` and prints the landmarks as a table. `--check` asserts *T*<sub>d</sub> ≤ *T*<sub>A</sub>, the zero interval wherever two candidates survive at *T*<sub>d</sub>, and agreement between every *T*<sub>A</sub> and the closed form (36 of 36 rows).
- `--sensitivity` reruns the table at record targets 0.50, 0.55 and 0.60. The two-candidate rows and the zero intervals exist only at 0.60, which the paper's definitional claims do not depend on.

### Checks

- `check_thresholds.py` re-derives the table from `simulation.py` (`--table`) and holds a pasted copy to it cell by cell; the two §5.6 claims are anchored as whole clauses.
- Three new mutation seeds: a moved table row, the lemma turned to three candidates, and the cutoff exponent. The row seed passes only on the row comparison, not on the word-count error beside it.

At that release the paper was 7,499 words / 17 pp (unchanged) and S1 was 10,039 words / 16 pp, the table and its caption accounting for the increase.

## [1.2.1] — 2026-12-04

Probe amendment. No data was collected under any version.

### Paper

- No wording changes. Its version line moves to 1.2.1 with the tag, as the versioning policy requires, so both of its builds are rebuilt.

### S1

- The probe now offers each candidate as its label and its text together — `1. A — 84 land reports` — instead of a bare label. A bare label has no referent: the label-to-text mapping is construction data the model never receives, so a reply to labels alone measures position rather than the mass the record gives a candidate, and the contamination screen would have been vacuous.
- The stored state is still withheld from the prior measurement and still never carries the options, so the probe stays a scored, discarded measurement rather than a re-storage event.

The paper is 7,499 words / 17 pp (unchanged); S1 is 10,103 words / 16 pp, the probe amendment accounting for the increase.

### Registration pack (not part of the deposit)

- Arm A, C and E record shares rebuilt into the survivable band [1/2, 5/8): at 1/4 a chain has crossed before cycle 0, and at 1/3 every rival survives but no crossing can occur.
- Record texts are materialised once by `build_records.py` into `records.jsonl`, which the loop reads and refuses if it does not match the set digest.
- The set, Standard and record digests move; the freeze record carries all three.

## [1.2.2] — 2026-12-04

The deposited version is `v1.2.1`; this patch only moves the citations to its DOI.

### Paper

- Version line `1.2.2`; text, references and word count unchanged (7,499 words, 17 pp).

### S1

- Version line `1.2.2`; text unchanged (5,218 words, 16 pp).

### Record

- `README.md`, `RELEASE_NOTES.md` and `.zenodo.json` cite version DOI `10.5281/zenodo.24821322`
  (record 24821322, `v1.2.1`, published 4 December 2026) under concept DOI `10.5281/zenodo.24655062`.
- `DEPOSIT.md` inventories this tree and records the served archive's 1,662,513 bytes and MD5
  `8e62e0f1964e7eb15ab3e93dfda676ca`.

## [1.2.7] — 2026-12-04

The 8,000-word limit is this series' own, so the twelve passages trimmed in 1.2.6 are back.

### Paper

- Restores the twelve passages 1.2.6 trimmed in §2, §4, §5.7–5.9, §6 and §7, including
  the duplicated restatement of the Resource Constraint Principle and the two §4 formulations.
- The paper is 7,673 words / 17 pp; S1 is 10,103 words / 16 pp, and no claim,
  threshold or result moves.

### Record

- Version lines `1.2.7`; `README.md` states the limit as the preprint series' own and moves
  every quoted count to 7,673; `.zenodo.json` and `RELEASE_NOTES.md` follow.
- `DEPOSIT.md` re-inventories the tree; the deposit it cites remains `v1.2.1`.

## [1.2.6] — 2026-12-04

Five works a reviewer found uncited now appear, paid for by trims so the count stays 7,499.

### Paper

- §4 model-collapse bullet cites Alemohammad et al. (2024), Dohmatob et al. (2024) and Bertrand
  et al. (2024); its iterated-learning bullet cites Suchow, Bourgin & Griffiths (2017).
- §5.9 cites Mahowald et al. (2024) where it says an emitted probability is not an observation.
- Five reference entries added in alphabetical order; 154 words of entries and 20 of
  parentheticals paid for by twelve trims measured in advance (§2 duplicate restatement, §4 two
  formulations, §5.7–5.9 closings, §6 caution and example, §7 two sentences).
- Word count unchanged at 7,499; page counts unchanged at 17 and 16.

### Record

- Version lines `1.2.6`; `DEPOSIT.md` re-inventories the tree, and the deposit it cites remains
  `v1.2.1`.

## [1.2.5] — 2026-12-04

The README byline now names the affiliation the paper and the deposit metadata give.

### Record

- `README.md`: byline `Independent Researcher`, matching the paper's author block and
  `.zenodo.json`, which already said so.
- Version lines `1.2.5`; paper and protocol text unchanged, so their word counts and page
  counts are unchanged.
- `DEPOSIT.md` re-inventories the tree; the deposit it cites remains `v1.2.1`.

## [1.2.4] — 2026-12-04

Section 5.6's closed form now states the two conditions it has always needed, and the reader
who found the counterexample gets a test that would have caught it.

### Paper

- §5.6 gives both conditions — the record leads at cycle 0, and `$m$`, the strongest rival above
  the floor, still leads at removal — and says the form fails when another candidate leads
  first. The reported cycle is one after Proposition 4's, since `$T_A$` reads `$A_n$` at a
  cycle's start. Text trimmed elsewhere in the section so the word count stays 7,499.

### Simulation

- `closed_form_T_A`'s docstring states both conditions; `closed_form_applies()` re-plays a draw
  under the rule and rejects it unless they hold, so the form is applied only where it is exact.

### Checker

- `check_closed_form_conditions()` holds the §5.6 sentence to its words, the guard to the
  review's lead-change draw (which must be rejected, and must disagree with the form), and the
  form to `run()` across 240 seeded draws that satisfy both conditions.

### Tests

- `mutation_check.py` seeds the disabled guard: with `closed_form_applies()` returning True, the
  checker must name the lead-change draw.

### Record

- Version lines `1.2.4`; README's DOI badge now points at the concept DOI 10.5281/zenodo.24655062.
- `DEPOSIT.md` re-inventories the tree; the deposit it cites is unchanged at `v1.2.1`.

## [1.2.3] — 2026-12-04

`--archive` proves the served file against the manifest it carries, and needs no hand list.

### Checker

- `--archive` now reads the `DEPOSIT.md` inside the archive: every member against its own row,
  the carrying row against its own size, and the `Total` row against the sum of the rows.
- It then compares that manifest with this tree's. A member whose row differs is newer
  than the deposit and passes; a member whose bytes differ while its row does not contradicts
  the deposit and fails.
- The `Amended since the deposit` section is retired, so a post-deposit edit costs its
  inventory row and nothing else.

### Tests

- `mutation_check.py` seeds the contradiction: it edits a file the deposit holds unchanged,
  leaving its row alone, and expects `--archive` to fail on it.

### Paper and S1

- Version lines `1.2.3`; text, references, word counts and page counts unchanged.

## [1.2.8] — 2026-12-04

Each of the five citations now has a sentence saying what it supports, and the word limit's
provenance is recorded rather than asserted.

### Paper

- §4 gives Alemohammad et al. (2024), Dohmatob et al. (2024), Bertrand et al. (2024) and
  Shumailov et al. (2024) a sentence each; its iterated-learning bullet gives Suchow, Bourgin &
  Griffiths (2017) one; §5.9 gives Mahowald et al. (2024) one. Each states what that work
  supports, so no citation stands as a bare parenthetical.
- The paper is 7,799 words / 18 pp; S1 is 10,103 words / 16 pp, and no claim, threshold or
  result moves.

### Record

- The 8,000-word limit is recorded as the author's own for this series: first stated at 1.2.7,
  documented here from 1.2.8, and raisable to 8,500 only with the author's express permission,
  which nothing in this tree grants or implies.
- Version lines `1.2.8`; `README.md`, `.zenodo.json` and `RELEASE_NOTES.md` carry the new counts.
- `DEPOSIT.md` re-inventories the tree; the deposit it cites remains `v1.2.1`.

## [1.2.9] — 2026-12-04

The word limit now has a decision record of its own, and reading the built paper at 1.2.8
found nothing to correct.

### Record

- `DECISIONS.md` records the 8,000-word limit: that it is the author's own for this series
  rather than an external journal's and was first stated at 1.2.7; that it covers the theory
  paper and not S1; that nothing in the tree enforces it as a ceiling; and that 8,500 needs the
  author's express permission, which nothing here grants, implies or records.
- `README.md` links the decision from the sentence that states the limit.
- The paper's references and the sentences §4 gives each citation were read in the 18-page build.
  They read cleanly: every reference is present and in order, and the two apparent joins in §4's
  extracted text come from text extraction collapsing a bold run, not from the build.
- Version lines `1.2.9`; the paper and S1 text, references, word counts and page counts do not
  move.

The paper is 7,799 words / 18 pp; S1 is 10,103 words / 16 pp.

## [1.2.10] — 2026-12-04

The record cites the deposit that exists. `v1.2.9` was deposited as record 24825293, and the
README, `DEPOSIT.md` and `RELEASE_NOTES.md` still named `v1.2.1`.

### Record

- The citation now names `v1.2.9` (10.5281/zenodo.24825293) and its archive: 26 members,
  1,677,601 bytes, MD5 `c8e59cf7cfa91b8ffc2d30f813961d16`, byte-identical to tag `v1.2.9`.
- `DEPOSIT.md` records that deposit's record, date, file and MD5, and states the rule that
  makes a one-version lag unavoidable: publishing a release deposits it, so a tree's own DOI
  is created after the file that describes it.
- Version lines `1.2.10`; the paper and S1 text, references, word counts and page counts do
  not move.

The paper is 7,799 words / 18 pp; S1 is 10,103 words / 16 pp.

## [1.2.11] — 2026-12-04

The citation names `v1.2.10` (record 24825769), and two statements in the 1.2.10 entry are
corrected.

### Record

- `README.md`, `DEPOSIT.md` and `RELEASE_NOTES.md` now name `v1.2.10`; the citation block calls
  it the deposit this tree cites rather than the current public version, a label each release
  outdates. `.zenodo.json` carries the version and tree it was built from, as it always has.
- Two statements in the 1.2.10 entry are corrected: `v1.2.1` was eight releases behind the tree
  that named it, not three, and `.zenodo.json` was not among the files that named `v1.2.1`.
- Version lines `1.2.11`; the paper and S1 text, references, word counts and page counts do
  not move.

The paper is 7,799 words / 18 pp; S1 is 10,103 words / 16 pp.

## [1.2.12] — 2026-12-04

One release command, and the two stale lines in `DEPOSIT.md` are fixed.

### Release

- `release.py` prepares, tags and verifies a release: it moves the version labels, builds
  both PDFs and DOCX files, regenerates the inventory from `git write-tree` (no provisional
  tag, no amend, no tag move), rewrites the four artifact rows, and hashes every member of
  the served Zenodo archive against the tag. `RELEASING.md` is the runbook.
- `check` audits what nothing read before: the artifact table's version label, and the tags
  named in command-shaped prose. It found `DEPOSIT.md`'s "25 members" (the tree has 26) and
  its `--inventory v1.2.1` examples, two releases behind.
- The citation moves to `v1.2.11` (record 24825984). The tree is 28 files.
- Version lines `1.2.12`; no claim or threshold moves. S1's text is amended after the tag: the
  probe paragraph, Section 6 and Section 8 now state the parsed-denominator rule, the 60% parsed
  floor and the run-level refusal monitor that the loop already applies, so the protocol and the
  harness agree before the run.   The deposited `v1.2.12` carries the text they replace; the
  amendments ship with the next release.

The paper is 8,000 words / 18 pp; S1 is 10,634 words / 16 pp.

## [1.3.0] — 2026-12-15

The post-v1.2.12 amendments and the major revision ship together, the word limit rises to 10,000,
and the probe rules are written into S1.

### Paper

- Abstract rewritten: Proposition 4's prior-mass cutoff and closed-form removal cycle are stated
  with their conditions, the latent status of `E_n` is named, the Mandela Effect appositive is
  dropped, and the closing is tightened.
- §2's re-storage requirement and Resource Constraint Principle restated shorter; §3's examples
  reframed so the attractor is the mode of the surviving support and no scholarly claim rests on a
  popular website; §4's cultural-attraction bullet tightened.
- Proposition 4 recast as prior-determined terminal support without a fixed-leader assumption:
  candidates that clear the relative floor at cycle `N` survive exactly when
  `P(x) >= theta^((1-alpha)/beta) P*`, where `P*` is the largest prior among them. The closed-form
  removal cycle becomes a corollary with the leader condition stated explicitly, and §5.6 updates
  its reference to that corollary.
- §5.9 adds an identification paragraph: `S_n` alone cannot separate direct removal from evidence
  decay, so an independent, pre-specified measure of `E_n` is required; the protocol's text score
  is a proxy, not `E_n` itself. It also notes that for alpha >= 1 the recursion does not contract
  and that candidate generation would need its own operator.
- §5.10 is retitled and rewritten as exclusions internal to the stated model, not model-independent
  claims: recovery of a removed candidate and delayed loss under fixed-`k` truncation.
- §7 adds four discriminating contrasts against single-pass prior dominance, fixed-support
  reweighting, undirected noise and spontaneous recovery; the reviewer-sample remark is removed;
  §6 and §7 tighten wording.
- The Broome (2009) website reference is removed; Prasad & Bainbridge (2022) carries the scholarly
  claim and the popular examples are labelled illustrations.
- Word limit raised to 10,000 words (was 8,000); the paper stands at 8,693 words, 19 pp.

### S1

- §2, §6, §8 and §9 state the parsed-denominator policy: an unparsed reply is recorded as `none`
  and excluded from the denominator of `m_n` and every derived measure, which now use the parsed
  count.
- A measurement with fewer than 60% parsed draws (12 of 20, 36 of 60) is void and its chain is
  recorded as failed.
- Each probe draw is persisted as an audit row per chain and cycle; a run-level refusal monitor
  halts a run at more than 10% unparsed over its first 300 measurements or a 5-point arm spread
  when a further arm reaches 40 measurements, recording the rates and the decision with the run.
- §8 states the three measurement facts the count lines inherit (equal chain weights, ties scored
  against support, sampling error carried) and the two stopping rules.
- Prediction 5c states Proposition 4 with `P*`, the largest prior among candidates that clear the
  floor when removal first reads the record, and notes that this need not be the initial leader.

### Record and release

- `DECISIONS.md` gains the 10,000-word limit (superseding 8,000) and three decisions: unparsed
  replies renormalised over parsed, the probe audit trail with a 60% minimum parsed count, and the
  run-level refusal monitor.
- `release.py check` now fails when a deposit newer than the cited one has not been folded into
  the citation; `RELEASING.md` records the audit.
- `check_thresholds.py` gains `check_prop4_support()`: Proposition 4's terminal-support cutoff is
  checked against `simulation.py` on a fixture whose leader changes at cycle 1 and on 240 seeded
  draws, including draws where the leader changes. `tests/mutation_check.py` adds faults for the
  paper's cutoff formula and for the checker's cutoff computation.
- Version lines `1.3.0`; the citation moves to `v1.2.12` (record 24829858). Both `.pdf`/`.docx`
  pairs are rebuilt at `1.3.0`; no claim or threshold outside the revision moves.

The paper is 8,693 words / 19 pp; S1 is 10,683 words / 16 pp.

## [1.3.1] — 2026-12-18

Preprint revision posted after outside review comments. The paper's version line
moves to `1.3.1`, and its PDF and DOCX are rebuilt from the revised Markdown. Release
labels, the S1 version line and artifact labels move to `1.3.1`, and the frozen qwen
replication folder is added to the tree. No claim or threshold moves.

The paper is 8,963 words / 19 pp; S1 is 10,683 words / 16 pp.

## [1.4.0] — 2026-12-18

- Corrected the public research narrative: `README.md`, `Restorage Drift.md`,
  `Iterative-Summarization Protocol.md`, `DEPOSIT.md`, `RELEASE_NOTES.md` and
  `.zenodo.json` no longer say that no empirical data exist or that no study has
  been run. They now distinguish completed paired-recovery studies from direct
  validation of the complete multi-cycle theory.
- Added `RESEARCH-HISTORY.md`: the authoritative empirical record, with Zenodo
  timestamps and relations, file checksum comparisons, a chronological history,
  evidence classification (preregistered/frozen, reused, new, confirmatory,
  exploratory, corrections), traceability, and known gaps.
- `README.md` gains an **Empirical research status** section covering the initial
  target-label error, erratum and withdrawn numbers, the frozen corrected
  follow-up, the small qwen replication, and the limit that none establishes the
  complete mechanism.
- `Restorage Drift.md` clarifies the relation between its conditional theoretical
  propositions and the separate empirical programme. S1 now identifies itself as a
  proposed direct-validation protocol and points to the related studies. Both PDFs
  and both DOCX companions are rebuilt.
- `DEPOSIT.md` explains which empirical artifacts are in the tree and which are in
  the archival records. `RELEASE_NOTES.md` and `.zenodo.json` are aligned.
- Strengthened the theoretical manuscript: each proposition and corollary is marked
  as a theoretical claim; central constructs are defined consistently; Section 5
  states seven scope limits and a narrow relation to established iterated-learning
  results; each proposition and corollary now has local assumptions, a plain-language
  reading and a limits statement; Section 7 adds a direct-validation standard;
  empirical references name their records and analyses; the data-availability
  statement is corrected; and the model-collapse comparison no longer overstates it
  as a direct instance or test. No new empirical claims.
- Restricted the closed-form removal-cycle corollary to the narrower conditions under
  which it is valid. The leading rival is the strongest rival among candidates above
  the initial floor, not across the whole universe. `closed_form_T_A()` now selects
  that rival, requires the target to lead at cycle 0, and returns None when the form
  does not apply. `check_thresholds.py` adds a fixture where the globally highest-prior
  rival is below the floor and leaves at cycle 0 while another above-floor rival leads.
- Phase 4 prediction audit: added `PREDICTION-AUDIT.md` and `scripts/prediction_audit.py`.
  S1 now reports Prediction 1 null sensitivity, Prediction 5 joint power under a
  stated beta-binomial dependence model, explicit median-effect failure bands for
  Predictions 6 and 7, Prediction 9 counting and censoring, and B1 censoring failure
  and indeterminate bands.
- Phase 5 evidence and reproduction: added `EVIDENCE-MAP.md` and `REPRODUCING.md`;
  documented follow-up reuse (1,600 cut + 180 kept reused, 620 new kept); reconciled
  published erratum status in the review pack without altering archived record bytes.
- Phase 7 submission package: added venue-neutral `submission/` materials. No journal
  has been selected or submitted to.
- Version labels move to `1.4.0`; binaries rebuilt; deposit inventory regenerated.

The paper is 9,945 words / 22 pp; S1 is 11,251 words / 17 pp.

## [1.4.1] — 2026-12-19

- Independent audit corrections to S1: Prediction 5c's pair-level null changes from
  `1/16` to a conservative `1/4` bound that assumes no independence between paired
  chains (`alpha = 3.0e-5`).
- S1 adds Section 7.2 with **provisional paired-design calibrations** for
  Predictions 1, 5a, 5b, 7 and 9, reproduced by `scripts/null_calibration.py`:
  exact discordant-item sign/McNemar for 1; strict no-drift matched-start
  simulation for 5a (`p0 = .016` working bound); conservative dependence-free
  pair bound `1/4` for 5b; paired shared-paraphrase null `p0 = 2/3` for 7
  (current 28/40 line alpha `.397`; candidate 34/28 alpha `.0079`, power .286 at
  `p1 = .80`); within-item permutation null for 9 (no fixed `p0`). Corrects the
  crossed 5a/5b labels and planning rates. **None is frozen or established**;
  Section 7.1 rates remain planning arithmetic and no confirmatory verdict is
  issued until the new calibration is frozen in a protocol version.
- S1 adds Section 6.1, a pre-specified construct-validity plan for the
  text-support proxy: construct and unit, rubric and blinding, reliability and
  adjudication, independence from probe outcomes, convergent and discriminant
  checks, falsifying patterns, and propagation of scoring error into landmarks
  and pathway classification. It separates convergent association from
  independent criterion validation, specifies the incremental predictive
  comparison and the .95 near-redundancy rationale, assigns calibration
  reference levels by scripted edits with the rubric-consistent ordering
  (0 > 1, 2 > 0, 3 > 2), labels calibration as controlled rubric calibration
  rather than independent validation, and describes the ±1 perturbations as
  bounded sensitivity checks. Validation has not been run.
- Reconciles claim statuses across `CLAIM-REGISTER.md`, README, S1, the paper's
  status statements and the audit documents: C04 is a conditional derived result
  with a positive internal proof audit and external second-reader verification
  pending; C10 keeps its provisional status and no-independent-criterion
  qualification with a revised overturning condition; C14 is recorded as a
  motivating hypothesis; audit documents mark completed ablations, implementation
  cleanup and calibration-plan status. Previous and new wording is recorded in
  the claim-status reconciliation record at the end of `CLAIM-REGISTER.md`.
- Adds a finite-state repeated semantic-compression surrogate
  (`semantic_compression_comparator.py`, `SEMANTIC-COMPRESSION-COMPARATOR.md`, and
  `tests/test_semantic_compression_comparator.py`): a full-support stochastic
  encoder–decoder keeps all four candidates reachable, while deterministic
  MAP–MAP collapses support without deriving Proposition 4's cutoff; neither
  reproduces the 2020 neural model. Records Nagy, Orbán and Wu (2025)
  adaptive-compression comparison and published text-VAE reconstruction details.
  C13 remains Not established. Aligns `FORMAL-BASELINE-COMPARISON.md`,
  `THEORETICAL-DIFFERENTIATION-AUDIT.md` and `BASELINE-ABLATION-RESULTS.md` with
  the surrogate's status, records the change in `CLAIM-REGISTER.md`, and
  regenerates the deposit inventory.
- Adds Zhou, Nagy, Dayan and Wu (2026), arXiv:2606.20623 [preprint], to the manuscript's
  related work, the theoretical-differentiation audit and the C13/C14 evidence records,
  and adds the 2026 conceptual comparison to the comparator report. The manuscript now
  distinguishes the implemented finite-state surrogate from the unbuilt faithful neural
  comparator. Word and page counts stay at 9,999 words / 22 pp after rebuilding.
- Revises the comparator's Restorage Drift example to reuse the matched delayed-removal
  configuration: candidate D clears the cycle-0 floor, is removed at cycle 2, and the
  simulated terminal support {A, B, C} matches the analytic Proposition 4 cutoff. Revises
  the older theoretical-audit test proposal so Restorage Drift mechanisms are not inserted
  into the source semantic-compression baseline.
- Corrects deposit provenance: `DEPOSIT.md` now labels the 113-file audit-branch inventory
  as an unreleased candidate against `HEAD`, not a `v1.4.1` tagged tree, and records the
  frozen `v1.4.0` release as 100 files. `check_thresholds.py` reads the build version from
  the candidate's version labels when the reproduce command names `HEAD`; `--build` still
  skips inventory and artifact-digest checks.
- `Item-Construction Standard.md` is added to the tree. The legacy eight-item pilot
  sets are labelled construction fixtures that fail the current arm-share bound.
- S1, the submission package, evidence map and research history state explicitly
  that the forty-item confirmatory set does not exist yet and S1 is not ready for
  confirmatory execution.
- `RESEARCH-HISTORY.md` records the published v1.4.0 tag, GitHub release and Zenodo
  record 25395765 with archive verification.
- Version labels move to `1.4.1`; both PDFs and DOCX companions are rebuilt. The uncited Suchow et al. (2017) reference is removed, Section 3's historical narratives are replaced by explicitly hypothetical model demonstrations, Section 7 and Item Construction Standard §5.1 qualify matched-chain terminal independence by the same post-initial-removal support, and `DEPOSIT.md`'s inventory and artifact rows are regenerated for the tree. The paper is 9,999 words / 22 pp; S1 is 14,377 words / 23 pp. No new empirical data; no old record is edited.


## Audit-candidate clarification — 20 December 2026

- Clarifies that the 113-file inventory is the audit-branch candidate tree at `HEAD`, not “this release's tree”; the four binaries are candidate artifacts carrying v1.4.1 labels, not a published v1.4.1 release.
- Records the earlier mutation run (41 caught, 2 skipped, 2 missed): the misses were the P1 wording guard (`P1 loses its contrast`) and the closed-form conditions fixture (`closed form conditions`), and the skips were two stale 7.1 wording anchors. Those four guards are now repaired and rerun. A clean checkout catches all 45 seeded faults it exercises with 0 misses and 0 skips; a working checkout with the external item-set pack catches 46. The earlier release-risk decision required repair and rerun before release; that condition is now met without a waiver.
- Reaffirms that independent mathematical review of Proposition 4 and the full source-by-source reference audit remain open. C13 remains Not established and C14 remains a motivating hypothesis.
- Aligns `check_thresholds.py` and `release.py` with the candidate inventory heading so `--inventory HEAD` and the inventory-emission mutation guard work again. Restores the build-label sentence pattern so `release.py check` recognizes the candidate artifacts, and states that the comparator's analytic helper is fixture-specific.

## Reviewer response and comparison table — 21 December 2026

- Applies the repo-side reviewer responses M02, M06, M09 and M11 to the paper, S1, the comparison record and the governance documents. External gates M03 (mathematical review), M04 (literature review) and M05 (construct validity) remain open and unresolved.
- M02: `Restorage Drift.md` §1 states the four-level classification (conceptual framework, mathematical instantiation, derived propositions, empirical operationalization); §2 marks the cycle equation as level 1; §4, §5 and §7 carry the levels through; S1 §1 identifies itself as level 4 testing the level-2 instantiation.
- M06: `Restorage Drift.md` §2 and §5.7 separate resource constraints as motivation, experimental manipulation, and an unestablished formal causal mechanism; S1 §5 states that `W` is an experimental variable, not a derived mapping. C14 remains Not established.
- M09: `FORMAL-BASELINE-COMPARISON.md` §10 adds the cross-framework comparison table across state, compression, evidence, support, reconstruction, iteration, terminal behavior and empirical status, with acknowledged overlaps; the paper's §4 points to it and states that it establishes neither equivalence nor priority.
- M11: `README.md` adds the seven-level document authority hierarchy; `CLAIM-REGISTER.md` states that it controls claim status and that README and the lab page summarize it.
- Adds an author-response table to `ACADEMIC-PEER-REVIEW-2DD66F4.md` while preserving the original reviewer wording above it.
- The paper is 9,999 words / 22 pp; S1 is 14,423 words / 23 pp.
