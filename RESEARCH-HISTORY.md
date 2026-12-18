# Research history and empirical record

**Project:** Restorage Drift  
**Prepared:** 18 December 2026  
**Scope:** This is the authoritative record of the empirical research programme associated with Restorage Drift. It records what was frozen, collected, reused, corrected, analysed and deposited, and separates the empirical work from direct validation of the theory.

## 1. Status in one paragraph

Restorage Drift is a **theoretical contribution** supported by a documented empirical research programme. It is not an experimentally validated theory. No study has run the complete multi-cycle iterative-summarization protocol in `Iterative-Summarization Protocol.md` (S1). The completed empirical studies test a narrower, one-step contrast: whether a language model recovers a target answer when the target sentence is present (`kept`) versus absent (`cut`) from a short passage. An initial paired test had a target-label construction error; its affected results were corrected and withdrawn by an erratum. A separately frozen corrected follow-up then completed 20 pairs, with 620 new kept draws added to previously saved draws. A small qwen replication covered four pairs (eight items). Exploratory analyses reused existing paired or open data. None of these studies independently establishes the complete multi-cycle Restorage Drift mechanism.

No study was registered on an independent registry such as OSF. OSF project creation was unavailable (HTTP 405, "Project creation is currently disabled"). The project treated a frozen design and its public Zenodo deposit as its preregistration record. The exact timing matters and is recorded below: the corrected follow-up was frozen and deposited before any new kept draw, but after the original data existed and with reuse of saved draws.

## 2. Archival records, timestamps and relationships

Zenodo API metadata was retrieved on 18 December 2026. Times are UTC. `publication_date` is the date Zenodo publishes; `created` and `updated` are API timestamps.

