#!/usr/bin/env python3
"""Check the protocol's derived numbers against the arithmetic that produces them.

Two blocks qualify. Section 7.1 states a count and two error rates per prediction, in a
table, a note and nine predictions that have to agree. Section 9 states call counts,
token estimates and band-share sensitivities that are all products of the design. Both
have drifted before, so build.py runs this first and refuses to make a PDF if it fails.

    python check_thresholds.py      # exit 0 when consistent, 1 with a report

ROWS is the specification for 7.1: unit count, the no-effect rate, the minimum effect,
and the two lines. alpha, beta and power are recomputed here from those four, so a
number written into the document cannot drift from the arithmetic behind it. The cost constants below play the same role for 9, and the prose that states them is anchored
too, so changing a replicate count in one place and not the other fails the check.

The word and page counts are checked the same way, against README, CHANGELOG,
RELEASE_NOTES and .zenodo.json, and the four built artifacts against the sizes and digests
DEPOSIT.md records for the deposit. --build skips the deposit comparisons - the four
artifacts, the inventory and the tag - because a build runs while the tree is being prepared:
its binaries are about to be replaced and the deposit's tag may not exist yet. The plain run
is the one to make at the tag, and --archive repeats it against the served archive itself.

The OSF registration draft is working material that is deliberately kept out of the
repository, so nothing else can see it drift from the protocol. check_registration_draft()
regenerates its figures from the same constants and runs only when the file is present. Pages come from the built PDFs, so build.py runs this
once before building (with --skip-pages, since the PDFs are about to be replaced) and
again afterwards to compare what was actually produced.

--table prints the 1.2.0 sweep table, rebuilt from simulation.py rather than copied out
of it, and a copy pasted into either document is compared to it cell by cell.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import re
import subprocess
import sys
from fractions import Fraction
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROTOCOL = ROOT / "Iterative-Summarization Protocol.md"

# The design as Section 8 states it. Prediction 9's unit count is derived from these
# rather than typed in, because typing it in is what went wrong.
ITEMS = 40
CODED_REPLICATES = 3
CODED_CHAINS = ITEMS * CODED_REPLICATES   # 120
PAIRS = ITEMS // 2                        # 20

# --- Section 9 cost model ---------------------------------------------------------
# Every figure in the cost table is a product of these, so they are stated once here
# and the prose that introduces them is checked against them as well.
CELLS = 6                 # arm-cells, as the table's own row label says
REPLICATES = 10           # chains per item per condition
CYCLES = 10               # K
Q_BASE = 20               # probe samples per measurement
Q_EXT = 60                # extended draw when the estimate is near one half
BAND_SHARE = 0.20         # planning assumption for the adaptive rule
TOK_SUMMARY = 110
TOK_PROBE = 100
MINIMAL_ITEMS = 4
CODED_CYCLES = 10

# Prediction 5c is scored only on pairs whose record leaves a rival above the floor, so the
# floor and the record's mass on its target are fixed rather than estimated. Both are stated
# in S1 and derived here: the window is the widest one at which a record still asserts its
# target by majority, and its upper end is where a rival stands exactly at the floor.
FLOOR = Fraction(1, 5)                                     # theta, fixed by the registration
TARGET_MIN = Fraction(1, 2)                                # the record asserts by majority
TARGET_MAX = Fraction(3, 5)                                # inside the survivable limit, with margin
LIMIT = Fraction(FLOOR.denominator,                         # 5/8: a rival exactly on the floor
                 FLOOR.denominator + 3 * FLOOR.numerator)
B1_TARGET = Fraction(3, 4)                                 # the control's record, above the limit
BUDGETS = (15, 30, 60)                                     # Section 5's summary budgets
MAX_BUDGET = max(BUDGETS)                                  # B1's record must fit this one whole
CHAINS_PER_PAIR = 2
CYCLES_CODED_5C = 2                                        # cycle K and cycle 0
CANDIDATES = 4

COST_LABELS = ("Summarization calls", "Probe calls", "Total calls", "Approximate tokens")

# --- quoted counts ----------------------------------------------------------------
PAPER_MD = ROOT / "Restorage Drift.md"
PAPER_PDF = ROOT / "Restorage Drift.pdf"
S1_PDF = ROOT / "Iterative-Summarization Protocol.pdf"

# The sweep arrived with 1.2.0. A tree that predates it has no simulation.py, and the
# table check reports that it had nothing to compare rather than failing on the import.
try:
    import simulation
except ImportError:  # pragma: no cover - only the pre-1.2.0 tree
    simulation = None
LATEX_BLOCK = re.compile(r"^```\{=latex\}.*?^```", re.S | re.M)
NUMBER_WORDS = {w: n for n, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
    "fifteen sixteen seventeen eighteen nineteen twenty".split())}
NUMBER_WORDS["twenty-one"] = 21
NUMBER_WORDS["twenty-three"] = 23

ROWS = [
    # Prediction 1's one-half rate is a planning value only. The audit shows that absence of
    # re-storage does not make the record's assertion and the prior-favoured answer exchangeable:
    # the prior-favoured answer was selected for the model's expected preference. The check below
    # requires the protocol to say so and to require Arm C calibration. At .5 the old 26-of-40
    # line sat at .040 and the 28-of-40 line at .0083, both conditional arithmetic only.
    {"key": "1", "label": "1 Directionality", "n": ITEMS, "p0": 0.50, "p1": 0.75,
     "support": 28, "failure": 23,
     "text": ["at least 28 of 40 items", "at most 23 of 40"]},
    # Clause numbering in S1: 5a is the distance-ordering (closeness) clause and
    # 5b is the terminal-mode clause. The v1.4.1 draft had these two labels and their
    # planning rates crossed; the planning rates are restored here to the right clauses.
    # Section 7.2 carries the provisional paired-design calibration (unfrozen).
    {"key": "5a", "label": "5a Pair ordering", "n": PAIRS, "p0": 1 / 3, "p1": 0.75,
     "support": 14, "failure": 9,
     "text": ["at least 14 of the 20 pairs", "At most 9 of 20"]},
    {"key": "5b", "label": "5b Attractor mode", "n": PAIRS, "p0": 0.25, "p1": 0.75,
     "support": 14, "failure": 9,
     "text": ["at least 14 of the 20 pairs", "At most 9 of 20"]},
    # 5c is Proposition 4's cutoff clause, scored on the blinded text coding and not on
    # recovery: the probe answers from the prior, so a recovered set would be prior-shaped
    # whatever the summary held. Given the size k of the carried set, a null set is uniform
    # among C(4,k) subsets and exactly one is the prior's top k, so a chain lands on an upper
    # set with probability at most 1/4. The two chains share item, prior, arm and budget, so
    # their carried sets are not assumed independent. The pair event is a subset of the first
    # chain's event, so 1/4 is a conservative pair-level bound under arbitrary dependence.
    {"key": "5c", "label": "5c Support cutoff", "n": PAIRS, "p0": 0.25, "p1": 0.75,
     "support": 14, "failure": 9,
     "text": ["an upper set of $\\hat P$", "one in four for the cutoff",
     "does not assume the two chains are independent",
     "The 5c power assumes all twenty pairs exercise the cutoff"]},
    {"key": "7", "label": "7 Mode sensitivity", "n": ITEMS, "p0": 0.50, "p1": 0.80,
     "support": 28, "failure": 23,
     "text": ["at least 28 of 40 items", "Sign agreement in 23 or fewer"]},
    # Prediction 9's planning reference: two independent uniform landmark times over cycles 0..10,
    # lag 0..2, counts (11 + 10 + 9) / 11^2 = 30/121; the table displays it as .25. The protocol
    # states this is not an established null and requires the permutation calibration of 7.2.
    {"key": "9", "label": "9 Evidence lag", "n": CODED_CHAINS, "p0": 30 / 121, "p1": 0.80,
     "support": 90, "failure": 84,
     "text": ["at least 90 of the 120 coded chains", "84 or fewer is failure"]},
]

ALPHA_CEILING = 0.01
BETA_CEILING = 0.10
HOLM_FWER = 0.05         # family-wise error the four confirmatory hypotheses are held to
MIN_BAND = 0.04          # the note promises a band of at least 4% of the units
LOG_TOLERANCE = 0.05     # ~12% in ratio terms, for values quoted to two figures
# The 7.1 correction paragraph quotes its alphas to two significant figures (8.3e-3 for
# 8.294e-3), so half a unit in the last quoted digit is well under 1%. The table's own
# tolerance is a tenth of a decade, which is too wide here: at 12% a quoted 9.3e-3 would
# pass against a computed 8.29e-3, and that sentence is a claim about the line's size.
ALPHA_QUOTE_TOLERANCE = 0.01

NOTE_MARKER = "The error rates behind each line, by row:"
NOTE_END = "stated above."
TABLE_HEAD = "| Prediction | $n$ |"

SCI = r"([0-9]+(?:\.[0-9]+)?)\s*\\times\s*10\^\{(-?\d+)\}"
BOUND = r"<\s*10\^\{(-?\d+)\}"
DEC = r"(?<![\d.])\.(\d+)"
TOKEN = re.compile(f"{SCI}|{BOUND}|{DEC}")


def ge(n: int, p: float, k: int) -> float:
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def le(n: int, p: float, k: int) -> float:
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def derived(row: dict) -> dict:
    n, p0, p1 = row["n"], row["p0"], row["p1"]
    s, f = row["support"], row["failure"]
    return {"alpha": ge(n, p0, s), "beta": le(n, p1, f), "power": ge(n, p1, s),
            "band": (s - f - 1) / n}


def numbers(segment: str) -> list[tuple[str, float]]:
    out = []
    for m in TOKEN.finditer(segment):
        if m.group(1):
            out.append(("point", float(m.group(1)) * 10 ** int(m.group(2))))
        elif m.group(3):
            out.append(("upper", 10 ** int(m.group(3))))
        else:
            out.append(("point", float("0." + m.group(4))))
    return out


def matches(kind: str, got: float, want: float) -> bool:
    if kind == "upper":                      # "< 10^-40": true only if below the bound
        return got < want
    if got <= 0 or want <= 0:
        return got == want
    return abs(math.log10(got) - math.log10(want)) <= LOG_TOLERANCE


def table_rows(text: str) -> dict[str, list[str]]:
    lines = text.splitlines()
    start = next((i for i, ln in enumerate(lines) if ln.startswith(TABLE_HEAD)), None)
    if start is None:
        raise ValueError("the 7.1 table header was not found")
    rows = {}
    for ln in lines[start + 2:]:
        if not ln.startswith("|"):
            break
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) == 7:
            rows[cells[0]] = cells
    return rows


def note_segments(text: str) -> dict[str, str]:
    i = text.index(NOTE_MARKER)
    # The per-row list ends where the summary sentence begins; otherwise the last row
    # swallows "the .01 and .10 ceilings" and reports 0.1 as its beta.
    end = text.find("The largest", i)
    j = end if end != -1 else text.index(NOTE_END, i)
    parts = re.split(r"\*\*([0-9]+[abc]?)\*\*", text[i:j])
    return {parts[k]: parts[k + 1] for k in range(1, len(parts) - 1, 2)}


def calls(items: int) -> int:
    """Chains times cycles: one summarization, and one measurement, per cycle."""
    return CELLS * items * CYCLES * REPLICATES


def band_samples(share: float) -> float:
    return Q_BASE + share * (Q_EXT - Q_BASE)


def cell_value(cell: str) -> float:
    raw = cell.replace(",", "").strip()
    return float(raw[:-1]) * 1e6 if raw.endswith("M") else float(raw)


def cost_rows(text: str) -> dict[str, list[str]]:
    rows = {}
    for line in text.splitlines():
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 3 and cells[0].startswith(COST_LABELS):
            rows[cells[0]] = cells[1:]
    return rows


def holm_steps(fwer: float = HOLM_FWER, members: int = 4) -> list[str]:
    """The Holm thresholds, derived rather than typed: .0125, .0167, .025, .05."""
    return [f"{fwer / (members - i):.4f}"[1:].rstrip("0").rstrip(".") for i in range(members)]


def check_multiplicity(text: str) -> list[str]:
    """Holm over the four confirmatory hypotheses: the step thresholds are arithmetic.

    Four hypotheses at a family-wise .05 give steps .0125, .0167, .025 and .05. All four
    are derived here, so a hand-edited step, a family that silently gains a member, or a
    table that forgets the correction cannot pass.
    """
    fwer, members = HOLM_FWER, 4
    steps = holm_steps(fwer, members)
    out = []

    # Scope to the rule's own paragraph: a step quoted anywhere else in the protocol is not
    # the correction, and a wrong step must not be masked by a coincidental match.
    start = text.find("**Multiplicity.**")
    rule = text[start:text.find("\n\n", start)] if start != -1 else ""
    if not rule:
        return ["Section 7: the multiplicity paragraph is missing"]
    for step in steps:
        if step not in rule:
            out.append(f"Section 7: the Holm step {step} is missing from the multiplicity rule")
    for phrase, why in (
        ("one family of four hypotheses", "the family's composition"),
        ("intersection-union", "why 5a and 5b count once"),
    ):
        if phrase not in rule:
            out.append(f"Section 7: the multiplicity statement lost {why}")
    # The claim that the table is conservative lives in 7.1, and must keep that form: the
    # phrase "lower bound" alone also occurs about a count line and would mask its removal.
    if "every power in the table is a lower bound" not in text:
        out.append("Section 7.1: the statement that the table's powers are lower bounds is missing")
    return out


def check_screen(text: str) -> list[str]:
    """The contamination screen is the only exclusion rule; its arithmetic can drift too.

    Four candidates, q = 20 draws, one-sided at .05: the rejection region starts at the
    smallest count whose binomial tail falls under .05. Those three inputs produce the
    threshold and the probability quoted in Section 3, so both are recomputed here.
    """
    n, p = 20, 0.25

    def upper(k):
        return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))

    reach = min(k for k in range(1, n + 1) if upper(k) <= 0.05)   # 9 of 20, p = .041
    tail = f"{upper(reach):.3f}"[1:]
    out = []
    for phrase, why in (
        ("Binomial}(20, 1/4)", "the binomial basis"),
        (f"{reach} or more of the {n} reconstructions", "the rejection threshold"),
        (tail, "the probability chance alone assigns that threshold"),
        (f"{reach - 1} or fewer", "the retention rule"),
        ("`screen`: `{recovered, q, passes}`", "the ground_truth field"),
    ):
        if phrase not in text:
            out.append(f"Section 3: the contamination screen lost {why} ({phrase!r})")
    return out


def check_costs(text: str) -> list[str]:
    """Recompute Section 9 from the design and compare every stated figure."""
    out: list[str] = []
    flat = " ".join(text.split())
    rows = cost_rows(text)
    q = band_samples(BAND_SHARE)
    c_min, c_full = calls(MINIMAL_ITEMS), calls(ITEMS)

    def tokens(c: int) -> float:
        return c * TOK_SUMMARY + c * q * TOK_PROBE

    def row(label: str, expected: tuple[float, float]) -> None:
        cells = next((c for k, c in rows.items() if k.startswith(label)), None)
        if cells is None:
            out.append(f"cost table: no row starting {label!r}")
            return
        for side, cell, want in zip(("minimal", "full"), cells, expected):
            try:
                got = cell_value(cell)
            except ValueError:
                out.append(f"cost table {label} ({side}): {cell!r} is not a number")
                continue
            # Counts are exact; only the "7.0M" token cells are rounded, so only they
            # get a percentage tolerance. Anything else must match the count itself.
            tol = 0.015 * want if cell.strip().endswith("M") else 0.5
            if abs(got - want) > tol:
                out.append(f"cost table {label} ({side}): reads {cell}, "
                           f"computes {want:,.0f}")

    row("Summarization calls", (c_min, c_full))
    row("Probe calls", (c_min * q, c_full * q))
    row("Total calls", (c_min * (1 + q), c_full * (1 + q)))
    row("Approximate tokens", (tokens(c_min), tokens(c_full)))

    probe_label = next((k for k in rows if k.startswith("Probe calls")), "")
    if f"{q:g} samples" not in probe_label:
        out.append(f"cost table: the probe row does not name {q:g} samples per measurement")

    # the arithmetic the adaptive rule is introduced with: 20 + 0.2 x 40 = 28
    eq = re.search(r"\$%d \+ ([0-9.]+) \\times %d = (\d+)\$" % (Q_BASE, Q_EXT - Q_BASE), text)
    if not eq:
        out.append("Section 9: the probe-rule equation was not found")
    else:
        share_seen, total_seen = float(eq.group(1)), int(eq.group(2))
        if abs(share_seen - BAND_SHARE) > 1e-9:
            out.append(f"probe rule: the equation uses a {share_seen:g} band share, "
                       f"the model {BAND_SHARE:g}")
        if total_seen != q:
            out.append(f"probe rule: the equation totals {total_seen}, computes {q:g}")

    # the design sentence the whole table rests on
    for anchor in (f"$m = {REPLICATES}$", f"$K = {CYCLES}$", f"$q = {Q_BASE}$",
                   f"{CELLS} arm-cells", f"about {TOK_SUMMARY} per summary",
                   f"about {TOK_PROBE} per probe"):
        if anchor not in flat:
            out.append(f"Section 9: expected the design statement {anchor!r}")

    # band-share sensitivities, the two named plus the ceiling
    for share in (0.10, 0.30, 1.0):
        s = band_samples(share)
        expected = f"{c_min * s:,.0f} and {c_full * s:,.0f}"
        if expected not in flat:
            where = "every measurement" if share == 1.0 else f"{share:.0%} in the band"
            out.append(f"sensitivity ({where}): expected {expected!r}")

    # probe share of calls and tokens, quoted to the nearest percent
    share_calls = 100 * q / (1 + q)
    share_tokens = 100 * (c_full * q * TOK_PROBE) / tokens(c_full)
    m = re.search(r"Probes are about (\d+)% of both calls and tokens", flat)
    if not m:
        out.append("Section 9: the probe-share sentence was not found")
    else:
        for name, value in (("calls", share_calls), ("tokens", share_tokens)):
            if abs(value - int(m.group(1))) > 1.0:
                out.append(f"probe share of {name}: the sentence says {m.group(1)}%, "
                           f"computes {value:.1f}%")

    # the coding cost in the same section is derived the same way
    def texts(items: int) -> int:
        return CELLS * items * CODED_REPLICATES * CODED_CYCLES

    t_min, t_full = texts(MINIMAL_ITEMS), texts(ITEMS)
    for needle in (f"{t_min:,} stored texts", f"{2 * t_min:,} codings",
                   f"{t_full:,} texts scored twice", f"{2 * t_full:,} codings",
                   f"about {2 * t_min // 60} and {2 * t_full // 60} hours"):
        if needle not in flat:
            out.append(f"coding cost: expected {needle!r}")

    print(f"    {'cost':8s} {'minimal':>10s} {'full':>12s}")
    print(f"    {'calls':8s} {c_min:10,d} {c_full:12,d}")
    print(f"    {'probes':8s} {c_min * q:10,.0f} {c_full * q:12,.0f}")
    print(f"    {'tokens':8s} {tokens(c_min) / 1e6:9.1f}M {tokens(c_full) / 1e6:11.1f}M")
    print(f"    probes are {share_calls:.1f}% of calls, {share_tokens:.1f}% of tokens")
    return out


def check_prediction_5c(text: str) -> list[str]:
    """Prediction 5c's floor, its construction window and its coding cost, all derived.

    The clause is scored only on pairs that survive the record, so theta and the record's
    mass on its target have to be fixed rather than left open. Both ends of the window do
    work: the top stays below the survivable limit by a margin, because a record built at
    the limit leaves a rival exactly on the floor and rounding decides the transient; and
    B1 is built outside the window entirely, so the control's no-crossing claim follows
    from the rule rather than from the prior. The coding cost is pairs x chains x coded
    cycles x candidates - the figure that was 160 before cycle 0 was coded as well.
    """
    out: list[str] = []
    flat = " ".join(text.split())
    words = {n: w for w, n in NUMBER_WORDS.items()}

    def ratio(share: Fraction) -> Fraction:
        """A rival's reconstructed mass as a fraction of the leader's, at a record share."""
        return (1 - share) / (3 * share)

    # the two derived facts the construction rests on: every rival inside the window is
    # above the floor, and B1's rival is below it at cycle 0. Integer arithmetic, so the
    # comparisons are exact rather than rounded.
    if TARGET_MAX >= LIMIT:
        out.append(f"5c: the window closes at {TARGET_MAX}, at or past the survivable "
                   f"limit {LIMIT}, so a rival would sit on the floor")
    if ratio(TARGET_MAX) <= FLOOR:
        out.append(f"5c: a record at {TARGET_MAX} leaves a rival at {ratio(TARGET_MAX)} "
                   f"of the leader, at or under the floor {FLOOR}")
    if ratio(TARGET_MIN) <= FLOOR:
        out.append(f"5c: a record at {TARGET_MIN} leaves a rival at {ratio(TARGET_MIN)} "
                   f"of the leader, at or under the floor {FLOOR}")
    if B1_TARGET <= LIMIT:
        out.append(f"5c: B1's record at {B1_TARGET} is not above the survivable limit "
                   f"{LIMIT}, so its rivals would survive cycle 0")
    if ratio(B1_TARGET) >= FLOOR:
        out.append(f"5c: B1's rival at {ratio(B1_TARGET)} of the leader is not below the "
                   f"floor {FLOOR}, so the control would not keep its target alone")

    m = re.search(r"registration sets the floor at \$\\theta = (\d+)/(\d+)\$", flat)
    if not m:
        out.append("5c: the fixed floor is not stated")
    elif Fraction(int(m.group(1)), int(m.group(2))) != FLOOR:
        out.append(f"5c: the floor reads {m.group(1)}/{m.group(2)}, "
                   f"the registration's value is {FLOOR}")

    m = re.search(r"asserted target at least \$(\d+)/(\d+)\$ and at most "
                  r"\$(\d+)/(\d+)\$ of its candidate mass", flat)
    if not m:
        out.append("5c: the construction window is not stated")
    else:
        low, high = Fraction(int(m.group(1)), int(m.group(2))), \
                    Fraction(int(m.group(3)), int(m.group(4)))
        if low != TARGET_MIN:
            out.append(f"5c: the window opens at {low}, the record asserts by majority at {TARGET_MIN}")
        if high != TARGET_MAX:
            out.append(f"5c: the window closes at {high}, the construction gives {TARGET_MAX}")

    # the rival's share at each end of the window, which the clause quotes
    for label, want in (("the narrowest rival", (1 - TARGET_MAX) / 3),
                        ("the widest rival", (1 - TARGET_MIN) / 3)):
        needle = f"${want.numerator}/{want.denominator}$"
        if needle not in flat:
            out.append(f"5c: {label}'s share is not quoted as {needle}")

    # the margin the top of the window leaves, and the limit it stays under
    if f"survivable limit of ${LIMIT.numerator}/{LIMIT.denominator}$" not in flat:
        out.append(f"5c: the survivable limit is not quoted as {LIMIT}")
    if rf"$\theta = {FLOOR.numerator}/{FLOOR.denominator}$" not in flat:
        out.append(f"5c: the floor is not quoted as {FLOOR}")

    # the control, which is built outside the window so the rule culls its rivals
    # The whole clause, not the bare share: Sections 3 and 4 now quote B1's three quarters
    # too, so a substring anchor would still be satisfied after Section 7's sentence moved.
    for anchor in ("B1 is built outside the window, at three quarters or more",
                   "below the floor at cycle 0"):
        if anchor not in flat:
            out.append(f"5c: expected {anchor!r}")

    # The construction is stated where the arms and items are defined, not only in this
    # clause: Section 3 fixes the record's mass per arm and Section 4 repeats it in the
    # table and in both arm paragraphs. Those copies are now the only statement of the
    # construction outside this section, so each is anchored as a whole clause - the bare
    # share is quoted in three sections and would still match after one of them moved.
    # B1's share is written in words, so the spelling is pinned to the constant: a new
    # B1_TARGET needs a new spelling here rather than a silent pass against "three quarters".
    b1_words = {Fraction(3, 4): "three quarters"}.get(B1_TARGET)
    lo, hi = (f"${TARGET_MIN.numerator}/{TARGET_MIN.denominator}$",
              f"${TARGET_MAX.numerator}/{TARGET_MAX.denominator}$")
    if b1_words is None:
        out.append(f"5c: B1's share {B1_TARGET} has no spelling the arm anchors can look for")
    else:
        for where, anchor in (
            ("Section 3's per-arm rule",
             "The record's mass on its target is fixed per arm, not held equal"),
            ("Section 3's Arm D share",
             f"Arm D's records give the target between {lo} and {hi}, "
             "so each rival begins above the floor"),
            ("Section 3's B1 share",
             f"B1's give it {b1_words} or more, so every rival begins below the floor"),
            ("Section 3's no-fixed-share clause",
             "The remaining arms are built to no fixed share"),
            ("Section 4's B1 table row",
             f"its record asserting its target at {b1_words} or more"),
            ("Section 4's Arm D table row",
             f"each record asserting its target at {lo} to {hi}"),
            ("Section 4's B1 paragraph",
             f"Their records assert their targets at {b1_words} or more, "
             "above the survivable limit"),
            ("Section 4's Arm D paragraph",
             f"each record asserts its target between {lo} and {hi} of the candidate mass"),
        ):
            if anchor not in flat:
                out.append(f"5c: {where} no longer states {anchor!r}")

    # properness: a rival has to be dropped for the clause to have anything to score
    for anchor in ("unexercised and reports indeterminate",):
        if anchor not in flat:
            out.append(f"5c: expected {anchor!r}")

    # the coding cost: pairs x chains x coded cycles x candidates, both slices
    full = PAIRS * CHAINS_PER_PAIR * CYCLES_CODED_5C * CANDIDATES
    minimal = (MINIMAL_ITEMS // 2) * CHAINS_PER_PAIR * CYCLES_CODED_5C * CANDIDATES
    m = re.search(r"which is ([\d,]+) further coding decisions", flat)
    if not m:
        out.append("5c: the coding decisions are not stated")
    elif int(m.group(1).replace(",", "")) != full:
        out.append(f"5c: the coding decisions read {m.group(1)}, "
                   f"computes {full} = {PAIRS} pairs x {CHAINS_PER_PAIR} chains x "
                   f"{CYCLES_CODED_5C} cycles x {CANDIDATES} candidates")
    m = re.search(r"and (\d+) on the minimal slice", flat)
    if not m:
        out.append("5c: the minimal slice's coding decisions are not stated")
    elif int(m.group(1)) != minimal:
        out.append(f"5c: the minimal slice reads {m.group(1)}, computes {minimal}")
    parts = (f"{PAIRS} pairs, {words[CHAINS_PER_PAIR]} chains, "
             f"{words[CYCLES_CODED_5C]} cycles, {words[CANDIDATES]} candidates")
    if parts not in flat:
        out.append(f"5c: the cost is not broken down as {parts!r}")
    if f"about {words[full // 60]} hours" not in flat:
        out.append(f"5c: the coding time is not quoted as about {words[full // 60]} hours")

    print(f"    5c       floor {FLOOR}  window {TARGET_MIN}..{TARGET_MAX} "
          f"(limit {LIMIT})  B1 {B1_TARGET}  codings {minimal}/{full}")
    return out


def word_count(path: Path) -> int:
    """Whitespace-separated tokens once the LaTeX layout blocks are removed.

    Deliberately locale-independent. GNU wc -w splits multibyte text differently under
    LC_ALL=C: it counts 5,142 for S1 where C.UTF-8 counts 5,167, and the published
    figures had come from the C-locale run. A quoted count should not depend on the
    shell's locale, so this is the definition the documents are held to.
    """
    kept: list[str] = []
    inside = False
    for line in path.read_text(encoding="utf-8").splitlines(keepends=True):
        if inside:
            inside = "```" not in line
            continue
        if "```{=latex}" in line:
            inside = True
            continue
        kept.append(line)
    return len("".join(kept).split())


def page_count(pdf: Path) -> int | None:
    try:
        from pypdf import PdfReader
    except ImportError:
        return None
    try:
        return len(PdfReader(str(pdf)).pages)
    except Exception:
        return None


def built_version() -> str:
    """The version the built files claim, read from the tag DEPOSIT.md describes.

    Four guards below used to compare against a literal, so every release had to remember to
    edit the same string in four places and twice in this module; a missed one either failed
    the build or let a stale claim through. DEPOSIT.md's inventory names the tagged tree whose
    bytes the binaries are, so that ref is the version they carry.
    """
    path = ROOT / "DEPOSIT.md"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    m = re.search(r"git ls-tree -r --long (\S+)", text)
    ref = m.group(1) if m else "v1.0.0"
    if re.fullmatch(r"v\d+\.\d+\.\d+", ref):
        return ref[1:]
    # An audit-branch candidate names HEAD in its reproduce block because no release
    # tag exists yet. Its version labels still identify the build version.
    tree = re.search(r"This tree is `v(\d+\.\d+\.\d+)`", text)
    return tree.group(1) if tree else ref


def check_quotes(include_pages: bool) -> list[str]:
    """Compare every quoted word and page count outside the documents with the source."""
    out: list[str] = []
    built = built_version()
    words = {"paper": word_count(PAPER_MD), "S1": word_count(PROTOCOL)}
    pages: dict[str, int | None] = {"paper": None, "S1": None}
    if include_pages:
        pages = {"paper": page_count(PAPER_PDF), "S1": page_count(S1_PDF)}
        if None in pages.values():
            print("    (page counts unavailable - PDFs not built or pypdf missing)")
    else:
        print("    (page counts skipped: the PDFs are about to be rebuilt)")

    def read(name: str) -> str:
        path = ROOT / name
        if not path.exists():
            out.append(f"{name}: missing")
            return ""
        return path.read_text(encoding="utf-8")

    def figure(where: str, label: str, seen: str, want: int, unit: str) -> None:
        try:
            value = int(seen.replace(",", ""))
        except ValueError:
            out.append(f"{where}: {label} {unit} reads {seen!r}")
            return
        if value != want:
            out.append(f"{where}: {label} says {value:,} {unit}, the source has {want:,}")

    readme = read("README.md")
    m = re.search(r"The theory paper, source text, ([\d,]+) words", readme)
    if not m:
        out.append("README.md: the paper's source word count was not found")
    else:
        figure("README.md", "paper", m.group(1), words["paper"], "words")
    m = re.search(r"The paper as built at `v([\d.]+)`: (\d+) pp", readme)
    if not m:
        out.append("README.md: the built paper's page count was not found")
    else:
        if m.group(1) != built:
            out.append(f"README.md: calls the built paper v{m.group(1)}, "
                       f"but this tree's build is v{built}")
        if pages["paper"]:
            figure("README.md", "paper", m.group(2), pages["paper"], "pp")
    m = re.search(r"Current count: ([\d,]+) words", readme)
    if not m:
        out.append("README.md: the current word count line was not found")
    else:
        figure("README.md", "current count", m.group(1), words["paper"], "words")

    notes = read("RELEASE_NOTES.md")
    m = re.search(r"the theory paper, source text, ([\d,]+) words", notes)
    if not m:
        out.append("RELEASE_NOTES.md: the paper line was not found")
    else:
        figure("RELEASE_NOTES.md", "paper", m.group(1), words["paper"], "words")
    m = re.search(r"the paper as built at `v([\d.]+)`, (\d+) pp", notes)
    if not m:
        out.append("RELEASE_NOTES.md: the built paper's page line was not found")
    else:
        if m.group(1) != built:
            out.append(f"RELEASE_NOTES.md: calls the built paper v{m.group(1)}, "
                       f"but this tree's build is v{built}")
        if pages["paper"]:
            figure("RELEASE_NOTES.md", "paper", m.group(2), pages["paper"], "pp")
    m = re.search(r"S1 as built at `v([\d.]+)`, (\d+) pp", notes)
    if not m:
        out.append("RELEASE_NOTES.md: the S1 page line was not found")
    else:
        if m.group(1) != built:
            out.append(f"RELEASE_NOTES.md: calls the built S1 v{m.group(1)}, "
                       f"but this tree's build is v{built}")
        if pages["S1"]:
            figure("RELEASE_NOTES.md", "protocol", m.group(2), pages["S1"], "pp")

    raw = read(".zenodo.json")
    try:
        description = json.loads(raw)["description"]
    except Exception as exc:
        out.append(f".zenodo.json: {exc}")
        description = ""
    m = re.search(r"Theory paper \(source text, ([\d,]+) words; the PDF and DOCX in this "
                  r"record are the v([\d.]+) builds, (\d+) pp\)", description)
    if not m:
        out.append(".zenodo.json: the description's paper figures were not found")
    else:
        figure(".zenodo.json", "paper", m.group(1), words["paper"], "words")
        if m.group(2) != built:
            out.append(f".zenodo.json: calls the record's PDF v{m.group(2)}, "
                       f"but this tree's build is v{built}")
        if pages["paper"]:
            figure(".zenodo.json", "paper", m.group(3), pages["paper"], "pp")
    m = re.search(r"(?:a|an) ([a-z]+(?:-[a-z]+)?)-page test protocol", description)
    if not m:
        out.append(".zenodo.json: the S1 page phrase was not found")
    elif pages["S1"]:
        spelled = NUMBER_WORDS.get(m.group(1))
        if spelled is None:
            out.append(f".zenodo.json: cannot read the page number {m.group(1)!r}")
        elif spelled != pages["S1"]:
            out.append(f".zenodo.json: says {m.group(1)}-page, the protocol has {pages['S1']} pp")

    # CHANGELOG keeps history, so only its latest summary line is a current claim.
    history = re.findall(
        r"The paper is ([\d,]+)\s+words\s+/\s+(\d+)\s+pp[^;]*;\s*S1 is ([\d,]+)\s+words\s+/\s+(\d+)\s+pp",
        read("CHANGELOG.md"))
    if not history:
        out.append("CHANGELOG.md: the current summary line was not found")
    else:
        wp, pp, ws, ps = history[-1]
        figure("CHANGELOG.md", "paper", wp, words["paper"], "words")
        figure("CHANGELOG.md", "protocol", ws, words["S1"], "words")
        if pages["paper"]:
            figure("CHANGELOG.md", "paper", pp, pages["paper"], "pp")
        if pages["S1"]:
            figure("CHANGELOG.md", "protocol", ps, pages["S1"], "pp")

    for label in ("paper", "S1"):
        shown = "" if pages[label] is None else f", {pages[label]} pp"
        print(f"    {label:8s} {words[label]:6,d} words{shown}")
    return out


# --- the registration draft ----------------------------------------------------------
# Working material, untracked and outside the archive, so no other check sees it. It has
# drifted from S1 twice: an alpha of .05 where the protocol says .01, and a Holm family
# of nine where the protocol has four. Every figure below is regenerated from the
# constants that hold the protocol (ROWS, MINIMAL_ITEMS, ITEMS, the Section 9 design),
# and every number the draft states must be claimed by one of the rules here - a number
# no rule claims is itself an error, which is what catches a third drift being written
# in rather than merely repeated.
DRAFT = ROOT / "Registration Fields Draft.md"

# The share of an arm's chains whose exclusion triggers the compromised-arm report. S1
# fixes the exclusion clauses but not this number, so it is the author's choice, settled
# on 29 November 2026 and recorded in the draft as fact. It is kept here so that the
# draft's statement of it cannot drift away from the record of what was chosen.
COMPROMISE_SHARE = 10

# Section references and version strings are not figures. They are masked before the
# coverage pass, so only numbers making a claim have to survive it.
DRAFT_STRUCTURAL = (
    r"Sections? 1–9",
    r"Sections? \d+(?:\.\d+)?(?:, \d+(?:\.\d+)?)*(?: and \d+(?:\.\d+)?)?",
    r"v\d+\.\d+\.\d+",
    r"\d+ November \d{4}",
    r"SHA-256",
    r"UTF-8",
    r"5a|5b",
    r"Prediction \d+",
    r"items\.[a-z]+\.jsonl",
    r"\bS1\b",
)


# The text this record is built from. Binary artifacts are excluded on purpose: a .pdf and
# a .docx carry control bytes legitimately.
TEXT_FILES = (
    "Restorage Drift.md", "Iterative-Summarization Protocol.md", "CHANGELOG.md",
    "DEPOSIT.md", "README.md", "RELEASE_NOTES.md", ".zenodo.json", ".gitignore",
    ".gitattributes", "LICENSE", "build.py", "check_thresholds.py", "make_docx.py",
    "fig-header.tex", "figures/make_figures.py",
)


def check_no_control_characters() -> list[str]:
    """No stray control bytes in the prose this release is built from.

    A backslash typed inside a heredoc can arrive as the character it names - ``\\a`` is
    0x07 - and the damage is invisible in a diff, survives a read of the paragraph, and
    surfaces only in the built file, where LaTeX refuses it. Repairing the bytes is not
    enough: this is what stops the next edit from writing them again.
    """
    out: list[str] = []
    for name in TEXT_FILES:
        path = ROOT / name
        if not path.exists():
            continue
        # A tab belongs in Python indentation and nowhere in prose. Allowing 0x09 in the
        # first version of this check is what hid the second casualty: ``\times`` had
        # become ``<TAB>imes`` and passed as "no control bytes".
        allowed = {0x0A, 0x09} if name.endswith(".py") else {0x0A}
        bad = sorted({b for b in path.read_bytes() if b < 0x20 and b not in allowed})
        if bad:
            out.append(f"{name}: control byte(s) {', '.join(hex(b) for b in bad)}")
    return out


def check_registration_draft() -> list[str]:
    """Hold the registration draft's figures to the protocol, when the draft is here.

    The draft is gitignored and absent from a clean clone, so a missing file is a skip
    with a note rather than a failure: the deposit must still build on a machine that does
    not have the author's working files. When it is present, every number it states is
    either checked against a constant the protocol is also held to, or reported.
    """
    if not DRAFT.exists():
        print("    (registration draft absent - skipped; it is not part of the archive)")
        return []
    draft = DRAFT.read_text(encoding="utf-8")
    protocol = PROTOCOL.read_text(encoding="utf-8")
    out: list[str] = []
    masked = draft
    rows = {r["key"]: r for r in ROWS}

    # DEPOSIT.md names the registered text by content, which is the only tie the record can
    # carry to a file it does not contain. A stale digest there would be worse than none,
    # so it is compared whenever the file is here to compare against - and only then, since
    # a clean clone has neither the draft nor any way to verify it.
    deposit = ROOT / "DEPOSIT.md"
    if deposit.exists():
        recorded = deposit.read_text(encoding="utf-8")
        digest = hashlib.sha256(DRAFT.read_bytes()).hexdigest()
        size = DRAFT.stat().st_size
        found = re.search(r"\| SHA-256 \| `([0-9a-f]{64})` \|", recorded)
        if not found:
            out.append("DEPOSIT.md: the draft's SHA-256 is not recorded")
        elif found.group(1) != digest:
            out.append(f"DEPOSIT.md: records the draft as {found.group(1)[:16]}..., "
                       f"the file hashes to {digest[:16]}...")
        found = re.search(r"\| Bytes \| ([\d,]+) \|", recorded)
        if not found:
            out.append("DEPOSIT.md: the draft's byte size is not recorded")
        elif int(found.group(1).replace(",", "")) != size:
            out.append(f"DEPOSIT.md: records {found.group(1)} bytes for the draft, "
                       f"the file is {size:,}")

        # The reproduce block prints the same two values as comments a reader is meant to
        # compare against. They drifted once while the table above them was correct, so
        # they are held to the file as well.
        m = re.search(r'sha256sum "Registration Fields Draft\.md"\s+# ([0-9a-f]{8})',
                      recorded)
        if not m:
            out.append("DEPOSIT.md: the reproduce block no longer prints the digest")
        elif not digest.startswith(m.group(1)):
            out.append(f"DEPOSIT.md: the reproduce block prints {m.group(1)}..., "
                       f"the file hashes to {digest[:8]}...")
        m = re.search(r'wc -c < "Registration Fields Draft\.md"\s+# (\d+)', recorded)
        if not m:
            out.append("DEPOSIT.md: the reproduce block no longer prints the byte count")
        elif int(m.group(1)) != size:
            out.append(f"DEPOSIT.md: the reproduce block prints {m.group(1)} bytes, "
                       f"the file is {size:,}")

    def take(label: str, pattern: str) -> list[str] | None:
        nonlocal masked
        m = re.search(pattern, draft)
        masked = re.sub(pattern, " ", masked)
        if not m:
            out.append(f"draft: {label} was not found")
            return None
        return list(m.groups()) or [m.group(0)]

    def same(label: str, pattern: str, want: str, tol: float | None = None) -> None:
        got = take(label, pattern)
        if got is None:
            return
        value = got[0]
        if tol is None:
            if value != want:
                out.append(f"draft: {label} reads {value!r}, the protocol gives {want!r}")
            return
        try:
            seen = float(value.replace(",", ""))
        except ValueError:
            out.append(f"draft: {label} reads {value!r}, which is not a number")
            return
        if abs(seen - float(want.replace(",", ""))) > tol:
            out.append(f"draft: {label} reads {value}, the protocol gives {want}")

    max_alpha = max(derived(r)["alpha"] for r in ROWS)
    max_beta = max(derived(r)["beta"] for r in ROWS)

    # 1. the error ceilings, and the maxima Section 7.1's note reports
    same("the per-row alpha ceiling", r"no-effect rate at \$\\alpha \\leq (\.\d+)",
         f"{ALPHA_CEILING:.2f}"[1:])
    same("the beta ceiling", r"keeps \$\\beta \\leq (\.\d+)", f"{BETA_CEILING:.2f}"[1:])
    same("the largest alpha", r"largest achieved \$\\alpha\$ is (\.\d+)",
         f"{max_alpha:.4f}"[1:], tol=5e-5)
    # The note quotes the maxima to three decimals and the draft follows it, so that is
    # the precision this pair is held to; the old value is far outside it either way.
    same("the largest beta", r"largest \$\\beta\$ is (\.\d+)",
         f"{max_beta:.4f}"[1:], tol=5e-4)

    # 2. the correction: four steps, one family, and who is outside it
    steps = take("the Holm thresholds",
                 r"compared with (\.\d+), then (\.\d+), (\.\d+) and (\.\d+)")
    if steps is not None and steps != holm_steps():
        out.append(f"draft: the Holm thresholds read {', '.join(steps)}, "
                   f"the protocol's family of four gives {', '.join(holm_steps())}")
    level = f"{HOLM_FWER:.2f}"[1:]
    same("the family-wise error", r"family-wise \$\\alpha = (\.\d+)\$", level)
    if f"family-wise error at {level}" not in protocol:
        out.append("Section 7: the multiplicity rule no longer holds the family-wise "
                   f"error at {level}")
    fam = take("the family's membership",
               r"one family of four hypotheses — (\d+), (\d+), (\d+) and (\d+)")
    members = sorted({r["key"][0] for r in ROWS})
    if fam is not None and list(fam) != members:
        out.append(f"draft: the family is listed as {'/'.join(fam)}, "
                   f"the count-based rows are {'/'.join(members)}")
    for phrase in (r"intersection-union",
                   r"Predictions 2, 3 and 6 are decided by hazard ratios",
                   r"4 and 8 are tolerance lines"):
        if not re.search(phrase, draft):
            out.append(f"draft: the correction's scope lost {phrase!r}")
        masked = re.sub(phrase, " ", masked)

    # 3. the five count lines, parsed as claims and compared to the rows themselves
    start = draft.find("**Criteria in counts.**")
    para = draft[start:draft.find("\n\n", start)] if start != -1 else ""
    if not para:
        out.append("draft: the criteria-in-counts paragraph was not found")
    else:
        expected = {"1": rows["1"], "5": rows["5a"], "7": rows["7"], "9": rows["9"]}
        if (rows["5a"]["support"], rows["5a"]["n"]) != (rows["5b"]["support"], rows["5b"]["n"]):
            out.append("draft: Prediction 5 is quoted as one line, but 5a and 5b differ")
        body = para.split(":", 1)[1] if ":" in para else ""
        seen: set[str] = set()
        for part in re.split(r";\s*(?=Prediction )", body):
            key = re.search(r"Prediction (\d+)", part)
            if key is None:
                continue
            k = key.group(1)
            seen.add(k)
            row = expected.get(k)
            if row is None:
                out.append(f"draft: the counts paragraph quotes Prediction {k}, "
                           f"which is not one of the five count-based rows")
                continue
            nums = re.search(r"(\d+) of (?:the )?(\d+)", part)
            fail = re.search(r"(\d+) or fewer", part)
            if nums is None or fail is None:
                out.append(f"draft: the line for Prediction {k} has no support or failure count")
                continue
            if (int(nums.group(1)), int(nums.group(2))) != (row["support"], row["n"]):
                out.append(f"draft: Prediction {k} support reads {nums.group(1)} of "
                           f"{nums.group(2)}, the protocol has {row['support']} of {row['n']}")
            if int(fail.group(1)) != row["failure"]:
                out.append(f"draft: Prediction {k} failure reads {fail.group(1)}, "
                           f"the protocol has {row['failure']}")
        for k in sorted(set(expected) - seen):
            out.append(f"draft: Prediction {k} is missing from the counts paragraph")
        masked = masked.replace(para, " ")

    # 4. the design: slice size, full run, and the range of unit counts
    word = take("the minimal slice's item count", r"minimal slice is (\w+) items")
    if word is not None:
        spelled = NUMBER_WORDS.get(word[0])
        if spelled is None:
            out.append(f"draft: cannot read the slice size {word[0]!r}")
        elif spelled != MINIMAL_ITEMS:
            out.append(f"draft: the minimal slice is {word[0]} items, "
                       f"Section 9 makes it {MINIMAL_ITEMS}")
    same("the full run's item count", r"(\d+)-item full run", str(ITEMS))
    span = take("the range of unit counts", r"count on (\d+) to (\d+) units")
    if span is not None:
        want = (str(min(r["n"] for r in ROWS)), str(max(r["n"] for r in ROWS)))
        if tuple(span) != want:
            out.append(f"draft: the unit counts span {span[0]} to {span[1]}, "
                       f"the protocol's rows run {want[0]} to {want[1]}")

    # 5. the ceiling a Holm step is compared against, the interval level, the binomial
    same("the ceiling clearing a Holm step is compared against",
         r"clearing (\.\d+) but not its step", f"{ALPHA_CEILING:.2f}"[1:])
    same("the interval level", r"with (\d+)% intervals", "95")
    if "95% intervals" not in draft:
        out.append("draft: the 95% interval level is stated without its scope")
    binom = take("the screen's binomial", r"Binomial\}\((\d+), 1/(\d+)\)")
    if binom is not None and (int(binom[0]), int(binom[1])) != (Q_BASE, 4):
        out.append(f"draft: the screen is modelled as Binomial({binom[0]}, 1/{binom[1]}), "
                   f"Section 3 uses Binomial({Q_BASE}, 1/4)")

    # 6. the uniformity p the slice paragraph quotes, and the probe extension
    same("the four-item unanimity p", r"gives \$p = (\.\d+)\$",
         f"{ge(MINIMAL_ITEMS, rows['1']['p0'], MINIMAL_ITEMS):.4f}"[1:], tol=5e-5)
    ext = take("the probe extension", r"(\d+)-to-(\d+) probe extension")
    if ext is not None and tuple(ext) != (str(Q_BASE), str(Q_EXT)):
        out.append(f"draft: the probe extension reads {ext[0]}-to-{ext[1]}, "
                   f"Section 9 extends {Q_BASE} to {Q_EXT}")

    # 7. the contamination screen, recomputed exactly as check_screen() recomputes it
    nb, p_cand = Q_BASE, 1 / 4

    def upper(k: int) -> float:
        return sum(comb(nb, i) * p_cand**i * (1 - p_cand) ** (nb - i) for i in range(k, nb + 1))

    reach = min(k for k in range(1, nb + 1) if upper(k) <= 0.05)
    same("the screen's draws", r"\$q = (\d+)\$ draws", str(nb))
    same("the candidate count's chance rate", r"chance is \$1/(\d+)\$", str(4))
    cut = take("the screen threshold", r"discarded when (\d+) or more of the (\d+)")
    if cut is not None and (int(cut[0]), int(cut[1])) != (reach, nb):
        out.append(f"draft: the screen discards at {cut[0]} of {cut[1]}, "
                   f"Section 3 discards at {reach} of {nb}")
    same("the screen's tail probability", r"probability (\.\d+)",
         f"{upper(reach):.3f}"[1:], tol=5e-5)
    same("the screen's retention rule", r"retained at (\d+) or fewer", str(reach - 1))

    # 8. the call count the model-identity paragraph sizes the snapshot against
    full_calls = calls(ITEMS) * (1 + band_samples(BAND_SHARE))
    same("the full run's call count", r"about ([\d,]+) calls", f"{full_calls:,.0f}",
         tol=0.02 * full_calls)

    # 9. the exchangeability rate Prediction 5's ordering clause is counted against
    rate = take("the ordering clause's no-effect rate", r"\$(\d)/(\d)\$")
    if rate is not None and abs(int(rate[0]) / int(rate[1]) - rows["5b"]["p0"]) > 1e-9:
        out.append(f"draft: the ordering clause is counted against {rate[0]}/{rate[1]}, "
                   f"the protocol's rate for 5b is {rows['5b']['p0']:.4f}")

    # 10. the three fields the protocol leaves open are settled in the draft, so the guard
    # reverses: a threshold stated as a proposal is no longer registrable, and anything
    # still marked as a proposal or a decision means the field was not closed. The share
    # is the author's choice and cannot be derived from S1, so it is compared to the
    # constant rather than to a protocol figure - a choice checked against itself would
    # guard nothing, but a choice the draft no longer states empties the field.
    i = draft.find("If more than ")
    if i == -1:
        out.append("draft: the arm-compromise threshold was not found")
    else:
        window = draft[i:i + 400]
        got = re.search(r"If more than (\d+)%", window)
        if got is None:
            out.append("draft: the arm-compromise threshold is not stated as a percentage")
        elif int(got.group(1)) != COMPROMISE_SHARE:
            out.append(f"draft: the arm-compromise threshold reads {got.group(1)}%, "
                       f"the settled choice is {COMPROMISE_SHARE}%")
        if "flagged rather than voided" not in window:
            out.append("draft: the threshold does not say a compromised arm is flagged "
                       "rather than voided")
    masked = re.sub(r"If more than \d+%", " ", masked)

    # 10b. Prediction 5c's single prediction rests on two values the protocol now fixes, so
    # the registration that would be pasted into OSF has to fix them the same way. A floor of
    # one half or a target share of nine tenths does not change the wording, it changes what
    # the clause predicts, so a mismatch is a disagreement about the study rather than a
    # phrasing difference. The draft is absent from a clean clone; the phrases are masked
    # from the coverage pass because they are checked here.
    for phrase in (f"$\\theta = {FLOOR.numerator}/{FLOOR.denominator}$",
                   f"asserted target at least ${TARGET_MIN.numerator}/{TARGET_MIN.denominator}$ "
                   f"and at most ${TARGET_MAX.numerator}/{TARGET_MAX.denominator}$ of its "
                   f"candidate mass"):
        if phrase not in draft:
            out.append(f"draft: Prediction 5c's fixed floor or construction window is "
                       f"missing ({phrase!r}) - the protocol states it, so the registration "
                       f"has to as well")
        masked = masked.replace(phrase, " ")
    for marker in ("[decision]", "[default]"):
        if marker in draft:
            out.append(f"draft: {marker} survives; the field is closed, not proposed")

    # 11. coverage: anything numeric left over is a figure with no protocol behind it
    # The sampler settings are the author's choices, fixed by value in the model-identity
    # field and not derived from S1; the coverage pass would demand a protocol rule for a
    # choice, so each is held to its stated value here instead.
    rest = masked
    for setting in ("temperature 0.7", "top-p 1.0"):
        if setting not in draft:
            out.append(f"draft: the model-identity field lost {setting!r}")
        rest = rest.replace(setting, " ")
    for pat in DRAFT_STRUCTURAL:
        rest = re.sub(pat, " ", rest)
    for token in sorted(set(re.findall(r"\d+(?:[.,]\d+)*", rest))):
        i = rest.find(token)
        near = " ".join(rest[max(0, i - 30):i + 30].split())
        out.append(f"draft: the figure {token!r} is not checked against the protocol "
                   f"[near: {near!r}] - add a rule, or mark it [default] if S1 does not fix it")

    if not out:
        print("    registration draft: figures match the protocol")
    return out


# --- the deposit inventory ---------------------------------------------------------------
# DEPOSIT.md's table is the only place in the record that claims what the archive contains,
# and it was verified by hand on every release pass. The table describes the *tagged* tree,
# not the working tree: on main after a release it should keep describing the tag, so the
# comparison is against the ref its own reproduce block names.
DEPOSIT_DOC = ROOT / "DEPOSIT.md"


def check_deposit_inventory(document: str | None = None) -> list[str]:
    """The inventory table, its total row and the sentence above it must match the tag.

    `document` reads the table from that text instead of the file, which is how
    `--inventory --verify` holds the pasted copy to the tag without writing it anywhere.
    """
    if document is None and not DEPOSIT_DOC.exists():
        print("    (no DEPOSIT.md - inventory not checked)")
        return []
    text = document if document is not None else DEPOSIT_DOC.read_text(encoding="utf-8")
    m = re.search(r"git ls-tree -r --long (\S+)", text)
    ref = m.group(1) if m else "v1.0.0"
    if subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=ROOT,
                      capture_output=True).returncode != 0:
        print("    (not a git checkout - inventory not checked against a tag)")
        return []
    listing = subprocess.run(["git", "ls-tree", "-r", "--long", ref], cwd=ROOT,
                             capture_output=True, text=True)
    if listing.returncode != 0:
        print(f"    ({ref} is not in this clone - inventory not checked)")
        return []

    tree: dict[str, int] = {}
    for line in listing.stdout.splitlines():
        meta, path = line.split("\t", 1)
        tree[path] = int(meta.split()[3])
    rows = {m.group(1): int(m.group(2).replace(",", ""))
            for m in re.finditer(r"^\| `([^`]+)` \| ([\d,]+) \|", text, re.M)}

    out: list[str] = []
    if not rows:
        return ["DEPOSIT.md: the inventory table was not found"]
    for path in sorted(set(rows) | set(tree)):
        if path not in tree:
            out.append(f"DEPOSIT.md: lists {path}, which {ref} does not contain")
        elif path not in rows:
            out.append(f"DEPOSIT.md: does not list {path}, which {ref} contains")
        elif rows[path] != tree[path]:
            out.append(f"DEPOSIT.md: {path} reads {rows[path]:,} bytes, "
                       f"{ref} has {tree[path]:,}")
    total = sum(tree.values())
    m = re.search(r"\| \*\*Total\*\* \| \*\*([\d,]+)\*\*", text)
    if not m:
        out.append("DEPOSIT.md: the total row was not found")
    elif int(m.group(1).replace(",", "")) != total:
        out.append(f"DEPOSIT.md: total row reads {m.group(1)} bytes, {ref} totals {total:,}")
    m = re.search(r"\*\*(\d+) files,\s*\n?([\d,]+) bytes\*\*", text)
    if not m:
        out.append("DEPOSIT.md: the sentence above the table was not found")
    else:
        if int(m.group(1)) != len(tree):
            out.append(f"DEPOSIT.md: the sentence reads {m.group(1)} files, {ref} has {len(tree)}")
        if int(m.group(2).replace(",", "")) != total:
            out.append(f"DEPOSIT.md: the sentence reads {m.group(2)} bytes, {ref} totals {total:,}")
    if not out:
        print(f"    deposit inventory: {len(tree)} files, {total:,} bytes match {ref}")
    return out


# --- the item set's name ----------------------------------------------------------------
# S1 promised one file called `items.jsonl` while the pack holds `items.pilot.jsonl` and
# `items.real.jsonl`, each with a manifest, so the promise named a file no reader could
# find. The documents now use the pack's own per-set names, and this holds them to it: to
# each other in a clean clone, and to the files on disk where the pack is present.
PACK = ROOT / "registration-pack" / "pilot"
PACK_SETS = ("items.pilot.jsonl", "items.real.jsonl")


def check_item_set_names() -> list[str]:
    """The documents must name the same item files, and the pack must hold them.

    The item text is outside the archive by design, so a clean clone has no pack to check
    against; what it can check is that the protocol, the paper and the registration draft
    agree on the names, which is the disagreement that produced the stale promise. Where
    the pack is here, its files, their manifests and the digests those manifests record
    are held to the names the documents use, as the draft's own digest already is.
    """
    out: list[str] = []
    named: dict[str, set[str]] = {}
    for label, path in (("S1", PROTOCOL), ("paper", PAPER_MD), ("draft", DRAFT)):
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        found = set(re.findall(r"`(items\.[a-z]+\.jsonl)`", text))
        if not found:
            out.append(f"{label}: names no item-set file")
        if re.search(r"\bitems\.jsonl\b", text):
            out.append(f"{label}: names a bare `items.jsonl`, which the pack does not hold")
        named[label] = found

    reference = named.get("S1") or set(PACK_SETS)
    for label, found in named.items():
        for missing in sorted(reference - found):
            out.append(f"{label}: does not name {missing}")
        for extra in sorted(found - reference):
            out.append(f"{label}: names {extra}, which the protocol does not")

    if not PACK.exists():
        print("    (registration pack absent - item-set names compared across documents)")
        return out
    # S1 states the pilot sets' size, so the manifests are held to it rather than trusted.
    stated = re.search(r"each of (\d+) items", PROTOCOL.read_text(encoding="utf-8"))
    for name in sorted(set().union(*named.values()) if named else set(reference)):
        path = PACK / name
        if not path.exists():
            out.append(f"registration pack: {name} is named but not on disk")
            continue
        manifest = path.with_name(name.replace(".jsonl", ".manifest.json"))
        if not manifest.exists():
            out.append(f"registration pack: {name} has no manifest beside it")
            continue
        recorded = manifest.read_text(encoding="utf-8")
        m = re.search(r'"sha256": "([0-9a-f]{64})"', recorded)
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if not m:
            out.append(f"registration pack: {manifest.name} records no digest")
        elif m.group(1) != digest:
            out.append(f"registration pack: {manifest.name} records {m.group(1)[:16]}..., "
                       f"{name} hashes to {digest[:16]}...")
        m = re.search(r'"bytes": (\d+)', recorded)
        size = path.stat().st_size
        if not m:
            out.append(f"registration pack: {manifest.name} records no byte count")
        elif int(m.group(1)) != size:
            out.append(f"registration pack: {manifest.name} records {m.group(1)} bytes, "
                       f"{name} is {size:,}")
        rows = sum(1 for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip())
        m = re.search(r'"records": (\d+)', recorded)
        if not m:
            out.append(f"registration pack: {manifest.name} records no item count")
        elif int(m.group(1)) != rows:
            out.append(f"registration pack: {manifest.name} records {m.group(1)} items, "
                       f"{name} has {rows}")
        elif stated is not None and int(stated.group(1)) != rows:
            out.append(f"S1: the pilot sets are stated as {stated.group(1)} items, "
                       f"{name} has {rows}")
    return out


ARTIFACTS = ("Restorage Drift.pdf", "Restorage Drift.docx",
             "Iterative-Summarization Protocol.pdf", "Iterative-Summarization Protocol.docx")
# The file that carries the inventory cannot record its own SHA-256. Its row is held to the
# byte count and required to keep the placeholder, so the impossibility is a rule rather than
# something each release rediscovers.
CARRYING_FILE = "DEPOSIT.md"


def check_null_calibration(text: str) -> list[str]:
    """Section 7.2 and the construction standard must remain visible and honest.

    The audit found that correct binomial arithmetic was being read as established error
    control. This check holds the protocol to the distinction: provisional and unfrozen rows
    are planning values only, 5c keeps the dependence-free 1/4 bound, the confirmation set is marked not
    built, and the construction standard is present in the tree and named by S1.
    """
    out: list[str] = []
    flat = " ".join(text.split())
    for anchor, why in (
            ("### **7.2 Null-model justification and calibration**", "the null-calibration section"),
            ("Provisional paired-design calibration results", "the paired-calibration results"),
            ("None of those five calibrations is frozen or established", "the unfrozen caveat"),
            ("scripts/null_calibration.py", "the paired-calibration script"),
            ("candidate 34/28", "the Prediction 7 paired candidate line"),
            ("no single pre-run $p_0$", "the Prediction 9 conditional-null statement"),
            ("does not assume the two chains are independent", "the 5c dependence caveat"),
            ("permutation null", "the Prediction 9 permutation calibration"),
            ("not ready for confirmatory execution", "the execution gate"),
            ("does not yet exist", "the confirmatory-set status"),
            ("No registration has been filed", "the registration status")):
        if anchor not in flat:
            out.append(f"null calibration: expected {why} ({anchor!r})")
    audit_path = ROOT / "PREDICTION-AUDIT.md"
    if audit_path.exists():
        audit = " ".join(audit_path.read_text(encoding="utf-8").split())
        for anchor, why in (
                ("## 6. Provisional paired-design calibration (19 December 2026, unfrozen)",
                 "the audit's provisional calibration section"),
                ("None is established until a later protocol version and registration freeze",
                 "the audit's unfrozen caveat"),
                ("scripts/null_calibration.py", "the audit's calibration script")):
            if anchor not in audit:
                out.append(f"audit calibration: expected {why} ({anchor!r})")
    standard = ROOT / "Item-Construction Standard.md"
    if not standard.exists():
        out.append("Item-Construction Standard.md: missing from the tree")
    if "Item-Construction Standard.md" not in text:
        out.append("S1: does not name Item-Construction Standard.md")
    if "Legacy pilot sets" not in (standard.read_text(encoding="utf-8") if standard.exists() else ""):
        out.append("Item-Construction Standard.md: the legacy-pilot caveat is missing")
    print("    audit    null status flagged; Item-Construction Standard.md present")
    return out


def check_item_record(text: str) -> list[str]:
    """Section 3.1's per-arm storage for the record's share, and B1's length bound.

    Prediction 4 and 5c are conditional on what each arm's record does to its target, so
    the share gets a field of its own with one entry per arm: a single scalar per item
    would store one construction where the design has several. B1's entry carries the
    length bound because identity is a property of the item - a passage longer than the
    largest budget could only be copied in part - so the field and its bound are checked
    together.
    """
    out: list[str] = []
    flat = " ".join(text.split())

    # The bound is the largest of Section 5's budgets, so that set is checked here rather
    # than a number typed beside the sentence that uses it.
    want = ", ".join(str(budget) for budget in BUDGETS)
    if "$W \\in \\{" + want + "\\}$" not in flat:
        out.append(f"5: the budget set is not stated as {want}")

    for anchor in ("| `records` | object | keyed by arm",
                   "one entry for every arm the item is run under",
                   "`{numerator, denominator}` in lowest terms",
                   "in the item record's `records` field",
                   "a `B1` entry only if `strata.length_tokens` is at or under the largest budget",
                   "per arm, the range of that arm's `records` share",
                   "whose longest `B1` record exceeds the largest budget"):
        if anchor not in flat:
            out.append(f"3.1: expected {anchor!r}")

    print(f"    3.1      share per arm; B1 record at or under {MAX_BUDGET} tokens")
    return out


def check_binaries(released: bool = True) -> list[str]:
    """The four built files must be the deposited bytes, not a rebuild of the sources.

    README, RELEASE_NOTES and .zenodo.json call them the v1.0.0 builds, so the claim needs a
    check and not only a label. DEPOSIT.md records each file's size and SHA-256 as served in
    the deposit, and a rebuild changes both; the inventory table, also taken from the deposit,
    is cross-checked for the size so the two records cannot disagree.

    `released` is false for build.py's post-build pass. There the binaries are the ones that
    build has just written, so holding them to the deposit's digests would fail a legitimate
    rebuild rather than catch a stale one; the pre-build pass runs before anything is replaced
    and does check them.
    """
    if not released:
        print("    (artifacts rebuilt by this build - deposit digests not checked)")
        return []
    if not DEPOSIT_DOC.exists():
        print("    (no DEPOSIT.md - artifact digests not checked)")
        return []
    text = DEPOSIT_DOC.read_text(encoding="utf-8")
    rows = {m.group(1): (int(m.group(2).replace(",", "")), m.group(3))
            for m in re.finditer(r"^\| `([^`]+)` \| ([\d,]+) \| `([0-9a-f]{64})` \|$",
                                 text, re.M)}
    inventory = {m.group(1): int(m.group(2).replace(",", ""))
                 for m in re.finditer(r"^\| `([^`]+)` \| ([\d,]+) \|$", text, re.M)}
    out: list[str] = []
    for name in ARTIFACTS:
        if name not in rows:
            out.append(f"DEPOSIT.md: no digest row for {name}")
            continue
        size, digest = rows[name]
        if name in inventory and inventory[name] != size:
            out.append(f"DEPOSIT.md: {name} is {size:,} bytes in the digest table, "
                       f"{inventory[name]:,} in the inventory")
        path = ROOT / name
        if not path.exists():
            out.append(f"{name}: missing from the tree")
            continue
        actual = path.stat().st_size
        if actual != size:
            out.append(f"{name}: is {actual:,} bytes, the deposit has {size:,}")
            continue
        got = hashlib.sha256(path.read_bytes()).hexdigest()
        if got != digest:
            out.append(f"{name}: hashes to {got[:16]}..., the deposit's is {digest[:16]}...")
    if not out:
        print(f"    artifacts: {len(ARTIFACTS)} builds match the deposit's sizes and digests")
    return out


def parse_inventory(text: str) -> dict[str, tuple[int, str | None]]:
    """The inventory table in a DEPOSIT.md-shaped document, keyed by path.

    The working copy and the copy carried inside the served archive are read by this same
    function, so a difference between the two tables is a difference in the documents and not
    in two parsers.
    """
    rows: dict[str, tuple[int, str | None]] = {}
    for m in re.finditer(r"^\| `([^`]+)` \| ([\d,]+) \| (`[0-9a-f]{64}`|—|-) \|$", text, re.M):
        cell = m.group(3)
        rows[m.group(1)] = (int(m.group(2).replace(",", "")),
                            cell.strip("`") if cell.startswith("`") else None)
    return rows


ARCHIVE_RECORD = re.compile(r"^\| Zenodo record \| (https://zenodo\.org/records/(\d+)) \|$",
                             re.M)
ARCHIVE_FILE = re.compile(r"^\| File \| `([^`]+\.zip)`, ([\d,]+) bytes \|$", re.M)
ARCHIVE_MD5 = re.compile(r"^\| File MD5 \| `([0-9a-f]{32})` \|$", re.M)
ARCHIVE_TOTAL = re.compile(r"^\| \*\*Total\*\* \| \*\*([\d,]+)\*\* \|$", re.M)


def check_archive(fetch: bool = False, skip: bool = False) -> list[str]:
    """Hold this tree to its tag, and the served archive to the manifest it carries.

    Against git the reference is the tag: a tree tagged differently from the one that was
    served is exactly the drift this catches, and comparing 22 digests against `v1.0.0` needs
    no network. `--archive` adds the other end of the chain, and it reads that end from the
    archive itself: the `DEPOSIT.md` inside the zip must agree with every member beside it,
    with its own size row and with its own total, so a served file that does not match its own
    manifest fails before anything about this tree is considered.

    Only then are the two manifests compared. A member whose row differs between them has been
    declared changed by the tree's own table and is reported as newer than the deposit; a
    member whose bytes differ while its row does not is a contradiction and fails, because
    nothing declares that change. No separate list is kept, so a post-deposit edit costs its
    row and nothing else.

    A clone that cannot supply the tag fails rather than passing without a comparison: a
    shallow CI checkout is exactly the case where the check would otherwise report nothing
    and exit 0. `--no-archive` is the explicit way out for a checkout that carries no tags
    by design, and it says in the output that the comparison did not happen.
    """
    if skip:
        print("    (archive not checked: --no-archive)")
        return []
    if not DEPOSIT_DOC.exists():
        print("    (no DEPOSIT.md - archive not checked)")
        return []
    text = DEPOSIT_DOC.read_text(encoding="utf-8")
    rows = parse_inventory(text)
    if not rows:
        return ["DEPOSIT.md: the inventory table carries no digests"]
    m = re.search(r"git ls-tree -r --long (\S+)", text)
    ref = m.group(1) if m else "v1.0.0"
    out: list[str] = []
    newer: list[str] = []

    def problems_for(path: str, data: bytes, where: str,
                     table: dict[str, tuple[int, str | None]]) -> list[str]:
        """Hold one file to its row: size always, digest except for the carrying file."""
        size, digest = table[path]
        problems: list[str] = []
        if len(data) != size:
            problems.append(f"{where} is {len(data):,} bytes, the table records {size:,}")
        if path == CARRYING_FILE:
            if digest is not None:
                problems.append("records a digest for the file that carries the table; a file "
                                "cannot hold its own SHA-256, so the cell must be the placeholder")
            return problems
        if digest is None:
            problems.append("no digest recorded")
            return problems
        got = hashlib.sha256(data).hexdigest()
        if got != digest:
            problems.append(f"{where} hashes to {got[:16]}..., the table records {digest[:16]}...")
        return problems

    compared_with_tag = False

    if subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=ROOT,
                      capture_output=True).returncode != 0:
        out.append("archive: not a git checkout, so the deposit cannot be compared with the "
                   f"tag; run from a clone (`git fetch --tags`) or pass --no-archive to skip "
                   "the comparison deliberately")
    elif subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"],
                        cwd=ROOT, capture_output=True).returncode != 0:
        out.append(f"archive: tag {ref} is not in this clone, so none of the deposit has been "
                   "verified; run `git fetch --tags` (or pass --no-archive to skip the "
                   "comparison deliberately)")
    else:
        compared_with_tag = True
        listing = subprocess.run(["git", "ls-tree", "-r", "--name-only", ref], cwd=ROOT,
                                 capture_output=True, text=True)
        tracked = {ln for ln in listing.stdout.splitlines() if ln}
        for path in sorted(tracked ^ set(rows)):
            where = "the tag" if path in tracked else "the table"
            out.append(f"DEPOSIT.md: {path} is in {where} only")
        for path in sorted(tracked & set(rows)):
            blob = subprocess.run(["git", "cat-file", "blob", f"{ref}:{path}"], cwd=ROOT,
                                  capture_output=True).stdout
            out.extend(f"{path}: {p}" for p in problems_for(path, blob, f"at {ref}", rows))

    if fetch:
        record, served, md5_row = (ARCHIVE_RECORD.search(text), ARCHIVE_FILE.search(text),
                                   ARCHIVE_MD5.search(text))
        if not (record and served and md5_row):
            out.append("DEPOSIT.md: the record URL, the archive name or its MD5 was not found")
        else:
            import io
            import urllib.request
            import zipfile
            url = (f"https://zenodo.org/api/records/{record.group(2)}"
                   f"/files/{served.group(1)}/content")
            try:
                with urllib.request.urlopen(url, timeout=180) as response:
                    data = response.read()
            except Exception as exc:                      # network, DNS, 404
                return out + [f"archive: {url} could not be read ({exc})"]
            got_md5 = hashlib.md5(data).hexdigest()
            if got_md5 != md5_row.group(1):
                out.append(f"archive: the served file hashes to {got_md5}, "
                           f"the record has {md5_row.group(1)}")
            if len(data) != int(served.group(2).replace(",", "")):
                out.append(f"archive: the served file is {len(data):,} bytes, "
                           f"DEPOSIT.md says {served.group(2)}")
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                members = {}
                for info in z.infolist():
                    if info.filename.endswith("/"):
                        continue
                    head, _, tail = info.filename.partition("/")
                    if not tail:
                        out.append(f"archive: member outside the archive root: {head}")
                        continue
                    members[tail] = z.read(info.filename)
            carried = members.get(CARRYING_FILE)
            if carried is None:
                out.append("archive: the served file carries no DEPOSIT.md, so it cannot be "
                           "held to its own manifest")
            else:
                carried_text = carried.decode("utf-8", "replace")
                deposited = parse_inventory(carried_text)
                if not deposited:
                    out.append("archive: the DEPOSIT.md inside the served file carries no "
                               "inventory, so the archive cannot be held to it")
                for path in sorted(deposited):
                    if path not in members:
                        out.append(f"archive: {path} is in the manifest the archive carries but "
                                   "not in the archive")
                        continue
                    for problem in problems_for(path, members[path], "the archive holds",
                                                deposited):
                        out.append(f"the archive contradicts the manifest it carries: "
                                   f"{path}: {problem}")
                total = ARCHIVE_TOTAL.search(carried_text)
                if total is not None:
                    claimed = int(total.group(1).replace(",", ""))
                    counted = sum(size for size, _ in deposited.values())
                    if claimed != counted:
                        out.append("the archive contradicts the manifest it carries: its Total "
                                   f"row says {claimed:,}, its rows sum to {counted:,}")

                for path in sorted(set(rows) | set(deposited)):
                    if path not in deposited or path not in rows:
                        newer.append(path)          # added to, or dropped from, this tree
                        continue
                    if rows[path] != deposited[path]:
                        newer.append(path)          # this tree's own table declares the change
                        continue
                    if path == CARRYING_FILE:
                        continue
                    live = ROOT / path
                    if live.exists() and live.read_bytes() == members[path]:
                        continue
                    out.append(f"{path}: contradicts the deposit: this tree's table still records "
                               "the deposit's own row, but the file no longer holds the bytes "
                               "that row describes")

            matched = len([p for p in members if p not in set(newer)])
            if not out:
                if newer:
                    served_version = re.search(r"-v(\d+\.\d+\.\d+)\.zip$", served.group(1))
                    called = f"v{served_version.group(1)}" if served_version else "the"
                    print(f"    archive: {len(members)} members; the archive matches the manifest "
                          f"it carries; {matched} match this tree's table and {len(newer)} are "
                          f"newer than the {called} deposit, as the tables themselves say")
                else:
                    print(f"    archive: {len(members)} members of the served file match the table"
                          + (f" and {ref}" if compared_with_tag else ""))

    if not out and compared_with_tag and not fetch:
        print(f"    archive: {len(rows)} members match {ref}")
    return out


def check_reproduce_block() -> list[str]:
    """The reproduce block's comments must print the values the table above records.

    The block and the table are both in DEPOSIT.md, so they can be held to each other with no
    working file present - which is how they drifted apart once before, and why this guard
    must not live inside the draft-only check. Where the draft is on the machine its digest is
    checked against the file as well.
    """
    if not DEPOSIT_DOC.exists():
        return []
    text = DEPOSIT_DOC.read_text(encoding="utf-8")
    row = re.search(r"^\| SHA-256 \| `([0-9a-f]{64})` \|$", text, re.M)
    size = re.search(r"^\| Bytes \| ([\d,]+) \|$", text, re.M)
    out: list[str] = []
    m = re.search(r'sha256sum "Registration Fields Draft\.md"\s+# ([0-9a-f]{8})', text)
    if not m:
        out.append("DEPOSIT.md: the reproduce block no longer prints the digest")
    elif row and not row.group(1).startswith(m.group(1)):
        out.append(f"DEPOSIT.md: the reproduce block prints {m.group(1)}..., "
                   f"the table records {row.group(1)[:8]}...")
    m = re.search(r'wc -c < "Registration Fields Draft\.md"\s+# (\d+)', text)
    if not m:
        out.append("DEPOSIT.md: the reproduce block no longer prints the byte count")
    elif size and int(m.group(1)) != int(size.group(1).replace(",", "")):
        out.append(f"DEPOSIT.md: the reproduce block prints {m.group(1)} bytes, "
                   f"the table records {size.group(1)}")
    return out


# --- Proposition 4's removal cycle -------------------------------------------
# The proposition states the cycle in closed form; the rule it solves is a step, so this
# check steps the rule and compares the two. The boundaries are constructed rather than
# sampled - a candidate sitting at the floor at cycle N, and one that reaches it at an
# integer cycle - because that is where a floor and a ceiling part company. The rule is
# exact in Fractions; only the formula's own logarithms are floating point, and each
# boundary is chosen so its quotient is an exact integer (or exactly 1) there.

P4_STATED = (r"\max\left(0,\ \left\lfloor "
             r"\frac{\log\left((\log\theta - \rho(x))/(r_N(x) - \rho(x))\right)}"
             r"{\log\alpha} \right\rfloor + 1\right);")
P4_CEILING = (r"\left\lceil "
              r"\frac{\log\left((\log\theta - \rho(x))/(r_N(x) - \rho(x))\right)}"
              r"{\log\alpha} \right\rceil ;")
P4_CLAUSE = r"namely $0$ when $r_N(x) < \log\theta$ and otherwise"
P4_OLD_CLAUSE = r"namely $0$ when $r_N(x) \le \rho(x)$ and otherwise"


def removal_cycle(alpha: Fraction, rho: Fraction, log_theta: Fraction,
                  rN: Fraction, limit: int = 5000) -> int | None:
    """Step the rule: the first cycle whose relative mass falls below the floor."""
    r = rN
    for k in range(limit):
        if r < log_theta:
            return k
        r = alpha * r + (1 - alpha) * rho
    return None


def p4_cycle(alpha: Fraction, rho: Fraction, log_theta: Fraction, rN: Fraction) -> int:
    """Proposition 4's closed form, evaluated as written."""
    if rN <= rho:
        return 0
    x = math.log((log_theta - rho) / (rN - rho)) / math.log(alpha)
    return max(0, math.floor(x) + 1)


