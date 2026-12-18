# Deposit record

What was checked before this release was deposited, how, and what a reviewer can
re-run. Every figure names the tree it belongs to, so it can be checked against Git
rather than against a page that may have been cached.

## Research artifacts in this record

Version `v1.4.0` carries the theoretical paper, S1, and materials from the related
empirical research programme. The programmes are separate: the empirical studies test a
one-step paired-recovery contrast and do not validate the complete multi-cycle theory.
`RESEARCH-HISTORY.md` is the authoritative trace of datasets, protocols, analyses,
corrections and limits.

Included in the tree at tag `v1.4.0`:

- `Restorage Drift.md`, `.pdf` and `.docx` — the v1.4.0 theoretical manuscript, and
  `Iterative-Summarization Protocol.*` — S1, the proposed direct-validation protocol.
- `review-packs/first-paper-erratum/` — outside-review pack for original paired record
  25252400 and erratum record 25254730, with core reports and all reference source files.
- `review-packs/followup/` — outside-review pack for completed follow-up report
  25349321, including `core/FOLLOWUP-REPORT.md`, `core/pairs.followup.report.json`,
  report metadata, reviewer notes and the theory brief.
- `registration-pack/pairs-v3-replication/` — the nine frozen qwen replication files:
  code, inputs, freeze, draws, analysis, report and run log.

This release also includes `RESEARCH-HISTORY.md`, `EVIDENCE-MAP.md`, `PREDICTION-AUDIT.md`,
`REPRODUCING.md`, the venue-neutral `submission/` package, and `scripts/prediction_audit.py`.

Held in separate Zenodo deposits rather than copied wholesale into this tree:

| Record | Artifact |
| :--- | :--- |
| [25101790](https://zenodo.org/records/25101790) | Screening phase: real-stratum pack and confirmatory re-screen (15 files). |
| [25252400](https://zenodo.org/records/25252400) | Original paired screen `pairs-v3` (10 files); affected numbers withdrawn by 25254730. |
| [25254730](https://zenodo.org/records/25254730) | Erratum (16 files): corrected rescore, label corrections, correction note and manifests. |
| [25257889](https://zenodo.org/records/25257889) | Frozen corrected follow-up design (11 files), deposited before new kept draws. |
| [25349321](https://zenodo.org/records/25349321) | Completed follow-up report (11 files): full raw/work data, report, freeze and code. |
| [25386527](https://zenodo.org/records/25386527) | Revised v1.3.1 preprint (4 files): Markdown, PDF, DOCX and theory brief. |
| [25247102](https://zenodo.org/records/25247102) | Last repository deposit (`v1.3.0`, one archive file). |

Tag-only tag (not deposited): `v1.3.1` — aligned the paper with preprint record 25386527;
it has no GitHub release and no Zenodo repository archive. The previous repository deposit
is `v1.3.0`.

The full `openai/gpt-oss-120b` follow-up raw/work data and frozen design, the
item-construction working packs, the S1 Stage 1 package, and the exploratory
analysis inputs remain outside the `v1.4.0` tag under `registration-pack/` and are
available in the records or working files named in `RESEARCH-HISTORY.md`.

## The source archive

Zenodo archives a release's Git tree: the tracked files at the tag, without `.git` and
without anything untracked or ignored. This release's tree is **100 files,
3,567,887 bytes**:

| File | Bytes | SHA-256 |
| :---- | ----: | :---- |
| `.gitattributes` | 114 | `95c07fd72d298e7f3cc311f360dda0095f4ebda1832749c2db46fe7cd53b84a6` |
| `.gitignore` | 474 | `9d11f25fe027ba4e443c67e01b2262a25fd09767a2afbfff73622521b84e0c83` |
| `.zenodo.json` | 4,158 | `e9870af4a617ccfb7ecf327ae6bc052d594d3b184704bd23fb1c1981aa5397f4` |
| `BUILDING.md` | 3,583 | `dce3a0b1adadeb3f630cb2cac12f3fa87cc43beacda9c9fcc16bed225b742e5b` |
| `CHANGELOG.md` | 78,503 | `baf9b928326727515d758c0d9d8bd43efa5a506e1ab54720f1bc984fe03c0ec8` |
| `DECISIONS.md` | 9,313 | `afcc7dc6547565813a2c6c95d1011415973ce77d49f0dffa9e35e44ca56c26c6` |
| `DEPOSIT.md` | 29,073 | — |
| `EVIDENCE-MAP.md` | 16,692 | `4e4d8eb54d8aac118aab0d877bea9ff3a6af29c61ee3b7a71e4c067732554e11` |
| `Iterative-Summarization Protocol.docx` | 41,455 | `10661be93b1ff3c02f608cf12ee158308f28d759a6eee30859a686d4ea3b5dd0` |
| `Iterative-Summarization Protocol.md` | 65,133 | `bddde524906521c3a95e7af71daa6d51471c6b9696cb20c05c605ae1f39fccb8` |
| `Iterative-Summarization Protocol.pdf` | 278,213 | `d3789eb1302a30a66471563051a5317954441a3dea281387322a2ed47b7a0924` |
| `LICENSE` | 3,009 | `055acf7e446bf36a3aa4d001cccdb350cb03dec1879de39686faaeed5161bed2` |
| `PREDICTION-AUDIT.md` | 27,773 | `da50226c62f6a509b45025bf25645bf70afa7f23f51e13268d39db61aeae5330` |
| `README.md` | 23,036 | `45e4bacc13d3dff436af500169c3b77b974d168d6f1b9e6c2ddc2373ae47d2c1` |
| `RELEASE_NOTES.md` | 22,523 | `c21195f88b45ebe7d21a756a7ff1b2015a6474b88b4812df60aca0fc86ae7a1f` |
| `RELEASING.md` | 6,953 | `13f9e1df4e12c16fbca5cab1ccc2b951d89935ec4c804eb224646c8b93ef3010` |
| `REPRODUCING.md` | 14,114 | `4d8247b25878fb479f1a1db377a596d20d0a2d80d85554ed56a9c192923f5862` |
| `RESEARCH-HISTORY.md` | 39,861 | `65e644a90e137dafa90d50033f39bc0bf185ea216cf6c8a51d06cb2acf276b3a` |
| `Restorage Drift.docx` | 331,204 | `6f6cf1ebbb6abdb8ed3e7852117e34437aee7e39acac0f7f1d2d9544a83abe63` |
| `Restorage Drift.md` | 70,402 | `156c2372baa741b6b3cf89af653426ab433842d7b9b3d7e273faf11d6f0e30b3` |
| `Restorage Drift.pdf` | 660,845 | `820cba81187f7195340b874f29b187cd62b72bdafcab59c629af85b5f35641c3` |
| `build.py` | 11,591 | `919c456164e61b44683bbfe8e48f5e252c788a14be61b2d77954f1c091523f10` |
| `check_thresholds.py` | 113,295 | `ba14756cf0ce54977ccb7a795b7b2da4139fcd681404f7f62815340e6aba816c` |
| `fig-header.tex` | 200 | `ae7a1117341dda5f45d2bc8c81b400afc9f0f9716598d2c08d5924fbeb97420f` |
| `figures/fig1-cycle.png` | 116,678 | `bf577138d0a255c194eee2fbed22071d0e45016688389dc8b66ecceeef247397` |
| `figures/fig2-drift.png` | 190,526 | `0e081be4b901d6768395b52d2b21e83604f21c6401f2a3967f766bedc0b562c1` |
| `figures/make_figures.py` | 12,184 | `0385928b54f87c100805dabfa0c5ebfd73dd4771ba28d5a66c488821c4b2d211` |
| `make_docx.py` | 7,829 | `da46066aabd2f9396aa38ad6c9eee4ac9bb26a9867f6c357d64fcbcd44f3f98e` |
| `registration-pack/pairs-v3-replication/analyse_replication.py` | 9,715 | `8fbfd6bf16ec2cae4fa784ecf3f59837a28570efacc678adce121c86aac6106d` |
| `registration-pack/pairs-v3-replication/items.qwen.replication.jsonl` | 11,377 | `62b1edf755ebf84e6bf6f14c0e8f9361687864360644b513e3b45dfdcd6a087f` |
| `registration-pack/pairs-v3-replication/make_replication.py` | 4,741 | `0f051f16c1c5e7d645e3896aad7c85b3ee5eb7ab39a865e6100e0bb10ef099d9` |
| `registration-pack/pairs-v3-replication/replication.freeze.json` | 3,102 | `863091f28f1c03f290d5dcae4604e336a8fb0be7fc2c66daa36f950c3efe32ac` |
| `registration-pack/pairs-v3-replication/replication.raw.jsonl` | 48,004 | `54852a0c4ae92e1b4944c5ccde7e2cfc30e31373f661fda0295691c19263f5da` |
| `registration-pack/pairs-v3-replication/replication.report.json` | 9,544 | `e6d5399bbc323c03fe81e4750e935239b456f7b2453199dec5027a3cd61b42e6` |
| `registration-pack/pairs-v3-replication/replication.work.json` | 9,973 | `299d8124c02f533b30a25967d2919095359bf1ada073a5ef4e5f60b05f8e3bce` |
| `registration-pack/pairs-v3-replication/run_sequential.log` | 16,298 | `01bc947ea9b504225871d107c02c5548e6e7214a670f4b34119f9feb6f758d15` |
| `registration-pack/pairs-v3-replication/run_sequential.py` | 6,303 | `6ca5ce1d7f0e49a214444f613591d18fcacbc1d7093b86ae10d1daf5064fd3d6` |
| `release.py` | 33,841 | `05ea04dfadfeab2189c11aac72e8beacd07dde72fb27c5b9e35d7303502bab8b` |
| `review-packs/README.md` | 498 | `33cf8f13bbb079e40b7719de339e95321b062a8933ff703ffbd7dcc6efe182d4` |
| `review-packs/first-paper-erratum/PACK-MANIFEST.json` | 7,683 | `145ba3c16d48c06168c90dc9e7e56df70666ae246134b823611215b8f3e53a05` |
| `review-packs/first-paper-erratum/README.md` | 3,314 | `5d7ad62b2c05ee9699e566423b18c8be9d7779951a612b79d611999c760bcd30` |
| `review-packs/first-paper-erratum/core/CORRECTION-NOTE.md` | 6,700 | `4e0fd7195da59cbfc516c69b24bb64937a4e71b39f9b7074b0bb90a75aa2ba87` |
| `review-packs/first-paper-erratum/core/OUTSIDE-REVIEW-CHECKLIST.md` | 2,707 | `bdce39a6e827b51ce61d0042a0436d2be33e33adc82c57b92718e020167cff95` |
| `review-packs/first-paper-erratum/core/OUTSIDE-REVIEW-INVITATION.md` | 2,525 | `aa8e12ca0e6797a21ac08011a892dbdd2644095e251e7521c4c7146abb8eb031` |
| `review-packs/first-paper-erratum/core/REVIEW-BRIEF.md` | 3,241 | `1a675c7a5557627b6794eff2e4b15173e753adc4dd1584b65d9e4f1087766da5` |
| `review-packs/first-paper-erratum/core/pairs.v3.corrected.report.json` | 48,575 | `d8f9d710498609482eb1bbaac8ea531afead64ef9821cd4486a9494500f7e5bc` |
| `review-packs/first-paper-erratum/core/pairs.v3.report.json` | 22,301 | `1e0000e1684b8c531a34062d7acf5b2d70a2ea92d0b72312b204c9363b0e6289` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/CORRECTION-NOTE.md` | 6,271 | `ab5d66f33e4a19fb27b196769692657c3c6b9fc5c970b3aa52ee098cd12e0223` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/MANIFEST.json` | 6,709 | `ec53752b44d881d10bcc81da1ad6538fc49dec2a2f694678d95e1c5dd4c7ad32` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/MANIFEST.sha256` | 80 | `b74efb1ebc2b76cebdd418cf37d0954644804a4e46139755845d578661a44041` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/analyse_pairs.py` | 7,806 | `29d7e6b3ce508ef9482843726bce7935416c976ec9efd8a45984572e57f5c3c5` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/items.pairs.v3.jsonl` | 114,173 | `fc4b3a2a60f866750837b7ffa29ab1fd0ea8beb85e5b6099dff8cc18d459e1a3` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/items.pairs.v3.manifest.json` | 771 | `6e0fcafec5c2a72199d324e7752f870f1dab16eebfef14ae74ac1ba4ae7b13d2` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/make_pairs_set.py` | 9,256 | `bb4c3db034085a2a50922d4eaf5a5aa00490e8e6f61cc6e16dd957cf11395cf3` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/pairs.v3.freeze.json` | 1,784 | `e812f5752950c1944ae45362726d6e31ab22eec2eb52157d2bb6876e3a4f1e1e` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/pairs.v3.label-corrections.json` | 9,831 | `ebb8f57fe8762ae2dfdcd03bc0ab8d70e4924ca6c2e702206a7e30f92084c601` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/pairs.v3.raw.jsonl` | 266,360 | `c18271e5356e9dd3a91adfc45136c6432366677f09bd0b8a6a56613a2a2bcc70` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/pairs.v3.report.json` | 22,301 | `1e0000e1684b8c531a34062d7acf5b2d70a2ea92d0b72312b204c9363b0e6289` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/pairs.v3.work.json` | 51,808 | `73eab5a885c0d3ae638e9e9e7eb621f05771dbbf1645ecdf37573a56d86be825` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/register_pairs.py` | 3,644 | `4821b27dd613eb434be5194170f6b9d04e629367db3821bffe4ea2451739fae3` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/rescore_pairs_v3.py` | 11,362 | `d0d31c0433289a38170c0ed4e66d36bcf6bac31b7ead55843e06eafbd84f8b82` |
| `review-packs/first-paper-erratum/reference/erratum-25254730/run_pairs.py` | 8,166 | `53c5ba2b1fe9db2336cb4b7501e26110b521ecad846b4e9e154d664a7d41c547` |
| `review-packs/first-paper-erratum/reference/original-record-25252400/analyse_pairs.py` | 7,806 | `29d7e6b3ce508ef9482843726bce7935416c976ec9efd8a45984572e57f5c3c5` |
| `review-packs/first-paper-erratum/reference/original-record-25252400/items.pairs.v3.jsonl` | 114,173 | `fc4b3a2a60f866750837b7ffa29ab1fd0ea8beb85e5b6099dff8cc18d459e1a3` |
| `review-packs/first-paper-erratum/reference/original-record-25252400/items.pairs.v3.manifest.json` | 771 | `6e0fcafec5c2a72199d324e7752f870f1dab16eebfef14ae74ac1ba4ae7b13d2` |
| `review-packs/first-paper-erratum/reference/original-record-25252400/make_pairs_set.py` | 8,562 | `3f45b593da88d5538700cface5eb97e52da779b6b90c56c8ae1a3546dabc231d` |
| `review-packs/first-paper-erratum/reference/original-record-25252400/pairs.v3.freeze.json` | 1,784 | `e812f5752950c1944ae45362726d6e31ab22eec2eb52157d2bb6876e3a4f1e1e` |
| `review-packs/first-paper-erratum/reference/original-record-25252400/pairs.v3.raw.jsonl` | 266,360 | `c18271e5356e9dd3a91adfc45136c6432366677f09bd0b8a6a56613a2a2bcc70` |
| `review-packs/first-paper-erratum/reference/original-record-25252400/pairs.v3.work.json` | 51,808 | `73eab5a885c0d3ae638e9e9e7eb621f05771dbbf1645ecdf37573a56d86be825` |
| `review-packs/first-paper-erratum/reference/original-record-25252400/register_pairs.py` | 3,644 | `4821b27dd613eb434be5194170f6b9d04e629367db3821bffe4ea2451739fae3` |
| `review-packs/first-paper-erratum/reference/original-record-25252400/run_pairs.py` | 8,166 | `53c5ba2b1fe9db2336cb4b7501e26110b521ecad846b4e9e154d664a7d41c547` |
| `review-packs/followup/EMAIL-SEND-LOG.md` | 2,682 | `161578caeb5bc6699383c981148201887c7b6eef7cee4f1f44177748bfd54a99` |
| `review-packs/followup/FOLLOWUP-DECISION.md` | 468 | `f0a508b6ffa27a8afcf34544b3d7a526a9dd95ba0cebc9d2e818a7c60200114a` |
| `review-packs/followup/IDENTIFICATION-LIMIT.md` | 3,851 | `bcf9078c8fec1e7cfca9b34158bdc0a42b1bfeec4e67e3a45fae7871ff977009` |
| `review-packs/followup/LATER-REVIEWER-NOTE.md` | 874 | `434eed2446e8f1569d10a658cefa1bdd4ccc945ad5f5e68bc981d990f35882ae` |
| `review-packs/followup/NEW-REVIEWERS-20.md` | 7,239 | `728817bc0f8b85fc70892a8e52abdcf8ffd8026935f3c570727e2648939a528a` |
| `review-packs/followup/OPEN-CHAIN-DATA.md` | 1,720 | `4b0cc08b788745e24b328795bc31cc6bce1f442afd5e767b7f9bf022ec56983c` |
| `review-packs/followup/OUTSIDE-REVIEW-CHECKLIST.md` | 2,870 | `a295865e869d4c496d96f492dd8b4657439b5fed33dfddf1a8414df6228731f7` |
| `review-packs/followup/OUTSIDE-REVIEW-INVITATION.md` | 1,532 | `b86b5da039f34ef513daa68518448d78352001faf9dfdd7bb0c28c67ac16a4de` |
| `review-packs/followup/PREPRINT.md` | 1,149 | `1409160895394161310abd7f9b24fd2768a259b26ca1d0b11f528ef90cfd87c2` |
| `review-packs/followup/README.md` | 2,495 | `0fbe7a3e342e07358329c64d78e39d204b7c15b64e828a2ee197a136fdccdec7` |
| `review-packs/followup/RELAX-ASSUMPTIONS.md` | 3,141 | `e7a1872c4986bbdd63ace6d40331279de45a9a83ba3f25c8fbed5d7e8df033c0` |
| `review-packs/followup/REPLICATION-QWEN.md` | 2,336 | `5cd5e186e910840567f835d563cdf43baa8b1d0f2bb0ac34f95b06a1ac4e5c13` |
| `review-packs/followup/REVIEWER-REPLIES.md` | 1,099 | `da7219c65cbe388c5cdee57603760f0893414aa8f91351d50e957b100229148b` |
| `review-packs/followup/THEORY-BRIEF.md` | 1,507 | `191023606d0661fb3b4f28bc1143720104923c7a0c063534c8ef1da2cc7592ff` |
| `review-packs/followup/THEORY-PAPER-REVISION.md` | 827 | `961c3339231b36b4f80d45dda58781734a007af61e016434017f2024666267fb` |
| `review-packs/followup/UNUSED-PAIRED-DATA.md` | 2,279 | `ea3dfaf4a18f79d7adc5e64ae9025aedc7dc24888426d06c4b0ba5eeb9269adb` |
| `review-packs/followup/build_emails.py` | 5,877 | `9668455d1b66827200052daea7719ba584cfec6ee0aa584ad1b29f8b60a34e92` |
| `review-packs/followup/core/FOLLOWUP-REPORT.md` | 9,296 | `9f1d4e2f5027776a71cdce5662785ace46dadd92b391dff2fcbce0b8be1c39a4` |
| `review-packs/followup/core/followup.report.metadata.json` | 4,644 | `1ff283ff0e3020e471ca5a1fd40190739997e103a4e63eed0ae5fd3e9c3e82e0` |
| `review-packs/followup/core/pairs.followup.report.json` | 26,723 | `97e9f6cbca4fad4d8c29a819438643de90bda82bbcfec291e56c7983e7b01c32` |
| `scripts/check-author.py` | 2,122 | `40c1654d4443db8d2b20dfdad377d874b9a25b93f3586aa04ca1982699da8a8f` |
| `scripts/prediction_audit.py` | 5,229 | `d711b01eec56a8eedf4d33b89a46b566632ccb2852850b2c7254b2288e2bb590` |
| `simulation.py` | 14,041 | `217a96e5c724b83df543d45a9dc3398e22805395f99ffb28d01e6190ae5394e7` |
| `submission/ABSTRACT-KEYWORDS-DECLARATIONS.md` | 8,576 | `9d1cad5da947a54a7c92a319fae74841206d9def81a9ee54a9db39c1369892fa` |
| `submission/COVER-LETTER.md` | 3,197 | `739baaa7e32c9744b880e570a60642ccdb8e80fbbe18ed52ea74a9482bd2b1a8` |
| `submission/README.md` | 3,042 | `53675fc43c79c71c4ca9707f06cba6bc5a1ae90e462b3839955fb5013a3ff2e3` |
| `submission/SUBMISSION-CHECKLIST.md` | 5,967 | `c903cd3bcb8a16bde17cb651e0c6bef0c5492241dbea4882dafb7600082a4d50` |
| `tests/mutation_check.py` | 28,622 | `91922d13e7da2ed6df7efa60aad90c94ab0974e324e2cc5195fb98bc39d143d9` |
| `tests/rehearsal_guard.py` | 1,910 | `28d5361671f79e1a37f35df65873778d83ef15ef483cc72900b13be83eb230d1` |
| **Total** | **3,567,887** | |

Reproduce the count and the total:

```sh
git ls-tree -r --long v1.4.0 | awk '{n++; s+=$4} END {print n, s}'
```

Each row's SHA-256 is the digest of that file as served in the archive, so the table is a
manifest of the deposit and not only a byte count. `check_thresholds.py` hashes every file at tag `v1.4.0` and compares it with its row, which needs no network; `python
check_thresholds.py --archive` adds the served file itself, checking its MD5 against the
record's and comparing all 100 members with these same rows. A clone that does not hold the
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
`--inventory v1.4.0` prints the same block, `--verify` holds a pasted copy to the tag
before anything moves, and the plain checker prints `archive: 100 members match v1.4.0`.

For a new deposit the inventory is not written by hand. `python release.py prep --version X`
builds the tree, turns the staged index into a tree object with `git write-tree`, and emits the
block above from that object — no provisional tag, no amend, no tag move. Its own row is solved
to a fixed point, and `release.py tag` then commits, tags and runs this checker at the tag.
`--inventory v1.4.0 --verify` still answers the same question by hand, by pasting the block into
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

## What is included and what stays out

The `v1.4.0` tag includes the research artifacts listed above. The remaining
`registration-pack/` working material stays outside the tag even though `.gitignore` also
lists `registration-pack/`: the qwen replication folder was force-added, so ignore rules do
not decide what is tracked. Outside the tag are the full gpt-oss paired and follow-up
raw/work data and frozen designs (held in Zenodo records 25101790, 25252400, 25254730,
25257889 and 25349321), the item-construction and future-protocol working packs, the
human-study design (`Human Restorage Study.md`, `.pdf`, `.docx`), the preregistration draft
(`Registration Fields Draft.md`), and build intermediates (`*.aux`, `*.log`, `*.out`,
`*.toc`, `*.synctex.gz`, `*.pyc`, `__pycache__/`, `.tmp_*`).

Check the exclusion against the Git index, not only against ignore rules. A `.gitignore`
entry says nothing about whether a file was committed before the rule was added, so it
cannot certify absence:

```sh
git ls-tree -r --name-only v1.4.0 | grep -E '^registration-pack/'
git ls-tree -r --name-only v1.4.0 | grep -icE 'study\.(md|pdf|docx)|registration fields'
git ls-tree -r --name-only v1.4.0 | grep -icE '\.(aux|log|out|toc|synctex\.gz|pyc)$|__pycache__|\.tmp_'
```

The first command lists only the nine files under `registration-pack/pairs-v3-replication/`;
the next two return `0`. Ignored working material is absent from the index.
`RESEARCH-HISTORY.md` is included in the tag inventory below.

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

This tree is `v1.4.0`; the deposit it comes from is `v1.3.0`, record 25247102, whose members are byte-identical to the files at the `v1.3.0` tag. The `v1.3.1` tag aligned the paper with preprint record 25386527 but has no GitHub release and no Zenodo repository archive. This release (`v1.4.0`) includes the empirical-status and theoretical-scope corrections, the prediction audit, evidence map, reproduction guide and submission package described in `CHANGELOG.md`; its rebuilt paper is 9,945 words / 22 pp and S1 is 11,251 words / 17 pp. Earlier deposits, including `v1.3.0`, `v1.2.12`, `v1.2.11`, and the first deposit `v1.0.0`, are frozen at their own DOIs.

| | |
| :---- | :---- |
| Zenodo record | https://zenodo.org/records/25247102 |
| Version DOI (v1.3.0) | `10.5281/zenodo.25247102` |
| Concept DOI (all versions) | `10.5281/zenodo.24655062` |
| Registered | 2026-12-15T16:42:06Z |
| State | published, findable, open access |
| File | `nueraresearch/Restorage-Drift-v1.3.0.zip`, 1,718,761 bytes |
| File MD5 | `6e445d164bbddd1977c9b78754d85bad` |

`--archive` reads the record URL, the served file's name and its MD5 from this file, so it
downloads the `v1.3.0` archive, checks that MD5 against the record, and then holds the archive
to the `DEPOSIT.md` it carries: every member against the row beside it, its self row against
its own size, and its `Total` against the sum of those rows. Only then are that manifest and
this one compared. Because the archive is the `v1.3.0` deposit, the two manifests are expected
to agree member for member: a member whose row differs is reported as newer than the deposit,
the rest must match byte for byte, and a member whose bytes differ while its row does not is a
contradiction and fails, because nothing declares it. No separate
list is kept, so a post-deposit edit costs its row and nothing else. The version DOI names a
release and is the one to cite; the concept DOI names the project and resolves to the newest
version. A published version is not edited: `v1.2.10` keeps its DOI and its bytes.

## The built artifacts, as built for this version

The four binaries below are the `v1.4.0` builds, made from the Markdown at that tag;
`python build.py` and `python make_docx.py` reproduce them byte for byte from a clean clone of
the tag.

| File | Bytes | SHA-256 |
| :---- | ----: | :---- |
| `Restorage Drift.pdf` | 660,845 | `820cba81187f7195340b874f29b187cd62b72bdafcab59c629af85b5f35641c3` |
| `Restorage Drift.docx` | 331,204 | `6f6cf1ebbb6abdb8ed3e7852117e34437aee7e39acac0f7f1d2d9544a83abe63` |
| `Iterative-Summarization Protocol.pdf` | 278,213 | `d3789eb1302a30a66471563051a5317954441a3dea281387322a2ed47b7a0924` |
| `Iterative-Summarization Protocol.docx` | 41,455 | `10661be93b1ff3c02f608cf12ee158308f28d759a6eee30859a686d4ea3b5dd0` |

`check_thresholds.py` holds each of the four files to its size and digest on every plain run,
which is the check to make at the tag. A build's own passes use `--build` and skip that
comparison, along with the inventory and the tag: a tree being prepared for a release has no
tag yet, and the binaries it is about to write are not the deposit's. For `v1.0.0`
the four members of the served archive were compared with the checkout and matched the digests
its own `DEPOSIT.md` records; those bytes belong to the frozen record, not to this table.

## What this record does not establish

- The empirical status is narrower than the full theory: related paired-recovery studies
  exist and a corrected follow-up is confirmatory for its frozen one-step contrast, but no
  chain under S1 has been run and the complete multi-cycle mechanism is not established.
  See `RESEARCH-HISTORY.md`.
- The whole tree is machine-checked against the tag, not against a deposit. All 100 files are
  held to the digests above against tag `v1.4.0` on every run, and the four binaries are
  additionally held from the working tree. A checkout without the tag fails the check rather
  than skipping it: `git fetch --tags` is the fix, and `--no-archive` the deliberate opt-out
  for a tree that carries no tags. `--archive` reads the `v1.3.0` deposit and holds it to the
  manifest it carries before comparing that manifest with this tree's, so a member whose row
  moved is reported as newer and a member whose bytes moved without its row is a contradiction
  and fails.
- The metadata check is static, and the record above is its receipt for `v1.3.0` only. It
  shows the file carried the required fields before the deposit was made; it does not cover
  a later edit to `.zenodo.json` until that edit is itself deposited.
- An archive hash quoted from a dry-run transcript is not the hash GitHub serves, since it
  depends on the archive prefix and file timestamps. Compare the file list and the total.
  The MD5 above is the served file's own checksum, read from the record rather than from a
  dry run, so it is the exception to that caveat rather than an instance of it.