| Record | Role | Version label | DOI | Concept DOI | Created (`created`) | Updated (`updated`) | Published date | Files / bytes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | ---: |
| [25101790](https://zenodo.org/records/25101790) | Screening phase: real-stratum pack and confirmatory re-screen | none currently served (see note) | `10.5281/zenodo.25101790` | `10.5281/zenodo.25062885` | 2026-12-11T18:58:05Z | 2026-12-12T18:23:44Z | 2026-12-11 | 15 / 472,659 |
| [25247102](https://zenodo.org/records/25247102) | Last repository deposit (`v1.3.0` archive) | `1.3.0` | `10.5281/zenodo.25247102` | `10.5281/zenodo.24655062` | 2026-12-15T16:42:06Z | 2026-12-15T16:42:07Z | 2026-12-15 | 1 / 1,718,761 |
| [25252400](https://zenodo.org/records/25252400) | Original paired confirmatory test (`pairs-v3`); numbers affected by label error | `pairs-v3` | `10.5281/zenodo.25252400` | `10.5281/zenodo.25252399` | 2026-12-15T19:44:23Z | 2026-12-15T19:44:23Z | 2026-12-15 | 10 / 485,375 |
| [25254730](https://zenodo.org/records/25254730) | Erratum to record 25252400 | `pairs-v3-erratum` | `10.5281/zenodo.25254730` | `10.5281/zenodo.25252399` | 2026-12-15T21:03:49Z | 2026-12-15T21:03:50Z | 2026-12-15 | 16 / 568,897 |
| [25257889](https://zenodo.org/records/25257889) | Frozen corrected paired follow-up design | `pairs-v3-followup` | `10.5281/zenodo.25257889` | `10.5281/zenodo.25257888` | 2026-12-15T22:31:10Z | 2026-12-15T22:31:11Z | 2026-12-15 | 11 / 476,731 |
| [25349321](https://zenodo.org/records/25349321) | Completed corrected follow-up report | `pairs-v3-followup-report` | `10.5281/zenodo.25349321` | `10.5281/zenodo.25349320` | 2026-12-17T22:02:44Z | 2026-12-17T22:02:45Z | 2026-12-17 | 11 / 585,592 |
| [25386527](https://zenodo.org/records/25386527) | Revised theoretical preprint (`v1.3.1`) | `1.3.1` | `10.5281/zenodo.25386527` | `10.5281/zenodo.25386526` | 2026-12-18T14:12:20Z | 2026-12-18T14:12:21Z | 2026-12-18 | 4 / 1,039,870 |

### 2.1 Version history and metadata caveats

- Record 25101790 currently serves **no `metadata.version` field**. The version note `registration-pack/osf/RECORD-25101790-VERSION-NOTE.md` records that it served `pack-v2` when pinned at 14:53Z on 12 December 2026, that the field was absent when checked later, and that `metadata.modified` and the record `updated` time moved to `2026-12-12T18:23:44Z` while all 15 files and MD5 checksums stayed unchanged. The record description still labels its two stages "Version 1 (pack-v1)" and "Version 2 (pack-v2)". No audit log is available through the API, and the record was not edited in later work. The earlier 4 December confirmatory measurement (`registration-pack/confirmatory.freeze.json`) is marked `measurement_valid: false`: a `max_tokens=64` harness setting truncated some reasoning replies, and the re-screen freeze v2 of 11 December repaired it.
- Records 25252400, 25254730, 25257889, 25349321 and 25386527 each serve **one version**; their `created` and `updated` timestamps differ by less than one second and no later version exists.
- All records after 25101790 have explicit version labels. The concept DOIs group versions: 25252400 and 25254730 share concept DOI `10.5281/zenodo.25252399`; each other record has its own concept DOI shown in the table.

### 2.2 Related-record links as served by the API

| Record | `related_identifiers` served | Important qualification |
| :--- | :--- | :--- |
| 25101790 | none | No explicit relation to later records in the API. |
| 25252400 | `isSupplementTo` 25101790; `isDerivedFrom` GitHub repository | Does not name erratum 25254730 in its related identifiers. |
| 25254730 | `isSupplementTo` 25101790; `isDerivedFrom` GitHub repository | Shares the concept DOI and states in its description that it erratum-corrects 25252400; the API related list does not include 25252400. |
| 25257889 | `isSupplementTo` 25252400 and 25101790; `isDerivedFrom` GitHub repository | Its description names erratum 25254730, but the API related list does not include 25254730. |
| 25349321 | `isSupplementTo` 25257889, 25252400, 25101790 and 25254730; `isDerivedFrom` GitHub repository | Links the four source records and the repository. |
| 25386527 | `references` 25247102, 25349321, 25257889, 25252400, 25254730 and 25101790; `isDerivedFrom` GitHub repository | Links the earlier preprint deposit and all five empirical records. |

The omission of some pairwise links is a metadata limitation of records that were already published. The project left all old records unchanged; the descriptions and this document carry the missing relations.

### 2.3 File comparison and checksums

Method: each file listed by the Zenodo API was downloaded from its `links.self` URL, checked against the MD5 value in the API record, and hashed with SHA-256. The repository tree (including ignored working files) was indexed by SHA-256 and compared by content. **Result: all 26 downloaded files from the three primary records verified against their Zenodo MD5 checksums.** The tables below give the full SHA-256 comparison for records 25257889, 25349321 and 25386527.

#### Record 25257889 — frozen follow-up design (11 files, 476,731 bytes; all MD5s verified)

Nine files are byte-identical to repository copies held under `registration-pack/pairs-v3-followup/` (or the shared builder). Two files differ from the completed repository versions for the expected reason: this record captures the freeze state before the 620 new kept draws, and those two files were appended to after the deposit.

| File | Bytes | SHA-256 | GitHub/working match |
| :--- | ---: | :--- | :--- |
| `analyse_pairs.py` | 9,600 | `7e4d54e853d438499225bc2c1ea04d49b9e01175d0dd8918388efa939da7cbf7` | `registration-pack/pairs-v3-followup/analyse_pairs.py` |
| `README.md` | 5,259 | `351c345edfbdd92559ff3b1d98467a829bace9847440a68fde7fbd5b7d4daf00` | `registration-pack/pairs-v3-followup/README.md` |
| `pairs.followup.work.json` | 44,638 | `475dcea0d35e340b41ad31a392e46469eeb16877563ddbb8b1ca89a6641eec53` | none — frozen partial; completed version in 25349321 has SHA-256 `2f523e25...` |
| `pairs.followup.freeze.json` | 19,418 | `023743b60a84a2dd53a222afee73679153047062f8fd2da28332dfbebc5e8289` | `registration-pack/pairs-v3-followup/pairs.followup.freeze.json` |
| `items.pairs.followup.manifest.json` | 1,678 | `a43dd5b035c6bfa688b97bc684db8d5e428097f2e0067da857adb88e80ca2585` | `registration-pack/pairs-v3-followup/items.pairs.followup.manifest.json` |
| `run_pairs.py` | 9,285 | `5a6eabb20156ce5bc9362e97cf4da3f51e9693dafefe9b606d685c6415530da0` | `registration-pack/pairs-v3-followup/run_pairs.py` |
| `items.pairs.followup.paired.jsonl` | 57,029 | `48b028c7cc802eb2471abdf3917510c5462dc88c591b197437e8aa3896f79c83` | `registration-pack/pairs-v3-followup/items.pairs.followup.paired.jsonl` |
| `items.pairs.followup.jsonl` | 114,173 | `0ff45c5f75e333c020873cdd32eecf82c52298dfb4c354358c9cd177b73db0b1` | `registration-pack/pairs-v3-followup/items.pairs.followup.jsonl` |
| `make_pairs_set.py` | 9,256 | `bb4c3db034085a2a50922d4eaf5a5aa00490e8e6f61cc6e16dd957cf11395cf3` | `registration-pack/make_pairs_set.py` and three pack copies |
| `pairs.followup.plan.json` | 2,405 | `32c12be93bdc51c05df2ce77168204f3c39e9cd57c78dc321d99377b92834498` | `registration-pack/pairs-v3-followup/pairs.followup.plan.json` |
| `pairs.followup.raw.jsonl` | 203,990 | `073566f07ade4dd3c24339f8909ebcabcfcd54d169f6b77338aea11b5c239ff7` | none — frozen partial (1,780 rows); completed version in 25349321 has SHA-256 `f66eafd8...` |

#### Record 25349321 — completed follow-up report (11 files, 585,592 bytes; all MD5s verified)

All eleven files are byte-identical to repository copies. The completed work and raw files supersede the partial freeze versions in 25257889; their hashes match the report's embedded SHA-256 table.

| File | Bytes | SHA-256 | GitHub/working match |
| :--- | ---: | :--- | :--- |
| `pairs.followup.freeze.json` | 19,418 | `023743b60a84a2dd53a222afee73679153047062f8fd2da28332dfbebc5e8289` | `registration-pack/pairs-v3-followup/pairs.followup.freeze.json` |
| `FOLLOWUP-REPORT.md` | 9,296 | `9f1d4e2f5027776a71cdce5662785ace46dadd92b391dff2fcbce0b8be1c39a4` | `review-packs/followup/core/FOLLOWUP-REPORT.md`; `registration-pack/osf/followup-report/FOLLOWUP-REPORT.md` |
| `items.pairs.followup.paired.jsonl` | 57,029 | `48b028c7cc802eb2471abdf3917510c5462dc88c591b197437e8aa3896f79c83` | `registration-pack/pairs-v3-followup/items.pairs.followup.paired.jsonl` |
| `run_pairs.py` | 9,285 | `5a6eabb20156ce5bc9362e97cf4da3f51e9693dafefe9b606d685c6415530da0` | `registration-pack/pairs-v3-followup/run_pairs.py` |
| `pairs.followup.raw.jsonl` | 275,600 | `f66eafd87103d79333c3d1d4da4a054e21005ab5299f93a17c6557eca7ab4af2` | `registration-pack/pairs-v3-followup/pairs.followup.raw.jsonl` |
| `analyse_pairs.py` | 9,600 | `7e4d54e853d438499225bc2c1ea04d49b9e01175d0dd8918388efa939da7cbf7` | `registration-pack/pairs-v3-followup/analyse_pairs.py` |
| `pairs.followup.report.json` | 26,723 | `97e9f6cbca4fad4d8c29a819438643de90bda82bbcfec291e56c7983e7b01c32` | `review-packs/followup/core/pairs.followup.report.json`; `registration-pack/pairs-v3-followup/pairs.followup.report.json` |
| `items.pairs.followup.jsonl` | 114,173 | `0ff45c5f75e333c020873cdd32eecf82c52298dfb4c354358c9cd177b73db0b1` | `registration-pack/pairs-v3-followup/items.pairs.followup.jsonl` |
| `make_pairs_set.py` | 9,256 | `bb4c3db034085a2a50922d4eaf5a5aa00490e8e6f61cc6e16dd957cf11395cf3` | `registration-pack/make_pairs_set.py` and three pack copies |
| `pairs.followup.work.json` | 53,534 | `2f523e25ec0501e4235287d3856c71fedd6e90aeeacbe0b1c0dd99c15ef72f13` | `registration-pack/pairs-v3-followup/pairs.followup.work.json` |
| `items.pairs.followup.manifest.json` | 1,678 | `a43dd5b035c6bfa688b97bc684db8d5e428097f2e0067da857adb88e80ca2585` | `registration-pack/pairs-v3-followup/items.pairs.followup.manifest.json` |

#### Record 25386527 — revised preprint (4 files, 1,039,870 bytes; all MD5s verified)

| File | Bytes | SHA-256 | GitHub/working match |
| :--- | ---: | :--- | :--- |
| `Restorage Drift.md` | 62,974 | `650fb2c3be1a613967ded3b2922f6061b4931e66f806c87886cfeccc11b10b4d` | `Restorage Drift.md`; `registration-pack/osf/preprint-revised/Restorage Drift.md` |
| `Restorage Drift.docx` | 327,871 | `81d8aba3a8310dc66ead3dcd05e5b6923cadd3783f64d735d7f59ce8de6e9520` | `registration-pack/osf/preprint-revised/Restorage Drift.docx` only |
| `Restorage Drift.pdf` | 647,518 | `9e2da38eb682b2729b903a11c0b6bfcbe7c8c35cf87beacfea8f08d42cd72c2d` | `registration-pack/osf/preprint-revised/Restorage Drift.pdf` only |
| `THEORY-BRIEF.md` | 1,507 | `191023606d0661fb3b4f28bc1143720104923c7a0c063534c8ef1da2cc7592ff` | `review-packs/followup/THEORY-BRIEF.md`; `registration-pack/osf/preprint-revised/THEORY-BRIEF.md` |

**Built-file note for 25386527.** At the time of Phase 1 comparison, before the Phase 2 empirical-status rebuilds, the root working tree held separate rebuilds: `Restorage Drift.pdf` had SHA-256 `c10e918959736e90351b491edcb669f43b6de1c3e2debb0dcd06a826986f8f24` (647,518 bytes) and `Restorage Drift.docx` had SHA-256 `8101138b59562f9da2ed27b1b02c08c66f5664b42f4d6aaff543edbcd0b8ed90` (327,716 bytes). They were not byte-identical to the Zenodo uploads. Both Markdown sources matched byte for byte, both PDFs rendered to 19 pages with identical extracted text, and both DOCX files extracted to 226 identical paragraphs. The DOCX upload has one extra package relationship entry (`word/_rels/footnotes.xml.rels`) and a 14:11:03Z core timestamp; the root rebuild uses the reproducible-build timestamp. This was a packaging/rebuild difference only, and the staged `registration-pack/osf/preprint-revised/` copies are the exact record copies. The Phase 2 working-tree rebuild changes the paper and S1 further (see §7 item 6); record 25386527 remains unchanged.

#### Supporting downloads

- Record 25101790 (screening phase): all 15 files and 472,659 bytes also verified against the Zenodo API MD5 checksums; all 15 match repository copies under `registration-pack/`. The record description lists the pack-v1 real-stratum work (20 items, 10 pairs, 400 draws, 13 pass/7 fail, 4 usable pairs) and the pack-v2 confirmatory re-screen (40 items, 800 draws, 13 pass/27 fail, at most 5 pairs reachable). These are screening-phase results, not tests of the multi-cycle theory.
- Manifest checks in the review pack (`review-packs/first-paper-erratum/`) were re-run by content and matched the recorded SHA-256/MD5 values. `registration-pack/pairs-v3-followup/verify_and_rerun.py` exited 0 (frozen hashes, 2,400 raw rows, 120 complete conditions and byte-identical report rebuild). `registration-pack/pairs-v3-replication/analyse_replication.py` exited 0.

## 3. Chronological research history

Times come from Zenodo API timestamps, freeze timestamps embedded in the files, run logs, and repository commits. Where only a local timestamp exists, the text says so.

1. **27 November 2026 — theory and protocol first released.** `v1.0.0` of the theoretical paper and S1 was prepared with no empirical data in the repository. The theory was and remains a conditional formal contribution.
2. **4 December 2026 — first confirmatory item-set measurement; later invalidated.** `registration-pack/confirmatory.freeze.json` records a 40-item set and measurements on 4–5 December 2026. The freeze marks the measurement invalid because `max_tokens=64` truncated model reasoning to empty replies; an empty reply was counted as non-recovery. The freeze and its record were retained unchanged as history.
3. **11–12 December 2026 — repaired screening phase.** `confirmatory.freeze.v2.json` (frozen 11 December) repairs the harness to `max_tokens=4096` and re-screens the frozen 40-item confirmatory set: 800 draws, 13 pass and 27 fail, at most 5 pairs reachable. Zenodo record 25101790 was created 11 December 18:58:05Z and its description also covers the 20-item real-stratum pack (400 draws, 10 pairs) and the screening results. Its API metadata changed at 12 December 18:23:44Z (version field removed; files unchanged; see §2.1). These were screening/feasibility activities, not a test of the full theory.
4. **12 December 2026, 18:09:59Z — original paired freeze.** `registration-pack/pairs.v3.freeze.json` records a local freeze of 80 items (40 B2-inside, 40 B2-outside), 20 planned pairs, 20 draws per item-condition, threshold 9 of 20 target recoveries, model `openai/gpt-oss-120b`, temperature 1.0, max 1024 tokens. It records `calls_before_freeze: 3`: three smoke draws preceded this re-freeze; the note says the design and set were the same and only the pre-call budget-check order changed. The record 25252400 description summarises this as "registered before the measurement" with three smoke draws before the re-freeze. The freeze file was local; the complete record was published later, after data collection.
5. **12–15 December 2026 — original paired data collection.** Cut-screen and kept draws were collected under the frozen rule. Kept progress is logged across quota walls in `pairs.v3.RUN-STATE.md`; the kept phase completed at **15 December 2026, 19:30:27Z** with 1,600 cut draws and 720 kept draws (2,320 raw rows), 36 complete kept conditions and 18 formed pairs. The freeze forbade redrawing to reach 20 pairs when only 18 outside items passed the (then wrong) cut screen.
6. **15 December 2026, 19:44:23Z — original paired record published (25252400).** It reported the then-computed results: cut screen 57 pass / 23 fail; 18 pairs; kept recovery 360 / 720 (share 0.5); cut recovery 38 / 720 (share 0.0528); mean difference 8.9444; sign test p = 0.122078. These numbers are now withdrawn.
7. **15 December 2026 — target-label error discovered and erratum published (25254730, 21:03:49Z).** `make_pairs_set.py` rotated candidates with `pos = n % 4` and set `label = "ABCD"[pos]`. For odd rotations the target text moved but the label did not track it. All 40 B2-outside items had the wrong `target.label` and `ground_truth.target_label`: 20 `B`→`D` and 20 `D`→`B`; the 40 B2-inside items were correct. The published scorer counted the recorded label, so outside-target recovery was mis-scored. The erratum withdraws the affected numbers and rescoring makes **no new model calls**:
   - Corrected cut screen: **75 pass / 5 fail** (B2-inside 39/1; B2-outside 36/4).
   - Saved 18 pairs rescored: kept **720 / 720 (100%)**; cut **105 / 720 (14.58%)**; mean difference **17.0833 / 20**; all 36 item differences positive; approximate descriptive two-sided sign test p ≈ 2.91e-11.
   - Only **14 of the 18** saved pairs have both items true-passing. On those 14: kept 560 / 560, cut 49 / 560 (8.75%), mean difference 18.25, 28/28 positive; still descriptive only.
   - The saved rescore is **not** a preregistered confirmatory result because the screen and pair selection used the wrong labels. The published record 25252400 and earlier record 25101790 were left unchanged.
   - The archived `CORRECTION-NOTE.md` retains the pre-publication words "draft erratum, not published"; record 25254730 is published, and the review copy preserves the exact archived file separately (see §7).
8. **15 December 2026, 21:10:37Z — corrected follow-up frozen locally; 22:31:10Z — deposited as 25257889.** The follow-up uses the corrected target rule (target label = label of candidate whose text equals `target.text`) and 80 corrected items. It freezes 20 pairs, each one B2-inside and one B2-outside item, both true-passing, matched greedily on cut-distribution L1 distance with item-ID tie-break. It records `new_study_calls_before_freeze: 0`. It reuses **all 1,600 saved cut draws** and **180 saved kept draws for 9 paired items**; **620 new kept draws** are needed for the remaining 31 paired items. The frozen freeze file still says "not registered or published" because it is the snapshot made at 21:10Z; the Zenodo deposit became public at 22:31:10Z and was verified at 22:31:14Z. The first new kept run started at **22:32:21Z**, one minute after publication.
9. **15–17 December 2026 — new follow-up kept draws.** Run logs `pairs.followup.run.out` through `run8.out` show new kept collection from 15 December 22:32:21Z through **17 December 21:11:10Z**, paused by API quota walls and resumed. It finished 120/120 conditions with no partials, completing 20/20 pairs and 2,400 total raw rows (1,600 reused cut + 800 kept: 180 reused + 620 new). No item, pair, label, rule, model or analysis changed after the freeze.
10. **17 December 2026, 22:02:44Z — completed follow-up report published (25349321).** Primary result from the 20 frozen pairs (40 item differences): kept **800 / 800 (100%)**; cut **12 / 800 (1.50%)**; mean difference **19.7000 / 20**; 40 positive, 0 negative, 0 zero; exact two-sided sign test p = **1.8189894035458565e-12** (reported as 0.000000 at six decimals). By position: B2-inside cut 2/400, kept 400/400, mean difference 19.9; B2-outside cut 10/400, kept 400/400, mean difference 19.5. This is a confirmatory result for the frozen one-step paired contrast only.
11. **17 December 2026 — theory revision for preprint.** Reviewer comments (including Daniël Lakens, 17 December) prompted revisions to the theory paper: recast Proposition 4, identification limit in §5.9, relaxed assumptions, and practical framing. These are theoretical changes, not new data.
12. **18 December 2026, 14:12:20Z — revised theoretical preprint posted (25386527, version 1.3.1).** Its four uploaded files are `Restorage Drift.md`, `.pdf`, `.docx` and `THEORY-BRIEF.md`. It references the six earlier records and the GitHub repository. The staged copies match the record; the root working binaries were separately rebuilt (see §2.3 note). This is a preprint, not a new empirical report.
13. **18 December 2026, 14:13:12Z — S1 v1.4.0 / Stage 1 direct-validation package frozen.** `registration-pack/iterative-summarization/freeze.json` records a proposed direct-validation protocol and Registered Report Stage 1 package. It is **not run, not submitted and has no data**: the 40-item confirmatory set is not built, API quotas are far below the 69,600-call minimal slice, two blinded coders are unavailable, OSF creation is disabled, and no journal portal credentials are present. The root S1 in this tree is now v1.4.0; this Stage 1 package is an earlier frozen working snapshot outside the archive.
14. **18 December 2026, 14:15:16Z — small qwen replication frozen.** Three minutes after the v1.3.1 preprint was created, `registration-pack/pairs-v3-replication/replication.freeze.json` froze a 4-pair (8-item) copy for `qwen/qwen3.8-27b`: 20 draws per item and phase at temperature 1.0, plus a 5-draw-per-condition temperature 0.6 probe for 4 items. The 4 pairs were selected from the parent follow-up before any new qwen draw (spanning L1 0.0–0.2, including the pairs with cut recoveries). The replication completed 24/24 work conditions and 360 raw rows. At the frozen 9-of-20 threshold, 7/8 items pass and 1 fails; primary result: kept 160/160, cut 38/160, 8 positive differences, exact two-sided sign test p = 0.0078125. Draws are not pooled with gpt-oss-120b. The 5-draw threshold/temperature probes are descriptive only and cannot support a threshold verdict.
15. **17–18 December 2026 — exploratory and theoretical follow-up analyses.** These were not preregistered and are not confirmatory: unused-pair descriptive analysis (35 true-passing unpaired items; of 23 with saved kept draws, cut mean 1.91/20 and kept mean 20/20, all 23 differences positive), open-chain descriptive check on Acerbi & Stubbersfield Study 1 (5 chains, 3 steps; support narrows; `T_d`/`T_o` not testable from those data), identification-limit worked example (latent evidence cannot be recovered from `S_n` alone), and assumption-relaxation derivations (candidate regeneration and non-geometric evidence decay). The last two are theoretical analyses, not new empirical observations.
16. **18 December 2026, 15:09:58Z — repository release metadata synced to v1.3.1.** Commit `17f508f` updated release labels and inventory and force-added the qwen replication folder to the tracked tree. The `v1.3.1` tag was created locally and pushed to GitHub as a commit-pointing ref at `17f508f` after the release check; old Zenodo records were not edited. The documentation and `RESEARCH-HISTORY.md` changes prepared in the present working tree are later corrections and are not in the frozen v1.3.1 preprint record.
17. **18 December 2026 — theory-manuscript strengthening (v1.4.0 working tree).** `Restorage Drift.md` now marks each proposition and corollary as a theoretical claim, defines each central construct, states seven scope limits and a narrow novelty claim, gives local assumptions and plain-language limits for each result, restricts the closed-form removal-cycle corollary to the strongest rival above the initial floor, and traces the empirical programme to records, datasets and analyses without new empirical claims. `closed_form_T_A()` now selects the leading rival only from candidates above the initial floor, and `check_thresholds.py` adds that case as a fixture. PDF and DOCX rebuilt; this work is in the v1.4.0 tree and not in any Zenodo record yet.
18. **18 December 2026 — Phase 4–7 release preparation.** Added `PREDICTION-AUDIT.md`, `scripts/prediction_audit.py`, `EVIDENCE-MAP.md`, `REPRODUCING.md` and the venue-neutral `submission/` package. Corrected Prediction 9's null derivation in S1, the audit and the checker from `.27 = 3/11` to `30/121` (two independent uniform landmarks over cycles 0–10), updated the related error rate and rebuilt all four binaries. Reconciled erratum publication status without altering archived record bytes. Release labels moved to v1.4.0; public tag/release and any new Zenodo deposit require GitHub credentials, and no new deposit was made in this step.

## 4. Evidence classification

The categories requested for the programme are kept separate. "Confirmatory" means an analysis specified in a frozen design before the relevant new data were collected; it does not mean confirmation of the whole theory.

| Category | Items in this programme | Limits / notes |
| :--- | :--- | :--- |
| **Preregistered before data collection (independent public registry)** | None. | OSF project creation was disabled (HTTP 405); no independent registry timestamp exists. Public Zenodo deposits of frozen designs are the available archival substitute. |
| **Frozen before main data collection, but after some data existed** | Original `pairs-v3` freeze: 2026-12-12T18:09:59Z, after 3 smoke draws (`calls_before_freeze: 3`); local freeze published only later as part of 25252400. Corrected follow-up freeze: 2026-12-15T21:10:37Z, published 22:31:10Z, before new kept draws but after original data and erratum, with saved draws reused. Qwen replication freeze: 2026-12-18T14:15:16Z before its new draws, after selecting pairs from parent data; no independent registration. | Only the follow-up deposit has a public archival timestamp that precedes its new data collection (22:31:10Z vs first new run 22:32:21Z). The freeze files themselves retain their pre-publication wording; this history explains the sequence. |
| **Previously collected data reused** | Follow-up 25257889/25349321: all 1,600 cut draws (80 items) and 180 kept draws (9 paired items). Erratum 25254730: rescored the saved 2,320 original draws with no new calls. Exploratory unused-pair and open-chain analyses reused existing data. | Reuse is explicitly frozen and listed in the follow-up design. The open-chain dataset is external (Acerbi & Stubbersfield, Study 1). |
| **New data collected under a follow-up protocol** | 620 new kept draws for 31 paired items under frozen 25257889, run 15–17 December 2026; total 800 kept / 2,400 raw rows in 25349321. Qwen replication: 360 raw rows (320 primary + 40 temperature-probe calls) under its own freeze. | No new cut draws were made for the follow-up. Qwen draws are not pooled with gpt-oss-120b. |
| **Confirmatory analysis** | Follow-up 25349321 primary exact two-sided sign test on the 20 frozen pairs (40 item differences), fixed in 25257889. | Valid confirmatory test only for the one-step kept-vs-cut recovery contrast in `openai/gpt-oss-120b`. The original 25252400 confirmatory test is invalid because of the label error; its corrected rescore is descriptive. |
| **Exploratory / descriptive analysis** | Screening phase 25101790 (pack-v1/v2); erratum corrected rescore of all 18 saved pairs and 14-pair subset; 35 unpaired true-passing items; qwen threshold sensitivity and 5-draw temperature probe; open-chain Study 1 check. | Not confirmatory; cannot substitute for a registered test; all listed as descriptive where applicable. |
| **Theoretical analysis / protocol preparation** | Proposition 4 recast, identification-limit example, assumption relaxations, S1 v1.4.0 Stage 1 freeze. | No empirical data; not evidence for the theory. S1 protocol v1.3.1/v1.4.0 not run. |
| **Correction and withdrawal** | Erratum 25254730 withdraws the affected 25252400 numbers: cut screen 57/23, 18 pairs, kept 360/720, cut 38/720, mean 8.9444, p 0.122078, plus the associated pair status. Also the earlier 4 December screening measurement is marked invalid and retained as history. | Records 25252400, 25254730 and 25101790 were not edited. No old Zenodo record was changed. |

## 5. Traceability of empirical claims

The theory paper reports no original empirical data of its own and conducts no new empirical analysis. It cites external literature and briefly summarises the related empirical programme with record IDs (manuscript Sections 1 and 7 and Data availability). The programme's empirical claims are traced here by dataset, protocol, analysis code, report and archival record. Neither the cited literature nor the programme is a direct test of the complete multi-cycle mechanism.

| Claim or analysis | Dataset | Protocol / freeze | Analysis code | Report / output | Archival record | Hash or status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Screening pack-v1: 20 items, 10 pairs, 400 draws, 13 pass / 7 fail, 4 usable pairs | `items.real.*`, `screen.raw*.jsonl`, `items.real.final.json` | `confirmatory.freeze.json` (4 Dec) and v2 (11 Dec) | `measure_prior.py`, `write_final.py` | record description; `items.real.final.json` | 25101790 | 15 files; all MD5 verified; exploratory/screening |
| Screening re-screen v2: 40 items, 800 draws, 13 pass / 27 fail, at most 5 pairs | `items.confirmatory.jsonl`, `confirmatory.rescreen.raw.jsonl` | `confirmatory.freeze.v2.json` (11 Dec) | `finish_rescreen.py`, scripts in pack | `confirmatory.rescreen.report.json` | 25101790 | file MD5 `a35f4f3e...`; exploratory/feasibility |
| Original paired result (withdrawn): 57/23 cut screen, 18 pairs, kept 360/720, cut 38/720, mean 8.9444, p 0.122078 | `items.pairs.v3.jsonl`, `pairs.v3.work.json`, `pairs.v3.raw.jsonl` | `pairs.v3.freeze.json` (12 Dec 18:09:59Z, after 3 smoke draws) | `run_pairs.py`, `analyse_pairs.py` | `pairs.v3.report.json` | 25252400 | SHA-256 `1e0000e1...`; **withdrawn numbers**; original kept unchanged |
| Defect: 40/80 items wrong target label; outside kept claim artifact | `pairs.v3.label-corrections.json`, `make_pairs_set.py` | erratum pack | `rescore_pairs_v3.py`, fixed `make_pairs_set.py` | `CORRECTION-NOTE.md`, `pairs.v3.corrected.report.json` | 25254730 | corrected report SHA-256 `d8f9d710...`; record not edited |
| Corrected rescore (descriptive): 75/5 cut screen; saved 18 pairs kept 720/720, cut 105/720, mean 17.0833; 14 true-passing pairs kept 560/560, cut 49/560 | saved draws reused; no new calls | erratum 25254730 | `rescore_pairs_v3.py` | `pairs.v3.corrected.report.json` | 25254730 | descriptive, not confirmatory |
| Follow-up primary (confirmatory): 20 frozen pairs; kept 800/800; cut 12/800; mean difference 19.7/20; 40 positive differences; exact sign test p = 1.8189894e-12 | 1,600 reused cut + 800 kept (180 reused + 620 new), 2,400 raw rows | `pairs.followup.freeze.json` (15 Dec 21:10:37Z; record 25257889 published 22:31:10Z) | `run_pairs.py`, `analyse_pairs.py`, `verify_and_rerun.py` | `pairs.followup.report.json`, `FOLLOWUP-REPORT.md` | 25257889 (freeze), 25349321 (completed report) | report SHA-256 `97e9f6cb...`; raw SHA-256 `f66eafd8...`; all hashes/rebuild verified; confirmatory for one-step contrast only |
| 35 unpaired true-passing items: cut 48/700, kept 20/20 on 23 items with saved kept draws | unused rows of the follow-up set | none (exploratory) | `analyse_unused.py` | `unused-pairs.report.json` | working pack / review note | descriptive only; not a substitute for paired test |
| Open-chain Study 1: support narrows; initial-final rank correlation 0.855; T_d/T_o not testable | Acerbi & Stubbersfield, `study1.csv` (external, 5 chains × 3 steps) | none (exploratory) | `open_chain_data.py` | `open_chain_study1.json` | working pack / review note | descriptive only; no new data collected |
| Qwen small replication: 4 pairs / 8 items; 7 pass at 9/20; kept 160/160; cut 38/160; 8 positive; sign test p = 0.0078125; T=0.6 probe descriptive | `items.qwen.replication.jsonl`, 360 raw rows | `replication.freeze.json` (18 Dec 14:15:16Z) | `run_sequential.py`, `analyse_replication.py` | `replication.report.json`, `REPLICATION-QWEN.md` | repository `registration-pack/pairs-v3-replication/` | not pooled; small replication, not a full threshold verdict; added to v1.3.1 tree |
| Identification limit: hidden history cannot be distinguished from `S_n` alone | constructed worked example (no new empirical data) | none (theoretical) | `identify_limit.py` | `identification_example.json` | working pack / review note | theoretical analysis, not empirical evidence |
| Candidate regeneration / non-geometric evidence decay relaxations | symbolic/numeric examples (no new empirical data) | none (theoretical) | `relax_assumptions.py` | `relaxations.json` | working pack / review note | theoretical analysis |
| Direct multi-cycle validation: nine predictions, five arms | no protocol data; 40-item confirmatory set not built | S1 v1.3.1 / v1.4.0 Stage 1 frozen 18 Dec 14:13:12Z; not registered, not submitted | no chains run | no report | none (only protocol document and freeze) | zero new protocol data; quota/coder/OSF blockers documented |

## 6. What the evidence does and does not establish

**Supported in the narrow tested setting:** In the frozen 20-pair corrected follow-up on `openai/gpt-oss-120b`, with target labels fixed by text match and the cut screen reused from saved draws, keeping the target sentence in the prompt yielded near-ceiling target recovery (800/800) and cutting it yielded low recovery (12/800). The paired difference was positive in all 40 item differences. The small qwen copy showed the same direction (8/8 positive item differences; kept 20/20 in every cell tested).

**Not established:**

- That the three mechanisms or propositions of the full model operate in the tested system: the paired task is one-step probe recovery, not repeated compression, reconstruction and re-storage.
- Any `T_A`, `T_d` or `T_o` distribution across cycles; any convergence or attractor claim; any direct removal versus evidence-decay separation.
- Cross-system application to human memory, organizations, cultural transmission or other models; the theory paper's examples are illustrative, not evidence.
- A threshold verdict from the qwen probe (5 draws per condition) or from the small 8-item replication.
- That the original `pairs-v3` confirmatory analysis succeeded: its label error invalidates the registered test, and the erratum rescore is descriptive only.
- That the full S1 direct-validation protocol has run, or that its 40-item set, chain data, coded evidence or analyses exist.

## 7. Known gaps and cautions for readers and reviewers

1. **Registration terminology:** The freeze and report metadata use words such as "registered" because the project archived frozen designs as Zenodo records before new draws. No independent registry (OSF) accepted the preregistration. The public follow-up record 25257889 was published at 22:31:10Z on 15 December, one minute before the first new kept draw; the original paired freeze was local until after its data collection. Do not describe either as an independently registered preregistration.
2. **Partial freeze record:** Record 25257889 contains partial `pairs.followup.work.json` and `pairs.followup.raw.jsonl` (the state at freeze; 1,780 rows), not the completed data. Completed work/raw data are in 25349321 and match the repository copies. The differing hashes are expected and listed in §2.3.
3. **Withdrawn numbers:** The numbers in record 25252400 and the 15 December 19:44Z published description are superseded by erratum 25254730. Do not cite the original 57/23, 360/720, 38/720, 8.9444 or 0.122078 as valid evidence. The corrected rescore of the saved 18 pairs is descriptive and not a repair of the original registration.
4. **Record relationships:** The served API related lists omit some pairwise links (notably between 25252400 and 25254730, and 25257889 and 25254730). See §2.2. This document records the actual descriptions and links; the old records were left unchanged.
5. **Chronology of preprint and qwen:** The revised preprint 25386527 was created at 14:12:20Z on 18 December, before the qwen replication freeze at 14:15:16Z. The posted preprint does not report the qwen replication. The qwen replication is in the repository tree; it is not a separate Zenodo deposit.
6. **Preprint vs repository binaries:** The root rebuilt `Restorage Drift.pdf`/`.docx` differ in bytes from the 25386527 uploads although the Markdown and extracted text match; the staged copies match the record. Later working-tree corrections (including `RESEARCH-HISTORY.md`) are not in the frozen 25386527 record or the v1.3.1 tag; they require a future documented release if deposited.
7. **No edits to old records:** Records 25101790, 25252400, 25254730 and 25247102 were not edited during the 15–18 December correction and follow-up work. Their files, DOIs and checksums remain the archival baseline.
8. **Erratum publication wording:** Record 25254730 is a **published erratum**. Its archived `CORRECTION-NOTE.md` retains the pre-publication words "draft erratum, not published" because the file was uploaded before publication. That wording is historical and does not mean the erratum is unpublished. The repository review copy `review-packs/first-paper-erratum/core/CORRECTION-NOTE.md` states the published status; the byte-exact archived file is preserved at `review-packs/first-paper-erratum/reference/erratum-25254730/CORRECTION-NOTE.md` and pinned in `PACK-MANIFEST.json`.

## 8. Reproduction and check log

Download and hash check used the Zenodo API on 18 December 2026:

```python
# For each record id and each file in the API response:
# 1. GET https://zenodo.org/api/records/<id>
# 2. GET each file's links.self
# 3. assert md5(bytes) matches files[].checksum ("md5:<hex>")
# 4. record sha256(bytes) and compare with local repository files
```

Local verification run while preparing this document:

- `python3 registration-pack/pairs-v3-followup/verify_and_rerun.py` → exit 0; frozen hashes, manifest, 2,400 raw rows, 120 complete conditions and byte-identical report rebuild pass.
- `python3 registration-pack/pairs-v3-replication/analyse_replication.py` → exit 0; wrote the replication report and `REPLICATION-QWEN.md` consistently.
- Zenodo MD5 checks: 26/26 files from records 25257889, 25349321 and 25386527 verified; 15/15 files from 25101790 also verified. SHA-256 comparisons are tabulated in §2.3.
- Old records were left unchanged; no Zenodo write calls were made.