def p4_cycle_ceiling(alpha: Fraction, rho: Fraction, log_theta: Fraction,
                     rN: Fraction) -> int:
    """The form the paper used before the boundary correction, kept so the cases can bite."""
    if rN <= rho:
        return 0
    x = math.log((log_theta - rho) / (rN - rho)) / math.log(alpha)
    return math.ceil(x)


def check_prop4_cycle() -> list[str]:
    """Hold the stated formula to the rule it solves, at the boundaries as well as inside."""
    if not PAPER_MD.exists():
        return [f"missing source: {PAPER_MD.name}"]
    text = PAPER_MD.read_text(encoding="utf-8")
    out: list[str] = []
    if P4_STATED not in text:
        out.append("Proposition 4: the paper no longer states the floor-and-increment "
                   "removal cycle")
    if P4_CEILING in text:
        out.append("Proposition 4: the paper states the ceiling removal cycle, which "
                   "removes a boundary case one cycle early")
    if P4_CLAUSE not in text:
        out.append("Proposition 4: the paper no longer gives r_N < log theta as the "
                   "condition for cycle zero")
    if P4_OLD_CLAUSE in text:
        out.append("Proposition 4: the paper states the old cycle-zero clause, r_N <= rho, "
                   "which is not the condition the rule uses")

    # rho and log theta are fixed and their difference is the whole parameter the cycle
    # depends on; rN is then placed relative to them.
    rho, log_theta = Fraction(-9), Fraction(0)
    span = log_theta - rho
    cases: list[tuple[str, Fraction, Fraction, bool]] = []
    for alpha in (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2),
                  Fraction(3, 4), Fraction(9, 10)):
        for share in (Fraction(1, 2), Fraction(2), Fraction(7), Fraction(100)):
            cases.append((f"alpha={float(alpha):g}, r_N = log theta + "
                          f"{float(share):g}(log theta - rho)", alpha,
                          log_theta + share * span, False))
        cases.append((f"alpha={float(alpha):g}, r_N = log theta", alpha, log_theta, True))
    # The ties are built only for powers of two. There alpha^k (rN - rho) = log theta - rho
    # exactly and the quotient of the two logarithms is an integer in double precision too,
    # so the case tests the formula; with a non-dyadic alpha it would test log rounding.
    for alpha in (Fraction(1, 2), Fraction(1, 4)):
        for k in (1, 2, 12):
            cases.append((f"alpha={float(alpha):g}, exact tie at k={k}", alpha,
                          rho + span / alpha ** k, True))

    for label, alpha, rN, boundary in cases:
        want = removal_cycle(alpha, rho, log_theta, rN)
        got = p4_cycle(alpha, rho, log_theta, rN)
        if want is None:
            out.append(f"Proposition 4: {label}: the rule never crosses the floor")
            continue
        if got != want:
            out.append(f"Proposition 4: {label}: the rule removes at cycle {want}, "
                       f"the formula gives {got}")
        if boundary and p4_cycle_ceiling(alpha, rho, log_theta, rN) == want:
            out.append(f"Proposition 4: {label} no longer separates the floor from the "
                       f"ceiling, so the boundary case tests nothing")
    return out


