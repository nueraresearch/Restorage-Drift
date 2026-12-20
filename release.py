#!/usr/bin/env python3
"""Prepare, tag and verify one release in the order that has no moving parts.

    python release.py check                 # audit the tree as it stands (no writes)
    python release.py prep --version 1.2.12 --date 2026-12-05
    python release.py tag  --version 1.2.12
    python release.py verify --version 1.2.12 [--wait 900]
    python release.py all  --version 1.2.12 --date 2026-12-05

Why this exists. The hand ritual needed a provisional tag, then the inventory emitted
against it, then an amend and a tag move, then a forced update of the GitHub ref. Each
step could be skipped without anything complaining, and two of them were: the artifact
table kept a stale label and the prose under the inventory named a tag two releases old.
Both are checked here, and the inventory is generated from the index, so no provisional
tag is needed and nothing has to be amended afterwards.

The rule this file cannot break: a deposit cannot contain its own record. Zenodo mints
the DOI from the release, so `DEPOSIT.md` names the deposit *before* the tree it ships in.
`check` holds that claim to Zenodo instead of letting it drift.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ZENODO = ROOT / ".zenodo.json"
DEPOSIT = ROOT / "DEPOSIT.md"
README = ROOT / "README.md"
NOTES = ROOT / "RELEASE_NOTES.md"
CHANGELOG = ROOT / "CHANGELOG.md"
PAPER = ROOT / "Restorage Drift.md"
PROTOCOL = ROOT / "Iterative-Summarization Protocol.md"
ARTIFACTS = ("Restorage Drift.pdf", "Restorage Drift.docx",
             "Iterative-Summarization Protocol.pdf", "Iterative-Summarization Protocol.docx")
CARRYING = "DEPOSIT.md"
CONCEPT_DOI = "10.5281/zenodo.24655062"

MONTHS = ("January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December")


class Fail(Exception):
    """A condition the release must not continue past."""


def sh(cmd: list[str], capture: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run([str(c) for c in cmd], cwd=ROOT,
                          capture_output=capture, text=capture)


def sh_out(cmd: list[str]) -> str:
    p = sh(cmd)
    if p.returncode != 0:
        raise Fail(f"{' '.join(map(str, cmd))} failed: {(p.stderr or '').strip()}")
    return p.stdout


def version_tuple(v: str) -> tuple[int, ...]:
    return tuple(int(x) for x in v.split("."))


def current_version() -> str:
    return json.loads(ZENODO.read_text(encoding="utf-8"))["version"]


def tree_version() -> str:
    m = re.search(r"This tree is `v(\d+\.\d+\.\d+)`", DEPOSIT.read_text(encoding="utf-8"))
    if not m:
        raise Fail("DEPOSIT.md does not say which tree it describes (\"This tree is `vX`\")")
    return m.group(1)


def fmt_date(iso: str) -> str:
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d} {MONTHS[m - 1]} {y}"


def previous_version() -> str:
    m = re.search(r"the deposit it comes from is `v(\d+\.\d+\.\d+)`",
                  DEPOSIT.read_text(encoding="utf-8"))
    if not m:
        raise Fail("DEPOSIT.md does not name the deposit this tree came from")
    return m.group(1)


def tag_exists(ref: str) -> bool:
    return sh(["git", "rev-parse", "--verify", "-q", f"refs/tags/{ref}^{{commit}}"]).returncode == 0


def remote_slug() -> str:
    url = sh_out(["git", "remote", "get-url", "origin"]).strip()
    m = re.search(r"github\.com[:/]+([^/]+)/([^/.]+)", url)
    if not m:
        raise Fail(f"cannot read the GitHub repository from {url!r}")
    return f"{m.group(1)}/{m.group(2)}"


# ---------------------------------------------------------------- version labels

# Every token below asserts "this tree is version X". They are replaced together, and the
# files that must end up free of the old version are listed so a missed one is an error
# rather than a discovery two releases later.
# Labels are replaced by pattern, never by substring: a tree that cites the deposit before it
# contains that deposit's version, and a global replace would rewrite the citation.
def label_subs(old: str, new: str, old_date: str, new_date: str) -> dict:
    versioned = [(f"**Version {old} — {old_date}.**", f"**Version {new} — {new_date}.**")]
    return {
        ZENODO: [(f'"version": "{old}"', f'"version": "{new}"'),
                 (f"tree/v{old}", f"tree/v{new}"),
                 (f"v{old} builds", f"v{new} builds"),
                 (f"likewise v{old}", f"likewise v{new}")],
        README: [(f"badge/version-{old}-", f"badge/version-{new}-"),
                 (f"Version {old} — {old_date}.", f"Version {new} — {new_date}."),
                 (f"Version `{old}`", f"Version `{new}`"),
                 (f"built at `v{old}`", f"built at `v{new}`"),
                 (f"are the `v{old}` builds", f"are the `v{new}` builds"),
                 (f"--inventory v{old}", f"--inventory v{new}"),
                 (f"refs/tags/v{old}", f"refs/tags/v{new}"),
                 (f"tree/v{old}", f"tree/v{new}")],
        PAPER: versioned,
        PROTOCOL: versioned,
        DEPOSIT: [(f"This tree is `v{old}`", f"This tree is `v{new}`"),
                  (f"the `v{old}` builds", f"the `v{new}` builds"),
                  (f"against tag `v{old}`", f"against tag `v{new}`"),
                  (f"git ls-tree -r --long v{old}", f"git ls-tree -r --long v{new}")],
    }


def bump(new: str, date: str, dry: bool = False) -> list[str]:
    old = current_version()
    if version_tuple(new) <= version_tuple(old):
        raise Fail(f"new version {new} is not greater than the tree's {old}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise Fail(f"--date must be YYYY-MM-DD, found {date!r}")
    notes = NOTES.read_text(encoding="utf-8")
    if not notes.startswith(f"# Restorage Drift v{new}\n"):
        raise Fail(f"{NOTES.name} must start with '# Restorage Drift v{new}': the notes are "
                   "authored for the release, not generated from the previous ones")
    entries = re.findall(r"^## \[(\d+\.\d+\.\d+)\]", CHANGELOG.read_text(encoding="utf-8"), re.M)
    if not entries or entries[-1] != new:
        raise Fail(f"CHANGELOG.md's last entry is {entries[-1] if entries else 'missing'}, "
                   f"not {new}; append the entry before releasing")

    old_date = re.search(r"\*\*Version " + re.escape(old) + r" — (\d+ \w+ \d{4})\.\*\*",
                         PAPER.read_text(encoding="utf-8"))
    if not old_date:
        raise Fail("the paper's version line could not be located")
    changes: list[str] = []
    new_date = fmt_date(date)
    for path, pairs in label_subs(old, new, old_date.group(1), new_date).items():
        before = path.read_text(encoding="utf-8")
        after = before
        moved = 0
        for needle, repl in pairs:
            moved += after.count(needle)
            after = after.replace(needle, repl)
        if path is ZENODO:
            after = re.sub(r'"publication_date": "\d{4}-\d{2}-\d{2}"',
                           f'"publication_date": "{date}"', after)
        if path is README:
            moved += after.count(old_date.group(1))
            after = after.replace(old_date.group(1), new_date)
        if after != before:
            changes.append(f"{path.name}: {moved} label(s)")
            if not dry:
                path.write_text(after, encoding="utf-8")
    if dry:
        return changes
    if f'"version": "{new}"' not in ZENODO.read_text(encoding="utf-8"):
        raise Fail(".zenodo.json still does not carry the new version")
    if f"badge/version-{new}-" not in README.read_text(encoding="utf-8"):
        raise Fail("README's badge still carries the old version")
    for path in (PAPER, PROTOCOL):
        if f"**Version {new} — {new_date}.**" not in path.read_text(encoding="utf-8"):
            raise Fail(f"{path.name}: the version line did not move")
    if f"This tree is `v{new}`" not in DEPOSIT.read_text(encoding="utf-8"):
        raise Fail(f"{CARRYING}: the tree label did not move")
    return changes


# ---------------------------------------------------------------- build

def build() -> None:
    env = dict(os.environ)
    env["SOURCE_DATE_EPOCH"] = "1795910400"
    env["PATH"] = f"{Path.home() / '.local/bin'}:{env.get('PATH', '')}"
    if not shutil.which("pandoc"):
        raise Fail("pandoc is not on PATH; see BUILDING.md for the static install")
    doc_py = Path.home() / ".venvs/docs/bin/python"
    doc_python = str(doc_py) if doc_py.exists() else sys.executable
    for cmd in ([sys.executable, "build.py", "--skip-figures", "--no-archive"],
                [doc_python, "make_docx.py", "Restorage Drift"],
                [doc_python, "make_docx.py",
                 "Iterative-Summarization Protocol"]):
        p = subprocess.run([str(c) for c in cmd], cwd=ROOT, env=env)
        if p.returncode != 0:
            raise Fail(f"{' '.join(map(str, cmd[:2]))} exited {p.returncode}")


# ---------------------------------------------------------------- inventory + artifacts

INVENTORY_START = re.compile(r"(?:This release's tree|The audit-branch candidate tree at `HEAD`) is "
                             r"\*\*\d+ files,\n[\d,]+ bytes\*\*:\n\n"
                             r"\| File \| Bytes \| SHA-256 \|\n\| :---- \| ----: \| :---- \|\n")
TOTAL_ROW = re.compile(r"\| \*\*Total\*\* \| \*\*[\d,]+\*\* \| \|\n")


def stage_and_tree() -> tuple[str, list[tuple[str, int]]]:
    """Stage the tree and return its tree object and its files with sizes.

    The inventory must describe what the commit will hold, not what a provisional tag
    happened to point at. `git write-tree` turns the index into a tree object without a
    commit, so the digests are the ones the commit will carry and no tag exists yet.
    """
    sh_out(["git", "add", "-A"])
    tree = sh_out(["git", "write-tree"]).strip()
    listing = sh_out(["git", "ls-tree", "-r", "--long", tree])
    files = []
    for line in listing.splitlines():
        meta, path = line.split("\t", 1)
        files.append((path, int(meta.split()[3])))
    return tree, files


def blob(tree: str, path: str) -> bytes:
    return subprocess.run(["git", "cat-file", "blob", f"{tree}:{path}"], cwd=ROOT,
                          capture_output=True).stdout


def inventory_block(files: list[tuple[str, int]], tree: str, carrying_size: int,
                    candidate: bool = False) -> str:
    digests = {p: hashlib.sha256(blob(tree, p)).hexdigest() for p, _ in files if p != CARRYING}
    rows = []
    for path, size in files:
        if path == CARRYING:
            rows.append(f"| `{path}` | {carrying_size:,} | — |")
        else:
            rows.append(f"| `{path}` | {size:,} | `{digests[path]}` |")
    total = sum(carrying_size if p == CARRYING else s for p, s in files)
    lead = ("The audit-branch candidate tree at `HEAD` is" if candidate
            else "This release's tree is")
    return (f"{lead} **{len(files)} files,\n{total:,} bytes**:\n\n"
            "| File | Bytes | SHA-256 |\n| :---- | ----: | :---- |\n"
            + "\n".join(rows) + "\n" + f"| **Total** | **{total:,}** | |\n")


def write_inventory() -> int:
    """Rewrite the inventory block until the carrying row equals the file's real size."""
    tree, files = stage_and_tree()
    if not any(p == CARRYING for p, _ in files):
        raise Fail(f"{CARRYING} is not in the index")
    text = DEPOSIT.read_text(encoding="utf-8")
    m = INVENTORY_START.search(text)
    total = TOTAL_ROW.search(text, m.end()) if m else None
    if not (m and total):
        raise Fail(f"{CARRYING}: the inventory block could not be located")
    # The block is the only part that moves, so the head and tail are read once. Slicing
    # the rewritten text on each pass silently cuts at the old total row's offset.
    head, tail = text[:m.start()], text[total.end():]
    is_candidate = m.group(0).startswith("The audit-branch candidate tree")
    size = dict(files)[CARRYING]
    for _ in range(20):
        block = inventory_block(files, tree, size, candidate=is_candidate)
        candidate = head + block + tail
        grown = len(candidate.encode("utf-8"))
        if grown == size:
            DEPOSIT.write_text(candidate, encoding="utf-8")
            sh_out(["git", "add", CARRYING])
            return grown
        size = grown
    raise Fail(f"the carrying row did not settle (last tried {size:,} bytes)")


