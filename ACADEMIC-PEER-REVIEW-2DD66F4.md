# Academic Peer Review — Numbered Reviewer Report (commit `2dd66f4`)

**Branch:** `audit/v1.5.0-integrity-gate`  
**Commit reviewed:** `2dd66f45567955f483944196b280091b307d574d`  
**Source review date:** 20 December 2026  
**Report prepared:** 21 December 2026  
**Source:** adversarial academic peer review of the v1.5.0 audit candidate, sections 1–15.  
**Purpose:** turn that review into numbered comments mapped to exact manuscript and protocol sections, each with a required author response. This report adds no evidence, closes no gate, and is not itself an independent review.

> **Scope note.** The source review inspected the current manuscript, README, comparator, and relevant research-accountability and release material. The reviewer states that they did not independently execute the complete test suite, re-derive every mathematical result, or complete a source-by-source audit of every reference. This report is therefore advisory. It does not replace the open external mathematical review, full reference audit, or independent construct-validity review.

All manuscript line numbers refer to `Restorage Drift.md` at commit `2dd66f4`.

## Summary index

| ID | Severity | Topic | Primary locations | Status at this revision |
| :--- | :--- | :--- | :--- | :--- |
| M01 | Critical | Overall verdict and publication readiness | Abstract; §1; §7; README; DEPOSIT | Open |
| M02 | High | General framework versus exact instantiation | Abstract; §1; §2; §4; §5; §7; S1 §§1–2 | Partly addressed |
| M03 | Critical | Independent mathematical review of Proposition 4 | §5.2; §5.5 Proposition 4 and corollary; Proposition 4 audit; C04 | Open |
| M04 | Critical | Novelty, differentiation, and C13 | §1; §4; §5; §7; C13; theoretical-differentiation audit | Open |
| M05 | Critical | Construct validity of the text-support proxy | §5.1; §5.9; S1 §6 and §6.1; C09–C10; prediction audit | Partly addressed; validation not run |
| M06 | High | Status of the Resource Constraint Principle | §2; §5.7; §6; S1; C14 | Partly addressed |
| M07 | High | S1 readiness and evidential-outcome hierarchy | S1 §§6–10; §5.9; §7; C11; prediction audit | Partly addressed |
| M08 | High | Empirical scope and limits of the follow-up and replication | Abstract; §1; §6; §7; README; research history | Largely in place; preserve |
| M09 | High | Formal comparison table against neighbouring models | §4; §5 final comparison; comparator and baseline records | Open |
| M10 | Medium | Mutation-test coverage limit and separation of verification claims | DEPOSIT residual limits; CHANGELOG; mutation harness | Limitation added to DEPOSIT in this revision |
| M11 | Medium | Documentation authority hierarchy | README; claim register; evidence map; audit documents; DEPOSIT | Open |
| M12 | Critical | Three separate independent review workstreams | Proposition 4 audit; theoretical-differentiation audit; S1 §6.1; DEPOSIT; C04/C10/C13 | Open |
| M13 | High | Required revision priority schedule | Review §12; tracked across all documents above | Open |
| M14 | Critical | Keep v1.5.0 in audit status | DEPOSIT candidate notice; README; release notes; C04/C10/C13 | Open; no tag or release made |
| m01 | Minor | Proposition 1 is conditional, not evidence about real systems | §5.5 Proposition 1 | In place; preserve |
| m02 | Minor | Proposition 2 is a structural lemma, not substantial novelty | §5.5 Proposition 2; §4; C02 | In place; preserve |
| m03 | Minor | Proposition 3 convergence has precedents; claim only the support interaction | §5.5 Proposition 3; §4; abstract; C03 | In place; preserve |
| m04 | Minor | Keep the Proposition 4 qualification on post-initial-removal support `B` | §5.5 Proposition 4; §7 discriminating contrasts; C04 | In place; preserve |
| m05 | Minor | A separate evidence variable is not novelty by itself | §4; §5.1; §5.9; C09; C13 | Partly addressed |
| m06 | Minor | One-model and one-setting generality limits; proxy failure interpretation | S1 §6; §7.2; §9; §10; C11–C12 | Partly addressed |
| m07 | Minor | Preservation checklist P01–P06 | §1; §2; §4; §5.1; §5.7; §5.9; §7; research history; comparator records | Preserve |
| m08 | Minor | Reviewer scope is advisory, not independent verification | Whole record; DEPOSIT; theoretical-differentiation audit | Recorded; gates stay open |

---

## Major comments and required author responses

### M01 — Overall verdict and publication readiness

**Reviewer comment.** Recommendation: major revision, not abandonment. The project has a coherent mathematical object and a defensible theoretical-preprint basis, but it is not ready for a journal submission claiming a new, empirically grounded general theory of information evolution. Passing mutation tests do not change that verdict.

**Exact location.** Abstract (line 13); §1 (lines 21–25); §7 status paragraph (lines 369–373); README “What is established vs. not established” (lines 111–121); `DEPOSIT.md` candidate notice (lines 63–76); `RELEASE_NOTES.md`; `submission/`.

**Required author response.** State clearly in the manuscript, README, submission package, and any public summary that the current contribution is a conditional model-specific formal analysis plus a validation agenda, not an established general theory or empirical finding. Record the major-revision/audit status in the release record. Do not submit or publish under an unqualified theoretical-contribution or empirical claim until the critical gates in M03, M04, M05, and M12 are closed.