P4_SUPPORT_STATED = (r"A_\infty = \left\{\, x \in A_N^+ : P(x) \ge "
                     r"\theta^{(1-\alpha)/\beta} P^* \,\right\}.")
P4_SUPPORT_WRONG = (r"A_\infty = \left\{\, x \in A_N^+ : P(x) \ge "
                    r"\theta^{\beta/(1-\alpha)} P^* \,\right\}.")
# The leader changes at cycle 1: candidate 0 leads the record, candidate 1 carries the
# largest prior and overtakes it. The cutoff's P* is candidate 1's prior, not the initial
# leader's; using the initial leader would keep all four candidates and fail the fixture.
P4_SUPPORT_FIXTURE = ([0.20, 0.40, 0.25, 0.15], [0.50, 0.20, 0.20, 0.10],
                      0.20, 0.5, 1.5)


def p4_support(prior, record, theta, alpha, beta) -> list[int]:
    """Proposition 4's terminal-support cutoff, evaluated as stated."""
    lead = max(record)
    cleared = [x for x, value in enumerate(record) if value >= theta * lead]
    pstar = max(prior[x] for x in cleared)
    cutoff = theta ** ((1 - alpha) / beta)
    return sorted(x for x in cleared if prior[x] >= cutoff * pstar)


def check_prop4_support(draws: int = 240, seed: int = 20261215,
                        cycles: int = 60) -> list[str]:
    """Hold Proposition 4's terminal-support cutoff to the stepped rule.

    The proposition predicts the terminal support from the record's candidates that clear
    the floor and the largest prior among them, without fixing which candidate leads. The
    fixture changes leader at cycle 1 and carries a prior gap that separates the stated
    cutoff from one using the initial leader; seeded draws add varying candidate counts
    and parameters, including draws in which the leader changes.
    """
    if not PAPER_MD.exists():
        return [f"missing source: {PAPER_MD.name}"]
    text = PAPER_MD.read_text(encoding="utf-8")
    out: list[str] = []
    if P4_SUPPORT_STATED not in text:
        out.append("Proposition 4: the paper no longer states the terminal-support cutoff")
    if P4_SUPPORT_WRONG in text:
        out.append("Proposition 4: the paper states the flipped-exponent terminal-support "
                   "cutoff")
    try:
        import simulation as sim
    except ImportError:
        return out + ["Proposition 4: simulation.py is missing, so the terminal-support "
                      "cutoff cannot be exercised"]

    prior, record, theta, alpha, beta = P4_SUPPORT_FIXTURE
    leaders = [leader for _, leader in sim._replay(
        prior, record, theta, alpha, beta, cycles)]
    top_prior = max(range(len(prior)), key=lambda x: prior[x])
    if len(set(leaders)) < 2 or leaders[0] == top_prior:
        out.append("Proposition 4: the leader-change fixture no longer changes from a "
                   "non-top prior leader, so the terminal-support check is unexercised")
    rule = sim.run(prior, record, alpha, beta, theta, cycles=cycles)["support"]
    cutoff = p4_support(prior, record, theta, alpha, beta)
    if rule != cutoff:
        out.append(f"Proposition 4: terminal-support cutoff disagrees on the leader-change "
                   f"fixture: the rule leaves {rule}, the cutoff gives {cutoff}")

    rng = random.Random(seed)
    checked = leader_changes = 0
    first_mismatch = None
    for _ in range(draws):
        n = rng.choice((2, 3, 4, 5))
        prior = [rng.gammavariate(1.5, 1.0) for _ in range(n)]
        total = sum(prior)
        prior = [value / total for value in prior]
        record = [rng.gammavariate(1.5, 1.0) for _ in range(n)]
        total = sum(record)
        record = [value / total for value in record]
        alpha = rng.uniform(0.1, 0.95)
        beta = rng.uniform(0.2, 3.0)
        theta = rng.uniform(0.05, 0.95)
        leaders = [leader for _, leader in sim._replay(
            prior, record, theta, alpha, beta, cycles)]
        if len(set(leaders)) > 1:
            leader_changes += 1
        rule = sim.run(prior, record, alpha, beta, theta, cycles=cycles)["support"]
        cutoff = p4_support(prior, record, theta, alpha, beta)
        checked += 1
        if rule != cutoff and first_mismatch is None:
            first_mismatch = (rule, cutoff)
    if checked == 0:
        out.append("Proposition 4: no seeded draw was checked, so the terminal-support "
                   "cutoff is unexercised")
    if leader_changes == 0:
        out.append("Proposition 4: no seeded draw changed leader, so the leader-change "
                   "case is unexercised")
    if first_mismatch is not None:
        out.append(f"Proposition 4: terminal-support cutoff disagrees on a seeded draw: "
                   f"the rule leaves {first_mismatch[0]}, the cutoff gives {first_mismatch[1]}")
    if not out:
        print(f"    terminal support: {checked} draws, {leader_changes} with a leader "
              "change, match Proposition 4's cutoff")
    return out