def write_artifacts() -> list[str]:
    """Replace the four artifact rows with the bytes that were just built."""
    text = DEPOSIT.read_text(encoding="utf-8")
    changed = []
    for name in ARTIFACTS:
        path = ROOT / name
        if not path.exists():
            raise Fail(f"{name} was not built")
        data = path.read_bytes()
        row = (f"| `{name}` | {len(data):,} | `{hashlib.sha256(data).hexdigest()}` |")
        pattern = re.compile(r"^\| `" + re.escape(name) + r"` \| [\d,]+ \| `[0-9a-f]{64}` \|$", re.M)
        if not pattern.search(text):
            raise Fail(f"{CARRYING}: no artifact row for {name}")
        # Both tables carry this file; both must show the bytes just built. Replacing only
        # the first match rewrites the inventory row and leaves the artifact row stale,
        # which is the failure this function exists to prevent.
        new = pattern.sub(row, text)
        if new != text:
            changed.append(f"{name}: {len(data):,} bytes")
        text = new
    DEPOSIT.write_text(text, encoding="utf-8")
    return changed


# ---------------------------------------------------------------- checks

def check_version_labels(require_tag: bool = True) -> list[str]:
    out = []
    tree = tree_version()
    v = current_version()
    if tree != v:
        out.append(f"version: the tree says v{tree}, .zenodo.json says {v}")
    badge = re.search(r"badge/version-(\d+\.\d+\.\d+)-", README.read_text(encoding="utf-8"))
    if not badge or badge.group(1) != v:
        out.append(f"README: the badge reads {badge.group(1) if badge else 'nothing'}, tree {v}")
    for path in (PAPER, PROTOCOL):
        m = re.search(r"\*\*Version (\d+\.\d+\.\d+) — ", path.read_text(encoding="utf-8"))
        if not m or m.group(1) != v:
            out.append(f"{path.name}: version line reads {m.group(1) if m else 'nothing'}, tree {v}")
    last = re.findall(r"^## \[(\d+\.\d+\.\d+)\]", CHANGELOG.read_text(encoding="utf-8"), re.M)
    if not last or last[-1] != v:
        out.append(f"CHANGELOG.md: last entry is {last[-1] if last else 'missing'}, tree {v}")
    if not NOTES.read_text(encoding="utf-8").startswith(f"# Restorage Drift v{v}\n"):
        out.append(f"RELEASE_NOTES.md: the notes do not open on v{v}")
    if require_tag and not tag_exists(f"v{v}"):
        out.append(f"git: tag v{v} is not in this clone (git fetch --tags)")
    return out


