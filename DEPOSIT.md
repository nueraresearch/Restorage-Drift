# Deposit record

What was checked before this release was deposited, how, and what a reviewer can
re-run. Every figure names the tree it belongs to, so it can be checked against Git
rather than against a page that may have been cached.

## The source archive

Zenodo archives a release's Git tree: the tracked files at the tag, without `.git` and
without anything untracked or ignored. This release's tree is **28 files,
2,043,897 bytes**:

| File | Bytes | SHA-256 |
| :---- | ----: | :---- |
| `.gitattributes` | 114 | `95c07fd72d298e7f3cc311f360dda0095f4ebda1832749c2db46fe7cd53b84a6` |
| `.gitignore` | 474 | `9d11f25fe027ba4e443c67e01b2262a25fd09767a2afbfff73622521b84e0c83` |
| `.zenodo.json` | 2,792 | `6f04a79efaf5152649075eccac8c5ce34fbb8128c43ca00027cf8928e1831210` |
| `BUILDING.md` | 3,583 | `dce3a0b1adadeb3f630cb2cac12f3fa87cc43beacda9c9fcc16bed225b742e5b` |
| `CHANGELOG.md` | 70,235 | `1b1013350a1acf22b6888f02c55ca69d9bd38253c6841e9f7fbd4dd661a8680d` |
| `DECISIONS.md` | 2,600 | `43305716b5e83271f447954fe0d2bb303fc6fe6e3c80a24fe6ecadc0032ef668` |
| `DEPOSIT.md` | 15,549 | — |
| `Iterative-Summarization Protocol.docx` | 38,584 | `6d382e6816ae5ceb9ee6e5f42bc06b6eb5d4954d2bac1f3d29718acd93a913b2` |
| `Iterative-Summarization Protocol.md` | 58,385 | `e9fcac615641ea88f0d1757b2840818e4fc969d6e8f99de2e0a4ec8ab8866ee3` |
| `Iterative-Summarization Protocol.pdf` | 270,027 | `ad241d4988e9ce2ac85d3405b7e4103ddf0858963cfba477f7e9ff883ff7c3d6` |
| `LICENSE` | 3,009 | `055acf7e446bf36a3aa4d001cccdb350cb03dec1879de39686faaeed5161bed2` |
| `README.md` | 18,612 | `cce716f4208018e953ae36b67029ec547bf79d92ad76f376c6e0f66ee2e1b611` |
| `RELEASE_NOTES.md` | 14,591 | `2011285637c5b485c16f11726ef9f7a7f0050cd69fd2bd2a6ec20f82bca32d8b` |
| `RELEASING.md` | 6,875 | `e92ad42893a2726e6bfe802d579fda1297189417bff7eb07a7bfcd613ea350f1` |
| `Restorage Drift.docx` | 324,513 | `608dcf35f49cbd91e272712ddbab3689c8f204ad99c2aace63fa6a20ea1859e8` |
| `Restorage Drift.md` | 55,372 | `0b091877fece515b0a804254c3f90f06dce55f8cea16e25f2cef59b85f49499f` |
| `Restorage Drift.pdf` | 638,035 | `a6896b2134d215ca6abf3e4b81f2b6471e3ae4a6cf9dc39f0244a9f290dbba37` |
| `build.py` | 11,591 | `919c456164e61b44683bbfe8e48f5e252c788a14be61b2d77954f1c091523f10` |
| `check_thresholds.py` | 107,281 | `20633bddb47ac0b44576a17e949661eba32f97054879075dc1d231714c54b21b` |
| `fig-header.tex` | 200 | `ae7a1117341dda5f45d2bc8c81b400afc9f0f9716598d2c08d5924fbeb97420f` |
| `figures/fig1-cycle.png` | 116,678 | `bf577138d0a255c194eee2fbed22071d0e45016688389dc8b66ecceeef247397` |
| `figures/fig2-drift.png` | 190,526 | `0e081be4b901d6768395b52d2b21e83604f21c6401f2a3967f766bedc0b562c1` |
| `figures/make_figures.py` | 12,184 | `0385928b54f87c100805dabfa0c5ebfd73dd4771ba28d5a66c488821c4b2d211` |
| `make_docx.py` | 7,829 | `da46066aabd2f9396aa38ad6c9eee4ac9bb26a9867f6c357d64fcbcd44f3f98e` |
| `release.py` | 30,875 | `fab64a2fb7f24ea0bdda4ebf9595cc922713e7f87d59f212a69d3fc91903357c` |
| `simulation.py` | 13,765 | `c6f688594e1abedfd1c3f1d75b560c75c709ed0ca502403bd038759e366b8986` |
| `tests/mutation_check.py` | 27,708 | `8a8cb2d48dc632e633307190560081343253092edb5872a6dbe5707e3e72f9ca` |
| `tests/rehearsal_guard.py` | 1,910 | `28d5361671f79e1a37f35df65873778d83ef15ef483cc72900b13be83eb230d1` |
| **Total** | **2,043,897** | |