**Status at this revision.** Open. The manuscript already uses qualified language, but the review verdict remains major revision.

### M02 — General framework versus exact mathematical instantiation

**Reviewer comment.** Separating removal, evidence decay, and prior-weighted reconstruction is useful. The risk is that the paper moves between the broad conceptual cycle `S_{n+1} = R(C(S_n), P)` and the narrower instantiation without marking that they are not interchangeable. The propositions follow from the latter, not every system that compresses, reconstructs, and re-stores.

**Exact location.** Abstract (line 13); §1 (lines 21–42); §2 operational cycle and equation (lines 46–70); §4 final comparison paragraph (line 167); §5 opening, status, and scope conditions (lines 171–179); §7 opening (lines 371–373); S1 §1 and §2 (lines 9–28).

**Required author response.** Add one explicit four-level statement at first use, then maintain it throughout: (1) the general conceptual framework; (2) the specific mathematical instantiation; (3) the propositions derived from that instantiation; (4) the empirical operationalization in S1. State in the Abstract, §1, §2, §5, and §7 that the propositions apply only to the stated instantiation and its assumptions. Audit every sentence that attributes a consequence to “the framework” or to compression–reconstruction systems generally, and rewrite it to name the level it belongs to.

**Status at this revision.** Partly addressed. Several local qualifications exist, but no single four-level classification is stated and maintained across all sections.

### M03 — Independent mathematical review of Proposition 4

**Reviewer comment.** Proposition 4 is the strongest original result. The correction that terminal membership is conditionally independent of the later starting distribution `S_N` only when the post-initial-removal support `B` is held fixed is correct; the initial record still affects `B` and `P*`. The proof still needs independent line-by-line verification, specifically on: (1) strict removal inequality versus equality-survival; (2) threshold derivation at every boundary case; (3) whether `P*` is always defined under the stated nonempty-support assumptions; (4) whether no-later-evidence-crossing is sufficient at every step; (5) permitted parameter boundary values; (6) whether assumptions are necessary or only sufficient.

**Exact location.** §5.2 removal rule (lines 195–208); §5.5 Proposition 4 and proof/limits (lines 263–271); corollary (lines 273–297); §7 discriminating contrast (line 382); `PROPOSITION-4-MATHEMATICAL-AUDIT.md` status, boundary audit, and open item 6; `tests/proposition4_regression.py`; `CLAIM-REGISTER.md` C04.

**Required author response.** Obtain a written independent proof audit from a mathematically competent second reader using a frozen copy of §5.1–§5.5 and the audit document. Require a line-by-line verdict that addresses each of the six questions, including equality/tie cases, empty or singleton support, parameter limits, and sufficiency versus necessity. Record the reviewer, date, frozen inputs, and verdict. Do not describe the internal audit or computational tests as external verification. Keep C04’s external-verification status open until that record exists.

**Status at this revision.** Open, critical. Internal audit and boundary tests exist; no external proof review is recorded.

### M04 — Novelty, differentiation, and C13

**Reviewer comment.** The novelty problem is the largest academic risk. The possible contribution is the exact combination `(K_n, E_n, S_n, P)` with irreversible inventory, separate evidence state, availability threshold, relative-mass removal, power-prior reconstruction, and the derived terminal-support condition. Literature overlap is substantial. A separate variable `E_n` does not establish a new construct by itself; it must change predictions, explanatory capacity, or empirical identification. Do not claim the first theory of repeated compression and reconstruction, a new general law of memory, or priority.

**Exact location.** §1 contribution statement (lines 19–25); §4 related work and final comparison (lines 150–167); §5 opening (line 171); §5.1 state variables (lines 181–193); §5.9 (lines 343–351); §7 (lines 371–382); `CLAIM-REGISTER.md` C09 and C13; `THEORETICAL-DIFFERENTIATION-AUDIT.md` open gates; `FORMAL-BASELINE-COMPARISON.md`; `SEMANTIC-COMPRESSION-COMPARATOR.md`.

**Required author response.** Complete the source-by-source reference audit and a dedicated search for prior models combining irreversible support selection, separate evidence retention, and prior-weighted reconstruction. State that Restorage Drift proposes and analyzes a particular recursive architecture and that theoretical differentiation remains under investigation. Identify a concrete discriminating result or prediction that the nearest model cannot reproduce without the proposed mechanism; if none survives, narrow the novelty claim. Remove any broad priority or field-level novelty language. Keep C13 **Not established** until the external literature review is recorded.

**Status at this revision.** Open, critical. C13 is correctly marked Not established; the full literature audit and closest-model search are not complete.

### M05 — Construct validity of the text-support proxy

**Reviewer comment.** The latent evidence state `E_n(x)` is distinct from reconstructed probability `S_n(x)` and response frequency. S1’s blinded text-support coding is better than using response frequency, but it may measure explicit mention, semantic entailment, summary recoverability, retained information, or coder interpretation rather than `E_n`. The proxy must be shown to distinguish retained evidence from prior-based reconstruction. This is a major unresolved empirical issue; C10 remains provisional.

