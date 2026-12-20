#!/usr/bin/env python3
"""Break each guard in turn and confirm the checker catches it.

    python tests/mutation_check.py            # every mutation, restore after each
    python tests/mutation_check.py -k alpha   # only the ones whose name contains "alpha"

A guard that passes its own test is still unguarded: an edit can silence one by rewording an
anchor, and the release then ships with a claim nothing verifies. This script is the other
half of `check_thresholds.py` - every check it names is broken here on purpose, and a
mutation that the checker fails to notice is reported as a miss.

Each mutation edits one tracked file, runs the checker, and restores the file from the bytes
it read, so a run leaves the tree exactly as it found it; the script verifies that at the end
and exits non-zero if anything was left changed. Guards that depend on working material held
outside the archive - the registration draft and the item-set pack - are skipped, with a note,
on a machine that does not have them, exactly as the checker itself skips those checks.
"""
from __future__ import annotations

import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
S1 = ROOT / "Iterative-Summarization Protocol.md"
DEPOSIT = ROOT / "DEPOSIT.md"
DRAFT = ROOT / "Registration Fields Draft.md"
MANIFEST = ROOT / "registration-pack" / "pilot" / "items.real.manifest.json"
CHECKER = ROOT / "check_thresholds.py"
PAPER = ROOT / "Restorage Drift.md"
SIM = ROOT / "simulation.py"
# The Proposition 4 fixtures are the checker's own constants: a copy of a formula here could
# drift from the string the check reads and the fault would stop testing anything.
sys.path.insert(0, str(ROOT))
from check_thresholds import (LANDMARK_CUTOFF, LANDMARK_LEMMA, P4_CEILING, P4_CLAUSE,
                              P4_OLD_CLAUSE, P4_STATED, P4_SUPPORT_STATED, SWEEP_HEADER)
try:
    import simulation
except ImportError:  # the pre-1.2.0 tree has no sweep to seed
    simulation = None


def run_checker(*flags: str) -> tuple[int, str]:
    proc = subprocess.run([sys.executable, str(CHECKER), "--skip-pages", *flags], cwd=ROOT,
                          capture_output=True, text=True, encoding="utf-8",
                          env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    return proc.returncode, proc.stdout + proc.stderr


def tracked_files() -> list[Path]:
    listing = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True)
    if listing.returncode != 0:
        return []
    return [ROOT / name for name in listing.stdout.splitlines() if name.strip()]


def digest_tree() -> dict[str, str]:
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in tracked_files() if p.exists()}


def apply(path: Path, old: str, new: str) -> bool:
    text = path.read_bytes().decode("utf-8")
    if old not in text:
        return False
    path.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")
    return True


def digest_mutation() -> tuple[str, str] | None:
    """The digest prefix the reproduce block prints, and a same-length wrong one.

    Read from DEPOSIT.md rather than written here: the draft is re-hashed whenever it is
    edited, and a hard-coded prefix turns this mutation into a silent skip exactly when the
    guard it tests is most likely to be needed.
    """
    m = re.search(r"# ([0-9a-f]{8})\.\.\.", DEPOSIT.read_text(encoding="utf-8"))
    if not m:
        return None
    prefix = m.group(1)
    flipped = ("0" if prefix[0] != "0" else "1") + prefix[1:]
    return f"# {prefix}...", f"# {flipped}..."


def inventory_row() -> tuple[str, str] | None:
    """A DEPOSIT inventory row whose size can be nudged without changing the file's length."""
    text = DEPOSIT.read_text(encoding="utf-8")
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("| `") or stripped.count("|") < 3:
            continue
        name = stripped.split("`")[1]
        size = stripped.split("|")[2].strip()
        if name in ("DEPOSIT.md",) or not size.replace(",", "").isdigit():
            continue
        bumped = f"{int(size.replace(',', '')) + 1:,}"
        if len(bumped) == len(size):
            return size, bumped
    return None


def deposit_digest_row() -> tuple[str, str] | None:
    """A text file's recorded SHA-256, and the same digest with one hex digit flipped.

    Read from DEPOSIT.md rather than written here: a hard-coded digest stops matching the
    moment the table is regenerated, and this mutation would then skip exactly when the
    digest guard is the thing that needs testing.
    """
    m = re.search(r"^\| `\.gitignore` \| [\d,]+ \| `([0-9a-f]{64})` \|$",
                  DEPOSIT.read_text(encoding="utf-8"), re.M)
    if not m:
        return None
    digest = m.group(1)
    flipped = ("0" if digest[0] != "0" else "1") + digest[1:]
    return f"`{digest}`", f"`{flipped}`"


