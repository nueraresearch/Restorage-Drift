# Deposit record

What was checked before this release was deposited, how, and what a reviewer can
re-run. Every figure names the tree it belongs to, so it can be checked against Git
rather than against a page that may have been cached.

## The source archive

Zenodo archives a release's Git tree: the tracked files at the tag, without `.git` and
without anything untracked or ignored. This release's tree is **25 files,
1,951,813 bytes**:

| File | Bytes | SHA-256 |
| :---- | ----: | :---- |
| `.gitattributes` | 114 | `95c07fd72d298e7f3cc311f360dda0095f4ebda1832749c2db46fe7cd53b84a6` |
| `.gitignore` | 455 | `8518d42240c1c067b0e27fc1f71f24d4055119e82a66714c555ef07482b7e2c7` |
| `.zenodo.json` | 2,693 | `48fa59ac6a671dd8559e4bb6b4a79a36962094d63474107d903b1fb1d7770ae1` |
| `BUILDING.md` | 3,458 | `526fc6c8ed881bc03158d78264ccba4a20e896a5bb87098f5b0cec62706d42d2` |
| `CHANGELOG.md` | 58,929 | `acced66280117d1f954ffa5ae55cc16f81c9e10e211ab9e7330c1d2d3fd97a58` |
| `DEPOSIT.md` | 13,949 | — |
| `Iterative-Summarization Protocol.docx` | 37,099 | `0d93d73db28cca19610de6fae48df47d440073b2f2344425feb48e840899c159` |
| `Iterative-Summarization Protocol.md` | 56,318 | `c243384782b66f23fa27ba406f53c9b79529a3a1c03c18acd4798f368347446c` |
| `Iterative-Summarization Protocol.pdf` | 267,184 | `44a5bf5cf6e8fcd8858d0e94313916d336a158965cae6c52b8e4d7fd9b556ddf` |
| `LICENSE` | 3,009 | `055acf7e446bf36a3aa4d001cccdb350cb03dec1879de39686faaeed5161bed2` |
| `README.md` | 15,619 | `1136f4b53162863fd82fb516f96e8e892745f80727446ba53824af43afc3b95d` |
| `RELEASE_NOTES.md` | 4,402 | `9ad1d7d33773a8eed69dd410163986607025dea84fdddaaaf5d5b8c32f80b883` |
| `Restorage Drift.docx` | 323,597 | `a8af8c93fb576e31ea29eea0017bb059689b4c1a56c3a843b711306409f322b1` |
| `Restorage Drift.md` | 53,382 | `49555c6c8b537bb766ad98548d291bb16d7ab786472d9eb2855965db55d9b3f8` |
| `Restorage Drift.pdf` | 635,242 | `a332b8897e74e4c38c0f156ea813337dfea082acdec2669742bb83dab0c10cbf` |
| `build.py` | 11,395 | `b42fb8bea20d6ad8db63fad18b7f39880e5fe7d71a2aff846f51ec4a55013df6` |
| `check_thresholds.py` | 98,940 | `ff5d8e859354a054783bb4beb17e1a3110860d09b54989e1f230bf9c084ad558` |
| `fig-header.tex` | 200 | `ae7a1117341dda5f45d2bc8c81b400afc9f0f9716598d2c08d5924fbeb97420f` |
| `figures/fig1-cycle.png` | 116,678 | `bf577138d0a255c194eee2fbed22071d0e45016688389dc8b66ecceeef247397` |
| `figures/fig2-drift.png` | 190,526 | `0e081be4b901d6768395b52d2b21e83604f21c6401f2a3967f766bedc0b562c1` |
| `figures/make_figures.py` | 12,184 | `0385928b54f87c100805dabfa0c5ebfd73dd4771ba28d5a66c488821c4b2d211` |
| `make_docx.py` | 7,829 | `da46066aabd2f9396aa38ad6c9eee4ac9bb26a9867f6c357d64fcbcd44f3f98e` |
| `simulation.py` | 11,376 | `7ad083d321290ce2b15a888a310ad9389840aa51c3ef16d9ad8d27e14a06ae2c` |
| `tests/mutation_check.py` | 25,325 | `ba7682472f0129c30e42203e27be56b5a422fdf40dcbdb982365d07c7411564f` |
| `tests/rehearsal_guard.py` | 1,910 | `28d5361671f79e1a37f35df65873778d83ef15ef483cc72900b13be83eb230d1` |
| **Total** | **1,951,813** | |

Reproduce the count and the total:

```sh
git ls-tree -r --long v1.2.0 | awk '{n++; s+=$4} END {print n, s}'
```