**Exact location.** §5.1 (lines 181–193); §5.9 Identification (lines 343–351); S1 §6 measures (lines 93–130) and §6.1 construct-validity plan (lines 131–148); `PREDICTION-AUDIT.md`; `CLAIM-REGISTER.md` C09 and C10; README status table.

**Required author response.** Keep `E_n` latent and keep the proxy separate from the construct. Extend the construct-validity plan to require: inter-rater reliability; agreement across coding procedures; discriminant validity against response probability; sensitivity to paraphrase and semantic equivalence; prediction of independent candidate recoverability; and discrimination of retained evidence from prior-based reconstruction. State the criterion-validation limitation: current checks are convergent and internal, not validation against an independent criterion. State what observation would invalidate the proxy and that proxy failure makes pathway attribution inconclusive, not the whole model false. Keep C10 provisional until validation is run.

**Status at this revision.** Partly addressed. S1 §6.1 pre-specifies reliability, rubric calibration, convergent association, near-redundancy checks, and falsifying patterns; no validation study has been run and no independent criterion measure exists.

### M06 — Status of the Resource Constraint Principle

**Reviewer comment.** Downgrading the Resource Constraint Principle to a motivating hypothesis is necessary. The model does not derive a mapping from resource budget to `(θ, ρ, α, β)`. The paper should distinguish resource constraints as motivation, as an experimental manipulation, and as a formal causal mechanism. Only the first is currently established; the second is proposed; the third is unestablished. Do not elevate it back into an independent explanatory principle.

**Exact location.** §2 Resource Constraint Principle (lines 66–70); §5.7 Resource Budget: Hypotheses, Not Theorem (lines 325–331); §6 (lines 363–367); S1 resource-budget arms and sections; `CLAIM-REGISTER.md` C14; `THEORETICAL-DIFFERENTIATION-AUDIT.md`.

**Required author response.** Add the three-way distinction explicitly in §2 and §5.7 and carry it into S1. State that no derived budget-to-parameter mapping exists, that any budget manipulation is an experimental variable requiring independent definition, and that a formal causal mechanism is not established. Keep C14 **Not established** and described as a motivating hypothesis.

**Status at this revision.** Partly addressed. The manuscript already calls the principle a motivating hypothesis and denies a derived mapping; the three-way distinction is not explicit.

### M07 — S1 readiness and evidential-outcome hierarchy

**Reviewer comment.** S1 is a valuable protocol and correctly separates latent constructs, observable records, proxies, and derived statistics. It is not ready for confirmatory execution. The text-support proxy remains provisional; some thresholds rest on planning assumptions; probe-derived distributions are not direct measurements of the internal stored state; response behaviour may change independently of stored text; the design does not automatically separate direct removal from evidence decay; and one model and one summarization setting cannot establish cross-system generality. S1 needs a hierarchy of evidential outcomes: prediction succeeds, prediction fails, proxy fails validation, one model succeeds, independent replication succeeds. A failed proxy must not count as decisive falsification of the mathematical theory; a successful proxy is not direct observation of the latent state.

**Exact location.** S1 §6 and §6.1 (lines 93–148); §7.1 thresholds (lines 176–206); §7.2 calibrations (lines 207–229); §9 power and cost (lines 246–270); §10 what the design cannot show (lines 271–278); `PREDICTION-AUDIT.md`; `CLAIM-REGISTER.md` C10–C11; manuscript §5.9 and §7 status (line 373).

**Required author response.** Add an explicit evidential-outcome table stating what each outcome can and cannot establish: prediction success supports the operationalized prediction; prediction failure bears on the tested instantiation; proxy failure is inconclusive about the latent construct; one-model success is evidence about that model and task; independent replication strengthens generality only within the replicated scope. State that proxy failure removes the basis for evidence-pathway attribution, not the recursion, and that proxy success is not direct measurement of `E_n`. Keep S1 marked not ready for confirmatory execution until the proxy validation, calibration freeze, and item-set gates close.

**Status at this revision.** Partly addressed. §6.1 gives falsifying patterns, §10 states one-model and textual-score limits, and the nulls remain unfrozen; the evidential-outcome hierarchy table is missing.

### M08 — Empirical scope and limits

**Reviewer comment.** The correction history is right: the initial target-label error is acknowledged, affected results are withdrawn, and the corrected rescore is not confirmatory. The frozen follow-up is more defensible but tests only a one-step kept-versus-cut recovery contrast. It does not test repeated re-storage, the multi-cycle recursion, evidence decay, terminal-support cutoff, attractor formation, or the Resource Constraint Principle. The four-pair second-model replication is too small for generality. Keep this narrow scope prominent in the abstract, discussion, repository overview, and public description.

**Exact location.** Abstract (line 13); §1 Theoretical scope and empirical evidence (line 25); §6 cross-system hypotheses (lines 363–367); §7 status (line 373); README “Empirical research status” and “What is established vs. not established” (lines 36–45, 111–121); `RESEARCH-HISTORY.md`; `EVIDENCE-MAP.md`; `CLAIM-REGISTER.md` C06–C08 and C16; `submission/`.

**Required author response.** Keep one consistent narrow description across the manuscript, README, submission package, and any public site summary: the confirmatory result is the frozen 20-pair one-step contrast only; the qwen four-pair replication is exploratory and too small; no multi-cycle study has been run. Do not cite the one-step result as evidence for any §5.5 mechanism, and keep the withdrawn initial study withdrawn.