CLOSED_FORM_ANCHORS = ("the record leads at cycle 0", "still leads at removal",
                       "the form fails")
# The draw that exposed the missing conditions: target 0 leads at cycle 0, rival 3 takes
# the lead at cycle 1, and the form reports removal at cycle 3 while the rule removes the
# target at cycle 2. Target 0 leading at cycle 0 is required for this fixture to reach
# _leaders_hold. It is a fixture, not a random draw, so the guard is exercised on every run
# rather than whenever a sample happens to contain one.
CLOSED_FORM_LIMIT = ([0.164145, 0.377499, 0.119171, 0.339185],
                     [0.343585, 0.153069, 0.179991, 0.323355],
                     0.2814252578062312, 1.6944866907470002, 0.3055714925180454)


def check_closed_form_conditions(draws: int = 240, seed: int = 20261204) -> list[str]:
    """The Section 5.6 form is quoted only where both of its conditions hold.

    The form tracks the ratio to m while the removal rule compares every candidate with the
    leader, so it is exact only when the record leads at cycle 0 and m still leads at removal.
    A draw where the lead changes is the one the form cannot report, and the paper says so in
    those words; this holds the sentence to the code, and the code to the simulation.
    """
    if not PAPER_MD.exists():
        return [f"missing source: {PAPER_MD.name}"]
    text = PAPER_MD.read_text(encoding="utf-8")
    out: list[str] = []
    for anchor in CLOSED_FORM_ANCHORS:
        if anchor not in text:
            out.append(f"5.6: the closed form no longer states its conditions ({anchor!r})")
    try:
        import simulation as sim
    except ImportError:
        return out + ["5.6: simulation.py is missing, so the conditions cannot be exercised"]

    prior, state, alpha, beta, theta = CLOSED_FORM_LIMIT
    if sim.closed_form_applies(prior, state, theta, alpha, beta):
        out.append("5.6: a draw where the lead changes is reported as satisfying the form")
    if sim.closed_form_T_A(prior, state, theta, alpha, beta) == \
            sim.run(prior, state, alpha, beta, theta)["T_A"]:
        out.append("5.6: the lead-change draw now agrees with the form, so the guard proves "
                   "nothing and this fixture needs replacing")

    # The globally highest-prior rival (index 2) is below the initial floor and leaves at
    # cycle 0; index 3, the strongest rival above the floor, leads and removes the target.
    # Selecting m across the whole universe would return None here and miss the valid case.
    floor_prior = [0.10, 0.15, 0.40, 0.30]
    floor_record = [0.34, 0.16, 0.05, 0.30]
    if not sim.closed_form_applies(floor_prior, floor_record, 0.5, 0.5, 1.0):
        out.append("5.6: the closed form rejects a draw whose strongest rival above the "
                   "floor leads and removes the target")
    else:
        floor_form = sim.closed_form_T_A(floor_prior, floor_record, 0.5, 0.5, 1.0)
        floor_rule = sim.run(floor_prior, floor_record, 0.5, 1.0, 0.5, cycles=60)["T_A"]
        if floor_form != floor_rule:
            out.append(f"5.6: a draw whose top-prior rival is below the floor has T_A "
                       f"{floor_rule}, the form says {floor_form}")

    rng = random.Random(seed)
    inside = rejected = 0
    for _ in range(draws):
        n = 4
        p = [rng.gammavariate(2.0, 1.0) for _ in range(n)]
        p = [x / sum(p) for x in p]
        if rng.random() < 0.7:
            # the domain the form is written for: the record leads at cycle 0 on state, the
            # rival with the largest prior is above the floor and takes the lead at cycle 1
            m = max(range(1, n), key=lambda i: (p[i], -i))
            q = [(1.0 - 0.45 - 0.35) / max(1, n - 2)] * n
            q[0], q[m] = 0.45, 0.35
            q = [x / sum(q) for x in q]
            a = rng.uniform(0.1, 0.4)
            b = rng.uniform(1.0, 2.5)
            th = 0.5
        else:
            q = [rng.gammavariate(1.5, 1.0) for _ in range(n)]
            q = [x / sum(q) for x in q]
            a = rng.uniform(0.15, 0.85)
            b = rng.uniform(0.2, 2.0)
            th = rng.choice([0.5, 1.0 / 3.0, 0.75, 0.9])
        if not sim.closed_form_applies(p, q, th, a, b):
            rejected += 1
            continue
        inside += 1
        form = sim.closed_form_T_A(p, q, th, a, b)
        rule = sim.run(p, q, a, b, th, cycles=60)["T_A"]
        if form != rule:
            out.append(f"5.6: a draw inside both conditions has T_A {rule}, the form says {form}")
    if inside == 0:
        out.append("5.6: no draw in the sample satisfied both conditions, so the form was "
                   "not exercised")
    if not out:
        print(f"    closed form: {inside} draws inside its conditions match the rule; "
              f"{rejected} reported inapplicable")
    return out