def deposit_self_digest() -> tuple[str, str] | None:
    """The carrying file's row with a digest put back where the placeholder belongs.

    The row keeps its byte count, so the size comparison still holds and only the rule can
    catch it; a fault that broke the size too would prove nothing about the placeholder.
    """
    m = re.search(r"^\| `DEPOSIT\.md` \| ([\d,]+) \| (—|-) \|$",
                  DEPOSIT.read_text(encoding="utf-8"), re.M)
    if not m:
        return None
    return (f"| `DEPOSIT.md` | {m.group(1)} | {m.group(2)} |",
            f"| `DEPOSIT.md` | {m.group(1)} | `{'0' * 64}` |")


def deposit_artifact_row() -> tuple[str, str, str] | None:
    """A built file's row in the artifact table, which the inventory block does not replace.

    Nudging it proves `--inventory --verify` reads the whole pasted document and not only the
    block it just wrote: the paste cannot overwrite this row, so only a check of the pasted
    copy against the tag can see it.
    """
    text = DEPOSIT.read_text(encoding="utf-8")
    m = re.search(r"\| File \| Bytes \| SHA-256 \|\n\| :---- \| ----: \| :---- \|\n"
                  r"\| `Restorage Drift\.pdf` \| ([\d,]+) \|", text)
    if not m:
        return None
    size = m.group(1)
    bumped = f"{int(size.replace(',', '')) + 1:,}"
    if len(bumped) != len(size):
        return None
    return (m.group(0), m.group(0).replace(f"| {size} |", f"| {bumped} |"),
            f"Restorage Drift.pdf reads {bumped} bytes")


def archive_contradiction() -> tuple[Path, str, str] | None:
    """A file the deposit holds unchanged, edited without touching its inventory row.

    The row still records the served archive's bytes, so neither the tag comparison nor the
    plain run can see this: they hold the tag's bytes to that row. Only `--archive` can name it,
    because only there do the tree's bytes and the archive's bytes sit beside the same row.
    """
    target = ROOT / ".gitattributes"
    if not target.exists():
        return None
    text = target.read_text(encoding="utf-8")
    if "* text=auto eol=lf" not in text:
        return None
    return target, "* text=auto eol=lf", "* text=auto eol=cr"


def closed_form_guard() -> tuple[Path, str, str] | None:
    """The second condition of Section 5.6's closed form, disabled.

    The form tracks the ratio to m while the removal rule compares with the leader, so it is
    exact only while m leads. Claiming it applies after the lead moves is the defect the paper
    carried through three releases; here the checker must name a draw where the lead changes.
    """
    old = "    return _leaders_hold(trace, m, target)"
    if SIM.exists() and SIM.read_text(encoding="utf-8").count(old) == 1:
        return SIM, old, "    return True"
    return None


def inventory_emission() -> tuple[str, str] | None:
    """The line that writes the block, and the print() that adds a byte the block lacks.

    This is the one fault that edits the checker rather than a document: the drift it guards
    against was in the tool - print() appended a newline the measurement never saw - so breaking
    a document could not reach it.
    """
    line = "        sys.stdout.write(measured)"
    if CHECKER.read_text(encoding="utf-8").count(line) != 1:
        return None
    return line, "        print(measured)"


def inventory_header() -> tuple[str, str] | None:
    """The inventory table's header row, which the generator needs to recognise the table."""
    header = "| File | Bytes | SHA-256 |"
    if header not in DEPOSIT.read_text(encoding="utf-8"):
        return None
    # The artifact table repeats this header further down; `apply` replaces the first
    # occurrence, and the inventory table is the one above it.
    return header, "| File | Size | SHA-256 |"


def deposit_ref() -> str:
    """The tag DEPOSIT.md's inventory describes, read from its own reproduce line.

    Hard-coding it here would make the missing-tag fault disappear on the release that moves
    the tag - silently, and at the moment the guard is the thing being changed.
    """
    m = re.search(r"git ls-tree -r --long (\S+)", DEPOSIT.read_text(encoding="utf-8"))
    return m.group(1) if m else "v1.0.0"


def deposit_archive_md5() -> tuple[str, str] | None:
    """The archive's recorded MD5, and the same value with one hex digit flipped."""
    m = re.search(r"^\| File MD5 \| `([0-9a-f]{32})` \|$",
                  DEPOSIT.read_text(encoding="utf-8"), re.M)
    if not m:
        return None
    md5 = m.group(1)
    flipped = ("0" if md5[0] != "0" else "1") + md5[1:]
    return f"`{md5}`", f"`{flipped}`"


