# Releasing

One release is four commands, in this order. The order is the point: the inventory is
generated from the index, so there is no provisional tag, no amend, no tag move and no
forced ref update — the four steps that failed silently on the v1.2.10 → v1.2.11 releases.

```
python release.py check                    # audit; no writes
python release.py prep --version 1.2.12 --date 2026-12-05
python release.py tag   --version 1.2.12
python release.py verify --version 1.2.12  # waits for Zenodo, then hashes the archive
```

`release.py all` runs the three after `check`, and stops at the GitHub release if it has no
credential (see "Publishing" below).

## Before starting

- A clean tree: `git status --porcelain` is empty. `prep` refuses otherwise; `tag` refuses
  a dirty tree too, so nothing is hidden between the build and the tag.
- The notes and the changelog are already written for the new version. `prep` will not
  invent them: `RELEASE_NOTES.md` must open `# Restorage Drift vX`, and the last `## [X]`
  entry in `CHANGELOG.md` must be X. Content is authored; labels are mechanical.
- The toolchain from `BUILDING.md` is on `PATH` (`pandoc`, `pdflatex`, and `~/.venvs/docs`).
- Tags are fetched: `git fetch --tags`.

## What each step does

**`check`** reads the tree and writes nothing. It holds four things that used to be held
by nobody:

| audit | what it catches |
| :--- | :--- |
| version labels | `.zenodo.json`, the badge, both version lines, the last changelog entry and the notes' title disagreeing |
| artifact label | "the four binaries are the `vX` builds" naming a version no clause used to read |
| command prose | `--inventory`, `match`, `git ls-tree` and the `--archive` sentence naming a tag that is neither this tree nor the cited deposit, and `N members` disagreeing with the inventory |
| citation | README's cited DOI, `DEPOSIT.md`'s deposit table and the tag this tree came from disagreeing, and a deposit released since the cited one that the citation never folded in |

`check --online` additionally reads the cited record and holds the table's file name,
byte count, MD5 and version to what Zenodo actually serves.

**`prep`** bumps the version and date tokens, runs `build.py --skip-figures --no-archive`,
rebuilds both DOCX files, regenerates the inventory block and the four artifact rows, and
runs `check`. The inventory comes from `git write-tree`: the staged files are turned into a
tree object without a commit, and each digest is read from that tree. `DEPOSIT.md`'s own row
is solved to its fixed point against the file it will be, so the block is pasted by the
script rather than by hand, and nothing has to be amended afterwards.

**`tag`** commits, creates an annotated tag, and runs `check_thresholds.py` against it. If
the checker fails at the tag, the release stops; a tree that does not pass its own checker
is not pushed.

**`verify`** polls the Zenodo API for the record whose `metadata.version` is the new
version, requires the served archive's name, byte count and MD5 to match the record, then
downloads the zip and compares every member's SHA-256 with the blob at the tag. It prints
one line per fact it checked and exits non-zero on any difference.

## Publishing

`release.py` does not push, and holds no credential. After `tag`, the pushed branch, tag
ref and GitHub release are made with the repository's normal tooling:

1. push the branch (`cloud_git push`);
2. create the tag ref at the tag's full commit SHA (`GITHUB_CREATE_A_REFERENCE`);
3. create the release with `RELEASE_NOTES.md` as the body — that release is what triggers
   the Zenodo deposit;
4. `release.py verify --version X`.

If `GITHUB_TOKEN` (or `GH_TOKEN`) is in the environment, or `gh` is installed and
authenticated, `release.py release` and `release.py all` create the release themselves and
continue to `verify`. A token is read from the environment and never printed, stored or
committed.

`--wait` bounds the Zenodo poll (default 900 s). The record appears about six seconds after
the release in the two releases measured; the default is for the case where GitHub's
release API and Zenodo's webhook are slow.

## The invariant that sets what can be written

A deposit cannot contain its own record. Zenodo mints the version DOI from the release, so
the tree that is deposited cannot name that DOI — it does not exist when the files are
built, and amending afterwards would make the tag disagree with the archive, which is the
one thing `verify` exists to prevent. `DEPOSIT.md` and the README therefore cite the
deposit *before* the tree, and `check` holds that claim to be the immediately previous
version. This is why a release that moves the citation is doing the only thing it can.

If that lag is the thing you want gone, the fix is to reserve the DOI before the build
(Zenodo's new-version draft), which needs a `deposit:write` token and the repository's
Zenodo auto-archive turned off. That is a different change; this file does not do it.

## Failure playbook

- **`verify` reports a member mismatch.** Do not move the tag. The archive is what Zenodo
  will serve forever; a tag that no longer matches it is worse than a wrong version line.
  Withdraw the record in Zenodo (which leaves metadata), fix the tree, bump the patch
  version, and release again.
- **`verify` reports the archive's MD5 differs from the record's.** The download was
  truncated or the record changed. Re-run; if it repeats, read the record by hand.
- **`prep` fails on the citation.** That is the previous release not being folded in: paste
  the values `check --online` prints for the cited record into `DEPOSIT.md`'s table and the
  README block, then re-run.
- **`prep` fails on command prose.** The page names a tag two releases old. Fix the sentence;
  the checker will not do it, because only prose can say what it means.
- **A build is not byte-identical.** `build.py` pins `SOURCE_DATE_EPOCH` and rewrites the
  PDF `/ID`; `make_docx.py` pins the zip timestamps. A difference means the toolchain moved,
  not the sources.

## Known state at v1.2.11

`release.py check` currently fails on two real staleness bugs in `DEPOSIT.md`, both
pre-dating this script:

- the prose says "25 members" in two places; the inventory has 26 files;
- the inventory examples say `--inventory v1.2.1` and print `match v1.2.1`, two releases
  behind the tree.

They cannot be fixed without a release, because editing `DEPOSIT.md` changes the bytes its
own row records. The next `prep` will refuse to proceed until they are corrected, which is
the intended behaviour rather than a regression.

## What this does not do

- It does not write prose: notes, changelog entries and the citation paragraph are still
  authored, checked rather than generated.
- It does not touch Zenodo except to read, so it cannot reserve a DOI or publish a deposit.
- It does not push, tag the remote or create the release without a credential.