# --- 1.2.0's sweep table ----------------------------------------------------------
# The table is emitted from the recursion Figure 2's regression pins, so its numbers are
# re-derived rather than transcribed from a run. The abridged rows are the twelve the
# document prints out of the thirty-six the sweep computes.

SWEEP_CYCLES = 40
SWEEP_HEADER = ("| $\\theta$ | $\\alpha$ | $\\beta$ | $T_A$ | $T_d$ | $T_o$ "
                "| $T_o - T_d$ | support at $T_d$ |")

# The two §5.6 claims the sweep's checks rest on: the two-candidate equality that makes
# the zero interval definitional, and the cutoff Proposition 4 gives for the target once
# the lead changes. Whole clauses, because the bare symbols recur elsewhere in the section.
LANDMARK_LEMMA = ("If exactly two candidates survive at $T_d$, the other holds "
                  "$1 - S_{T_d}(x^{*}) > \\tfrac{1}{2}")
LANDMARK_CUTOFF = "$P(x^{*}) < \\theta^{(1-\\alpha)/\\beta}P(m')$"


def sweep_block() -> list[str]:
    rows = simulation.abridged(simulation.sweep(
        simulation.PRIOR, simulation.RECORD, simulation.THETAS, simulation.ALPHAS,
        simulation.BETAS, SWEEP_CYCLES))
    return simulation.table(rows).splitlines()


