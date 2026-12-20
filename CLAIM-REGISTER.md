# Claim Register — Restorage Drift

**Audit baseline:** repository default-branch working tree inspected 19 December 2026; manuscript identifies itself as v1.4.1. This register is an audit artifact, not a statement that v1.4.1's tag or Zenodo archive has been independently verified.

## Status vocabulary

- **Derived:** follows from the stated mathematical assumptions, subject to independent proof review.
- **Supported narrowly:** supported for the specific measured contrast and design only.
- **Provisional:** operationalization or calibration exists but assumptions or validation remain unresolved.
- **Hypothesis:** proposed empirical or cross-domain claim not yet tested.
- **Unsupported:** the available record does not establish the claim.
- **Withdrawn:** must not be presented as a current finding.

## Central claims

| ID | Claim | Type | Current status | Evidence / dependency | What could overturn or materially qualify it |
|---|---|---|---|---|---|
| C01 | Irreversible candidate removal and non-increasing evidence imply nested active support. | Mathematical | Derived | Proposition 1; definitions of K_n, E_n, epsilon and A_n. | Any violation of the stated monotonicity or irreversibility assumptions. |
| C02 | A finite nested active-set sequence eventually stabilizes. | Mathematical | Derived | Proposition 2; finite X and C01. | Not applicable under finite X; infinite X requires additional conditions. |
| C03 | On a stabilized nonempty support, with fixed P and parameters and 0<alpha<1, S_n converges to the normalized P^(beta/(1-alpha)) restricted to that support. | Mathematical | Derived, conditional | Proposition 3. | Failure of positivity, fixed-support, fixed-prior, or contraction assumptions; proof error. |
| C04 | Under the relative-mass removal rule and stated no-later-evidence-crossing condition, terminal support is a prior-mass upper set among candidates clearing the initial removal floor. | Mathematical | Derived, conditional; proof audit positive; external second-reader verification pending | Proposition 4 and its corollary; `PROPOSITION-4-MATHEMATICAL-AUDIT.md` finds it sound under its stated assumptions; boundary and counterexample tests are in `tests/proposition4_regression.py`; depends on update timing, removal rule and exact boundary inequalities. | Counterexample, boundary-case error, external proof error, or failure of stated assumptions. |
| C05 | Different surviving supports can produce different limiting distributions under the same prior and parameters. | Mathematical | Derived consequence, conditional | C03; restricted prior differs across supports. | Supports yield identical normalized restricted priors; claim must remain “can”, not “must”. |
| C06 | The one-step kept-versus-cut recovery contrast is positive in the frozen 20-pair follow-up. | Empirical | Supported narrowly (confirmatory for the frozen one-step contrast) | Follow-up record 25349321; 20 frozen pairs; archived analysis and data; `EVIDENCE-MAP.md` limits confirmatory status to the frozen one-step contrast. | Data/protocol/analysis discrepancy or failed independent reproduction. |
| C07 | The complete multi-cycle Restorage Drift mechanism has been empirically demonstrated. | Empirical | Unsupported / explicitly not established | No S1 chain data; one-step follow-up is not a multi-cycle test. | Only direct multi-cycle evidence could establish a specified instantiation. |
| C08 | Four-pair Qwen replication establishes cross-model generality. | Empirical | Unsupported | `EVIDENCE-MAP.md`; four pairs/eight items; directional replication observed, but explicitly exploratory and too small for a threshold or broad generalization. | Larger independent, adequately powered replication. |
| C09 | E_n is a latent evidence state distinct from S_n. | Construct/model distinction | Defined in the model; empirical identification unresolved | §5.1 and §5.9. | An application must show an independent operationalization; text-support proxy may not identify E_n. |
| C10 | Blinded textual-support coding is a valid proxy for E_n. | Measurement | Provisional | S1 §6.1 pre-specifies the construct definition, unit, rubric, blinding, reliability/adjudication, scripted calibration with the rubric-consistent ordering, convergent association, an incremental predictive check beyond surface features, a near-redundancy discriminant check, falsifying patterns, and bounded sensitivity analysis for landmarks and pathway classification. Validation has not been run, and the design has no independent criterion measure of E_n. | Failure of the planned reliability, convergent-association or incremental-predictive checks; dependence on S_n or response format; or failure of a future independent criterion-validation study. |
| C11 | Iterative summarization is a suitable system in which to test a Restorage Drift instantiation. | Empirical design hypothesis | Provisional | S1 design and five-arm controls; execution gate closed: the 40-item set is unbuilt and the §7.2 null calibrations are unfrozen. | Failure to establish construct validity, manipulation fidelity, or discriminating predictions. |
| C12 | The framework applies to human memory, cultural transmission, organizations and AI systems. | Generalization | Hypothesis | §6; no direct cross-domain validation. | Domain-specific evidence against shared mechanisms. |
| C13 | Restorage Drift is novel relative to iterated learning and semantic compression models. | Novelty claim | Not established | §4 comparison; `THEORETICAL-DIFFERENTIATION-AUDIT.md`; `FORMAL-BASELINE-COMPARISON.md`; finite-state repeated-operator surrogate in `SEMANTIC-COMPRESSION-COMPARATOR.md`; Nagy, Orbán & Wu (2025) adaptive-compression framework. Trained-VAE reproduction and executable 2025 reconstruction remain outstanding. | A prior model or equivalent update rule reproduces the same support dynamics or terminal cutoff under independently justified assumptions; or direct comparison fails to identify distinct predictions. |
| C14 | Resource Constraint Principle is a distinct explanatory principle. | Theoretical contribution | Not established; treated as a motivating hypothesis | §2 and §5.7 call it a motivating hypothesis, not a derived law; `THEORETICAL-DIFFERENTIATION-AUDIT.md` finds no distinct explanatory principle or budget mapping. | Demonstration it is only a general motivation or restatement of resource-limited compression. |
| C15 | Three drift pathways are empirically distinguishable. | Measurement / empirical | Hypothesis; not established | §5 separation; latent E_n and S1 proxy limitations. | Failure of independent measurement or inability to discriminate pathways. |
| C16 | The initial paired-recovery results support the current theory. | Empirical | Withdrawn as confirmatory evidence | Target-label construction error affected 40/80; erratum withdrew affected counts. | Do not reinstate without a new valid design and data. |