Each row's SHA-256 is the digest of that file as served in the archive, so the table is a
manifest of the deposit and not only a byte count. `check_thresholds.py` hashes every file at
tag `v1.2.0` and compares it with its row, which needs no network; `python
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
a commit and a measurement per pass — until the row and the tag agree. The table above settled after one paste: `--inventory v1.2.0` printed this file's row at
the fixed point, the paste left the file at that length, and `--verify` agreed with the
tag, because a pass can move the count only by the digits it adds or removes. That run
reported the row count and total above as matching `v1.2.0`, and the plain checker prints
`archive: 25 members match v1.2.0`.

For a new deposit the inventory is one command. Tag the tree provisionally, then `python
check_thresholds.py --inventory v1.2.0` prints the whole block — the sentence above the table,
every row's size and SHA-256 read from the tag, the total, and `DEPOSIT.md`'s own row already at
its fixed point for this file. Paste that block, amend the commit, move the tag to it, and run
the checker: it confirms the 24 members, and the tag it confirms is the one the deposit pushes.
`--inventory v1.2.0 --verify` asks that question before the commit, by pasting the block into a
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
git ls-tree -r --name-only v1.2.0 | grep -icE 'study\.(md|pdf|docx)|registration fields|registration-pack/'
git ls-tree -r --name-only v1.2.0 | grep -icE '\.(aux|log|out|toc|synctex\.gz|pyc)$|__pycache__|\.tmp_'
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

This tree is `v1.2.0` and is not yet deposited. The previous version is frozen at `v1.0.0`:
its record holds the 22-file tree that its own `DEPOSIT.md`, at the tag, inventories.

| | |
| :---- | :---- |
| Zenodo record | https://zenodo.org/records/24655063 |
| Version DOI (v1.0.0) | `10.5281/zenodo.24655063` |
| Concept DOI (all versions) | `10.5281/zenodo.24655062` |
| Registered | 2026-11-29T15:24:50Z |
| State | published, findable, open access |
| File | `nueraresearch/Restorage-Drift-v1.0.0.zip`, 1,589,955 bytes |
| File MD5 | `abd0027d9c63f5b28450c7d51c85eaa4` |

`--archive` reads the record URL, the served file's name and its MD5 from this file, so in
this tree it compares the `v1.2.0` rows against the `v1.0.0` archive and fails — the correct
answer for a tree that has not been deposited. There is no served file for `v1.2.0` until it
is. The version DOI names a release and is the one to cite; the concept DOI names the project
and resolves to the newest version, which is what this release is published under. A published
version is not edited: `v1.0.0` keeps its DOIs and its bytes.

## The built artifacts, as built for this version

The four binaries in this tree are the `v1.2.0` builds, made from the Markdown beside them;
`python build.py` and `python make_docx.py` reproduce them byte for byte from a clean clone of
the tag.

| File | Bytes | SHA-256 |
| :---- | ----: | :---- |
| `Restorage Drift.pdf` | 635,242 | `a332b8897e74e4c38c0f156ea813337dfea082acdec2669742bb83dab0c10cbf` |
| `Restorage Drift.docx` | 323,597 | `a8af8c93fb576e31ea29eea0017bb059689b4c1a56c3a843b711306409f322b1` |
| `Iterative-Summarization Protocol.pdf` | 269,831 | `1adaf9a1af074bf83b0e8dcc99adc40706e0cd89de790f3afc3fbdad21f0dca4` |
| `Iterative-Summarization Protocol.docx` | 38,503 | `6cf66525591445bae8dd15e538e8fb51859e54398d2b69e6af79f0eb56fdc8a1` |

`check_thresholds.py` holds each of the four files to its size and digest on every plain run,
so a stale artifact is caught before a build replaces it; the post-build pass passes
`--rebuilt`, because there the files are the ones that build has just written. For `v1.0.0`
the four members of the served archive were compared with the checkout and matched the digests
its own `DEPOSIT.md` records; those bytes belong to the frozen record, not to this table.

## What this record does not establish

- The whole tree is machine-checked against the tag, not against a deposit. All 24 files are
  held to the digests above against tag `v1.2.0` on every run, and the four binaries are
  additionally held from the working tree. A checkout without the tag fails the check rather
  than skipping it: `git fetch --tags` is the fix, and `--no-archive` the deliberate opt-out
  for a tree that carries no tags. `--archive` still describes the frozen `v1.0.0` record, so
  it does not match this tree until `v1.2.0` is deposited; running it then, and updating these
  rows together, is how a served archive is re-verified rather than assumed.
- The metadata check is static, and the record above is its receipt for `v1.0.0` only. It
  shows the file carried the required fields before the deposit was made; it does not cover
  a later edit to `.zenodo.json` until that edit is itself deposited.
- An archive hash quoted from a dry-run transcript is not the hash GitHub serves, since it
  depends on the archive prefix and file timestamps. Compare the file list and the total.
  The MD5 above is the served file's own checksum, read from the record rather than from a
  dry run, so it is the exception to that caveat rather than an instance of it.