def manifest_digest_mutation() -> tuple[Path, str, str] | None:
    """The first manifest's digest, one hex digit flipped.

    The construction sets are regenerated when their items change, so the seed reads the
    digest that is actually there rather than a letter that was true once; a hard-coded
    prefix would turn this fault into a silent skip exactly when the sets had been rebuilt.
    """
    for path in sorted(MANIFEST.parent.glob("*.manifest.json")):
        m = re.search(r'"sha256": "([0-9a-f]{64})"', path.read_text(encoding="utf-8"))
        if not m:
            continue
        digest = m.group(1)
        flipped = ("0" if digest[0] != "0" else "1") + digest[1:]
        return (path, f'"sha256": "{digest}', f'"sha256": "{flipped}')
    return None


def sweep_table_seed() -> tuple[str, str, str] | None:
    """One cell of the table as placed in S1, with its T_d moved a cycle later.

    The table lives in the document now, so the fault is one of its rows edited in place:
    a second copy appended below would sit behind the real table, and a checker that reads
    the first one would never look at it. The row is chosen for a finite T_d, because an
    infinity cannot be nudged by one, and the expected text names the row that was moved
    rather than the shared prefix, so neither the skip note nor a word-count error can
    count as a catch.
    """
    text = S1.read_text(encoding="utf-8")
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.strip() == SWEEP_HEADER), None)
    if start is None:
        return None
    for n, line in enumerate(lines[start + 2:], start=1):
        if not line.strip().startswith("|"):
            break
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 8 or cells[4] == "$\\infty$":
            continue
        moved = list(cells)
        moved[4] = str(int(cells[4]) + 1)
        if text.count(line) != 1:
            return None
        return (line, "| " + " | ".join(moved) + " |", f"S1: sweep table row {n} reads")
    return None


