<div align="center">

# 🧠 Restorage Drift

### A Theory of Information State Evolution Under Repeated Compression and Reconstruction

**A conditional theory of what repeated compression, reconstruction and re-storage do to an information state — with a proposed direct-validation protocol and an archived, documented empirical programme.**

[![Version: 1.4.1](https://img.shields.io/badge/version-1.4.1-blue.svg?style=flat-square)](CHANGELOG.md)
[![License: CC BY 4.0](https://img.shields.io/badge/license-CC--BY--4.0-green.svg?style=flat-square)](LICENSE)
[![Status: Theoretical contribution](https://img.shields.io/badge/status-theoretical_contribution-orange.svg?style=flat-square)](#-what-is-established-vs-not-established)
[![Empirical research: Archived](https://img.shields.io/badge/empirical_research-archived-yellow.svg?style=flat-square)](#-empirical-research-status)
[![Manuscript: PDF | DOCX](https://img.shields.io/badge/manuscript-PDF%20%7C%20DOCX%20verified-brightgreen.svg?style=flat-square)](DEPOSIT.md)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24655062.svg)](https://doi.org/10.5281/zenodo.24655062)

[**Paper (PDF)**](Restorage%20Drift.pdf) &nbsp;|&nbsp;
[**Paper (Markdown)**](Restorage%20Drift.md) &nbsp;|&nbsp;
[**Protocol S1 (PDF)**](Iterative-Summarization%20Protocol.pdf) &nbsp;|&nbsp;
[**Zenodo Record** (v1.4.0)](https://doi.org/10.5281/zenodo.25395765) &nbsp;|&nbsp;
[**Lab Page**](https://nueraresearch.com/papers/restorage-drift/) &nbsp;|&nbsp;
[**Deposit Manifest**](DEPOSIT.md) &nbsp;|&nbsp;
[**Citation**](#-citation)

Beebe, J.B.T. · ORCID [0009-0009-2394-9714](https://orcid.org/0009-0009-2394-9714) · Independent Researcher

Version 1.4.1 — 19 December 2026. Preprint; not peer reviewed.

---

</div>

> **Notice — 19 December 2026:** This repository holds a Version `1.4.1` theoretical paper and a proposed direct-validation protocol. The theory states mechanisms and conditional results. Related empirical studies have been completed and archived, but none independently tests the complete multi-cycle Restorage Drift mechanism. The direct iterative-summarization protocol (S1) has not been run. An independent audit of v1.4.0 found several unverified null rates and a missing construction standard. The working revision includes `Item-Construction Standard.md`, uses a conservative pair-level null for Prediction 5c, adds provisional paired-design calibrations for Predictions 1, 5a, 5b, 7 and 9 in S1 §7.2 and `PREDICTION-AUDIT.md` (none frozen or established), and states that the forty-item confirmatory set does not exist yet. S1 is not ready for confirmatory execution. Cross-system application — to human memory, organizations, cultural transmission, or artificial systems — remains a hypothesis throughout.

---

## 📚 Document authority

Each layer has one controlling record. Other documents summarize these records and do not redefine scientific or release status.

| Order | Document | Authority |
| :--- | :--- | :--- |
| 1 | `Restorage Drift.md` | Authoritative statement of the theory and its conditional results |
| 2 | `CLAIM-REGISTER.md` | Authoritative status of each scientific claim; controls README and public summaries |
| 3 | `EVIDENCE-MAP.md` | Authoritative connection between claims and supporting evidence |
| 4 | `PROPOSITION-4-MATHEMATICAL-AUDIT.md`, `THEORETICAL-DIFFERENTIATION-AUDIT.md` | Verification records and limitations for the mathematical and differentiation audits |
| 5 | `Iterative-Summarization Protocol.md`, `PREDICTION-AUDIT.md` | Proposed empirical tests and prediction audit |
| 6 | `RESEARCH-HISTORY.md` | Provenance, corrections and empirical limits |
| 7 | `DEPOSIT.md` | Artifact inventory and release state |

---

## 📊 Empirical research status

- Related paired-recovery experiments have been conducted. They test a one-step kept-versus-cut recovery contrast on short text passages, not the multi-cycle recursion of the framework.
- The initial paired experiment contained a target-label construction error. The error affected 40 of 80 items (all B2-outside items).
- The affected results were corrected and withdrawn. Published erratum record [25254730](https://doi.org/10.5281/zenodo.25254730) withdraws the affected published counts; original record [25252400](https://doi.org/10.5281/zenodo.25252400) remains unchanged. The corrected rescore of saved draws is descriptive, not confirmatory.
- A follow-up was frozen before new draws ([25257889](https://doi.org/10.5281/zenodo.25257889)) and completed ([25349321](https://doi.org/10.5281/zenodo.25349321)). It reused saved cut draws and 9 items' saved kept draws, and added 620 new kept draws under the frozen rule. Its primary test covered 20 frozen pairs.
- A small second-model replication was conducted (`qwen/qwen3.8-27b`, four pairs, eight items). It is archived in `registration-pack/pairs-v3-replication/`, is not pooled with the primary result, and is too small to establish a threshold verdict.
- None of these studies independently establishes the complete multi-cycle Restorage Drift mechanism. No chain under protocol S1 has been run, and no data test the framework in human memory, organizations, or cultural transmission.

[`RESEARCH-HISTORY.md`](RESEARCH-HISTORY.md) traces each empirical claim to its dataset, protocol, analysis and archival record, and records the corrections and limits. The [v1.3.1 preprint record 25386527](https://doi.org/10.5281/zenodo.25386527) is a theory preprint, not a validation study.

---

## 🧠 The question

A system that compresses, reconstructs and stores again is usually measured once, at the end. That terminal measurement conflates several things that can happen on the way there, and it cannot tell a system whose candidates survived from one whose reconstruction filled the gap.

**The question:** under fixed resource constraints, what does an information state do across repeated cycles of removal, evidence decay and prior-weighted reconstruction — and which of those operations is responsible for which outcome?

```
[ Store ] ──▶ [ Compress ] ──▶ [ Reconstruct ] ──▶ [ Re-storage ]
                   │                    │                  │
            candidates removed   evidence decayed     prior-weighted
                   └──────────────┬─────────────────────┘
                                  ▼
                    [ Evolved information state ]
                                  │
              ┌───────────────────┼────────────────────┐
              ▼                   ▼                    ▼
      gradual probability   direct representational   delayed evidence-
           drift                   loss               mediated loss
```

---

## ⚖️ What is claimed — and what is not new

Convergence of iterated transmission on a learner's prior is not new. Griffiths and Kalish (2007) established it for iterated Bayesian learning, and Kirby, Dowman and Griffiths (2007) showed that the transmission bottleneck, rather than prior strength, governs how far the outcome departs from unbiased copying. **Neither result is claimed here.**

What the paper claims is narrower, and conditional:

| Operation | What it does | Where it sits |
| :--- | :--- | :--- |
| **Direct removal** | Deletes candidates outright | Irreversible; the support shrinks |
| **Evidence decay** | Drops evidence below an availability threshold | Reversible in principle, lossy in practice |
| **Reconstruction** | Refills the distribution from a power-weighted prior over survivors | The only operation that is reconstruction |

Under stated conditions the active candidate set is nested and eventually stabilizes; once it does, the reconstructed distribution converges to a power-weighted prior **restricted to the survivors**. Two systems with the same prior and parameters therefore reach different attractors if their compressions removed different candidates — which is what makes the attractor depend on history rather than on the prior alone.

Section 5.5 attributes the convergence itself to Griffiths & Kalish (2007) and claims only the restriction of that limit to the surviving support. Section 5.8 records why the fixed-*k* truncation used in earlier drafts cannot produce the second or third outcome: with positive retained weights it selects a support once and then does nothing.

Proposition 4 states the terminal support without assuming a fixed leader: when removal follows the relative floor of §5.2 and no evidence crosses threshold after some cycle, the candidates that clear the floor at that cycle survive exactly when their prior is at least $\theta^{(1-\alpha)/\beta}$ times the largest prior among them. The closed-form removal cycle is a corollary for a candidate that leads throughout. The evidence state $E_n$ is latent: §5.9 states that $S_n$ alone cannot separate direct removal from evidence decay, and that an independent measure is needed. S1 supplies a blinded text score as a proxy, not as $E_n$ itself.

---

## 🔁 The model, in two figures

<div align="center">

<img src="figures/fig1-cycle.png" alt="Figure 1: the operational cycle, with re-storage highlighted" width="620"/>

*Figure 1 — the operational cycle. Re-storage, not compression, is what makes the process iterative.*

<br/>

<img src="figures/fig2-drift.png" alt="Figure 2: prior-weighted reweighting on a fixed support at two reconstruction settings" width="620"/>

*Figure 2 — prior-weighted reweighting on a fixed support, at two reconstruction settings.*

</div>

Both figures are drawn by `figures/make_figures.py` at the parameters stated in the paper. They plot the model's own arithmetic, not data.

---

## ✅ What is established vs. not established

| Dimension | Established in Version `1.4.1` | Not established / requires empirical work |
| :--- | :--- | :--- |
| **Formal structure** | Separation of removal, evidence decay and reconstruction into three operations on one state | That any observed system behaves this way |
| **Derived results** | Three conditional results for a finite candidate universe — nested active support, finite support stabilization, convergence to a restricted power-weighted prior — and, from Proposition 4, a terminal support that is a prior-mass cutoff independent of the initial leader when removal follows a relative-mass floor, with the removal cycle in closed form while one candidate leads throughout | That the conditions hold in any real compression pipeline, or that the latent evidence state can be identified without an independent measure |
| **Distinguishability** | Three outcomes — gradual probability drift, direct representational loss, delayed evidence-mediated loss — that a terminal measurement need not separate | That the three are separable in practice, at achievable sample sizes |
| **Empirical evidence** | Related one-step paired-recovery studies have been run with frozen designs; the follow-up's 20-pair result is confirmatory for that narrow contrast, and a small four-pair qwen replication shows the same direction but is exploratory and too small for a threshold or generality verdict | That the full multi-cycle protocol has been run, or that the paired recovery study establishes the complete Restorage Drift mechanism |
| **Testability** | S1 specifies a proposed direct run with controls the framework cannot survive without, and a planned analysis | That any chain under protocol S1 has been run, that the forty-item set exists, or that the provisional §7.2 nulls are frozen; S1 is not ready for confirmatory execution |

---

## 🧪 How the framework could fail

Section 7 lists five conditions that would undermine it:

1. No measurable drift under strict resource constraints.
2. Drift that is white-noise divergence with no relation to priors.
3. No convergence or threshold behaviour across compression modes.
4. Chains sharing a prior that converge on different attractors.
5. A system claimed to instantiate the model reconstructs candidates that were demonstrably unavailable, with no separately specified generation mechanism.

S1 specifies the test. Two of its arms are controls the framework cannot survive without — **verbatim transport** (compression is not the mechanism) and **star topology** (re-storage is not the mechanism) — and a third separates instant from gradual drift.

---

## 📂 Repository contents

```text
├── Restorage Drift.md / .pdf / .docx     # The theory paper
├── Iterative-Summarization Protocol.*    # Supplementary Material S1: proposed direct-validation protocol
├── RESEARCH-HISTORY.md                   # Empirical record, archive checks and chronological history
├── review-packs/                         # Outside-review packs for the erratum and follow-up report
├── registration-pack/pairs-v3-replication/ # Frozen qwen replication code, data and report
├── figures/
│   ├── fig1-cycle.png                    # The operational cycle, re-storage highlighted
│   ├── fig2-drift.png                    # Prior-weighted reweighting, two settings
│   └── make_figures.py                   # Draws both, at the paper's parameters
├── build.py                              # Rebuilds both PDFs; runs the checker first
├── make_docx.py                          # Rebuilds the .docx files with fixed table geometry
├── fig-header.tex                        # LaTeX header shared by both PDF builds
├── check_thresholds.py                   # Recomputes every derived number; fails on disagreement
├── simulation.py                         # Section 5's sweep; the table is re-derived from it
├── tests/mutation_check.py               # Confirms the checker still catches each seeded fault
├── DEPOSIT.md                            # File inventory and reproduce commands
├── DECISIONS.md                          # The standing decisions, including the word limit
├── CHANGELOG.md                          # Version history, claim by claim
├── .zenodo.json                          # Deposit metadata
└── LICENSE                               # CC BY 4.0, with MIT for the scripts
```

| File | What it is |
|---|---|
| `Restorage Drift.md` | The theory paper, source text, 9,999 words |
| `Restorage Drift.pdf` `.docx` | The paper as built at `v1.4.1`: 22 pp |
| `Iterative-Summarization Protocol.md` | Supplementary Material S1, the proposed validation protocol, source text |
| `Item-Construction Standard.md` | Construction rules for item sets; included from the 19 December 2026 audit revision |
| `Iterative-Summarization Protocol.pdf` `.docx` | S1 as built at `v1.4.1`: 23 pp |
| `RESEARCH-HISTORY.md` | Chronological empirical record, checksums, evidence classification and traceability |
| `DEPOSIT.md` | Candidate tree inventory, byte sizes and reproduce commands; not a tagged deposit |

> **Build state.** The working tree carries post-preprint empirical-status, theory-manuscript and audit corrections. These
> rebuild the pair as 22 pp for the paper and 23 pp for S1 from the Markdown in this tree; they
> are not the 19 pp / 16 pp files in the frozen v1.3.1 preprint record (25386527). `python build.py`
> and `python make_docx.py` reproduce the working-tree files byte for byte; `DEPOSIT.md`'s
> inventory and artifact digests are regenerated for this tree. The frozen `v1.0.0` record keeps
> the earlier builds.

---

## 🛠️ Build and verification

Requires Pandoc and a LaTeX distribution providing `pdflatex`.

```bash
python build.py
```

That rebuilds `Restorage Drift.pdf` and `Iterative-Summarization Protocol.pdf`. It first runs `check_thresholds.py`, which recomputes the protocol's derived numbers: every alpha, beta and power in Section 7.1 from that row's unit count, no-effect rate and line, and the Section 9 cost table's call counts, token estimates, band-share sensitivities and coding hours from the stated design. It stops the build when the table, the note beneath it, the prediction text or the design statements disagree with the arithmetic. Both of its passes run the checker with `--build`, which verifies the documents against their arithmetic and quoted counts but leaves the deposit alone: a tree being prepared for a release has no tag yet and its binaries are about to be replaced, so the inventory, the tag and the four digests belong to the release check. Run `python check_thresholds.py` at the tag to verify them.

```bash
python check_thresholds.py        # the numbers, the inventory, and every quoted count
python check_thresholds.py --inventory TAG  # print a release tag's inventory block
python check_thresholds.py --inventory TAG --verify  # hold the pasted copy to that tag
python check_thresholds.py --archive  # also re-download the served archive and hash every member
python tests/mutation_check.py    # every seeded fault; all must be caught, none may skip
python check_thresholds.py --counts
```

On this audit branch there is no release tag: `DEPOSIT.md` uses `HEAD` in its reproduce
command, and a plain check compares the candidate inventory with `HEAD`. At a release, the
inventory check needs the release tag in the clone: it hashes every listed file and compares
it with the tag's blob, and a clone without the tag **fails** rather than passing without a
comparison — a shallow CI checkout is exactly the case that matters. Fetch tags with
`git fetch --tags`, or fetch one branch tag with
`git fetch origin refs/tags/TAG:refs/tags/TAG`. A checkout that carries no tags by design
— a source archive downloaded from the record, say — opts out explicitly with `--no-archive`,
which reports in its output that the comparison did not happen; `python build.py --no-archive`
forwards the flag to both of its checker passes. Adding `--archive` goes further and re-downloads
the served archive, checks its MD5 against the record's, and compares every member
with the same rows; the record it reads is the `v1.4.0` deposit, and it first holds that archive to the `DEPOSIT.md` carried inside it; comparing the two
manifests then reports a member whose row moved as newer than the deposit, and a member whose
bytes moved without its row as a contradiction.

Word count, with the LaTeX layout blocks stripped and the result split on Unicode whitespace. The definition is locale-independent on purpose: GNU `wc -w` gives 5,142 for S1 under `LC_ALL=C` and 5,167 under `C.UTF-8`, so the pipeline this file used to recommend undercounted both documents by however the shell was configured. Current count: 9,999 words, within the 10,000-word limit this preprint series sets. That limit is the author's own, stated at 1.2.7 and recorded in `CHANGELOG.md`, and may be raised only by a later decision recorded in [`DECISIONS.md`](DECISIONS.md). The decision — what the limit covers and what would count as a change — is recorded there.

A single file by hand:

```bash
pandoc "Restorage Drift.md" -o "Restorage Drift.pdf" \
  --pdf-engine=pdflatex --pdf-engine-opt=-interaction=nonstopmode \
  --pdf-engine-opt=-halt-on-error --include-in-header fig-header.tex \
  -V geometry:margin=1in -V fontsize=11pt
```

---

## 🧾 Held outside this record

`Item-Construction Standard.md` is now included in the repository so the construction rules are auditable; the legacy pilot sets remain working material. Two other working documents are in neither this repository nor the frozen `v1.4.0` release, and neither is cited by the paper:

- `Human Restorage Study.*` — human-study design, v1.2. Its own header says it is not a supplement.
- `Registration Fields Draft.md` — draft OSF preregistration fields, derived from S1: its error ceilings, Holm family, count lines and design figures are the protocol's own values and are re-checked against it on every build made where the file exists. Its three open values are settled: an open-weights snapshot pinned by provider, repository, revision, quantization and engine version; one OSF project holding every artifact class; and a 10% share at which a compromised arm is flagged rather than voided. The file carries no proposal markers and is ready to file; it has not been filed. The exclusion rules were never open: five objective clauses, three redraws, and no rule added after the first chain.

---

## 🏷️ Versioning policy

Semantic versioning, with one exception: the record moves when **a claim, a threshold, or a `DEPOSIT.md` inventory line** moves — not when wording is polished.

- **`MAJOR`** — a change to a stated result, or to the definition of an operation.
- **`MINOR`** — new material that tests or extends the theory without altering it.
- **`PATCH`** — corrections that leave every claim, threshold and inventory line where it was.

Version `1.0.0` is the first published tree, `1.1.0` added Proposition 4's relative-mass floor, and `1.2.0` added Section 5's parameter sweep, the two-candidate lemma and a closed form for `T_A`. `1.2.1` amended S1's probe so each candidate is offered as its label and text — the wording the registration pack and the harness already use, since a bare label has no referent. `1.2.2` moved the version lines and the citations to the deposit's version DOI. `1.2.3` taught `--archive` to hold the served archive to the `DEPOSIT.md` inside it instead of to a hand-kept list. `1.2.4` stated Section 5.6's closed form under both of its conditions, with `simulation.py` refusing to apply it otherwise and a checker plus a seeded fault holding the two together. `1.2.5` moved the README byline to Independent Researcher, as the paper and `.zenodo.json` had it. `1.2.6` added the self-consuming-training, retraining-stability, iterated-learning and formal/functional-competence citations, paid for by trimming repetition in §2, §4, §5.7–5.9 and §6. `1.2.7` restored those twelve passages, so the paper stood at 7,673 words. `1.2.8` gives each of the five citations a sentence saying what it supports, bringing the paper to 7,799 words, and records in the limit line itself where the 8,000-word limit comes from. `1.2.9` gives that limit a decision record of its own in `DECISIONS.md` — where the 8,000 comes from, what it covers, and that 8,500 needs the author's express permission — and links it from the limit line. `1.2.10` moved the citation to `v1.2.9`, the deposit that then existed, and stated the rule that makes a one-version lag unavoidable. `1.2.11` moved the citation to `v1.2.10` and corrected two statements in the 1.2.10 notes. `1.2.12` added `release.py` and `RELEASING.md`, fixed two stale lines in `DEPOSIT.md`, and moved the citation to `v1.2.11`. `1.3.0` was the previous deposit: it ships the post-tag amendments to the paper and S1, raises the word limit to 10,000, adds three probe-policy decisions to `DECISIONS.md`, makes `release.py check` reject a skipped fold-in, and the post-deposit update moves the citation to `v1.3.0`. `1.3.1` synced the paper with the published preprint (record 25386527) and added the frozen qwen replication folder. `1.4.0` added the prediction audit, evidence map, reproduction guide, submission package and empirical-status corrections; its published archive is Zenodo record 25395765. `1.4.1` is the current audit revision: it includes `Item-Construction Standard.md`, corrects Prediction 5c's pair null to a dependence-free `1/4`, adds provisional paired-design calibrations for Predictions 1, 5a, 5b, 7 and 9 (unfrozen; Section 7.1 rates remain planning arithmetic), states that the 40-item confirmatory set is not built, and rebuilds S1 at 23 pp. `CHANGELOG.md` records each change and its reason.

---

## 📖 Citation

The deposit this tree cites is the Zenodo record, [10.5281/zenodo.25395765](https://doi.org/10.5281/zenodo.25395765), which holds the repository at tag `v1.4.0`: `nueraresearch/Restorage-Drift-v1.4.0.zip`, 1,955,291 bytes, MD5 `5483164b5e7f9e8d8fd0ba9d97aea98e`. Version 1.4.0 ships the theory-paper strengthening, empirical-status corrections, prediction audit, evidence map, reproduction guide and venue-neutral submission package. Publishing a release deposits it; the concept DOI [10.5281/zenodo.24655062](https://doi.org/10.5281/zenodo.24655062) always resolves to the newest version. The v1.3.1 preprint is record 25386527; the latest repository deposit is `v1.4.0`, and this tree is the `v1.4.1` audit revision. Read the paper on the lab site: <https://nueraresearch.com/papers/restorage-drift/>. Cite the deposited version:

```bibtex
@article{beebe2026restorage,
  author    = {Beebe, J.B.T.},
  title     = {Restorage Drift: A Theory of Information State Evolution Under
               Repeated Compression and Reconstruction},
  journal   = {Nuera Research and Developmental Laboratories Preprints},
  year      = {2026},
  version   = {1.4.0},
  doi       = {10.5281/zenodo.25395765},
  url       = {https://doi.org/10.5281/zenodo.25395765}
}
```

Repository: https://github.com/nueraresearch/Restorage-Drift/tree/v1.4.1

---

## 📄 Licence

Everything here, and in the archived record, is **[CC BY 4.0](LICENSE)**. The build scripts are additionally available under MIT, at your option. See `LICENSE`.
