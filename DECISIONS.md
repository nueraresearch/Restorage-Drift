# Decisions

The standing choices this record rests on, one section each: what was decided, where it comes
from, what it covers, and what would change it. A decision is not a result — nothing here is
evidence for the theory, and no paper text depends on it.

## The word limit: 8,000 words

**Decision.** The theory paper is held to 8,000 words. Its source stands at 7,799 words, 201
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
