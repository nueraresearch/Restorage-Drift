# Decisions

The standing choices this record rests on, one section each: what was decided, where it comes
from, what it covers, and what would change it. A decision is not a result — nothing here is
evidence for the theory, and no paper text depends on it.

## The word limit: 8,000 words

**Decision.** The theory paper is held to 8,000 words. Its source stands at 8,000 words, 0
under, at 18 pp.

**Where it comes from.** The limit is the author's own for the Nuera Research and Developmental
Laboratories Preprints series, not a journal's or a venue's. Earlier versions left it unnamed:
1.0.0's entry in `CHANGELOG.md` said "within a 7,500-word limit", and until 1.2.7 the line in
`README.md` set a limit for "this preprint series" without saying whose it was. 1.2.7 raised it
to 8,000 and stated it as this series' own, so the number is a decision recorded in this tree
rather than an external constraint being quoted. `README.md` states it beside the current count,
and `CHANGELOG.md` records the change at 1.2.7 and 1.2.8.

**What it covers.** The paper's own text, counted the way `check_thresholds.py` counts it: LaTeX
layout blocks removed, the rest split on Unicode whitespace, so the figure does not depend on the
shell's locale. S1 is a supplement rather than the paper and is not held to this limit; it stands
at 10,103 words by the same count.

**What enforces it.** Nothing in this tree fails when the paper passes 8,000 words.
`check_thresholds.py` recomputes the quoted count on every run and fails a quote that disagrees
with the source, but it has no ceiling test, so the limit is held by this record and by the
author's judgment, not by the build. Raising or lowering it would therefore not be caught by a
check: the change would have to be recorded here and in `README.md`'s limit line, and the version
would move with them.

**The 8,500 exception.** The limit may rise to 8,500 only with the author's express permission.
Nothing in this tree grants or implies that permission, and no file records it. Noting the 8,500
figure is not permission to use it: a request to note it is recorded as a note and nothing more.
What would count is the author stating the permission in their own words, and its being recorded
here together with the version it takes effect from. Until then 8,000 is the limit in force, and a
later decision that lifts it supersedes this section rather than editing it.

**How it stands.** Recorded from 1.2.8 in `README.md` and `CHANGELOG.md`, and given a decision
record of its own, this one, from 1.2.9. It stands until a later decision supersedes it.

---

## The word limit: 10,000 words (supersedes 8,000)

**Decision.** The theory paper is held to 10,000 words, raised from 8,000. Its source stands at
8,000 words, 2,000 under, at 18 pp.

**Where it comes from.** The author's own decision, recorded here in their own words. The 8,000
limit and the 8,500 exception are superseded; the limit now stands at 10,000.

**What it covers.** Unchanged: the paper's own text, counted the way `check_thresholds.py` counts
it. S1 remains a supplement and is not held to this limit.

**What would change it.** A later decision supersedes this section.

---

## Unparsed probe replies: renormalise over parsed (S1 sections 6 and 9)

**Decision.** A probe reply that does not parse to one of the four candidates is excluded from the
denominator. It is not counted as a fifth outcome and not counted as zero mass for every candidate.
`m_n`, the `T_d` and `T_A` landmarks and the `[0.35, 0.65]` extension rule all use the same
denominator: the number of parsed replies in that measurement. The contamination screen's binomial
threshold is computed at n = parsed. A measurement with no parsed reply is not scored: it raises
and its chain is recorded as failed instead of contributing a distribution.

**Why.** Dividing by `q` let an unparsed reply lower every proportion at once, which crosses `T_d`
sooner and can fire `T_A` on a parse failure rather than on a change in the stored text. It also
meant a rising unparsed rate would have looked like faster drift, in the direction the study
predicts, which is the one bias the design could not afford. Renormalising keeps the estimate a
distribution over the four candidates, so the relative-mass floor and the landmarks read the same
object.

**What it does not cover.** A reply that parses to a candidate but names the wrong one is still
scored as given. The parser accepts a letter only as the whole reply, as a labelled line, or as a
stated answer, so prose that merely contains "a" or a digit inside a restated value is not read as
a choice; anything else is unparsed and excluded.