def check_artifact_labels() -> list[str]:
    """The label above the four rows must name the version the binaries were built for.

    The digests were already held to the deposit by check_thresholds.py; the sentence they
    sit under was not, and it can say a version no clause of the checker reads.
    """
    text = DEPOSIT.read_text(encoding="utf-8")
    v = current_version()
    out = []
    for pattern, where in (
            (r"The four binaries below are the `v(\d+\.\d+\.\d+)` builds", "DEPOSIT.md"),
            (r"the `v(\d+\.\d+\.\d+)` builds, made from the Markdown", "RELEASE_NOTES.md")):
        target = DEPOSIT if where == "DEPOSIT.md" else NOTES
        m = re.search(pattern, target.read_text(encoding="utf-8"))
        if not m:
            out.append(f"{where}: the build label could not be found")
        elif m.group(1) != v:
            out.append(f"{where}: the binaries are labelled v{m.group(1)}, the tree is v{v}")
    return out


def check_command_prose() -> list[str]:
    """Tags named in runnable-looking prose must be the tag they claim to be.

    This is the class that survived two releases: `--inventory v1.2.1` and `25 members`
    in the middle of an otherwise correct page. Only command contexts are read, so the
    historical tags the file legitimately discusses (v1.0.0, v1.1.0) are not flagged.
    """
    text = DEPOSIT.read_text(encoding="utf-8")
    v, prev = current_version(), previous_version()
    allowed = {v, prev}
    out = []
    seen: dict[tuple[str, str], int] = {}
    contexts = (
        (r"--inventory (v\d+\.\d+\.\d+)", "inventory command"),
        (r"match (v\d+\.\d+\.\d+)", "checker output"),
        (r"git ls-tree -r --long (v\d+\.\d+\.\d+)", "reproduce command"),
        (r"git ls-tree -r --name-only (v\d+\.\d+\.\d+)", "exclusion command"),
        (r"--archive reads the (v\d+\.\d+\.\d+) deposit", "archive description"),
    )
    for pattern, what in contexts:
        for m in re.finditer(pattern, text):
            if m.group(1).lstrip("v") not in allowed:
                seen[(what, m.group(1))] = seen.get((what, m.group(1)), 0) + 1
    for (what, named), n in seen.items():
        places = f" in {n} place{'s' if n != 1 else ''}" if n > 1 else ""
        out.append(f"{CARRYING}: the {what} names {named}{places}; the tree is v{v} "
                   f"and the cited deposit is v{prev}")
    block = INVENTORY_START.search(text)
    end = TOTAL_ROW.search(text, block.end()) if block else None
    rows = (len(re.findall(r"^\| `[^`]+` \| [\d,]+ \| (?:`[0-9a-f]{64}`|—) \|$",
                           text[block.end():end.start()], re.M))
            if block and end else 0)
    # A member count is legitimate for this tree or for the deposit it cites; anything else
    # is the staleness this reads for ("25 members" outlived two releases).
    allowed_counts = {rows}
    if tag_exists(f"v{prev}"):
        listing = subprocess.run(["git", "ls-tree", "-r", "--name-only", f"v{prev}"],
                                 cwd=ROOT, capture_output=True, text=True).stdout.splitlines()
        allowed_counts.add(len([p for p in listing if p]))
    claimed = {int(m.group(1)) for m in re.finditer(r"(\d+) members", text)}
    for n in claimed:
        if rows and n not in allowed_counts:
            out.append(f"{CARRYING}: prose says {n} members; this tree has {rows} files "
                       f"(the cited deposit's tag has {sorted(allowed_counts - {rows})})")
    return out