**Status at this revision.** Largely in place. Preserve this wording and audit any external summary against it.

### M09 — Formal comparison table against neighbouring models

**Reviewer comment.** The finite-state semantic-compression comparator is useful, especially its negative result: a stochastic encoder–decoder can regenerate candidates, while deterministic MAP–MAP can collapse support without producing Proposition 4’s prior-mass cutoff. But it is not a faithful reproduction of the trained 2020 VAE models and not an implementation of the complete 2025 adaptive-compression framework. It is a finite-state surrogate. Add a formal comparison table covering state representation, absorbing support, whether missing candidates can reappear, whether a separate evidence state exists, whether reconstruction is prior-weighted, whether terminal support has an analytic characterization, and whether the evidence is theoretical, simulated, or empirical.

**Exact location.** §4 semantic-compression, adaptive-compression, iterated-learning, and model-collapse paragraphs (lines 150–167); §5 final comparison paragraph (lines 167–179); §5.10 ablation checks (lines 353–357); `SEMANTIC-COMPRESSION-COMPARATOR.md`; `FORMAL-BASELINE-COMPARISON.md`; `BASELINE-ABLATION-RESULTS.md`; `CLAIM-REGISTER.md` C13.

**Required author response.** Add one comparison table with the seven requested columns across the closest frameworks, including iterated Bayesian learning, semantic compression (2020), adaptive compression (2025), the 2026 path-dependent program-induction preprint, recursive model-collapse accounts, and Restorage Drift. Mark each cell as theoretical, simulated, or empirical. Keep the surrogate caveat and do not present the table alone as proof of novelty or priority.

**Status at this revision.** Open. The prose comparison and surrogate caveats exist; the consolidated comparison table is absent.

### M10 — Mutation-test coverage limit and separation of verification claims

**Reviewer comment.** The release record must separate four propositions: (1) the harness executes successfully; (2) the seeded mutations are caught; (3) the independent execution environment is verified; (4) the underlying scientific claims are valid. Passing mutation tests establishes sensitivity to the selected mutations, not exhaustive coverage of all possible semantic or scientific errors. Passing a clean-checkout test does not establish Proposition 4. Keep the repair record, but add an explicit coverage limitation.

**Exact location.** `DEPOSIT.md` “Residual verification limits” (lines 365–369); CHANGELOG audit-candidate clarification; `tests/mutation_check.py`; `PROPOSITION-4-MATHEMATICAL-AUDIT.md`; `CLAIM-REGISTER.md` C04.

**Required author response.** Add the statement that zero seeded mutation misses does not demonstrate exhaustive detection of all possible semantic or scientific errors. Keep the four verification claims separate in the release record. Keep the repair record and no-waiver statement, but do not use the harness as evidence for Proposition 4 or for any scientific claim. Record independent clean-checkout execution separately when a second party performs it.

**Status at this revision.** The coverage limitation was added to `DEPOSIT.md` in this revision. The distinction between harness execution, mutation catches, independent execution, and scientific validity remains a release-record requirement; independent execution is still open.

### M11 — Documentation authority hierarchy

**Reviewer comment.** The repository has many supporting layers, which helps transparency but risks documentary complexity exceeding clarity and producing status drift. Establish a formal authority order: manuscript; claim register; evidence map; mathematical audit; prediction audit/S1; research history; release record. The claim register should control claim status, and README and the website should derive summaries from it.

**Exact location.** README contents and status sections (lines 111–180); `CLAIM-REGISTER.md`; `EVIDENCE-MAP.md`; `PROPOSITION-4-MATHEMATICAL-AUDIT.md`; `PREDICTION-AUDIT.md`; `Iterative-Summarization Protocol.md`; `RESEARCH-HISTORY.md`; `DEPOSIT.md`; external lab page.

**Required author response.** Declare the seven-level authority order in a visible entry point and state that `CLAIM-REGISTER.md` is the controlling record for epistemic status. Make README and the lab page defer to it rather than restating status independently. Audit for conflicting status statements and record the change.

**Status at this revision.** Open. No explicit authority hierarchy is declared.

### M12 — Three separate independent review workstreams

**Reviewer comment.** Do not add another broad explanatory section. Set up three independent reviews because they test different claims: (A) mathematical review of the frozen Proposition 4 proof; (B) literature review searching for prior models combining irreversible support selection, separate evidence retention, and prior-weighted reconstruction; (C) construct-validity review of whether S1’s text-support proxy distinguishes retained evidence from prior-based reconstruction. Keep v1.5.0 in audit status until these questions have satisfactory answers. The next useful deliverable is a numbered reviewer report mapped to manuscript sections with a required author response.

**Exact location.** `PROPOSITION-4-MATHEMATICAL-AUDIT.md` open item 6; `THEORETICAL-DIFFERENTIATION-AUDIT.md` open gates (lines 340–348); S1 §6.1; `DEPOSIT.md` residual limits; `CLAIM-REGISTER.md` C04, C10, C13; manuscript §5.5, §5.9, §7.

