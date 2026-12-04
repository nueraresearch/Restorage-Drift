# Deposit record

What was checked before this release was deposited, how, and what a reviewer can
re-run. Every figure names the tree it belongs to, so it can be checked against Git
rather than against a page that may have been cached.

## The source archive

Zenodo archives a release's Git tree: the tracked files at the tag, without `.git` and
without anything untracked or ignored. This release's tree is **25 files,
1,968,267 bytes**:

| File | Bytes | SHA-256 |
| :---- | ----: | :---- |
| `.gitattributes` | 114 | `95c07fd72d298e7f3cc311f360dda0095f4ebda1832749c2db46fe7cd53b84a6` |
| `.gitignore` | 474 | `9d11f25fe027ba4e443c67e01b2262a25fd09767a2afbfff73622521b84e0c83` |
| `.zenodo.json` | 2,753 | `0aa4266e3b31e7bd94dffe16608febed728fb6bdbdeb51faa09da6f83419ba32` |
| `BUILDING.md` | 3,583 | `dce3a0b1adadeb3f630cb2cac12f3fa87cc43beacda9c9fcc16bed225b742e5b` |
| `CHANGELOG.md` | 61,352 | `f04fb9f9988bab5342d2d36f63f9ce9b0f6771a23fbd78a83a7ca710abf035f8` |
| `DEPOSIT.md` | 15,606 | — |
| `Iterative-Summarization Protocol.docx` | 38,583 | `55c8ef3a6f72e28f21a8812136f437af3a438e567de380cfe2ab6cc43167c1e0` |
| `Iterative-Summarization Protocol.md` | 58,384 | `c3e664d37fac1285980a5ab4571a471230a4cb156d4ea8f517f8f7f55a17323e` |
| `Iterative-Summarization Protocol.pdf` | 270,026 | `855dbf539e4e847007954a28aff3ccac127920fe3d9cf0e9c90ae7e64b19d0f5` |
| `LICENSE` | 3,009 | `055acf7e446bf36a3aa4d001cccdb350cb03dec1879de39686faaeed5161bed2` |
| `README.md` | 16,246 | `48a7294a7f7114b0924d97b8f45901df2704e922a81e45364a5ad4fa8e11e06a` |
| `RELEASE_NOTES.md` | 5,873 | `af0317793fc9b9a3f7157ff130a533f2a8d6467470c7f2bb32d94adba5dc887b` |
| `Restorage Drift.docx` | 323,597 | `37f251f8156578801221a05bdc169e3ca4b51d1c84f9405662470166b081b3f0` |
| `Restorage Drift.md` | 53,382 | `ce23e8ff511e302643749bc4f6cbfa8c37beb42480624e1ef1da4e122255aabb` |
| `Restorage Drift.pdf` | 635,242 | `7fb5d416176228200a9f39f98efb7d57964b554fd72e6ef716b0763b20588618` |
| `build.py` | 11,591 | `919c456164e61b44683bbfe8e48f5e252c788a14be61b2d77954f1c091523f10` |
| `check_thresholds.py` | 101,827 | `4bd6803a79d082210f077a5afdd08bbe312b738afdce0616ed473e4d969ed03f` |
| `fig-header.tex` | 200 | `ae7a1117341dda5f45d2bc8c81b400afc9f0f9716598d2c08d5924fbeb97420f` |
| `figures/fig1-cycle.png` | 116,678 | `bf577138d0a255c194eee2fbed22071d0e45016688389dc8b66ecceeef247397` |
| `figures/fig2-drift.png` | 190,526 | `0e081be4b901d6768395b52d2b21e83604f21c6401f2a3967f766bedc0b562c1` |
| `figures/make_figures.py` | 12,184 | `0385928b54f87c100805dabfa0c5ebfd73dd4771ba28d5a66c488821c4b2d211` |
| `make_docx.py` | 7,829 | `da46066aabd2f9396aa38ad6c9eee4ac9bb26a9867f6c357d64fcbcd44f3f98e` |
| `simulation.py` | 11,376 | `7ad083d321290ce2b15a888a310ad9389840aa51c3ef16d9ad8d27e14a06ae2c` |
| `tests/mutation_check.py` | 25,922 | `f013e6d3255addcd4f4be498c76527a3a63e6fa0bffb0c61747a5b5c7ad7d8b3` |
| `tests/rehearsal_guard.py` | 1,910 | `28d5361671f79e1a37f35df65873778d83ef15ef483cc72900b13be83eb230d1` |
| **Total** | **1,968,267** | |

Reproduce the count and the total:

```sh
git ls-tree -r --long v1.2.2 | awk '{n++; s+=$4} END {print n, s}'
```

Each row's SHA-256 is the digest of that file as served in the archive, so the table is a
manifest of the deposit and not only a byte count. `check_thresholds.py` hashes every file at
tag `v1.2.2` and compares it with its row, which needs no network; `python
check_thresholds.py --archive` adds the served file itself, checking its MD5 against the
record's and comparing all 24 members with these same rows. A clone that does not hold the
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
`--inventory v1.2.1` prints the same block, `--verify` holds a pasted copy to the tag
before anything moves, and the plain checker prints `archive: 25 members match v1.2.1`.