def check_citation() -> list[str]:
    """The cited record must be the deposit before this tree, and the table must agree."""
    text = DEPOSIT.read_text(encoding="utf-8")
    prev = previous_version()
    out = []
    dep = re.search(r"^\| Version DOI \(v(\d+\.\d+\.\d+)\) \| `10\.5281/zenodo\.(\d+)` \|$",
                    text, re.M)
    if not dep:
        out.append(f"{CARRYING}: the deposit table's version DOI row could not be read")
    elif dep.group(1) != prev:
        out.append(f"{CARRYING}: the deposit table names v{dep.group(1)}, the tree came "
                   f"from v{prev}")
    cite = re.search(r"The deposit this tree cites is the Zenodo record, "
                     r"\[10\.5281/zenodo\.(\d+)\]", README.read_text(encoding="utf-8"))
    if not cite:
        out.append("README: the citation block does not name the cited deposit")
    elif dep and cite.group(1) != dep.group(2):
        out.append(f"README cites zenodo.{cite.group(1)}; DEPOSIT.md's table names "
                   f"zenodo.{dep.group(2)}")
    return out


def released_tags() -> list[str]:
    """Every `vX.Y.Z` tag in this clone, as version strings."""
    listing = sh(["git", "tag", "--list", "v*"]).stdout or ""
    tags = []
    for line in listing.splitlines():
        m = re.fullmatch(r"v(\d+\.\d+\.\d+)", line.strip())
        if m:
            tags.append(m.group(1))
    return tags