**Required author response.** Record the three workstreams separately in the release record, each with frozen inputs, the question asked, required reviewer competence, and required written output. Record completion evidence for each before tagging or depositing. Do not treat this report as satisfying any of the three workstreams.

**Status at this revision.** Open, critical. The external proof review and reference audit are recorded as open; a separate external construct-validity review is not yet recorded as a workstream.

### M13 — Required revision priority schedule

**Reviewer comment.** The review gives a priority table of nine required revisions: independent proof review of Proposition 4; complete reference audit; construct validity of the evidence proxy; framework-versus-instantiation distinction; Resource Constraint Principle status; execute S1 only after proxy and design gates; formal comparison table; consolidate documentation authority; add mutation-test coverage limitations.

**Exact location.** The priority mapping table in section F below; tracked across Abstract, §1, §2, §4, §5.1, §5.5, §5.7, §5.9, §7, S1 §§6–10, `CLAIM-REGISTER.md`, `DEPOSIT.md`, and the audit documents.

**Required author response.** For each priority row, record an explicit disposition (accept and schedule, defer with a named gate, or reject with a scientific reason), an owner, and the document where the response will appear. Record the disposition in the claim register or CHANGELOG. Do not mark a row complete until the required evidence exists.

**Status at this revision.** Open. This report supplies the mapping; no dispositions are recorded yet.

### M14 — Keep v1.5.0 in audit status

**Reviewer comment.** Separate the three questions: there is a coherent mathematical object (yes); the project has established a new theory (not yet); it is ready for publication (depends on the kind of publication). As a carefully qualified theoretical preprint it has a defensible basis; as a journal submission claiming a new empirically grounded general theory it is not ready. Keep v1.5.0 in audit status until the three questions are answered.

**Exact location.** `DEPOSIT.md` candidate notice and residual limits; `README.md` version/status notice and “What is established vs. not established”; `RELEASE_NOTES.md`; `THEORETICAL-DIFFERENTIATION-AUDIT.md` open gates; `CLAIM-REGISTER.md` release gate.

**Required author response.** Keep the branch as an unreleased audit candidate. Do not create a `v1.4.1` or `v1.5.0` tag, GitHub release, or Zenodo deposit until the critical gates close. Record an explicit release-owner decision distinguishing a qualified preprint from a journal submission and keep C04/C10/C13 statuses aligned across documents.

**Status at this revision.** Open. No tag or release exists; the candidate notice is in place.

---

## Minor comments and required author responses

### m01 — Proposition 1 is conditional, not evidence about real systems

**Reviewer comment.** Nested support is valid under the stated irreversible removal and non-increasing evidence rules. It is not evidence that actual memory systems behave this way.

**Exact location.** §5.5 Proposition 1 and reading (lines 235–239); §7 (line 373).

**Required author response.** Keep the conditional wording and the explicit limits: it needs no finite `X`, fixed prior, or reconstruction, and gives no timing or identity of survivors. Do not use it as a real-system finding.

**Status at this revision.** In place; preserve.

### m02 — Proposition 2 is a structural lemma, not substantial novelty

**Reviewer comment.** Finite support stabilization follows from finiteness and nesting. It is a useful structural lemma, not independently a substantial novelty claim.

**Exact location.** §5.5 Proposition 2 and reading (lines 241–245); §4; `CLAIM-REGISTER.md` C02.

**Required author response.** Present it as a conditional structural consequence of finite `X` and nesting, not as a novelty claim. Keep the nonempty-limit and unbounded-`X` limits.

**Status at this revision.** In place; preserve.

### m03 — Proposition 3 convergence has precedents; claim only the support interaction

**Reviewer comment.** The derivation of convergence to `P^{β/(1−α)}` on fixed support is clean, but prior-shaped convergence has precedents in iterated Bayesian learning. The possible contribution is the interaction between convergence and a potentially history-dependent surviving support.

**Exact location.** §5.5 Proposition 3 and reading (lines 247–259); §4 iterated-learning paragraph (lines 161–165); Abstract (line 13); `CLAIM-REGISTER.md` C03.

**Required author response.** Keep the Griffiths and Kalish (2007) precedent and state that the model-specific claim is the support over which the limit is taken, not convergence itself. Do not present `P^{β/(1−α)}` convergence as new.

**Status at this revision.** In place; preserve.

### m04 — Keep the Proposition 4 qualification on post-initial-removal support `B`

**Reviewer comment.** The corrected interpretation is right: conditional on the same post-initial-removal support `B`, terminal membership is independent of the later starting distribution `S_N`. The initial record still matters because it affects which candidates enter `B` and therefore `P*`.

**Exact location.** §5.5 Proposition 4 (lines 263–271); §7 discriminating contrast (line 382); `CLAIM-REGISTER.md` C04.

**Required author response.** Keep the `B`-conditioned statement and the note that the starting record affects `B` and `P*` wherever the result is summarized. Do not shorten it to unconditional path independence.

**Status at this revision.** In place; preserve.

### m05 — A separate evidence variable is not novelty by itself

**Reviewer comment.** Adding a separate `E_n` does not establish a new construct unless its role changes predictions, explanatory capacity, or empirical identification.

**Exact location.** §4 final comparison (line 167); §5.1 (lines 181–193); §5.9 Identification (lines 343–351); `CLAIM-REGISTER.md` C09 and C13.