def mutations() -> list[tuple[str, Path, str, str, str, tuple[str, ...]]]:
    """(title, file, old, new, the text the checker must print, extra checker flags)."""
    out = [
        ("S1 control byte", S1, "\\alpha", "\x07alpha", "control byte", ()),
        ("7.1 alpha quote", S1, r"at $\alpha = .040$", r"at $\alpha = .052$",
         "alpha for 26 of 40", ()),
        ("P1 loses its contrast", S1, "two named answers", "two answers",
         "names the two answers", ()),
        ("7.1 loses the argument", S1, "That argument fails.", "That argument holds.",
         "the null-status paragraph no longer gives 'argument fails'", ()),
        ("7.1 zero-rate paragraph", S1,
         "**Why one half is a planning reference, not an established null.**",
         "**Why one half.**", "the Planning-reference paragraph is missing", ()),
        ("item-level rule loses its replicate count", S1,
         "mean of its ten chains' terminal distributions",
         "mean of its chains' terminal distributions",
         "item-level rule for the modal answer", ()),
        ("tie rule removed", S1, "tie for the largest share", "tie for the largest count",
         "tie rule", ()),
        # Prediction 5c's single prediction rests on a floor, a construction window and a
        # coding cost that is a product. Each is a figure the clause cannot be scored
        # without, so each is broken here: a stale 160 is what the cost was before cycle 0
        # was coded as well, and either end of the window moves a rival across the floor.
        ("5c coding decisions", S1, "320 further coding decisions",
         "160 further coding decisions", "5c: the coding decisions read 160", ()),
        ("5c fixed floor", S1, "sets the floor at $\\theta = 1/5$",
         "sets the floor at $\\theta = 1/4$",
         "5c: the floor reads 1/4", ()),
        # Section 3 and Section 4 now quote the same window, so the fault has to move the
        # sentence the checker reads rather than the first copy of the value: a bare "$3/5$"
        # edit lands in the new construction paragraph and leaves Section 7 intact.
        ("5c construction window", S1, "and at most $3/5$ of its candidate mass",
         "and at most $4/7$ of its candidate mass",
         "5c: the window closes at 4/7", ()),
        ("5c rival share", S1, "$2/15$", "$1/7$", "5c: the narrowest rival", ()),
        ("5c survivable limit", S1, "survivable limit of $5/8$",
         "survivable limit of $4/7$", "5c: the survivable limit", ()),
        # The control is built outside the window, so its no-crossing claim follows from the
        # rule. Move the record back inside the window and the clause loses its control.
        ("5c control outside the window", S1,
         "B1 is built outside the window, at three quarters or more",
         "B1 is built outside the window, at two thirds or more",
         "at three quarters or more", ()),
        ("5c control constant", CHECKER, "B1_TARGET = Fraction(3, 4)",
         "B1_TARGET = Fraction(1, 2)", "5c: B1's record at 1/2", ()),
        # Sections 3 and 4 state the per-arm record where the arms and items are built.
        # Now that the 5c faults point at Section 7's own sentence, those copies are what
        # nothing else protects, so each is moved here: the arm that fixes the share, the
        # share itself, and the same statement in the table and in both arm paragraphs.
        ("5c Section 3 per-arm rule", S1, "fixed per arm, not held equal",
         "fixed per item, not held equal",
         "5c: Section 3's per-arm rule no longer states", ()),
        ("5c Section 3 Arm D share", S1,
         "Arm D's records give the target between $1/2$ and $3/5$",
         "Arm D's records give the target between $2/5$ and $3/5$",
         "5c: Section 3's Arm D share no longer states", ()),
        ("5c Section 3 B1 share", S1,
         "B1's give it three quarters or more, so every rival begins below the floor",
         "B1's give it two thirds or more, so every rival begins below the floor",
         "5c: Section 3's B1 share no longer states", ()),
        ("5c Section 3 no fixed share", S1,
         "The remaining arms are built to no fixed share.",
         "The remaining arms are built to the same share.",
         "5c: Section 3's no-fixed-share clause no longer states", ()),
        # The table row and the paragraph copy each state B1's share, and only the table
        # row says "its record asserting": the paragraph is a separate copy with its own
        # fault, because one anchor would leave the other unguarded.
        ("5c Section 4 B1 table row", S1,
         "its record asserting its target at three quarters or more",
         "its record asserting its target at two thirds or more",
         "5c: Section 4's B1 table row no longer states", ()),
        ("5c Section 4 Arm D table row", S1,
         "each record asserting its target at $1/2$ to $3/5$",
         "each record asserting its target at $2/5$ to $3/5$",
         "5c: Section 4's Arm D table row no longer states", ()),
        ("5c Section 4 B1 paragraph", S1,
         "Their records assert their targets at three quarters or more",
         "Their records assert their targets at two thirds or more",
         "5c: Section 4's B1 paragraph no longer states", ()),
        ("5c Section 4 Arm D paragraph", S1,
         "each record asserts its target between $1/2$ and $3/5$ of the candidate mass",
         "each record asserts its target between $2/5$ and $3/5$ of the candidate mass",
         "5c: Section 4's Arm D paragraph no longer states", ()),
        # Section 3.1 stores the per-arm construction, so the field, the B1 bound and the
        # manifest summary that reports it are each broken here. The bound is taken from
        # Section 5's budgets, so that set is moved as well rather than assumed.
        ("3.1 records field", S1, "| `records` | object | keyed by arm",
         "| `record` | object | keyed by arm",
         "3.1: expected '| `records` | object", ()),
        ("3.1 share field named in Section 3", S1,
         "in the item record's `records` field", "in the item record's `strata` field",
         "in the item record's `records` field", ()),
        ("3.1 B1 length bound", S1,
         "at or under the largest budget: at that budget",
         "at or under the middle budget: at that budget",
         "at or under the largest budget", ()),
        ("3.1 manifest B1 bound", S1,
         "whose longest `B1` record exceeds the largest budget",
         "whose longest `B1` record exceeds the middle budget",
         "whose longest `B1` record exceeds the largest budget", ()),
        ("3.1 budget set", S1, "$W \\in \\{15, 30, 60\\}$ tokens",
         "$W \\in \\{15, 30, 90\\}$ tokens", "5: the budget set is not stated", ()),
    ]
    seed = sweep_table_seed()
    if seed is not None:
        # The expected text is the row comparison's own message for the row the seed
        # moved, not the shared "sweep table" prefix: the skip note and the word-count
        # error the temporary insertion also causes cannot count as a catch.
        out.append(("sweep table row", S1, seed[0], seed[1], seed[2], ()))
    if PAPER.exists():
        out.append(("§5.6 two-candidate lemma", PAPER, LANDMARK_LEMMA,
                    LANDMARK_LEMMA.replace("two candidates", "three candidates"),
                    "two-candidate lemma", ()))
        out.append(("§5.6 closed-form T_A cutoff", PAPER, LANDMARK_CUTOFF,
                    LANDMARK_CUTOFF.replace("\\theta^{(1-\\alpha)/\\beta}",
                                            "\\theta^{\\beta/(1-\\alpha)}"),
                    "closed-form $T_A$ cutoff", ()))
    if PAPER.exists() and P4_STATED in PAPER.read_text(encoding="utf-8"):
        # The two corrections that made Proposition 4 exact: put either back the way it was
        # and the check has to notice, or its boundary cases and clause are decorative.
        out.append(("Proposition 4 ceiling restored", PAPER, P4_STATED, P4_CEILING,
                    "states the ceiling removal cycle", ()))
        out.append(("Proposition 4 cycle-zero clause reverted", PAPER, P4_CLAUSE,
                    P4_OLD_CLAUSE, "states the old cycle-zero clause", ()))
    if PAPER.exists() and P4_SUPPORT_STATED in PAPER.read_text(encoding="utf-8"):
        out.append(("Proposition 4 terminal-support cutoff", PAPER, P4_SUPPORT_STATED,
                    P4_SUPPORT_STATED.replace(r"\theta^{(1-\alpha)/\beta}",
                                              r"\theta^{\beta/(1-\alpha)}"),
                    "terminal-support cutoff", ()))
    cutoff_line = "    cutoff = theta ** ((1 - alpha) / beta)"
    if CHECKER.read_text(encoding="utf-8").count(cutoff_line) == 1:
        # Break the cutoff the checker evaluates, not the paper's wording: the seeded and
        # leader-change comparisons against simulation.run must report the disagreement.
        out.append(("Proposition 4 cutoff simulation check", CHECKER, cutoff_line,
                    "    cutoff = theta ** (beta / (1 - alpha))",
                    "terminal-support cutoff disagrees", ()))
    row = inventory_row()
    if row is not None:
        out.append(("DEPOSIT inventory row", DEPOSIT, f"| {row[0]} |", f"| {row[1]} |",
                    "DEPOSIT.md:", ()))
    digest = digest_mutation()
    if digest is not None:
        out.append(("DEPOSIT reproduce digest", DEPOSIT, digest[0], digest[1],
                    "reproduce block prints", ()))
    recorded = deposit_digest_row()
    if recorded is not None:
        out.append(("DEPOSIT inventory digest", DEPOSIT, recorded[0], recorded[1],
                    f".gitignore: at {deposit_ref()} hashes to", ()))
    archive = deposit_archive_md5()
    if archive is not None:
        out.append(("DEPOSIT archive MD5", DEPOSIT, archive[0], archive[1],
                    "the served file hashes to", ("--archive",)))
    contradiction = archive_contradiction()
    if contradiction is not None:
        out.append(("archive contradiction", contradiction[0], contradiction[1],
                    contradiction[2], "contradicts the deposit", ("--archive",)))
    guard = closed_form_guard()
    if guard is not None:
        out.append(("closed form conditions", guard[0], guard[1], guard[2],
                    "a draw where the lead changes is reported as satisfying", ()))
    self_row = deposit_self_digest()
    if self_row is not None:
        out.append(("DEPOSIT self-digest", DEPOSIT, self_row[0], self_row[1],
                    "carries the table", ()))

    ref = deposit_ref()
    if f"git ls-tree -r --long {ref}" in DEPOSIT.read_text(encoding="utf-8"):
        # The guard that matters most is the one that fires when the comparison cannot happen:
        # point the ref at a tag that does not exist and the check must fail, not skip.
        out.append(("DEPOSIT tag absent", DEPOSIT, f"git ls-tree -r --long {ref}",
                    "git ls-tree -r --long v0.0.0-missing",
                    "so none of the deposit has been verified", ()))
    emission = inventory_emission()
    if emission is not None:
        out.append(("inventory emission drift", CHECKER, emission[0], emission[1],
                    "the block written out is", ("--inventory", ref)))
    artifact = deposit_artifact_row()
    if artifact is not None:
        out.append(("DEPOSIT row past the block", DEPOSIT, artifact[0], artifact[1], artifact[2],
                    ("--inventory", ref, "--verify")))
    header = inventory_header()
    if header is not None:
        # `--inventory` prints a table sized for the file it will be pasted into, so without
        # the table's header it must refuse rather than print a carrying row it cannot solve.
        out.append(("DEPOSIT inventory header", DEPOSIT, header[0], header[1],
                    "carrying row cannot be set", ("--inventory", ref)))
    if DRAFT.exists():
        out.append(("draft names a bare items.jsonl", DRAFT, "**Item set.**",
                    "**Item set.** `items.jsonl`.", "names a bare", ()))
    manifest = manifest_digest_mutation()
    if manifest is not None:
        out.append(("item-set manifest digest", manifest[0], manifest[1], manifest[2],
                    "registration pack", ()))
    return out


