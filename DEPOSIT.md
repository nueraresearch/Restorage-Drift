# Deposit record

What was checked before this release was deposited, how, and what a reviewer can
re-run. Every figure names the tree it belongs to, so it can be checked against Git
rather than against a page that may have been cached.

## The source archive

Zenodo archives a release's Git tree: the tracked files at the tag, without `.git` and
without anything untracked or ignored. This release's tree is **22 files,
1,850,022 bytes**:

| File | Bytes |
| :---- | ----: |
| `.gitattributes` | 114 |
| `.gitignore` | 455 |
| `.zenodo.json` | 2,222 |
| `CHANGELOG.md` | 41,537 |
| `DEPOSIT.md` | 6,333 |
| `Iterative-Summarization Protocol.docx` | 31,983 |
| `Iterative-Summarization Protocol.md` | 44,448 |
| `Iterative-Summarization Protocol.pdf` | 273,793 |
| `LICENSE` | 3,009 |
| `README.md` | 6,860 |
| `RELEASE_NOTES.md` | 3,486 |
| `Restorage Drift.docx` | 321,243 |
| `Restorage Drift.md` | 50,120 |
| `Restorage Drift.pdf` | 664,538 |
| `build.py` | 10,922 |
| `check_thresholds.py` | 56,378 |
| `fig-header.tex` | 200 |
| `figures/fig1-cycle.png` | 115,158 |
| `figures/fig2-drift.png` | 189,954 |
| `figures/make_figures.py` | 12,184 |
| `make_docx.py` | 7,829 |
| `tests/mutation_check.py` | 7,256 |
| **Total** | **1,850,022** |

Reproduce the count and the total:

```sh
git ls-tree -r --long v1.0.0 | awk '{n++; s+=$4} END {print n, s}'
```

The row for `DEPOSIT.md` is this file's own size in the tree, so the table and the total
include the page that reports them. Line endings are fixed by `.gitattributes`, so the
bytes an archive holds are the bytes a checkout holds; a working copy converted to CRLF
would print more and is not what Zenodo receives.

## What is not in it, and how that was shown

Three groups must stay out of the public record: the human-study design (`Human Restorage
Study.md`, `.pdf`, `.docx`), the preregistration draft (`Registration Fields Draft.md`), and
build intermediates (`*.aux`, `*.log`, `*.out`, `*.toc`, `*.synctex.gz`, `*.pyc`,
`__pycache__/`, `.tmp_*`).

The exclusion was checked against the Git index, not against the ignore rules. A
`.gitignore` entry says nothing about whether a file was committed before the rule was
added, so it cannot certify absence; these commands can:

```sh
git ls-tree -r --name-only v1.0.0 | grep -icE 'study\.(md|pdf|docx)|registration fields'
git ls-tree -r --name-only v1.0.0 | grep -icE '\.(aux|log|out|toc|synctex\.gz|pyc)$|__pycache__|\.tmp_'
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
| Measured at | tag `v1.0.0`, before the deposit |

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

The GitHub release was created on 29 November 2026 and Zenodo archived the tag from it.

| | |
| :---- | :---- |
| Zenodo record | https://zenodo.org/records/24655063 |
| Version DOI (this release) | `10.5281/zenodo.24655063` |
| Concept DOI (all versions) | `10.5281/zenodo.24655062` |
| Registered | 2026-11-29T15:24:50Z |
| State | published, findable, open access |
| Metadata | preprint; issued 2026-11-27; CC BY 4.0; `isDerivedFrom` the tag |
| File | `nueraresearch/Restorage-Drift-v1.0.0.zip`, 1,589,955 bytes |
| File MD5 | `abd0027d9c63f5b28450c7d51c85eaa4` |

Zenodo serves GitHub's own archive of the tag, so the deposited file is the tree this
record inventories, compressed by GitHub: 1,589,955 bytes against the table's 1,850,022
uncompressed. The two figures describe the same files and are not meant to be equal. A
listing of the served archive returns exactly the 22 paths in the table above, so the
inventory can be checked against the deposit as well as against the tag.

The version DOI names this release and is the one to cite; the concept DOI names the
project and resolves to the newest version, which is what a later release is published
under. The record is frozen at `v1.0.0`: later work takes a new version, it does not edit
this one.

## The built artifacts, as deposited

The four binaries in a checkout of the tag are the archived bytes rather than a rebuild. Each
was compared with its member of the served archive on 29 November 2026, after the archive's
own MD5 matched both the record and the table above:

| File | Bytes | SHA-256 |
| :---- | ----: | :---- |
| `Restorage Drift.pdf` | 664,538 | `8a4e25d827a83dbe4437a5582d8c433a79ceebc5ad0820c3605f4a0cc7c8b8c3` |
| `Restorage Drift.docx` | 321,243 | `7294d424ba5c95bc9a1fbeae7bc6bc1b78fe5df93f59404b2a562295044efbb9` |
| `Iterative-Summarization Protocol.pdf` | 273,793 | `1ff9d56bde52936cc33c8a3da6e7b07fbcdeef3a90ded1b8eb7dc43efca6c507` |
| `Iterative-Summarization Protocol.docx` | 31,983 | `e4166932a6c3b35b8e54b669e119fd86eb2cbc8936c789a74f37de657c25b869` |

Reproduce it on a machine holding the archive and a checkout:

```sh
md5sum nueraresearch-Restorage-Drift-v1.0.0.zip    # abd0027d9c63f5b28450c7d51c85eaa4
unzip -p nueraresearch-Restorage-Drift-v1.0.0.zip "*/Restorage Drift.pdf" | sha256sum
sha256sum "Restorage Drift.pdf"
```

`check_thresholds.py` holds each of the four files to its size and digest whenever the check
runs against the released tree, so a rebuilt PDF cannot pass as the deposited one. `build.py`'s
post-build pass is exempt — it passes `--rebuilt` — because there the files are the ones that
build has just written, and the pre-build pass, which runs before anything is replaced, is
where a stale artifact is caught. That is the intent: the table describes the deposit, not the
working tree, and a rebuild changes it rather than matching it.

## What this record does not establish

- Only the four built artifacts are machine-checked against the deposit. The digests above hold
  the two PDFs and two DOCX files to the deposited bytes, and the inventory is checked against
  tag `v1.0.0`; the eighteen text files are compared against the tag alone, so a deposit that
  drifted in those would not fail the build. The archive-wide comparison was made by hand, once,
  and is re-run after any re-deposit.
- The metadata check is static, and the record above is its receipt for `v1.0.0` only. It
  shows the file carried the required fields before the deposit was made; it does not cover
  a later edit to `.zenodo.json` until that edit is itself deposited.
- An archive hash quoted from a dry-run transcript is not the hash GitHub serves, since it
  depends on the archive prefix and file timestamps. Compare the file list and the total.
  The MD5 above is the served file's own checksum, read from the record rather than from a
  dry run, so it is the exception to that caveat rather than an instance of it.