**Required author response.** State explicitly that the formal separation must earn its place through a discriminating prediction or independent identification. Do not claim the separate evidence state as a novelty until that difference is shown. Keep empirical identification of `E_n` open.

**Status at this revision.** Partly addressed. The manuscript notes the latent variable and identification limits; the direct novelty caution should be explicit in the contribution discussion.

### m06 — One-model and one-setting generality limits; proxy failure interpretation

**Reviewer comment.** One model and one summarization setting cannot establish cross-system generality. Probe-derived distributions are not direct measurements of the stored state. Response behaviour may change independently of the stored text. The protocol does not automatically separate direct removal from evidence decay, and proxy failure must not be treated as decisive falsification of the mathematical theory.

**Exact location.** S1 §6 measures and §6.1 (lines 93–148); §7.1–§7.2 (lines 176–229); §9 (lines 246–270); §10 (lines 271–278); `CLAIM-REGISTER.md` C11–C12.

**Required author response.** State these limits where the design is described, not only in the limitations section. Keep probe measurements as estimates with explicit assumptions, keep pathway classification separate for removal and evidence crossing, and state that proxy failure is inconclusive about the latent theory.

**Status at this revision.** Partly addressed. §10 states one-model and textual-score limits; §6.1 says a failed proxy does not refute the recursion. Keep prominent and align with M07’s outcome table.

### m07 — Preservation checklist

**Reviewer comment.** Do not remove the withdrawn-result history, do not inflate empirical results, do not remove the latent-variable limitation, do not claim novelty prematurely, do not turn the Resource Constraint Principle back into a law, and do not present the comparator as a faithful reproduction of earlier neural models.

**Exact location and required response.** See table P01–P06 below.

**Status at this revision.** Preserve all six.

### m08 — Reviewer scope is advisory, not independent verification

**Reviewer comment.** The source review did not independently execute the complete suite, re-derive every mathematical result, or complete a source-by-source reference audit.

**Exact location.** Whole repository record; `DEPOSIT.md` residual limits; `THEORETICAL-DIFFERENTIATION-AUDIT.md` open gates; `PROPOSITION-4-MATHEMATICAL-AUDIT.md`.

**Required author response.** Record this review as advisory and keep the external proof, reference, and construct-validity gates open. Do not cite this review as independent verification or as closure of any gate.

**Status at this revision.** Recorded; gates remain open.

---

## Preservation checklist (review §13)

| ID | Must be preserved | Exact location | Required author response |
| :--- | :--- | :--- | :--- |
| P01 | Withdrawn-result history and target-label error correction | §1 (line 25); README empirical status (lines 36–45); `RESEARCH-HISTORY.md`; `EVIDENCE-MAP.md`; `CLAIM-REGISTER.md` C16 | Keep erratum record 25254730 and the withdrawal; never restore affected counts to evidence. |
| P02 | Narrow empirical result, not inflated | Abstract (line 13); §1 (line 25); §7 status (line 373); README (lines 36–45, 111–121); C06–C08 | Keep one-step, one-model, frozen-subset scope and keep the four-pair replication exploratory. |
| P03 | Latent-variable and proxy limitations | §5.1; §5.9; S1 §6.1; C09–C10; `PREDICTION-AUDIT.md` | Keep `E_n` latent and keep text support a proxy, not the construct. |
| P04 | No premature novelty claim | §1; §4; §7; C13; `THEORETICAL-DIFFERENTIATION-AUDIT.md` | Keep C13 Not established and the open literature gate visible. |
| P05 | Resource Constraint Principle remains a hypothesis | §2; §5.7; §6; C14 | Keep C14 a motivating hypothesis, not a derived law. |
| P06 | Comparator is a finite-state surrogate, not a faithful neural reproduction | §4; §5 final comparison; `SEMANTIC-COMPRESSION-COMPARATOR.md`; `FORMAL-BASELINE-COMPARISON.md`; `BASELINE-ABLATION-RESULTS.md` | Keep the surrogate caveat and make no subsumption, superiority, or reproduction claim. |

---

## Priority mapping (review §12)

| Priority | Required revision | Comment IDs | Primary locations | Release-gate effect |
| :--- | :--- | :--- | :--- | :--- |
| Critical | Independent mathematical review of Proposition 4 | M03, M12 | §5.5 Proposition 4; `PROPOSITION-4-MATHEMATICAL-AUDIT.md`; C04 | Blocks tag and release until recorded |
| Critical | Complete source-by-source reference audit | M04, M09, M12 | §4; `THEORETICAL-DIFFERENTIATION-AUDIT.md`; C13 | Blocks novelty claim and release |
| Critical | Establish construct validity of the evidence proxy | M05, M12 | §5.1; §5.9; S1 §6 and §6.1; C09–C10 | Blocks confirmatory S1 execution |
| High | Distinguish general framework from exact instantiation | M02 | Abstract; §1; §2; §4; §5; §7; S1 §§1–2 | Required before submission |
| High | Clarify Resource Constraint Principle status | M06 | §2; §5.7; §6; C14 | Required before submission |
| High | Execute S1 only after proxy and design gates close | M05, M07 | S1 §6.1; §7.2; §9; C10–C11; `PREDICTION-AUDIT.md` | Keeps S1 not ready for confirmatory execution |
| High | Add formal comparison against neighbouring models | M09 | §4; §5 final comparison; comparator records; C13 | Supports novelty audit; does not close it alone |
| Medium | Consolidate documentation authority | M11 | README; claim register; evidence map; audit documents; DEPOSIT | Reduces status drift |
| Medium | Add mutation-test coverage limitation | M10 | `DEPOSIT.md` residual limits; CHANGELOG; mutation harness | Added; release record separated from scientific validity |