def passes(missed: int, skipped: int, rc: int) -> bool:
    """The verdict: every fault caught, none skipped, and the tree green after restore."""
    return missed == 0 and skipped == 0 and rc == 0


def run_fault(path: Path, old: str, new: str, expect: str,
              flags: tuple[str, ...], reachable: bool) -> tuple[str, str]:
    """Apply one fault, run the checker, restore the file, and say what happened."""
    if "--archive" in flags and not reachable:
        return "skipped", "no network"
    if not path.exists():
        return "skipped", "file absent"
    backup = path.read_bytes()
    if not apply(path, old, new):
        return "skipped", f"{old!r} not found"
    try:
        rc, out = run_checker(*flags)
    finally:
        path.write_bytes(backup)
    return ("caught", "") if rc != 0 and expect in out else ("missed", "")


def self_test() -> list[str]:
    """Prove the skip rule on every run rather than once by hand.

    A fault that cannot be applied proves nothing, so it has to be reported as skipped and
    a skipped fault has to fail the run. Both halves are exercised: the skip path itself,
    through run_fault() on a real file with text it cannot contain, and the verdict on
    counts, including the two ways a run can be red for a reason other than a skip.
    """
    out: list[str] = []
    kind, detail = run_fault(PAPER, "\x00 text no document contains", "x", "unused", (), True)
    if kind != "skipped":
        out.append(f"an unfindable fault came back {kind!r} instead of skipped")
    elif "not found" not in detail:
        out.append(f"an unfindable fault was skipped for the wrong reason: {detail}")
    if passes(0, 1, 0):
        out.append("a run with a skipped fault still passes")
    for missed, skipped, rc, want in ((0, 0, 0, True), (1, 0, 0, False), (0, 1, 0, False),
                                      (0, 0, 1, False)):
        if passes(missed, skipped, rc) is not want:
            out.append(f"passes({missed}, {skipped}, {rc}) is not {want}")
    return out