Reproduce the count and the total:

```sh
git ls-tree -r --long v1.2.12 | awk '{n++; s+=$4} END {print n, s}'
```

Each row's SHA-256 is the digest of that file as served in the archive, so the table is a
manifest of the deposit and not only a byte count. `check_thresholds.py` hashes every file at tag `v1.3.0` and compares it with its row, which needs no network; `python
check_thresholds.py --archive` adds the served file itself, checking its MD5 against the
record's and comparing all 28 members with these same rows. A clone that does not hold the
tag fails the check instead of passing without a comparison — shallow checkouts are the case
that matters — and `--no-archive` is the explicit way to say the comparison is not being
made, which the output then reports.

One row has no digest. `DEPOSIT.md`'s own row carries its byte count and `—`, because a file
cannot contain its own SHA-256; `check_archive` verifies that row's size and requires the
placeholder, so a self-digest cannot be recorded by mistake. That count is also the only value
in the table that depends on the table: writing it changes the file's length, so it is iterated
to a fixed point — `--inventory` solves it against the working file, and by hand it is a write,
a commit and a measurement per pass — until the row and the tag agree.

The table above was pre-filled from the working tree: every other row was read from the
files, and this file's own row was solved to its fixed point locally, so the row and the
tree agree as written. The tag remains. Once the tree is committed and tagged,
`--inventory v1.2.12` prints the same block, `--verify` holds a pasted copy to the tag
before anything moves, and the plain checker prints `archive: 28 members match v1.3.0`.

For a new deposit the inventory is not written by hand. `python release.py prep --version X`
builds the tree, turns the staged index into a tree object with `git write-tree`, and emits the
block above from that object — no provisional tag, no amend, no tag move. Its own row is solved
to a fixed point, and `release.py tag` then commits, tags and runs this checker at the tag.
`--inventory v1.2.12 --verify` still answers the same question by hand, by pasting the block into
a copy of this file in memory and holding the copy to the tag, so a failing paste is seen without
committing or moving anything.

Rehearsing this on a scratch branch ends with `git checkout -f`, which discards uncommitted work
in the branch it returns to, so a rehearsal starts with `python tests/rehearsal_guard.py`: it
aborts unless `git status --porcelain` is empty, untracked files included, and prints the branch
the cleanup will return to. The restore itself stays in the rehearsal; the guard only refuses a
starting point it could destroy. Commit or stash before rehearsing: a rehearsal that begins dirty
can lose the edit it is rehearsing, and this one did.

The row for `DEPOSIT.md` is this file's own size in the tree, so the table and the total
include the page that reports them. Line endings are fixed by `.gitattributes`, so the
bytes an archive holds are the bytes a checkout holds; a working copy converted to CRLF
would print more and is not what Zenodo receives.

## What is not in it, and how that was shown

Four groups must stay out of the public record: the human-study design (`Human Restorage
Study.md`, `.pdf`, `.docx`), the preregistration draft (`Registration Fields Draft.md`), the
item pack (`registration-pack/`, both construction sets and their manifests), and
build intermediates (`*.aux`, `*.log`, `*.out`, `*.toc`, `*.synctex.gz`, `*.pyc`,
`__pycache__/`, `.tmp_*`).

The exclusion was checked against the Git index, not against the ignore rules. A
`.gitignore` entry says nothing about whether a file was committed before the rule was
added, so it cannot certify absence; these commands can:

```sh
git ls-tree -r --name-only v1.2.12 | grep -icE 'study\.(md|pdf|docx)|registration fields|registration-pack/'
git ls-tree -r --name-only v1.2.12 | grep -icE '\.(aux|log|out|toc|synctex\.gz|pyc)$|__pycache__|\.tmp_'
git ls-files --others --exclude-standard
```

At the time of the check the first two printed `0` and the third printed nothing: no file
from those groups was tracked, and no untracked file existed that a later commit could have
carried in.

## The registration, and what ties it to this deposit

`Registration Fields Draft.md` is the file that would be pasted into an OSF pre-registration,
and it is the one document this record deliberately does not contain. It is held outside the
archive and outside this repository — untracked, untagged, excluded by `.gitignore` — so a
reader cannot obtain it from the DOI. What this record can do is name it by content, so that
"the registered text" is a byte sequence rather than a description of one:

| | |
| :---- | :---- |
| File | `Registration Fields Draft.md` |
| SHA-256 | `00b2825c8f8616417103c7307034e1ed13c0a72e484b91c230b22fced0e869d8` |
| Bytes | 12,367 |
| Lines | 43 |
| Measured at | tag `v1.1.0`, before its deposit |

Reproduce it on a machine that holds the file:

```sh
sha256sum "Registration Fields Draft.md"   # 00b2825c...
wc -c < "Registration Fields Draft.md"      # 12367
```

Those two values identify the text that matches S1 v1.0.0 — its per-row $\alpha \le .01$,
its family of four hypotheses with Holm steps .0125 to .05, its four-item slice and its
40-item run, and its contamination threshold of 9 of 20 at $p = .041$. A copy with a
different digest is a different registration, whatever its filename, and the deposit cannot
say which one was registered: the archive holds no copy to compare against. The digest is
therefore checked where it can be — the build's draft guard hashes the file, compares it
with this table, and fails when either value disagrees — and is a claim about a file the
reader must obtain from the author when the file is absent.

## The metadata, and which schema settled it

Two schemas disagree about `.zenodo.json`, and the disagreement is why this section exists.

- **Zenodo's frozen legacy JSON schema** (`zenodo/modules/deposit/jsonschemas/deposits/records/legacyrecord.json`,
  `additionalProperties: false`) reports exactly one problem: `version` and `language` are
  not among its allowed properties. That schema belongs to the pre-2023 Zenodo, retired when
  the service moved to InvenioRDM.
- **The maintained schema for the current API** (zenodraft `metadata-schema-zenodo`,
  draft-07) validates the file with **0 errors**: `license: CC-BY-4.0` is in its 512-entry
  licence enumeration, `version` and `language` are permitted, and `"eng"` satisfies its
  language pattern `^[a-z]{2,3}$`.

The live software sides with the second. `.zenodo.json` is read by
`site/zenodo_rdm/legacy/deserializers/metadata.py`, which declares
`version = SanitizedUnicode()` and `language = fields.Method(deserialize="load_language")`
and maps `language` onto `languages`; Zenodo's own `.zenodo.json` documentation shows both
fields in its example. The strict legacy schema is therefore not the test a deposit is put
to, and `build.py` does not reproduce it. `check_metadata()` there enforces the fields the
deposit requires and fails the build when one is missing or malformed, so the claims in
this section are re-checked on every build rather than resting on a transcript.

## The deposit

This tree is `v1.2.12`; the deposit it comes from is `v1.2.12`, record 24829858, whose 28 members
are byte-identical to the files at the `v1.2.12` tag. Publishing a release deposits it, so a
tree's own version DOI is created with the record and only after the release that mints it;
the file that describes a tree therefore names the deposit before it. This tree differs from
that deposit in the version line and in the amendments made after the `v1.2.12` tag, which that
record does not carry: the paper's rewritten abstract, its §2–§7 revisions and new §5.10; S1's
§2, §6 and §8, which state the parsed-denominator policy, the 60% parsed floor, the probe audit
trail and the run-level refusal monitor; three probe-policy decisions and the 10,000-word limit in
`DECISIONS.md`; `release.py`'s check for a deposit newer than the cited one, with its row in
`RELEASING.md`; and the records that quote these — `README.md`, `RELEASE_NOTES.md`,
`CHANGELOG.md` and this file. No claim or threshold moves with any of it, and the counts stand:
the paper at 8,000 words and S1 at 10,634, both rebuilt at `v1.3.0`. The deposit before that,
`v1.2.11`, is frozen at its own DOI, and the first, `v1.0.0`, holds the 22-file tree its own
`DEPOSIT.md` inventories.