---

## Three independent review workstreams (review §15)

| Workstream | Question | Frozen inputs | Required output | Current status |
| :--- | :--- | :--- | :--- | :--- |
| A. Mathematical review | Are the assumptions and Proposition 4 proof valid at every boundary, and where is the result sufficient versus necessary? | `Restorage Drift.md` §5.1–§5.5 and Proposition 4 proof at a frozen commit; `PROPOSITION-4-MATHEMATICAL-AUDIT.md`; `tests/proposition4_regression.py` | Written line-by-line verification by an independent mathematically competent reviewer, signed and dated | Open; no external reviewer recorded |
| B. Literature review | Does prior work combine irreversible support selection, separate evidence retention, and prior-weighted reconstruction, and is the contribution genuinely differentiated? | `Restorage Drift.md` §4; `THEORETICAL-DIFFERENTIATION-AUDIT.md`; comparator and baseline records | Independent source-by-source audit and closest-model comparison table, with priority and scope limits | Open; scoped internal comparison only |
| C. Construct-validity review | Can S1’s text-support proxy distinguish retained evidence from reconstruction based on prior knowledge? | S1 §6 and §6.1; `Restorage Drift.md` §5.1 and §5.9; `PREDICTION-AUDIT.md`; C09–C10 | Independent methods review with validity criteria, required checks, and falsification conditions | Open; S1 §6.1 is an internal plan, validation not run |

These workstreams test different claims and must remain separate. This report does not satisfy any of them.

---

## Recording the author responses

For every comment, the author response should record the disposition, new or previous wording, reason, evidence, and affected documents in `CHANGELOG.md` and, where a claim status changes, in `CLAIM-REGISTER.md`. No change in this report closes a critical gate. No `v1.4.1` or `v1.5.0` tag, GitHub release, or Zenodo deposit should be created until the critical workstreams above have recorded satisfactory answers.

---

## Author response table (21 December 2026)

This table records the repo-side author response to the editorial and structural comments. It does not close any external review gate. The original reviewer wording above is unchanged.