def tag_only_versions() -> set[str]:
    """Tags explicitly recorded in DEPOSIT.md as not deposited."""
    versions = set()
    for line in DEPOSIT.read_text(encoding="utf-8").splitlines():
        if line.startswith("Tag-only tag (not deposited):"):
            versions.update(re.findall(r"`v(\d+\.\d+\.\d+)`", line))
    return versions


def check_citation_fold() -> list[str]:
    """A released version between the cited deposit and this tree must be cited.

    `check_citation` holds the README, the deposit table and `previous_version()` to each
    other, so all three can agree on a deposit two releases old: nothing read the tags in
    between. That is how the v1.2.12 record (24829858) was left out — the release was
    deposited and the next tree still named v1.2.11. A tag newer than the cited deposit and
    older than this tree is a fold-in that was skipped. A tag explicitly recorded in DEPOSIT.md
    as tag-only (no GitHub release or Zenodo repository archive) is not a skipped deposit.
    """
    prev, v = previous_version(), current_version()
    older, newer = version_tuple(prev), version_tuple(v)
    ignored = tag_only_versions()
    skipped = sorted((t for t in released_tags()
                      if older < version_tuple(t) < newer and t not in ignored),
                     key=version_tuple)
    if not skipped:
        return []
    names = ", ".join(f"v{t}" for t in skipped)
    verb = "is" if len(skipped) == 1 else "are"
    them = "it" if len(skipped) == 1 else "them"
    return [f"{CARRYING}: the citation names v{prev}, but {names} {verb} deposited and "
            f"uncited; this tree is v{v}, so fold {them} in before it is released"]