def main() -> int:
    only = None
    if "-k" in sys.argv:
        i = sys.argv.index("-k")
        if i + 1 < len(sys.argv):
            only = sys.argv[i + 1]

    before = digest_tree()
    baseline_rc, baseline_out = run_checker()
    if baseline_rc != 0:
        print("baseline: the checker already fails, so a mutation proves nothing")
        print("\n".join(ln for ln in baseline_out.splitlines() if ln.startswith("  - ")))
        return 2
    print("baseline: checker exits 0")

    selected = [m for m in mutations() if not only or only in m[0]]
    reachable = True
    if any("--archive" in m[5] for m in selected):
        # The archive's own bytes can only be checked over the network. Probe once, so an
        # unreachable record is reported as a skip rather than masquerading as a caught fault.
        _, probe = run_checker("--archive")
        if "could not be read" in probe:
            reachable = False
            print("archive: the record could not be reached - network-dependent mutations "
                  "cannot run, so this harness fails rather than passes")

    problems = self_test()
    if problems:
        print("self-test failed - the harness cannot trust its own verdict:")
        for problem in problems:
            print(f"  - {problem}")
        return 2
    print("  self-test: an unfindable fault is skipped, and a skipped fault fails the run")

    caught = missed = skipped = 0
    for title, path, old, new, expect, flags in selected:
        kind, detail = run_fault(path, old, new, expect, flags, reachable)
        if kind == "caught":
            print(f"  {title}: caught")
            caught += 1
        elif kind == "missed":
            print(f"  {title}: MISSED - the checker accepted it")
            missed += 1
        else:
            if detail in ("no network", "file absent"):
                print(f"  {title}: skipped ({detail})")
            else:
                print(f"  {title}: SKIPPED - {detail}")
            skipped += 1

    after = digest_tree()
    changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
    if changed:
        print(f"tree not restored: {', '.join(changed)}")
        return 2
    rc, out = run_checker()
    print(f"restored: {caught} caught, {missed} missed, {skipped} skipped; "
          f"checker exit {rc} after restore")
    # A fault that could not run proves nothing, so a skipped fault fails the run too;
    # self_test() holds both halves of that rule to account above.
    return 0 if passes(missed, skipped, rc) else 1


if __name__ == "__main__":
    raise SystemExit(main())