| ID | Reviewer comment | Author response | Files changed | Evidence supporting the response | Remaining limitations | Disposition |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| M01 | Major revision; not ready for an unqualified theoretical-contribution claim | Keep the qualified model-specific framing and release-gate status; no submission or release claim | `Restorage Drift.md` (Abstract), `ACADEMIC-PEER-REVIEW-2DD66F4.md` | Abstract and §1 state conditional scope; no tag or release exists | External gates and journal submission remain open | Partly addressed |
| M02 | Distinguish conceptual framework, mathematical instantiation, derived propositions, and empirical operationalization | Added the four-level classification and applied it across the paper and S1 | `Restorage Drift.md` (§1, §2, §4, §5, §7), `Iterative-Summarization Protocol.md` (§1) | §1 defines levels 1–4; §2 notes that the cycle equation is level 1; §5 labels levels 2–3; §7 and S1 §1 label level 4 | Wording is an editorial fix; it does not verify the propositions | Addressed |
| M03 | Independent line-by-line review of Proposition 4 and six boundary questions | No claim of external review; gate remains open | `ACADEMIC-PEER-REVIEW-2DD66F4.md`; no mathematical proof change | Internal proof audit and boundary tests already recorded in `PROPOSITION-4-MATHEMATICAL-AUDIT.md` | No external proof reviewer recorded; gate open | Unresolved |
| M04 | Novelty is not established; separate evidence variable is not novelty by itself | Keep C13 Not established; point to the formal comparison table and preserve no-priority wording | `Restorage Drift.md` (§4), `FORMAL-BASELINE-COMPARISON.md` (§10), `CLAIM-REGISTER.md` | C13 remains Not established; §4 defers to the comparison record | Full source-by-source literature audit and priority search open | Unresolved |
| M05 | Construct validity of the text-support proxy for `E_n` is unresolved | Keep C10 provisional and the proxy distinct from the latent construct; no validation claim | `ACADEMIC-PEER-REVIEW-2DD66F4.md`; existing S1 §6.1 retained | S1 §6.1 pre-specifies checks; no validation study has run | Independent construct-validity review and validation data absent | Unresolved |
| M06 | Resource Constraint Principle: separate motivation, experimental manipulation, and formal causal mechanism | Added the three-role distinction in the paper and S1; kept C14 as a motivating hypothesis | `Restorage Drift.md` (§2, §5.7), `Iterative-Summarization Protocol.md` (§1, §5) | §2 and §5.7 deny a derived budget-to-parameter mapping; S1 §5 states `W` is an experimental variable; C14 remains Not established | No formal causal mapping exists; C14 remains open | Addressed |
| M07 | S1 is not ready; add an evidential-outcome hierarchy and keep proxy limits explicit | Kept S1 in not-ready status; no evidential-outcome table added in this pass | `ACADEMIC-PEER-REVIEW-2DD66F4.md`; existing S1 §6.1 and §10 retained | S1 §6.1 already states that a failed proxy does not refute the recursion; §10 states one-model limits | Evidential-outcome hierarchy table and confirmatory-execution gates remain open | Unresolved |
| M08 | Keep the empirical result narrow and prominent | Preserved the one-step, one-model framing across paper, README and records | No substantive change; `Restorage Drift.md` (§1) and README retained | Frozen 20-pair one-step contrast only; four-pair qwen replication exploratory | Public lab-page summary not audited in this repository | Partly addressed |
| M09 | Add a formal comparison table across neighbouring frameworks | Added the eight-dimension comparison table and kept the surrogate caveat | `FORMAL-BASELINE-COMPARISON.md` (§10), `Restorage Drift.md` (§4) | Table covers state, compression, evidence, support, reconstruction, iteration, terminal behavior and empirical status for eight frameworks | Faithful 2020 neural comparator and executable 2025 reconstruction remain absent; table does not prove novelty | Addressed |
| M10 | Separate verification claims and state the mutation-coverage limit | Added the coverage limitation in the previous revision | `DEPOSIT.md` (Residual verification limits) | DEPOSIT states that zero seeded misses does not show exhaustive error detection or Proposition 4 correctness | Independent execution remains open; harness is not scientific verification | Addressed |
| M11 | Establish a documentation authority hierarchy | Added a seven-level authority table and made the claim register the controlling status record | `README.md` (Document authority), `CLAIM-REGISTER.md` (Authority) | Hierarchy names one controlling record per layer; README and public summaries defer to `CLAIM-REGISTER.md` | External lab page not edited in this repository; must follow the same hierarchy | Addressed |
| M12 | Keep three separate external review workstreams open | Kept the gates open; added no claim of external completion | `ACADEMIC-PEER-REVIEW-2DD66F4.md`; existing audit records retained | `THEORETICAL-DIFFERENTIATION-AUDIT.md` and `PROPOSITION-4-MATHEMATICAL-AUDIT.md` keep external gates open | Mathematical, literature, and construct-validity reviews have no recorded completion | Unresolved |
| M13 | Adopt a priority revision schedule | Recorded dispositions for the four requested repo-side responses; remaining rows stay open | `ACADEMIC-PEER-REVIEW-2DD66F4.md`, `CHANGELOG.md` | Priority mapping exists; M02, M06, M09 and M11 are addressed here | Critical proof, literature and construct-validity rows remain unresolved | Partly addressed |
| M14 | Keep v1.5.0 in audit status | Kept the branch as an unreleased candidate; no tag or release made | No release action; `DEPOSIT.md` notice retained | No `v1.4.1` or `v1.5.0` tag, release or deposit exists | Publication readiness remains dependent on the open gates | Partly addressed |
| m01 | Proposition 1 is conditional, not real-system evidence | Preserved conditional wording | `Restorage Drift.md` (§5.5) retained | Proposition 1 is labelled a theoretical claim with limits | None added | Addressed |
| m02 | Proposition 2 is a structural lemma, not substantial novelty | Preserved conditional wording | `Restorage Drift.md` (§5.5) retained | Proposition 2 is labelled a theoretical claim; C02 is Derived | None added | Addressed |
| m03 | Proposition 3 convergence has precedents; claim only the support interaction | Preserved precedent attribution | `Restorage Drift.md` (§4, §5.5) retained | §5.5 attributes convergence to Griffiths and Kalish (2007) and claims the support restriction | None added | Addressed |
| m04 | Keep the post-initial-removal support `B` qualification on Proposition 4 | Preserved the qualification | `Restorage Drift.md` (§5.5, §7) retained | Proposition 4 is conditional on `A_N^+`/`B` and notes the record affects `B` and `P*` | External proof review still open | Addressed |
| m05 | A separate evidence variable is not novelty by itself | Kept the formal separation and empirical-identification caveats | `Restorage Drift.md` (§4, §5.1, §5.9) retained; `FORMAL-BASELINE-COMPARISON.md` §10 | §5.9 states `E_n` is latent and not identified by `S_n`; §10 notes evidence contribution not shown in stable sweep | No new discriminating evidence result | Partly addressed |
| m06 | One model and setting cannot show generality; proxy failure is not theory falsification | Kept S1 limits; no new generalisation claim | Existing S1 §10 retained; `ACADEMIC-PEER-REVIEW-2DD66F4.md` | S1 §6.1 says failed proxy does not refute recursion; §10 limits one model and textual score | Outcome hierarchy and independent validity review remain open | Partly addressed |
| m07 | Preserve six items (P01–P06) | All six are retained | `Restorage Drift.md`, `RESEARCH-HISTORY.md`, `SEMANTIC-COMPRESSION-COMPARATOR.md` retained | Preservation checklist P01–P06 above maps each item | None added | Addressed |
| m08 | Reviewer scope is advisory, not independent verification | Recorded the review as advisory and kept external gates open | `ACADEMIC-PEER-REVIEW-2DD66F4.md`, `DEPOSIT.md` | Report header and residual limits state the scope limit | External reviews remain unrecorded | Addressed |