def sweep_cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def sweep_table_in(text: str) -> list[str] | None:
    """The table's data rows if this document carries one, else None."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.strip() == SWEEP_HEADER:
            rows = []
            for row in lines[i + 2:]:
                if not row.strip().startswith("|"):
                    break
                rows.append(row)
            return rows
    return None


def check_sweep_table(documents: dict[str, str]) -> list[str]:
    """Hold every pasted copy of the 1.2.0 table to the recursion that produces it."""
    if simulation is None:
        print("    (sweep table skipped: simulation.py is not in this tree)")
        return []
    expected = sweep_block()[2:]
    seen = 0
    out: list[str] = []
    for label, text in documents.items():
        got = sweep_table_in(text)
        if got is None:
            continue
        seen += 1
        if len(got) != len(expected):
            out.append(f"{label}: the sweep table has {len(got)} rows, the sweep "
                       f"generates {len(expected)}")
            continue
        for n, (g, w) in enumerate(zip(got, expected), start=1):
            if sweep_cells(g) != sweep_cells(w):
                out.append(f"{label}: sweep table row {n} reads {g.strip()!r}, "
                           f"computes {w.strip()!r}")
    if not seen:
        print("    (sweep table not placed: --table prints it; nothing to compare yet)")
    return out


def check_landmark_claims() -> list[str]:
    """The two §5.6 claims the sweep's checks rest on must stay in the paper."""
    if not PAPER_MD.exists():
        return [f"missing source: {PAPER_MD.name}"]
    text = PAPER_MD.read_text(encoding="utf-8")
    out: list[str] = []
    for phrase, label in ((LANDMARK_LEMMA, "the two-candidate lemma"),
                          (LANDMARK_CUTOFF, "the closed-form $T_A$ cutoff")):
        if phrase not in text:
            out.append(f"§5.6: {label} is missing")
    return out