**What would change it.** A later decision supersedes this section. The estimator is part of the
preregistered analysis, so this record has to stand before the confirmatory run and match S1
sections 6 and 9; changing it afterwards would be a change to the registered analysis, not a
harness fix.

---

## Probe audit trail and a minimum parsed count (S1 sections 6 and 9)

**Decision.** Two additions to the unparsed-reply policy above.

First, the loop persists every probe draw. Each chain writes
`runs/<run_id>/probes/<item>__<arm>__W<budget>__r<rep>.jsonl`, one row per draw: the raw reply,
the `served` object the endpoint returned, `finish_reason`, the parse method and the parsed label.
The chain keeps a `probe_q` entry per completed cycle, so a rerun truncates rows written after the
last completed cycle instead of duplicating them. A void measurement's rows are written before the
measurement is judged, so a refusal is auditable even when the chain fails.

Second, a measurement is scored only if at least 60% of its draws parsed (12 of 20, 36 of 60).
Below that floor the chain is recorded as failed in `run.json` and the screen item is not written
to the set, so it is retried on the next run. The floor applies at both q = 20 and q = 60.

**Why.** Renormalising removes the bias of a diluted denominator but not its variance: with two or
three parsed replies `m_n` is a point mass that can cross `T_d` or fire `T_A` by chance, which is
a parse artifact presented as drift. The probe rows exist because the confirmatory run has to be
auditable after the fact: the chain file records the distribution, not the replies it came from,
and the served model string and finish reason appear nowhere else.

**What it does not cover.** A chain that fails the floor loses its measurement rather than
topping it up with extra draws; that is deliberate, so the fixed q is not silently replaced by a
variable number of calls. The raw rows are large: about 480,000 rows for the default run.

**What would change it.** A later decision supersedes this section. The floor is part of the
preregistered analysis and has to match S1 sections 6 and 9 before the run.

---

## A run-level refusal monitor (S1 section 2, not yet in S1)

**Decision.** The loop stops a run whose probe has stopped parsing, independently of the 60%
per-measurement floor. Over the first 300 measurements it draws, the run aborts if more than 10%
of replies are unparsed. Independently, each time a further arm reaches 40 measurements the arm
refusal rates are compared and the run aborts if they spread by more than 5 points; with six arms
that is five comparisons, so every arm is checked as it enters rather than only the three present
at the opening window. The rates, every comparison and the decision are written to `run.json`
under `refusal_monitor`, and the run exits 5. Counts keep accruing after a check so `run.json`
reports the whole run's rate beside the rates the decisions saw (`at_window`, `checks`).

**Why it is separate from the floor.** The floor judges one measurement on its parsed count; the
monitor judges the run on its raw refusal rate. A run in which every measurement scrapes past 12
of 20 is exactly the run the floor lets through, and per-measurement validity cannot see that the
probe has changed. Counting is done before the validity test, so void measurements are counted
too, and the rate is over replies drawn rather than measurements, so an extended measurement
weighs three times a base one.

**Why the arm spread is checked.** If one arm refuses more than the others, renormalising over its
parsed replies reads a parsing difference as an arm effect. S1 compares arms, so that has to stop
the run rather than be corrected afterwards. An arm enters the comparison at 40 measurements,
reached within the first item of each arm (10 replicates x 10 cycles = 100 measurements per item),
and the comparison is repeated for each new arm, so the last one covers all six.

**What it does not cover.** The monitor's counts live in the process, so a resumed run starts a new
window (recorded as `scope` in `run.json`); a run resumed with fewer than 300 measurements left is
not re-checked. It is a stopping rule, not an exclusion rule: it never removes a completed chain,
so it does not change the analysis. A chain interrupted by the abort is discarded and re-run on
resume, which is why the abort message says to fix the probe, endpoint or model pin first.

**What would change it.** S1 sections 2 and 8 state the rule. It is a stopping rule in the
preregistered design, so the text and the two thresholds in `loop.py` have to move together.
