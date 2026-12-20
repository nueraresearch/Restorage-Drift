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
| C04 | Under the relative-mass removal rule and stated no-later-evidence-crossing condition, terminal support is a prior-mass upper set among candidates clearing the initial removal floor. | Mathematical | Provisional pending independent proof audit | Proposition 4 and its corollary; depends on update timing, removal rule and exact boundary inequalities. | Counterexample, boundary-case error, or failure of stated assumptions. |
| C05 | Different surviving supports can produce different limiting distributions under the same prior and parameters. | Mathematical | Derived consequence, conditional | C03; restricted prior differs across supports. | Supports yield identical normalized restricted priors; claim must remain “can”, not “must”. |
| C06 | The one-step kept-versus-cut recovery contrast is positive in the frozen 20-pair follow-up. | Empirical | Supported narrowly | Follow-up record 25349321; 20 frozen pairs; archived analysis and data. | Data/protocol/analysis discrepancy or failed independent reproduction. |
| C07 | The complete multi-cycle Restorage Drift mechanism has been empirically demonstrated. | Empirical | Unsupported / explicitly not established | No S1 chain data; one-step follow-up is not a multi-cycle test. | Only direct multi-cycle evidence could establish a specified instantiation. |
| C08 | Four-pair Qwen replication establishes cross-model generality. | Empirical | Unsupported | Four pairs/eight items; explicitly exploratory and too small for broad generalization. | Larger independent, adequately powered replication. |
| C09 | E_n is a latent evidence state distinct from S_n. | Construct/model distinction | Defined in the model; empirical identification unresolved | §5.1 and §5.9. | An application must show an independent operationalization; text-support proxy may not identify E_n. |
| C10 | Blinded textual-support coding is a valid proxy for E_n. | Measurement | Provisional | S1 §6.1 pre-specifies the construct definition, unit, rubric, blinding, reliability/adjudication, scripted calibration with the rubric-consistent ordering, convergent association, incremental predictive and discriminant checks, falsifying patterns, and bounded sensitivity analysis for landmarks and pathway classification. Validation has not been run, and the design has no independent criterion measure of E_n. | Discriminant, convergent and criterion-validity failures; dependence on S_n or response format. |
| C11 | Iterative summarization is a suitable system in which to test a Restorage Drift instantiation. | Empirical design hypothesis | Provisional | S1 design and five-arm controls. | Failure to establish construct validity, manipulation fidelity, or discriminating predictions. |
| C12 | The framework applies to human memory, cultural transmission, organizations and AI systems. | Generalization | Hypothesis | §6; no direct cross-domain validation. | Domain-specific evidence against shared mechanisms. |
| C13 | Restorage Drift is novel relative to iterated learning and semantic compression models. | Novelty claim | Not established | §4 comparison; nearest-neighbour discussion. | Existing models reproduce claimed additions through equivalent state-space/update assumptions. |
| C14 | Resource Constraint Principle is a distinct explanatory principle. | Theoretical contribution | Not established | §2 definition is broad; no unique derivation or discriminating prediction yet shown. | Demonstration it is only a general motivation or restatement of resource-limited compression. |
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
- C04 has an independent proof audit including boundary and counterexample checks;
- C10 has a defensible construct-validity plan;
- S1's null assumptions and power are justified or redesigned;
- the closest-prior-work comparison supports the exact novelty wording;
- all claim statuses agree across the manuscript, S1, README, audit and history;
- tag, build outputs, deposit manifest and archive are verified against one another.