def print_sweep_table() -> int:
    if simulation is None:
        print("sweep table: simulation.py is not in this tree")
        return 2
    block = sweep_block()
    print("\n".join(block))
    print(f"\n# {len(block) - 2} rows, {len(' '.join(block).split())} words, "
          f"re-derived from simulation.py")
    return 0


def check_analysis_specs(text: str) -> list[str]:
    """The analysis statements that tie a count line to the design must still be there.

    Three of them were added because a reader could not tell how a chain-level measurement
    became an item-level count, and one because the pilot had no boundary. Each is anchored
    to the constant it names where a constant exists.
    """
    out: list[str] = []
    m = re.search(r"mean of its (\w+) chains' terminal distributions", text)
    if not m:
        out.append("Section 8: the item-level rule for the modal answer is missing")
    elif NUMBER_WORDS.get(m.group(1)) != REPLICATES:
        out.append(f"Section 8: says {m.group(1)} chains, the design runs "
                   f"{REPLICATES} replicates per item")
    for anchor, where in (("tie for the largest share", "the tie rule"),
                          ("20-draw subset", "the probe-error sensitivity analysis"),
                          ("confirmatory sample begins with the first chain run after",
                           "the pilot-to-confirmatory boundary")):
        if anchor not in text:
            out.append(f"Section 8: {where} is missing")
    return out


# The sentence, its blank line and the table are one paste: the sentence states the same total
# the table does, and the checker holds both, so printing the table alone left a second edit -
# one the rehearsal found by pasting the table and getting a single complaint about the sentence.
INVENTORY_BLOCK = re.compile(
    r"(?:This release's tree|The audit-branch candidate tree at `HEAD`) is "
    r"\*\*\d+ files,\n[\d,]+ bytes\*\*:\n\n"
    r"\| File \| Bytes \| SHA-256 \|\n\| :---- \| ----: \| :---- \|\n(?:\|.*\n)+")


