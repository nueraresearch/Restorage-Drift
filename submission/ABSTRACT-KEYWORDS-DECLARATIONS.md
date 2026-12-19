# Abstract, keywords, metadata and declarations

This sheet is copy-ready for a submission portal or title page. The abstract and
keywords below are copied verbatim from the current `Restorage Drift.md`.

## Title

**Restorage Drift: A Theory of Information State Evolution Under Repeated Compression and Reconstruction**

## Author and corresponding details

J.B.T. Beebe
Independent Researcher
Corresponding author: jbbeebe@student.fullsail.edu
ORCID: 0009-0009-2394-9714

Current manuscript version in this tree: Version 1.4.1 — 19 December 2026.
Published preprint: Version 1.3.1, Zenodo record [25386527](https://doi.org/10.5281/zenodo.25386527).
The last repository deposit is v1.4.0, record 25395765; no v1.4.1 DOI is claimed here because a release DOI exists only after deposit.

## Abstract

Human recollection is reconstructive rather than archival, but the reconstruction literature mostly describes single retrieval episodes. This paper proposes Restorage Drift, which treats repeated compression, reconstruction, and re-storage as a state-evolution process. The Mandela Effect motivates the framework without bounding it. Under resource constraints a system compresses its stored state, reconstructs from the compressed trace using prior structure, and writes the result back as the state the next cycle operates on. Because re-storage closes the loop, the reconstruction error is never compared against the record; it becomes the record. The framework separates three things that are easily conflated: the candidate representations a system can still entertain, the evidence surviving for each of them, and the reconstructed probability each receives. Two compression pathways are modelled apart, irreversible removal of candidates and decay of evidence below an availability threshold, and only the third operation is reconstruction. For a finite candidate universe, with irreversible removal and non-increasing evidence, the active candidate set is nested and eventually stabilizes; once it does and $0<\alpha<1$, the reconstructed distribution converges to a power-weighted prior restricted to the survivors. When removal follows a stated relative-mass floor and no evidence crosses the availability threshold after some cycle, Proposition 4 gives the terminal support as a prior-mass cutoff and, where one candidate leads throughout, the removal cycle in closed form. The paper distinguishes gradual probability drift, direct representational loss, and delayed evidence-mediated loss: different trajectories to a prior-dominated terminus that differs in which candidates survive. It marks the central propositions as theoretical claims, states which results follow from the model and which remain hypotheses, identifies what would count as direct validation, and notes that the evidence variable is latent and needs an independent measure. The paper is a theoretical contribution: the multi-cycle mechanism has not been tested directly, and the completed paired-recovery studies, including a corrected follow-up and a small replication, test only a one-step prerequisite. It relates the framework to reconstructive memory, reconsolidation, iterated learning, cultural attraction, information bottleneck models, and model collapse, and specifies a test protocol.

## Keywords

**Keywords:** reconstructive memory; cultural transmission; iterated learning; model collapse; semantic drift; attractors; lossy compression; iterative summarization

## Length

- Paper source: 9,922 words; built PDF: 22 pp. This is within the series' own
  10,000-word limit. Check the chosen venue's separate limit.
- Supplementary Material S1 (`Iterative-Summarization Protocol.md`): 13,022
  words; built PDF: 21 pp. S1 is a proposed protocol and has not been run. Its
  Section 7.2 gives provisional paired-design calibrations, but none is frozen
  or established and no confirmatory verdict is available.

## Declarations

**Funding.** None to declare.

**Conflicts of interest.** The author declares no competing interests.

**Data availability.** This theoretical article reports no new empirical data. The related one-step empirical programme is archived separately: initial paired screen (record 25252400; target-label error in 40 of 80 items), published erratum and withdrawal of affected counts (record 25254730), frozen follow-up design (record 25257889), completed follow-up report and data (record 25349321), and a small qwen replication in `registration-pack/pairs-v3-replication/`. `RESEARCH-HISTORY.md` maps each dataset, protocol, analysis and archival record to its claim and limits. No direct multi-cycle data exist. For the proposed S1 study, the only pre-run artefacts are two unmeasured construction pilot sets, `items.real.jsonl` and `items.pilot.jsonl`, which predate the current arm-share rules and are construction fixtures only. The forty-item confirmatory set does not yet exist: it must be built under the included `Item-Construction Standard.md`, measured at q = 20, screened, paired after measurement, and frozen under a manifest before any chain runs, and only after the provisional paired-design calibration in S1 Section 7.2 is frozen. It is then released when the first chain is analysed rather than published in this repository. Publishing it here would place the item text in the training data of any model that later reads the repository, which is the contamination the protocol's screen exists to detect. No independent registry has accepted a preregistration; the 18 December 2026 Stage 1 folder is a frozen working package. Everything the run produces, together with the materials, prompts and analysis code, will be deposited in a public repository on execution, as Supplementary Material S1 specifies.

**Author contributions (CRediT).** J.B.T. Beebe: Conceptualization, Methodology, Formal analysis, Writing – original draft, Writing – review & editing.

**Ethics.** Not applicable. No human participants or animals were involved.

**Licence.** The paper and archived record are CC BY 4.0. The build scripts are
additionally offered under MIT at the reader's option.

**Code and reproduction availability.** The mathematical model and checks are in
`simulation.py` and `check_thresholds.py`; the audit calculations are in
`scripts/prediction_audit.py`; build and format checks are in `build.py`,
`make_docx.py` and `scripts/check-author.py`. Archived analysis code and data
are in Zenodo records 25252400, 25254730, 25257889 and 25349321, and the small
qwen replication is in `registration-pack/pairs-v3-replication/`. Offline
commands, expected outputs and checks are in [REPRODUCING.md](../REPRODUCING.md).
No API keys are stored in the repository.

## Availability and evidence links

- Paper source and built files: `Restorage Drift.md`, `Restorage Drift.pdf`, `Restorage Drift.docx`.
- Supplementary Material S1: `Iterative-Summarization Protocol.md`, `.pdf`, `.docx`.
- Claim-to-evidence map: [EVIDENCE-MAP.md](../EVIDENCE-MAP.md)
  (repository: https://github.com/nueraresearch/Restorage-Drift/blob/main/EVIDENCE-MAP.md).
- Empirical chronology, checksums and limits: [RESEARCH-HISTORY.md](../RESEARCH-HISTORY.md)
  (repository: https://github.com/nueraresearch/Restorage-Drift/blob/main/RESEARCH-HISTORY.md).
- Prediction and validation audit: [PREDICTION-AUDIT.md](../PREDICTION-AUDIT.md)
  (repository: https://github.com/nueraresearch/Restorage-Drift/blob/main/PREDICTION-AUDIT.md).
- Reproduction guide: [REPRODUCING.md](../REPRODUCING.md)
  (repository: https://github.com/nueraresearch/Restorage-Drift/blob/main/REPRODUCING.md).
- Published preprint record: https://doi.org/10.5281/zenodo.25386527
  (Version 1.3.1, 18 December 2026).
- Repository concept DOI: https://doi.org/10.5281/zenodo.24655062.
- Last deposited repository archive: v1.3.0, record 25247102,
  https://doi.org/10.5281/zenodo.25247102. The v1.3.1 tag was preprint-alignment
  only and had no repository archive deposit.

### Related empirical records (separate from this theoretical paper)

- Screening phase: record 25101790, https://doi.org/10.5281/zenodo.25101790.
- Original paired screen: record 25252400,
  https://doi.org/10.5281/zenodo.25252400. Affected counts are withdrawn: a
  target-label error affected 40 of 80 items.
- Published erratum: record 25254730,
  https://doi.org/10.5281/zenodo.25254730. Its corrected rescore of the saved
  draws is descriptive, not confirmatory. The archived correction note retains
  historical pre-publication wording; the record is published.
- Frozen corrected follow-up design: record 25257889,
  https://doi.org/10.5281/zenodo.25257889.
- Completed follow-up report and data: record 25349321,
  https://doi.org/10.5281/zenodo.25349321. Confirmatory only for its frozen
  one-step kept-versus-cut contrast. It reused 1,600 cut draws and 180 kept
  draws and added 620 new kept draws after the freeze.
- Small qwen replication (four pairs, eight items; not pooled with the primary
  result and too small for a threshold verdict):
  `registration-pack/pairs-v3-replication/`.

None of these studies tests the complete multi-cycle Restorage Drift mechanism;
no data have been collected under S1.