For a new deposit the inventory is one command. Tag the tree provisionally, then `python
check_thresholds.py --inventory v1.2.1` prints the whole block — the sentence above the table,
every row's size and SHA-256 read from the tag, the total, and `DEPOSIT.md`'s own row already at
its fixed point for this file. Paste that block, amend the commit, move the tag to it, and run
the checker: it confirms the 24 members, and the tag it confirms is the one the deposit pushes.
`--inventory v1.2.1 --verify` asks that question before the commit, by pasting the block into a
copy of this file in memory and holding the copy to the tag, so a failing paste is seen without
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
git ls-tree -r --name-only v1.2.1 | grep -icE 'study\.(md|pdf|docx)|registration fields|registration-pack/'
git ls-tree -r --name-only v1.2.1 | grep -icE '\.(aux|log|out|toc|synctex\.gz|pyc)$|__pycache__|\.tmp_'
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

This tree is `v1.2.2`; the deposit it cites is `v1.2.1`, whose 25 members are byte-identical
to the files at the `v1.2.1` tag. This tree differs from that deposit in the members listed under *Amended since the deposit*,
the two Markdown sources, their four builds, `README.md`, `RELEASE_NOTES.md`, `CHANGELOG.md`,
`.zenodo.json` and `check_thresholds.py` among them — which carry the new version line and the
DOI, and in this file, whose size moves with them and which no inventory comparison covers by
digest. The version
before the deposit, `v1.0.0`, is frozen: its record holds the 22-file tree that its own
`DEPOSIT.md`, at the tag, inventories.

| | |
| :---- | :---- |
| Zenodo record | https://zenodo.org/records/24821322 |
| Version DOI (v1.2.1) | `10.5281/zenodo.24821322` |
| Concept DOI (all versions) | `10.5281/zenodo.24655062` |
| Registered | 2026-12-04T08:46:57Z |
| State | published, findable, open access |
| File | `nueraresearch/Restorage-Drift-v1.2.1.zip`, 1,662,513 bytes |
| File MD5 | `8e62e0f1964e7eb15ab3e93dfda676ca` |

`--archive` reads the record URL, the served file's name and its MD5 from this file, so it
downloads the `v1.2.1` archive, checks that MD5 against the record, and then holds every member
to the row recorded for it. The members that moved after the deposit are the ones it reports
as newer than the deposit, and the check passes: a tree that cites a deposit rather
than being it cannot be expected to reproduce that deposit byte for byte. Everything else is
still measured against the archive's own bytes, and a difference DEPOSIT.md has not declared
is named as contradicting the deposit rather than as newer. The
version DOI names a release and is the one to cite; the concept DOI names the project and
resolves to the newest version. A published version is not edited: `v1.2.1` keeps its DOI and
its bytes.

### Amended since the deposit

`--archive` treats these members as newer than the served file rather than as contradicting
it. Every member not listed here must hold the bytes the archive holds, and a member listed
here that does match is a failure too, so the list cannot outlive the difference it describes.

- `.zenodo.json`
- `CHANGELOG.md`
- `DEPOSIT.md`
- `Iterative-Summarization Protocol.docx`
- `Iterative-Summarization Protocol.md`
- `Iterative-Summarization Protocol.pdf`
- `README.md`
- `RELEASE_NOTES.md`
- `Restorage Drift.docx`
- `Restorage Drift.md`
- `Restorage Drift.pdf`
- `check_thresholds.py`

## The built artifacts, as built for this version

The four binaries in this tree are the `v1.2.2` builds, made from the Markdown beside them;
`python build.py` and `python make_docx.py` reproduce them byte for byte from a clean clone of
the tag.

| File | Bytes | SHA-256 |
| :---- | ----: | :---- |
| `Restorage Drift.pdf` | 635,242 | `7fb5d416176228200a9f39f98efb7d57964b554fd72e6ef716b0763b20588618` |
| `Restorage Drift.docx` | 323,597 | `37f251f8156578801221a05bdc169e3ca4b51d1c84f9405662470166b081b3f0` |
| `Iterative-Summarization Protocol.pdf` | 270,026 | `855dbf539e4e847007954a28aff3ccac127920fe3d9cf0e9c90ae7e64b19d0f5` |
| `Iterative-Summarization Protocol.docx` | 38,583 | `55c8ef3a6f72e28f21a8812136f437af3a438e567de380cfe2ab6cc43167c1e0` |

`check_thresholds.py` holds each of the four files to its size and digest on every plain run,
which is the check to make at the tag. A build's own passes use `--build` and skip that
comparison, along with the inventory and the tag: a tree being prepared for a release has no
tag yet, and the binaries it is about to write are not the deposit's. For `v1.0.0`
the four members of the served archive were compared with the checkout and matched the digests
its own `DEPOSIT.md` records; those bytes belong to the frozen record, not to this table.

## What this record does not establish

- The whole tree is machine-checked against the tag, not against a deposit. All 24 files are
  held to the digests above against tag `v1.2.2` on every run, and the four binaries are
  additionally held from the working tree. A checkout without the tag fails the check rather
  than skipping it: `git fetch --tags` is the fix, and `--no-archive` the deliberate opt-out
  for a tree that carries no tags. `--archive` reads the `v1.2.1` deposit, whose archive predates this
  tree's eight changed members, so it reports those as newer than the deposit, holds the
  remaining members and passes; at the next deposit the archive and these rows agree and the
  declaration has nothing left to cover.
- The metadata check is static, and the record above is its receipt for `v1.2.1` only. It
  shows the file carried the required fields before the deposit was made; it does not cover
  a later edit to `.zenodo.json` until that edit is itself deposited.
- An archive hash quoted from a dry-run transcript is not the hash GitHub serves, since it
  depends on the archive prefix and file timestamps. Compare the file list and the total.
  The MD5 above is the served file's own checksum, read from the record rather than from a
  dry run, so it is the exception to that caveat rather than an instance of it.