def print_inventory(ref: str, verify: bool = False) -> int:
    """Print the inventory block for a tag, ready to paste into DEPOSIT.md.

    The block is the sentence that states the count and the total, then the table. Generating
    it by hand meant `git ls-tree`, a `cat-file` per file, a sum, and then iterating
    `DEPOSIT.md`'s own row because the table states the size of the file that carries it. The
    rows come from the tag; the carrying row is solved against this file, so the whole block is
    pasted once rather than written, measured and written again.
    """
    import contextlib
    import io
    is_tag = subprocess.run(["git", "rev-parse", "--verify", "-q", f"refs/tags/{ref}^{{commit}}"],
                            cwd=ROOT, capture_output=True).returncode == 0
    if not is_tag and ref != "HEAD":
        print(f"inventory: {ref} is not a tag in this clone, so a table generated from it "
              "would not describe a deposit")
        return 1
    listing = subprocess.run(["git", "ls-tree", "-r", "--long", ref], cwd=ROOT,
                             capture_output=True, text=True)
    if listing.returncode != 0:
        print(f"inventory: {ref} could not be read")
        return 1
    files: list[tuple[str, int]] = []
    for line in listing.stdout.splitlines():
        meta, path = line.split("\t", 1)
        files.append((path, int(meta.split()[3])))
    text = DEPOSIT_DOC.read_text(encoding="utf-8")
    # Two tables in this file use the same header - the inventory and the four built files - so
    # the inventory is the one whose body names the carrying file.
    blocks = [m for m in INVENTORY_BLOCK.finditer(text) if f"`{CARRYING_FILE}`" in m.group(0)]
    if len(blocks) != 1:
        print("inventory: DEPOSIT.md's inventory block could not be located unambiguously, so "
              "the carrying row cannot be set at its fixed point")
        return 1
    found = blocks[0]
    tag_sizes = dict(files)
    if CARRYING_FILE not in tag_sizes:
        print(f"inventory: {ref} does not contain {CARRYING_FILE}")
        return 1
    base = sum(size for path, size in files if path != CARRYING_FILE)
    digests = {path: hashlib.sha256(
                   subprocess.run(["git", "cat-file", "blob", f"{ref}:{path}"], cwd=ROOT,
                                  capture_output=True).stdout).hexdigest()
               for path, _ in files if path != CARRYING_FILE}

    def block(size: int) -> str:
        rows = [f"| `{path}` | {(size if path == CARRYING_FILE else held):,} | "
                f"{'—' if path == CARRYING_FILE else chr(96) + digests[path] + chr(96)} |"
                for path, held in files]
        lead = ("The audit-branch candidate tree at `HEAD` is" if ref == "HEAD"
                else "This release's tree is")
        return (f"{lead} **{len(files)} files,\n{base + size:,} bytes**:\n\n"
                "| File | Bytes | SHA-256 |\n| :---- | ----: | :---- |\n"
                + "\n".join(rows) + "\n" + f"| **Total** | **{base + size:,}** | |\n")

    size = tag_sizes[CARRYING_FILE]
    for _ in range(12):
        grown = len((text[:found.start()] + block(size) + text[found.end():]).encode())
        if grown == size:
            break
        size = grown
    else:
        print(f"inventory: the carrying row did not settle (last tried {size:,} bytes)")
        return 1
    # The block written out must be the block that was measured. print() adds a newline the
    # measurement never saw, and that one byte leaves the pasted file off by one - a drift that
    # a hand rehearsal caught and no test did, so the emission is captured and compared rather
    # than trusted.
    measured = block(size)
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        sys.stdout.write(measured)
    emitted = buffer.getvalue()
    if emitted != measured:
        print(f"inventory: the block written out is {len(emitted.encode()):,} bytes, the block "
              f"measured is {len(measured.encode()):,}; pasting it would be "
              f"{len(emitted.encode()) - len(measured.encode()):+d} bytes off")
        return 1
    pasted_text = text[:found.start()] + emitted + text[found.end():]
    pasted = len(pasted_text.encode())
    if pasted != size:
        print(f"inventory: the block written out would make the file {pasted:,} bytes, but its "
              f"own row states {size:,}")
        return 1
    sys.stdout.write(emitted)
    if size == tag_sizes[CARRYING_FILE]:
        print(f"# DEPOSIT.md's row already agrees with {ref} at {size:,} bytes")
    else:
        print(f"# DEPOSIT.md's row is {size:,} bytes at its fixed point; {ref} holds "
              f"{tag_sizes[CARRYING_FILE]:,}, so paste, amend, and move the tag")
    if verify:
        # The rehearsal asked this with a branch, two commits and a moved tag. The question is
        # only whether the pasted file satisfies the inventory check, and a string can answer it.
        problems = check_deposit_inventory(pasted_text)
        if problems:
            print(f"inventory --verify: pasting the block into this tree would not describe {ref}:")
            for problem in problems:
                print(f"  - {problem}")
            return 1
        print(f"# --verify: rows, total row and sentence of the pasted copy agree with "
              f"git ls-tree -r --long {ref}")
    return 0


def main() -> int:
    argv = sys.argv[1:]
    flags = {a for a in argv if a.startswith("--")}
    if "--inventory" in flags:
        i = argv.index("--inventory")
        if i + 1 == len(argv) or argv[i + 1].startswith("--"):
            print("inventory: --inventory needs a tag, e.g. --inventory v1.1.0")
            return 2
        return print_inventory(argv[i + 1], "--verify" in flags)
    if "--verify" in flags:
        print("inventory: --verify is only meaningful with --inventory REF")
        return 2
    if "--counts" in flags:
        for label, src, pdf in (("paper", PAPER_MD, PAPER_PDF), ("S1", PROTOCOL, S1_PDF)):
            pages = page_count(pdf)
            print(f"{label:6s} {word_count(src):,} words, "
                  f"{pages if pages is not None else '?'} pp")
        return 0
    if "--table" in flags:
        return print_sweep_table()
    if not PROTOCOL.exists():
        print(f"missing source: {PROTOCOL.name}")
        return 2
    text = PROTOCOL.read_text(encoding="utf-8")
    problems: list[str] = []

    try:
        table = table_rows(text)
        segments = note_segments(text)
    except (ValueError, StopIteration) as exc:
        print(f"cannot read Section 7.1: {exc}")
        return 1

    print(f"    {'row':4s} {'n':>4s} {'alpha':>10s} {'beta':>9s} {'power':>6s}")
    for row in ROWS:
        d = derived(row)
        print(f"    {row['key']:4s} {row['n']:4d} {d['alpha']:10.2e} "
              f"{d['beta']:9.2e} {d['power']:6.3f}")

        # 1. the table row
        cells = table.get(row["label"])
        if cells is None:
            problems.append(f"table: no row labelled {row['label']!r}")
        else:
            want = [str(row["n"]), f"{row['p0']:.2f}", f"{row['p1']:.2f}",
                    str(row["support"]), str(row["failure"]), f"{d['power']:.2f}"]
            got = cells[1:]
            for name, g, w in zip(("n", "p0", "p1", "support", "failure", "power"), got, want):
                same = (abs(float(g) - float(w)) <= 0.01 if name in ("p0", "p1")
                        else (abs(float(g) - float(w)) <= 0.005 if name == "power"
                              else g == w))
                if not same:
                    problems.append(f"table {row['key']}: {name} reads {g}, computes {w}")

        # 2. the note beneath it
        seg = segments.get(row["key"])
        if seg is None:
            problems.append(f"note: no entry for {row['key']!r}")
        else:
            toks = numbers(seg)
            if len(toks) < 2:
                problems.append(f"note {row['key']}: expected alpha and beta, found {len(toks)}")
            else:
                for label, (kind, value), want in (
                        ("alpha", toks[0], d["alpha"]), ("beta", toks[-1], d["beta"])):
                    if not matches(kind, want, value):
                        problems.append(
                            f"note {row['key']}: {label} reads {value:.3g}, computes {want:.3g}")

        # 3. the prediction text
        for pattern in row["text"]:
            if pattern not in text:
                problems.append(f"prediction text: expected {pattern!r}")

        # 4. the promises the section makes about itself
        if d["alpha"] > ALPHA_CEILING:
            problems.append(f"{row['key']}: alpha {d['alpha']:.3g} exceeds {ALPHA_CEILING}")
        if d["beta"] > BETA_CEILING:
            problems.append(f"{row['key']}: beta {d['beta']:.3g} exceeds {BETA_CEILING}")
        if d["band"] < MIN_BAND:
            problems.append(f"{row['key']}: band {d['band']:.3f} is under {MIN_BAND}")

    # 5. the summary sentence's two maxima
    max_alpha = max(derived(r)["alpha"] for r in ROWS)
    max_beta = max(derived(r)["beta"] for r in ROWS)
    m = re.search(r"largest\s+\$\\alpha\$\s+is\s+therefore\s+\.(\d+)", text)
    if not m or not matches("point", max_alpha, float("0." + m.group(1))):
        problems.append(f"note: largest alpha is {max_alpha:.3g}, "
                        f"the note says {m.group(0) if m else 'nothing'}")
    m = re.search(r"largest\s+\$\\beta\$\s+\.(\d+)", text)
    if not m or not matches("point", max_beta, float("0." + m.group(1))):
        problems.append(f"note: largest beta is {max_beta:.3g}, "
                        f"the note says {m.group(0) if m else 'nothing'}")

    # 6. Prediction 1's no-effect rate and the alpha it states against it. The four-way floor is
    #    not restated in P1: it is 5a's null, and a second inline value is a second thing to keep
    #    in step for no decision it changes.
    p1_line = next((ln for ln in text.splitlines()
                    if ln.startswith("1. **Directionality (provisional null).**")), "")
    for anchor, why in (
            ("planning values only", "the one-half rate is labelled provisional"),
            ("not valid", "the v1.4.0 exchangeability argument is rejected"),
            ("two named answers", "the contrast names the two answers"),
            ("one-step response from prior knowledge", "the failure direction is stated"),
            ("Arm C", "the no-re-storage control is named"),
            ("Prediction 5b", "one quarter is assigned to the four-candidate mode contest")):
        if anchor not in p1_line:
            problems.append(f"prediction 1: {why} ({anchor!r} missing)")
    inline = re.findall(r"\\alpha = ([0-9.]+) \\times 10\^\{(-?\d+)\}", p1_line)
    if len(inline) != 1:
        problems.append(f"prediction 1: expected one inline alpha, found {len(inline)}")
    elif not matches("point", derived(ROWS[0])["alpha"],
                     float(inline[0][0]) * 10 ** int(inline[0][1])):
        problems.append(f"prediction 1: inline alpha reads {inline[0][0]}e{inline[0][1]}, "
                        f"computes {derived(ROWS[0])['alpha']:.3g}")

    # 6b. the paragraph in 7.1 that explains the correction. It went unchecked until two
    #     stray control bytes passed every test, and it quotes two alphas at the same null:
    #     the old 26-of-40 line, which did not hold, and the 28-of-40 line that replaced it.
    para = next((ln for ln in text.splitlines()
                 if ln.startswith("**Prediction 1's one-half rate is not established.**")), "")
    if not para:
        problems.append("7.1: the Prediction 1 null-status paragraph is missing")
    else:
        if "one half" not in para:
            problems.append("7.1: the null-status paragraph no longer names the one-half rate")
        for claim in ("26 of 40", "28 of 40"):
            if claim not in para:
                problems.append(f"7.1: the null-status paragraph no longer quotes {claim}")
        quoted = []
        for m in re.finditer(r"\\alpha = ", para):
            token = TOKEN.match(para, m.end())
            if token:
                quoted.append(numbers(token.group(0))[0][1])
        if len(quoted) != 2:
            problems.append(f"7.1: expected two inline alphas in the null-status paragraph, "
                            f"found {len(quoted)}")
        else:
            for got, k in zip(quoted, (26, 28)):
                want = ge(ITEMS, 0.5, k)
                if got <= 0 or abs(math.log10(want / got)) > ALPHA_QUOTE_TOLERANCE:
                    problems.append(f"7.1: the alpha for {k} of 40 reads {got:.3g}, "
                                    f"computes {want:.3g}")
        for anchor in ("argument fails", "Arm C", "Prediction 5b"):
            if anchor not in para:
                problems.append(f"7.1: the null-status paragraph no longer gives {anchor!r}")

    # 6c. the paragraph that explains why a planning half is kept but not treated as a bound.
    strict = next((ln for ln in text.splitlines()
                   if ln.startswith("**Why one half is a planning reference, not an established null.**")), "")
    if not strict:
        problems.append("7.1: the Planning-reference paragraph is missing")
    else:
        for anchor in ("proxy", "Arm C", "Arm B1"):
            if anchor not in strict:
                problems.append(f"7.1: the planning-reference paragraph no longer gives {anchor!r}")

    # 7. the design facts the unit counts rest on
    for anchor in ("three replicates per item and arm-cell",
                   "120 coded chains per arm-cell and 720 in total"):
        if anchor not in text:
            problems.append(f"Section 8: expected {anchor!r}")

    problems.extend(check_multiplicity(text))
    problems.extend(check_screen(text))
    problems.extend(check_costs(text))
    problems.extend(check_prediction_5c(text))
    documents = {"S1": text}
    if PAPER_MD.exists():
        documents["paper"] = PAPER_MD.read_text(encoding="utf-8")
    problems.extend(check_sweep_table(documents))
    problems.extend(check_landmark_claims())
    problems.extend(check_no_control_characters())
    problems.extend(check_registration_draft())
    problems.extend(check_item_set_names())
    problems.extend(check_item_record(text))
    problems.extend(check_null_calibration(text))
    # A build runs while the tree is being prepared for a release: the binaries are about to be
    # replaced, and the tag DEPOSIT.md names may not exist yet. --build therefore checks what a
    # build can check - the documents against their arithmetic and quoted counts - and leaves the
    # deposit to the plain run at the tag.
    building = "--build" in flags
    if building:
        print("    (build: deposit inventory, tag and artifact digests not checked; "
              "run without --build at the tag)")
    else:
        problems.extend(check_deposit_inventory())
        problems.extend(check_archive("--archive" in flags, "--no-archive" in flags))
    problems.extend(check_binaries("--rebuilt" not in flags and not building))
    problems.extend(check_reproduce_block())
    problems.extend(check_prop4_cycle())
    problems.extend(check_prop4_support())
    problems.extend(check_closed_form_conditions())
    problems.extend(check_analysis_specs(text))
    problems.extend(check_quotes("--skip-pages" not in flags))

    if problems:
        print(f"\n{len(problems)} disagreement(s) between the documents and their numbers:")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("\nconsistent: 7.1 thresholds, 9 cost table and every quoted count")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