def zenodo_record(record_id: str) -> dict:
    url = f"https://zenodo.org/api/records/{record_id}"
    with urllib.request.urlopen(url, timeout=60) as response:
        return json.load(response)


def check_online() -> list[str]:
    """Hold the deposit table to the record itself, not to a transcript of it."""
    text = DEPOSIT.read_text(encoding="utf-8")
    out = []
    rec = re.search(r"^\| Zenodo record \| https://zenodo\.org/records/(\d+) \|$", text, re.M)
    size = re.search(r"^\| File \| `([^`]+\.zip)`, ([\d,]+) bytes \|$", text, re.M)
    md5 = re.search(r"^\| File MD5 \| `([0-9a-f]{32})` \|$", text, re.M)
    if not (rec and size and md5):
        return [f"{CARRYING}: the record row, file row or MD5 row is missing"]
    try:
        data = zenodo_record(rec.group(1))
    except Exception as exc:
        return [f"zenodo: record {rec.group(1)} could not be read ({exc})"]
    files = data.get("files", [])
    if not files:
        return [f"zenodo: record {rec.group(1)} has no files"]
    f = files[0]
    if f.get("key") != size.group(1):
        out.append(f"zenodo: the record serves {f.get('key')}, the table says {size.group(1)}")
    if f.get("size") != int(size.group(2).replace(",", "")):
        out.append(f"zenodo: the served file is {f.get('size'):,} bytes, the table says "
                   f"{size.group(2)}")
    served = (f.get("checksum") or "").split(":")[-1]
    if served != md5.group(1):
        out.append(f"zenodo: the served MD5 is {served}, the table records {md5.group(1)}")
    version = data.get("metadata", {}).get("version")
    if version and version != previous_version():
        out.append(f"zenodo: the record's version is {version}, the tree came from "
                   f"v{previous_version()}")
    return out


def check_author() -> list[str]:
    """Run the author metadata check; its problems join the release gate."""
    proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "check-author.py")],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if proc.returncode == 0:
        if proc.stdout.strip():
            print(f"    {proc.stdout.strip()}")
        return []
    lines = [line.strip() for line in (proc.stderr or proc.stdout).splitlines() if line.strip()]
    return lines or ["citation or author metadata does not use Beebe, J.B.T."]


def check_all(online: bool = False, require_tag: bool = True) -> int:
    problems = (check_version_labels(require_tag) + check_artifact_labels()
                + check_command_prose() + check_citation() + check_citation_fold()
                + check_author())
    if online:
        problems += check_online()
    for p in problems:
        print(f"  - {p}")
    if problems:
        print(f"\n{len(problems)} release problem(s); nothing was written")
        return 1
    print(f"release: v{current_version()} labels, artifact label, command prose, citation, "
          "author metadata and fold-in agree")
    return 0


# ---------------------------------------------------------------- tag + release