## Mandatory claim rules for v1.5.x

1. Do not promote a conditional mathematical result into an empirical finding.
2. Do not call C03 novel merely because it is expressed in this model; compare its derivation with the iterated-learning literature.
3. Keep C06 explicitly narrow. It is not evidence for C07.
4. Keep C09 and C10 separate. A proxy is not the latent construct.
5. Treat C11 as a proposed test system, not a validated instantiation.
6. Keep C12 and C15 labelled as hypotheses until tested.
7. Do not restore withdrawn results to evidence tables, abstracts, public summaries or graphical summaries.
8. Every future change to a claim must record the previous wording, new wording, reason, evidence and affected documents.

## Release gate

A v1.5.0 release must not be labelled confirmatory-ready unless:
- C04 has its proof audit and boundary/counterexample tests completed, and an external second mathematician has independently derived the cutoff;
- C10 has a defensible construct-validity plan, its pre-execution calibration passes, and the limits of the proxy are stated;
- S1's null assumptions and power are justified or redesigned;
- the closest-prior-work comparison supports the exact novelty wording;
- all claim statuses agree across the manuscript, S1, README, audit and history;
- tag, build outputs, deposit manifest and archive are verified against one another.

## Claim-status reconciliation record — 20 December 2026

- **C04.** Previous status: “Provisional pending independent proof audit.” New status: “Derived, conditional; proof audit positive; external second-reader verification pending.” Reason: the internal proof audit finds Proposition 4 sound under its stated assumptions, the unreachable branch is removed, and boundary tests exist; external proof review is still required. Evidence: `PROPOSITION-4-MATHEMATICAL-AUDIT.md`, `tests/proposition4_regression.py`, `V1.4.1-ADVERSARIAL-AUDIT.md` status note. Affected: this register, Proposition 4 audit, adversarial audit note, release-gate wording, README status table.
- **C06.** Previous status: “Supported narrowly.” New status: “Supported narrowly (confirmatory for the frozen one-step contrast).” Reason: the manuscript, README and `EVIDENCE-MAP.md` call the frozen one-step contrast confirmatory while excluding broader claims. Evidence: `EVIDENCE-MAP.md`, follow-up record 25349321. Affected: this register.
- **C08.** Status unchanged (“Unsupported” for cross-model generality); evidence wording now records that the four-pair replication shows the same direction but is exploratory and too small for a threshold or generality verdict. Reason: align with README and `EVIDENCE-MAP.md`. Affected: this register, README.
- **C10.** Status unchanged (“Provisional”). Overturning condition changed from “Discriminant, convergent and criterion-validity failures; dependence on S_n or response format” to “Failure of the planned reliability, convergent-association or incremental-predictive checks; dependence on S_n or response format; or failure of a future independent criterion-validation study.” Reason: the design has no independent criterion measure of E_n. Evidence: S1 §6.1. Affected: this register, `PREDICTION-AUDIT.md` wording.
- **C11.** Status unchanged (“Provisional”); dependency now notes the closed execution gate (40-item set unbuilt, §7.2 nulls unfrozen). Reason: align with S1 §7.2, S1 execution gate and README testability row. Affected: this register, README.
- **C13.** Status unchanged (“Not established”); evidence now points to the theoretical-differentiation and formal-baseline audits and to the unimplemented repeated semantic-compression comparator. Reason: align with audit-document status. Affected: this register.
- **C14.** Previous status: “Not established.” New status: “Not established; treated as a motivating hypothesis.” Reason: manuscript §2 and §5.7 already call the Resource Constraint Principle a motivating hypothesis, not a derived law. Evidence: manuscript §2/§5.7; `THEORETICAL-DIFFERENTIATION-AUDIT.md` §2.7. Affected: this register, theoretical-differentiation audit, adversarial audit note.
- **Audit-document status corrections.** `PROPOSITION-4-MATHEMATICAL-AUDIT.md` now records the removed unreachable branch and added boundary tests while keeping external proof review open; `THEORETICAL-DIFFERENTIATION-AUDIT.md` records that the manuscript already downgraded the Resource Constraint Principle and that formal-baseline comparison and matched ablations are done, with the semantic-compression comparator still pending; `FORMAL-BASELINE-COMPARISON.md` marks completed and outstanding next tests; `V1.4.1-ADVERSARIAL-AUDIT.md` adds an audit-branch status note; `PREDICTION-AUDIT.md` states that S1's text score is not an independent criterion measure of E_n. Reason: reconcile stale status statements with current manuscript, S1 and register. Affected: those four documents. README's heading “What is claimed as new” was changed to “What is claimed — and what is not new” to avoid implying an established priority claim.


- **C13 comparator update (20 December 2026).** Status remains “Not established.” Evidence now includes a finite-state repeated encoder–decoder surrogate and the 2025 adaptive-compression framework. The surrogate is not a reproduction of trained 2020 VAE models; the 2025 framework has not been reconstructed as an executable algorithm. Reason: narrow the novelty question without overstating comparator completion. Affected: this register, `THEORETICAL-DIFFERENTIATION-AUDIT.md`, `BASELINE-ABLATION-RESULTS.md`, and `SEMANTIC-COMPRESSION-COMPARATOR.md`.