| | |
| :---- | :---- |
| Zenodo record | https://zenodo.org/records/24829858 |
| Version DOI (v1.2.12) | `10.5281/zenodo.24829858` |
| Concept DOI (all versions) | `10.5281/zenodo.24655062` |
| Registered | 2026-12-04T11:59:13Z |
| State | published, findable, open access |
| File | `nueraresearch/Restorage-Drift-v1.2.12.zip`, 1,692,588 bytes |
| File MD5 | `00e7f47e724948cc1998bf93547b112c` |

`--archive` reads the record URL, the served file's name and its MD5 from this file, so it
downloads the `v1.2.12` archive, checks that MD5 against the record, and then holds the archive
to the `DEPOSIT.md` it carries: every member against the row beside it, its self row against
its own size, and its `Total` against the sum of those rows. Only then are that manifest and
this one compared. Because the archive is the deposit immediately before this tree, the two
tables differ exactly where this tree has moved: a member whose row differs is reported as
newer than the deposit, the rest must match byte for byte, and a member whose bytes differ
while its row does not is a contradiction and fails, because nothing declares it. No separate
list is kept, so a post-deposit edit costs its row and nothing else. The version DOI names a
release and is the one to cite; the concept DOI names the project and resolves to the newest
version. A published version is not edited: `v1.2.10` keeps its DOI and its bytes.

## The built artifacts, as built for this version

The four binaries below are the `v1.2.12` builds, made from the Markdown at that tag;
`python build.py` and `python make_docx.py` reproduce them byte for byte from a clean clone of
the tag.

| File | Bytes | SHA-256 |
| :---- | ----: | :---- |
| `Restorage Drift.pdf` | 638,035 | `a6896b2134d215ca6abf3e4b81f2b6471e3ae4a6cf9dc39f0244a9f290dbba37` |
| `Restorage Drift.docx` | 324,513 | `608dcf35f49cbd91e272712ddbab3689c8f204ad99c2aace63fa6a20ea1859e8` |
| `Iterative-Summarization Protocol.pdf` | 270,027 | `ad241d4988e9ce2ac85d3405b7e4103ddf0858963cfba477f7e9ff883ff7c3d6` |
| `Iterative-Summarization Protocol.docx` | 38,584 | `6d382e6816ae5ceb9ee6e5f42bc06b6eb5d4954d2bac1f3d29718acd93a913b2` |

`check_thresholds.py` holds each of the four files to its size and digest on every plain run,
which is the check to make at the tag. A build's own passes use `--build` and skip that
comparison, along with the inventory and the tag: a tree being prepared for a release has no
tag yet, and the binaries it is about to write are not the deposit's. For `v1.0.0`
the four members of the served archive were compared with the checkout and matched the digests
its own `DEPOSIT.md` records; those bytes belong to the frozen record, not to this table.

## What this record does not establish

- The whole tree is machine-checked against the tag, not against a deposit. All 28 files are
  held to the digests above against tag `v1.2.12` on every run, and the four binaries are
  additionally held from the working tree. A checkout without the tag fails the check rather
  than skipping it: `git fetch --tags` is the fix, and `--no-archive` the deliberate opt-out
  for a tree that carries no tags. `--archive` reads the `v1.2.12` deposit and holds it to the
  manifest it carries before comparing that manifest with this tree's, so a member whose row
  moved is reported as newer and a member whose bytes moved without its row is a contradiction
  and fails.
- The metadata check is static, and the record above is its receipt for `v1.2.12` only. It
  shows the file carried the required fields before the deposit was made; it does not cover
  a later edit to `.zenodo.json` until that edit is itself deposited.
- An archive hash quoted from a dry-run transcript is not the hash GitHub serves, since it
  depends on the archive prefix and file timestamps. Compare the file list and the total.
  The MD5 above is the served file's own checksum, read from the record rather than from a
  dry run, so it is the exception to that caveat rather than an instance of it.