def tag(new: str, message: str | None) -> None:
    # prep leaves its work staged; refuse only unstaged edits, which would not be in the tag.
    if sh(["git", "diff", "--quiet"]).returncode != 0:
        raise Fail("unstaged changes are present; stage them or revert them before tagging")
    if tag_exists(f"v{new}"):
        raise Fail(f"tag v{new} already exists")
    if subprocess.run([sys.executable, str(ROOT / "scripts" / "check-author.py")],
                      cwd=ROOT).returncode != 0:
        raise Fail("citation or author metadata does not use Beebe, J.B.T.")
    sh_out(["git", "add", "-A"])
    p = subprocess.run(["git", "commit", "-m", message or f"Release v{new}"], cwd=ROOT)
    if p.returncode != 0:
        raise Fail("commit failed")
    sh_out(["git", "tag", "-a", f"v{new}", "-m", f"v{new}"])
    print(f"tagged v{new} at {sh_out(['git', 'rev-parse', 'HEAD']).strip()[:12]}")
    rc = subprocess.run([sys.executable, "check_thresholds.py"], cwd=ROOT).returncode
    if rc != 0:
        raise Fail("check_thresholds.py fails at the tag; do not push a tree that does")


def create_release(new: str) -> None:
    """Create the GitHub release, or say exactly which step is missing.

    The release is what triggers Zenodo. There is no token in this repository and none is
    printed: GITHUB_TOKEN (or GH_TOKEN) is read from the environment if the caller has one,
    and `gh` is used when it is installed and authenticated. Otherwise the run stops here
    with the two facts the caller needs, and `verify` can be run once the release exists.
    """
    slug = remote_slug()
    body = NOTES.read_text(encoding="utf-8")
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        payload = json.dumps({"tag_name": f"v{new}", "name": f"v{new}",
                              "body": body, "draft": False, "prerelease": False}).encode()
        req = urllib.request.Request(
            f"https://api.github.com/repos/{slug}/releases", data=payload,
            headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
                     "Content-Type": "application/json", "User-Agent": "restorage-release"})
        with urllib.request.urlopen(req, timeout=60) as response:
            created = json.load(response)
        print(f"release: {created.get('html_url')}")
        return
    if shutil.which("gh"):
        p = subprocess.run(["gh", "release", "create", f"v{new}", "--title", f"v{new}",
                            "--notes-file", str(NOTES)], cwd=ROOT)
        if p.returncode == 0:
            print(f"release: v{new} created with gh")
            return
        raise Fail("gh release create failed")
    raise Fail(f"no GITHUB_TOKEN and no gh: create the release for v{new} on {slug} with "
               f"RELEASE_NOTES.md as its body, then run `release.py verify --version {new}`")


# ---------------------------------------------------------------- verify

def newest_for_concept(version: str | None = None) -> dict | None:
    query = urllib.parse.urlencode({"q": f'conceptdoi:"{CONCEPT_DOI}"',
                                    "sort": "newest", "size": 5})
    with urllib.request.urlopen(f"https://zenodo.org/api/records?{query}", timeout=60) as r:
        hits = json.load(r).get("hits", {}).get("hits", [])
    for hit in hits:
        if version is None or hit.get("metadata", {}).get("version") == version:
            return hit
    return None


