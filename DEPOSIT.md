# Deposit record

What was checked before this release was deposited, how, and what a reviewer can
re-run. Every figure names the tree it belongs to, so it can be checked against Git
rather than against a page that may have been cached.

## Research artifacts in this record

The unreleased `v1.4.1` audit-branch candidate carries the theoretical paper, S1, and
materials from the related empirical research programme. The programmes are separate: the
empirical studies test a one-step paired-recovery contrast and do not validate the complete
multi-cycle theory. `RESEARCH-HISTORY.md` is the authoritative trace of datasets, protocols,
analyses, corrections and limits.

Included in the audit-branch candidate tree:

- `Restorage Drift.md`, `.pdf` and `.docx` — the v1.4.1 theoretical manuscript, and
  `Iterative-Summarization Protocol.*` — S1, the proposed direct-validation protocol.
- `Item-Construction Standard.md` — auditable item-construction rules, added in the
  v1.4.1 audit revision.
- `scripts/null_calibration.py` — reproducible provisional paired-design null
  calibrations for Predictions 1, 5a, 5b, 7 and 9; none is frozen or established.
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
| [25395765](https://zenodo.org/records/25395765) | Repository release archive (`v1.4.0`, one archive file). |
| [25247102](https://zenodo.org/records/25247102) | Earlier repository deposit (`v1.3.0`, one archive file). |

Tag-only tag (not deposited): `v1.3.1` — aligned the paper with preprint record 25386527;
it has no GitHub release and no Zenodo repository archive. The previous repository deposit
is `v1.4.0`, record 25395765.

The full `openai/gpt-oss-120b` follow-up raw/work data and frozen design, the
item-construction working packs, the S1 Stage 1 package, and the exploratory
analysis inputs remain outside the candidate tree under `registration-pack/` and are
available in the records or working files named in `RESEARCH-HISTORY.md`.

## The source archive

Zenodo archives a release's Git tree: the tracked files at the tag, without `.git` and
without anything untracked or ignored.

**Candidate inventory, not a tagged release.** This `DEPOSIT.md` describes the unreleased
`audit/v1.5.0-integrity-gate` candidate tree. No `v1.4.1` or `v1.5.0` tag exists in this
repository, and this inventory has not been deposited. The last frozen release is `v1.4.0`
(tag `v1.4.0`, 100 files, Zenodo record 25395765). The candidate inventory below was
generated from the audit-branch tree at `HEAD` with the release-preparation inventory
mechanism; `release.py prep --version 1.5.0` will regenerate it from the future release
tree, and `release.py tag` will create and verify the tag. Do not cite this candidate as a
deposit. `check_thresholds.py --build` skips the inventory, tag and artifact-digest checks;
a plain run on this branch checks the candidate tree at `HEAD`, not a tag.

The audit-branch candidate tree at `HEAD` is **113 files,
3,873,965 bytes**:

| File | Bytes | SHA-256 |
| :---- | ----: | :---- |
| `.gitattributes` | 114 | `95c07fd72d298e7f3cc311f360dda0095f4ebda1832749c2db46fe7cd53b84a6` |
| `.gitignore` | 474 | `9d11f25fe027ba4e443c67e01b2262a25fd09767a2afbfff73622521b84e0c83` |
| `.zenodo.json` | 4,470 | `8ee49706bcd1d94470b5c1e78d0e692d2d254aa77d03657353708b8b08ede01a` |
| `BASELINE-ABLATION-RESULTS.md` | 19,196 | `4b1b040c87faf71f2f87a14215e8590b66d00f85308298e120ffdccdc7f2a5ed` |
| `BUILDING.md` | 3,583 | `dce3a0b1adadeb3f630cb2cac12f3fa87cc43beacda9c9fcc16bed225b742e5b` |
| `CHANGELOG.md` | 85,354 | `d6ed8ca4252d69cceb010eb2accef6d3d55c9cc778a7a0eadeb5db7a02a3d2fb` |
| `CLAIM-REGISTER.md` | 15,585 | `ee835ce432bc8fffd6c7941654716597c0267c9f4e36b06185bdf390311d7b37` |
| `DECISIONS.md` | 9,313 | `afcc7dc6547565813a2c6c95d1011415973ce77d49f0dffa9e35e44ca56c26c6` |
| `DEPOSIT.md` | 33,941 | — |
| `EVIDENCE-MAP.md` | 17,217 | `973bf3d297063fab6a810403e6443cc4b9e44c8213913dd43037aac37376d984` |
| `FORMAL-BASELINE-COMPARISON.md` | 18,167 | `4c7da1e48884fbd98678fdedacc1e535f8ddb846047bce35d1d5e351feb92669` |
| `Item-Construction Standard.md` | 12,607 | `e9cef2c776cd5fccac1ef165fcaca0f9601d87d837837171e85383b4660a4288` |
| `Iterative-Summarization Protocol.docx` | 50,149 | `45bdee410246751d4043f971599b7479fbcccec621d1f8f63e3c6fcfba54ecb5` |
| `Iterative-Summarization Protocol.md` | 85,717 | `61f81236e041397575dc5cc7febf4e39685f19916273afd5eb0681f9010d0299` |
| `Iterative-Summarization Protocol.pdf` | 302,433 | `644271371ec12e3f8d72fc5190fa43ab87f12aedf368b927d44d2dcb9d1654fc` |
| `LICENSE` | 3,009 | `055acf7e446bf36a3aa4d001cccdb350cb03dec1879de39686faaeed5161bed2` |
| `PREDICTION-AUDIT.md` | 36,748 | `8fb0bb00e9d7e472e0c99daa347f1561ac0bc706a1b2ddeb9f669d75bbc441db` |
| `PROPOSITION-4-MATHEMATICAL-AUDIT.md` | 10,727 | `4c1d677611ced4abdd71778dfacea93fa41cc22a6524f4e22c0aa547f2265679` |
| `README.md` | 24,425 | `b66d2e492581eda66090649a9a8d5325629bd0d2e0672a5fa0be5c6976159a95` |
| `RELEASE_NOTES.md` | 24,725 | `6229326a68471cc610aa4024ebf1fc31504179eed851b1558238190d0850042a` |
| `RELEASING.md` | 6,953 | `13f9e1df4e12c16fbca5cab1ccc2b951d89935ec4c804eb224646c8b93ef3010` |
| `REPRODUCING.md` | 15,360 | `2add87888f59f4e992cbd473d4700026f6d3df5909cfd9711b541e604a6035ac` |
| `RESEARCH-HISTORY.md` | 43,849 | `f2a1a6b094dac94ad6eb5f44b44c96a6264f7b4d05fd326d84afd48ba2b08781` |
| `Restorage Drift.docx` | 331,518 | `ca7d47c7116c591cb24ba9dc31ff11abd4b0f48f6552d36a7a235c9e3939cb1a` |
| `Restorage Drift.md` | 71,449 | `73202e92caaf93c48f74e70a6b69643cd137582e24ca872d73f018d5c480ecc5` |
| `Restorage Drift.pdf` | 663,233 | `776400110cb600f3418e7030361abf814e7bb3fbcdedf1a20f053964279be387` |
| `SEMANTIC-COMPRESSION-COMPARATOR.md` | 15,397 | `f82794e8c72e7ef609667b20ec3aa46eacc2d634920c5a3050745793cbca9f12` |
| `THEORETICAL-DIFFERENTIATION-AUDIT.md` | 41,139 | `b6da2bceeb2963e4d3d00247ddf66a5996dbdfe1b9845de8e62fea4d9169697d` |
| `V1.4.1-ADVERSARIAL-AUDIT.md` | 25,932 | `f5543e24c6ed0a026c122dab6b7b1a9b2b2fc282072b76e0bedf5e24c93e1ba2` |
| `baseline_experiments.py` | 26,189 | `3ff57cf005001abe409393ddf43900ec5db4fc821472c22ce750f60291b67484` |
| `build.py` | 11,591 | `919c456164e61b44683bbfe8e48f5e252c788a14be61b2d77954f1c091523f10` |
| `check_thresholds.py` | 117,557 | `96af289994b7d17ec4479c454f52b4b2178cbb805486d94871fa24146ed0766f` |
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
| `release.py` | 34,164 | `b1c334d2677bf0925236b748b205d121dde9b2c2066b193d403e8fcaf24ebe9e` |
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
| `scripts/null_calibration.py` | 9,652 | `5586aada85ae65581f11aab7ce91df72ff1d53cd333c05936b5adc10f6339336` |
| `scripts/prediction_audit.py` | 5,869 | `d8b5f3ebfd75dd165352d8a7f783879bbf6233db9eaf29c0c676b4290e51bdd6` |
| `semantic_compression_comparator.py` | 5,588 | `8ffdbcb14786d24bcffe2cd1a429a9e39b51a7b829ddc2ec8e7bff79d5778d11` |
| `simulation.py` | 14,210 | `1c9873ec19192c0af2c4257ce85e7b95e3f71e40e435fa806a7d9054b1944d73` |
| `submission/ABSTRACT-KEYWORDS-DECLARATIONS.md` | 9,174 | `f769916051735d4482978634c2edf68d0b304fa990781a29b4232abc883d41c6` |
| `submission/COVER-LETTER.md` | 3,197 | `739baaa7e32c9744b880e570a60642ccdb8e80fbbe18ed52ea74a9482bd2b1a8` |
| `submission/README.md` | 3,288 | `dc68c2311fd8b85b9b8a8dbf8464d0db1cd24eb957342a440137be4f8c38322a` |
| `submission/SUBMISSION-CHECKLIST.md` | 5,967 | `6a452285ac7f9152243bc6f05800f426ddf54674198d3c76f5f1b188874ac917` |
| `tests/mutation_check.py` | 28,622 | `91922d13e7da2ed6df7efa60aad90c94ab0974e324e2cc5195fb98bc39d143d9` |
| `tests/proposition4_regression.py` | 10,258 | `d152049ab51d81884b215a68807bf1a609292c07f379926cd591053e4a7f6948` |
| `tests/rehearsal_guard.py` | 1,910 | `28d5361671f79e1a37f35df65873778d83ef15ef483cc72900b13be83eb230d1` |
| `tests/test_semantic_compression_comparator.py` | 1,800 | `506a4379f9bca7690a4502d6b1bb3f6b35a21a18431b3cdfd8a91b6f9d95b9f1` |
| **Total** | **3,873,965** | |

Reproduce the count and the total:

```sh
git ls-tree -r --long HEAD | awk '{n++; s+=$4} END {print n, s}'
```

On the audit-branch tip; after a release tag is created, replace `HEAD` with that tag. Each
row's SHA-256 is the digest of that file in the candidate tree, so the table is a candidate
manifest and not a byte count for a deposit. `check_thresholds.py` hashes every candidate
file against its row, which needs no network; `python check_thresholds.py --archive` adds
the served record file itself, checking its MD5 against the record's and comparing the
served `v1.4.0` archive's 100 members with these rows. At a release tag, the plain checker
fails if the tag is absent instead of passing without a comparison; `--no-archive` is the
explicit way to skip that comparison on a checkout that carries no tags by design.

One row has no digest. `DEPOSIT.md`'s own row carries its byte count and `—`, because a file
cannot contain its own SHA-256; `check_archive` verifies that row's size and requires the
placeholder, so a self-digest cannot be recorded by mistake. That count is also the only value
in the table that depends on the table: writing it changes the file's length, so it is iterated
to a fixed point — `--inventory` solves it against the working file, and by hand it is a write,
a commit and a measurement per pass — until the row and the tag agree.

The table above was generated from the staged candidate tree: every other row was read
from the tree, and this file's own row was solved to its fixed point against it, so the row and
the candidate tree agree as written. No tag exists yet. On a clean checkout of this branch,
the plain checker compares the candidate inventory with `HEAD`; once a future tree is committed
and tagged, `--inventory <tag>` prints the same block, `--verify` holds a pasted copy to the tag
before anything moves, and the plain checker prints `archive: N members match <tag>`.

For a new deposit the inventory is not written by hand. `python release.py prep --version X`
builds the tree, turns the staged index into a tree object with `git write-tree`, and emits the
block above from that object — no provisional tag, no amend, no tag move. Its own row is solved
to a fixed point, and `release.py tag` then commits, tags and runs this checker at the tag.
`--inventory <tag> --verify` still answers the same question by hand, by pasting the block into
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

The candidate tree includes the research artifacts listed above. The remaining
`registration-pack/` working material stays outside the candidate tree even though
`.gitignore` also lists `registration-pack/`: the qwen replication folder was force-added,
so ignore rules do not decide what is tracked. Outside the tag are the full gpt-oss paired and follow-up
raw/work data and frozen designs (held in Zenodo records 25101790, 25252400, 25254730,
25257889 and 25349321), the item-construction and future-protocol working packs, the
human-study design (`Human Restorage Study.md`, `.pdf`, `.docx`), the preregistration draft
(`Registration Fields Draft.md`), and build intermediates (`*.aux`, `*.log`, `*.out`,
`*.toc`, `*.synctex.gz`, `*.pyc`, `__pycache__/`, `.tmp_*`).

Check the exclusion against the Git index, not only against ignore rules. A `.gitignore`
entry says nothing about whether a file was committed before the rule was added, so it
cannot certify absence (use `HEAD` on this audit branch; after release, use the tag):

```sh
git ls-tree -r --name-only HEAD | grep -E '^registration-pack/'
git ls-tree -r --name-only HEAD | grep -icE 'study\.(md|pdf|docx)|registration fields'
git ls-tree -r --name-only HEAD | grep -icE '\.(aux|log|out|toc|synctex\.gz|pyc)$|__pycache__|\.tmp_'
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

This tree is `v1.4.1` in its version labels, but it is an unreleased audit-branch candidate; no `v1.4.1` tag or deposit exists; the deposit it comes from is `v1.4.0`, record 25395765, whose members are byte-identical to the files at the `v1.4.0` tag. The `v1.3.1` tag aligned the paper with preprint record 25386527 but has no GitHub release and no Zenodo repository archive. The `v1.4.1` audit revision includes `Item-Construction Standard.md`, changes Prediction 5c to a dependence-free `1/4` pair-level bound, adds provisional paired-design null calibrations for Predictions 1, 5a, 5b, 7 and 9 in S1 Section 7.2 and `scripts/null_calibration.py` (none frozen or established), corrects the crossed 5a/5b labels and planning rates, and states that the 40-item confirmatory set does not exist; its rebuilt paper is 9,999 words / 22 pp and S1 is 14,377 words / 23 pp. Earlier deposits, including `v1.4.0`, `v1.3.0`, `v1.2.12`, `v1.2.11`, and the first deposit `v1.0.0`, are frozen at their own DOIs.

| | |
| :---- | :---- |
| Zenodo record | https://zenodo.org/records/25395765 |
| Version DOI (v1.4.0) | `10.5281/zenodo.25395765` |
| Concept DOI (all versions) | `10.5281/zenodo.24655062` |
| Registered | 2026-12-18T19:10:58Z |
| State | published, findable, open access |
| File | `nueraresearch/Restorage-Drift-v1.4.0.zip`, 1,955,291 bytes |
| File MD5 | `5483164b5e7f9e8d8fd0ba9d97aea98e` |

`--archive` reads the record URL, the served file's name and its MD5 from this file, so it
downloads the `v1.4.0` archive, checks that MD5 against the record, and then holds the archive
to the `DEPOSIT.md` it carries: every member against the row beside it, its self row against
its own size, and its `Total` against the sum of those rows. Only then are that manifest and
this one compared. Because the archive is the `v1.4.0` deposit and this tree is a later
candidate revision, a member whose row differs is reported as newer than the deposit, the rest
must match byte for byte, and a member whose bytes differ while its row does not is a
contradiction and fails, because nothing declares it. No separate
list is kept, so a post-deposit edit costs its row and nothing else. The version DOI names a
release and is the one to cite; the concept DOI names the project and resolves to the newest
version. A published version is not edited: `v1.2.10` keeps its DOI and its bytes.

## Candidate build artifacts

The four binaries below are the `v1.4.1` builds. They are candidate build artifacts carrying the `v1.4.1` version labels, not a published `v1.4.1` release, and are made from the Markdown in this tree;
`python build.py` and `python make_docx.py` reproduce them byte for byte from this source tree.

| File | Bytes | SHA-256 |
| :---- | ----: | :---- |
| `Restorage Drift.pdf` | 663,233 | `776400110cb600f3418e7030361abf814e7bb3fbcdedf1a20f053964279be387` |
| `Restorage Drift.docx` | 331,518 | `ca7d47c7116c591cb24ba9dc31ff11abd4b0f48f6552d36a7a235c9e3939cb1a` |
| `Iterative-Summarization Protocol.pdf` | 302,433 | `644271371ec12e3f8d72fc5190fa43ab87f12aedf368b927d44d2dcb9d1654fc` |
| `Iterative-Summarization Protocol.docx` | 50,149 | `45bdee410246751d4043f971599b7479fbcccec621d1f8f63e3c6fcfba54ecb5` |

`check_thresholds.py` holds each of the four files to its size and digest on every plain run,
which is the check to make at the tag. A build's own passes use `--build` and skip that
comparison, along with the inventory and the tag: a tree being prepared for a release has no
tag yet, and the binaries it is about to write are not the deposit's. For `v1.0.0`
the four members of the served archive were compared with the checkout and matched the digests
its own `DEPOSIT.md` records; those bytes belong to the frozen record, not to this table.

## Residual verification limits

The mutation harness is not yet a complete demonstration that every checker guard is effective. The latest reported run caught 41 seeded faults, skipped 2, and missed 2. The two misses are the **P1 wording guard** (the mutation labelled `P1 loses its contrast`) and the **closed-form conditions fixture** (the mutation labelled `closed form conditions`). These are recorded as unresolved test-coverage defects, not as passing checks. The skipped cases likewise provide no evidence that their corresponding guards work.

**Release-risk decision:** these misses are acceptable only while this branch remains an unreleased audit candidate. They are not acceptable as evidence for a fully verified release. Before tagging or depositing, either repair the two mutations so the intended defects are caught and rerun the harness with no misses or skips, or document an explicit release-owner waiver supported by independent tests of both behaviours. No such waiver is recorded here.

The independent mathematical review of Proposition 4 and the full source-by-source reference audit remain **open**. Internal proof checks, computational tests, and the scoped literature comparison do not substitute for either. C13 (theoretical differentiation) remains not established.

## What this record does not establish

- The empirical status is narrower than the full theory: related paired-recovery studies
  exist and a corrected follow-up is confirmatory for its frozen one-step contrast, but no
  chain under S1 has been run and the complete multi-cycle mechanism is not established.
  See `RESEARCH-HISTORY.md`.
- The whole candidate tree is machine-checked against the inventory, not against a deposit.
  All 113 files are held to the digests above; the four binaries are additionally held from
  the working tree. On this audit branch, the plain checker compares the candidate inventory
  with `HEAD` because no release tag exists yet; `--build` skips the inventory and artifact
  digests. At a release tag, a checkout without the tag fails rather than skipping the check:
  `git fetch --tags` is the fix, and `--no-archive` the deliberate opt-out for a tree that
  carries no tags. `--archive` reads the `v1.4.0` deposit and holds it to the manifest it
  carries before comparing that manifest with this tree's, so a member whose row moved is
  reported as newer and a member whose bytes moved without its row is a contradiction and
  fails.
- The metadata check is static, and the record above is its receipt for `v1.4.0` only. It
  shows the file carried the required fields before the deposit was made; it does not cover
  a later edit to `.zenodo.json` until that edit is itself deposited.
- An archive hash quoted from a dry-run transcript is not the hash GitHub serves, since it
  depends on the archive prefix and file timestamps. Compare the file list and the total.
  The MD5 above is the served file's own checksum, read from the record rather than from a
  dry run, so it is the exception to that caveat rather than an instance of it.