def verify(new: str, wait: int) -> int:
    """Wait for the record, then hash every member of the served archive against the tag."""
    if not tag_exists(f"v{new}"):
        raise Fail(f"tag v{new} is not in this clone")
    deadline = time.time() + wait
    record = newest_for_concept(new)
    while record is None and time.time() < deadline:
        time.sleep(20)
        print("  waiting for Zenodo to mint the record ...", flush=True)
        record = newest_for_concept(new)
    if record is None:
        raise Fail(f"no Zenodo record for v{new} after {wait}s; the release may not exist yet")
    rid = str(record["id"])
    files = record.get("files", [])
    if len(files) != 1:
        raise Fail(f"record {rid} carries {len(files)} files, expected the release archive")
    f = files[0]
    size, md5 = f.get("size"), (f.get("checksum") or "").split(":")[-1]
    print(f"record: {rid}  {f.get('key')}  {size:,} bytes  md5 {md5}")

    listing = sh_out(["git", "ls-tree", "-r", "--name-only", f"v{new}"]).splitlines()
    tracked = sorted(p for p in listing if p)
    url = f"https://zenodo.org/api/records/{rid}/files/{urllib.parse.quote(f['key'])}/content"
    with urllib.request.urlopen(url, timeout=300) as response:
        data = response.read()
    if len(data) != size:
        raise Fail(f"downloaded {len(data):,} bytes, the record says {size:,}")
    got_md5 = hashlib.md5(data).hexdigest()
    if got_md5 != md5:
        raise Fail(f"downloaded MD5 {got_md5}, the record says {md5}")

    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        names = [n for n in zf.namelist() if not n.endswith("/")]
        stripped = {}
        for n in names:
            parts = n.split("/", 1)
            if len(parts) != 2:
                raise Fail(f"archive member {n!r} has no prefix directory")
            stripped[parts[1]] = n
        if sorted(stripped) != tracked:
            missing = sorted(set(tracked) - set(stripped))
            extra = sorted(set(stripped) - set(tracked))
            raise Fail(f"archive and tag differ: missing {missing[:5]}, extra {extra[:5]}")
        bad = []
        for path in tracked:
            member = hashlib.sha256(zf.read(stripped[path])).hexdigest()
            at_tag = hashlib.sha256(
                subprocess.run(["git", "cat-file", "blob", f"v{new}:{path}"], cwd=ROOT,
                               capture_output=True).stdout).hexdigest()
            if member != at_tag:
                bad.append(path)
    if bad:
        raise Fail(f"{len(bad)} member(s) differ from v{new}: {bad[:5]}")
    print(f"verified: {len(tracked)} members byte-identical to v{new}; "
          f"{len(data):,} bytes; md5 {got_md5}")
    print(f"deposit: https://doi.org/10.5281/zenodo.{rid}")
    return 0


# ---------------------------------------------------------------- entry

def prep(new: str, date: str, dry: bool) -> None:
    if dry:
        for line in bump(new, date, dry=True):
            print(f"  would bump {line}")
        print("\ndash: the labels above would move; nothing built, nothing written. The notes "
              "must be authored for the new version first.")
        return
    if sh_out(["git", "status", "--porcelain"]).strip():
        raise Fail("the tree is dirty; release prep starts from a clean commit")
    changes = bump(new, date)
    for line in changes:
        print(f"  bumped {line}")
    build()
    write_inventory()
    for line in write_artifacts():
        print(f"  artifact {line}")
    rc = check_all(require_tag=False)  # the tag is made by the next command, not by prep
    if rc != 0:
        raise Fail("the tree does not pass `check` after prep; resolve the items above")
    print(f"\nprep done. Next: `release.py tag --version {new}`")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    c = sub.add_parser("check", help="audit the tree without writing")
    c.add_argument("--online", action="store_true",
                   help="also hold the deposit table to the Zenodo record")
    p = sub.add_parser("prep", help="bump labels, build, regenerate inventory and artifacts")
    p.add_argument("--version", required=True)
    p.add_argument("--date", required=True)
    p.add_argument("--dry-run", action="store_true")
    t = sub.add_parser("tag", help="commit the prepared tree, tag it and run the checker")
    t.add_argument("--version", required=True)
    t.add_argument("--message")
    r = sub.add_parser("release", help="create the GitHub release from RELEASE_NOTES.md")
    r.add_argument("--version", required=True)
    v = sub.add_parser("verify", help="wait for Zenodo and hash the archive against the tag")
    v.add_argument("--version", required=True)
    v.add_argument("--wait", type=int, default=900)
    a = sub.add_parser("all", help="prep, tag, release, verify")
    a.add_argument("--version", required=True)
    a.add_argument("--date", required=True)
    a.add_argument("--wait", type=int, default=900)
    a.add_argument("--message")
    args = ap.parse_args()
    try:
        if args.cmd in (None, "check"):
            return check_all(online=getattr(args, "online", False))
        if args.cmd == "prep":
            prep(args.version, args.date, args.dry_run)
            return 0
        if args.cmd == "tag":
            tag(args.version, args.message)
            return 0
        if args.cmd == "release":
            create_release(args.version)
            return 0
        if args.cmd == "verify":
            return verify(args.version, args.wait)
        if args.cmd == "all":
            prep(args.version, args.date, False)
            tag(args.version, args.message)
            create_release(args.version)
            return verify(args.version, args.wait)
    except Fail as exc:
        print(f"\nrelease: {exc}", file=sys.stderr)
        return 1
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
