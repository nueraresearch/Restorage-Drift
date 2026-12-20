# Theoretical Differentiation Audit — Restorage Drift

**Target:** v1.4.1 manuscript, especially §§1–6 and the formal instantiation in §5.  
**Audit branch:** `audit/v1.5.0-integrity-gate`.  
**Purpose:** determine which claimed distinctions survive comparison with the nearest established theories. This is a scoped literature and model-structure audit, not a systematic review, proof of priority, or external peer review.

## Executive finding

The current manuscript's strongest novelty language is not yet justified. Several central ideas are already present in neighbouring literatures:

- prior-shaped convergence under repeated Bayesian learning is established in iterated-learning theory;
- systematic, prior- and schema-shaped memory distortion under resource-limited semantic compression is directly modelled by Nagy, Török, and Orbán (2020);
- repeated reconstruction toward culturally stable variants is central to cultural-attraction theory;
- retrieval-triggered memory updating and restabilization are studied in reconsolidation research;
- recursive degradation under repeated use of generated outputs is studied in model-collapse research.

The formal model in §5 does specify a particular combination: a finite candidate universe, irreversible candidate removal, a separate monotonically decaying latent evidence variable, a relative-probability removal floor, and a power-weighted prior reconstruction update. Proposition 4 derives a terminal-support cutoff for that particular combination. This is a legitimate **model-specific mathematical result**, conditional on its assumptions.

What has not yet been established is that this combination is a new general theory, that its components cannot be represented in an existing framework, or that it explains a real memory or AI process. The present evidence does not support those stronger conclusions.

**Recommended v1.5.0 posture:** present Restorage Drift as a proposed formal model / synthesis with a specific conditional result, unless a fuller priority search and a formal non-equivalence argument establish a stronger contribution. Do not claim that the broad process of repeated compression, reconstruction, re-storage, prior influence, or convergence is itself novel.

---

## 1. Comparison matrix

| Neighbouring framework | Core object and process | Overlap with Restorage Drift | Candidate distinction in §5 | Audit classification |
|---|---|---|---|---|
| Bayesian iterated learning | Learners infer hypotheses from transmitted data and produce data for the next learner. Under posterior sampling, the stationary distribution can be the learner prior; MAP learning has different dynamics. | Repeated updating, prior influence, convergence, dependence on information transmitted. | Restorage Drift uses one within-system state recursion, explicitly removes candidates, tracks a separate evidence variable, and derives a cutoff on the surviving support. | Prior convergence is **not a distinction**. Support-removal/evidence decomposition is a **possible model-specific distinction**, but must be compared formally with equivalent absorbing-state or restricted-state-space models. |
| Semantic compression of episodic memory | Episodes are compressed through a generative model adapted to the environment; systematic distortions arise from semantic rather than purely random loss. | Resource limits, compression, generative reconstruction, schema/prior-shaped distortion, memory errors. | Restorage Drift iterates a state update and allows support and latent evidence to change across cycles. | The resource-constrained semantic distortion mechanism is **not a distinction**. Repeated re-encoding with explicit absorbing support is a **possible distinction**, not yet shown to be absent from related work. |
| Reconstructive memory / schema theory | Recall reconstructs past material using schemas, gist, expectations, and current knowledge. | Reconstructive rather than archival recall; prior-shaped substitutions and omissions. | Explicit cycle-indexed state, distinct candidate/evidence/probability variables, formal removal and update equations. | The general reconstructive premise is **not a distinction**. Formal decomposition is a **formalization choice**; empirical construct validity remains unresolved. |
| Memory reconsolidation | Retrieval can render a consolidated memory labile; subsequent processes restabilize or update it. | Retrieval can alter what is later stored; memory is not always an untouched archive. | Restorage Drift's equations specify candidate-space removal and prior-weighted reconstruction; they do not model neural lability, protein synthesis, prediction error, or biological restabilization. | **Different level and explanandum**, not a demonstrated competing explanation. Do not claim reconsolidation is a single-retrieval theory; repeated reactivation and updating are already part of this literature. |
| Cultural attraction | Variants are transformed during acquisition; cognitive, ecological, and informational factors make some outcomes more likely and generate population-level clusters. | Repeated transformation, recurrent variants, attractor language, prior/context influence. | Restorage Drift models within-trajectory support restriction and an explicit terminal distribution under a fixed prior. | Attractor / repeated transformation is **not a distinction**. A single-system support-cutoff model may be a **formal specialization**, but cultural-attraction theory is broader and not reducible to simple copying. |
| Recursive model collapse / self-training | Models are trained on recursively generated data; distributional tails and diversity can be lost across generations, depending on data mixture, learning, and sampling. | Recursive feedback, loss of alternatives, accumulated distortion, degradation over cycles. | Restorage Drift's system is a fixed probability recursion with explicit candidate removal and evidence decay, not parameter training on generated corpora. | **Different mechanism and unit of analysis**. It is an analogy, not evidence for Restorage Drift and not a novelty claim. |
| Information bottleneck / rate-distortion | A representation is optimized under a trade-off between compression rate and retained task-relevant information. | Resource budget, lossy representation, retained information, distortion. | Restorage Drift specifies repeated state updates and support dynamics rather than only an encoding objective. | Repeated trajectory is a **possible extension**; current Resource Constraint Principle is too broad to count as a distinct principle. |

## 2. Primary comparison findings

### 2.1 Bayesian iterated learning — strongest mathematical overlap

Griffiths and Kalish (2007) analyse learners who infer hypotheses from data produced by previous learners. Under posterior sampling, the iterated process converges to a distribution determined by the learner prior; under maximum-posterior selection, the dynamics depend on both prior and the information transmitted. Their analysis explicitly treats the transmission process as a Markov chain and relates posterior sampling to Gibbs sampling.

This directly overlaps with the manuscript's prior-determined convergence result. The manuscript already acknowledges this, and correctly says Proposition 3 is not the novelty.

The distinction currently claimed is that Restorage Drift's support is narrowed along the trajectory, so its limit is the prior restricted to the surviving support. That is mathematically correct for the stated model, but the manuscript has not yet shown that this is a fundamentally new class of dynamics rather than a familiar Markov process with absorbing states or a state-dependent transition kernel.

**Required test:** construct the closest iterated-learning model with an absorbing candidate state and compare transition kernels. Show whether the Restorage Drift model can be represented exactly as a restricted iterated-learning chain, and if so, identify what explanatory or predictive consequence remains additional. If it is representable, state the contribution as a particular decomposition or parameterization, not a new convergence principle.

The claim that iterated learning requires a learner–teacher boundary is too strong. The mathematical process can be described at the level of a single evolving chain; the manuscript itself cites work on within-mind evolutionary dynamics. The distinction should be the **specific update and support architecture**, not the physical number of agents.

Sources:
- Griffiths & Kalish (2007), *Language Evolution by Iterated Learning with Bayesian Agents*, Cognitive Science 31:441–480. DOI: https://doi.org/10.1080/15326900701326576
- Kalish, Griffiths & Lewandowsky (2007), *Iterated learning: intergenerational knowledge transmission reveals inductive biases*, Psychonomic Bulletin & Review 14:288–294. DOI: https://doi.org/10.3758/BF03194066
- Suchow, Bourgin & Griffiths (2017), cited in the manuscript; verify exact bibliographic record and the scope of the within-mind analogy before retaining the current wording.

**Classification**
- “Prior convergence is new”: **Not a distinction; established prior work.**
- “The terminal distribution is restricted to survivors”: **Possible formal distinction; non-equivalence not demonstrated.**
- “The process has no learner–teacher boundary”: **Not a reliable distinction as currently worded.**
- “Transient landmarks are not studied in the same way”: **Possible measurement emphasis**, not yet shown to be absent from related Markov-chain analyses.

### 2.2 Semantic compression of episodic memory — closest cognitive neighbour

Nagy, Török, and Orbán's *Optimal Forgetting: Semantic Compression of Episodic Memories* (2020) explicitly connects resource constraints, lossy compression, generative models, and systematic memory distortions. Their work uses chess games, natural text, and sketches and reports that semantic compression can account for domain expertise, gist-based distortions, contextual effects, and delayed recall.

This makes the manuscript's current contrast — “they compress an episode once, whereas Restorage Drift compresses it again” — insufficient as a novelty argument. A difference in the number of iterations is not automatically a theoretical difference. The key question is whether the repeated application of their semantic-compression operator already produces the qualitative dynamics attributed to Restorage Drift.

The paper should not imply that semantic compression is only single-pass unless the cited work itself explicitly limits the process in that way. Even if a particular implementation is single-pass, repeated application is a natural extension that must be ruled out before claiming novelty.

**Required test:** first define a repeated semantic-compression baseline using the cited model's own reconstruction/compression mechanism and measure its repeated-reconstruction behaviour. Separately introduce, in explicitly labelled modified models, an absorbing candidate set, a latent evidence variable, a relative-mass removal floor, or a power-prior update, and test which additional assumptions are necessary for the terminal-support result. Compare trajectories, terminal support, and landmarks. Do not insert Restorage Drift's mechanisms into the source baseline and then treat them as properties of the original model. If the same outcomes arise from the source model without those additions, the claimed necessity of the Restorage Drift decomposition is weakened. If the terminal cutoff is unique to the added floor, identify it as a theorem of that specified rule, not as a general discovery about memory.

Source:
- Nagy, D. G., Török, B., & Orbán, G. (2020), *Optimal Forgetting: Semantic Compression of Episodic Memories*, PLOS Computational Biology 16(10): e1008367. DOI: https://doi.org/10.1371/journal.pcbi.1008367

**Classification**
- Resource-limited semantic compression produces systematic distortion: **Not a distinction.**
- Prior/generative-model-shaped reconstruction: **Not a distinction.**
- Repeated iteration plus irreversible support reduction: **Possible distinction requiring a direct baseline.**
- A separate latent evidence variable: **Formal distinction in the model; empirical identification unresolved.**

### 2.3 Reconstructive memory and schema theory

Bartlett's reconstructive account is an appropriate historical foundation for the premise that recall is not verbatim playback. But the contrast in §4 should not suggest that the wider memory literature is confined to single recall episodes. Repeated remembering, rehearsal, retelling, and updating are longstanding subjects. The manuscript needs a more precise statement of what the selected formal model contributes beyond the general reconstructive premise.

The formal state variables (K_n), (E_n), and (S_n) are a useful modelling separation. However, the existence of three variables in a formal model does not establish three separable processes in a person. In particular, (E_n) remains latent, and the proposed textual-support measure may be a proxy for something else.

**Required test:** state an empirical operationalization in which candidate availability, evidence/support, and response probability are measured independently or through independently validated indicators. Demonstrate that the measures do not simply restate the same response distribution.

**Classification**
- Recall is reconstructive: **Established background, not a distinction.**
- A formal three-variable decomposition: **A model specification, not yet a validated psychological decomposition.**
- Independent evidence-state measurement: **Unresolved; central validity requirement.**

### 2.4 Reconsolidation

Nader, Schafe, and LeDoux (2000) reported that reactivated consolidated fear memories can return to a labile state and require new protein synthesis for restabilization. This literature therefore already treats memory updating as a process that can recur after retrieval; the manuscript should not characterize reconsolidation as concerned only with a single episode.

The two accounts operate at different explanatory levels. Reconsolidation concerns biological mechanisms and conditions under which retrieved memories become labile and restabilize. Restorage Drift's current formal model concerns abstract probability distributions, candidate support, and a stipulated update rule. It contains no neural mechanism and does not derive the conditions for reconsolidation.

Accordingly, reconsolidation is neither a direct mathematical competitor nor evidence for the Restorage Drift mechanism. It is a potentially relevant biological process whose relationship to the abstract model would need to be specified and tested.

Source:
- Nader, K., Schafe, G. E., & LeDoux, J. E. (2000), *Fear memories require protein synthesis in the amygdala for reconsolidation after retrieval*, Nature 406:722–726. DOI: https://doi.org/10.1038/35021052

**Classification:** **Different level and explanandum.** Remove any suggestion that Restorage Drift adds repeated updating where reconsolidation has only one retrieval episode.

### 2.5 Cultural attraction

Cultural attraction theory explicitly studies transformations during acquisition and explains why variants may recur or cluster around attractors even without faithful copying. Its attractors are generated by concrete psychological, ecological, and informational factors; they are not necessarily fixed prior distributions or single-candidate endpoints.

Restorage Drift's use of “attractor” for a limiting probability distribution is mathematically more specific than the broad cultural-attraction concept, but the shared terminology creates a risk of implying a new discovery where there is a conceptual overlap. The manuscript should state that it uses “attractor” in the dynamical-systems sense defined in §1, and should not imply that cultural-attraction theory is merely a content-specific version of the same mechanism.

**Required test:** distinguish population-level cultural transformation from within-trajectory probability updating. Specify whether Restorage Drift predicts anything about population distributions that cultural attraction does not, or restrict its claim to the single-system formal model.

Sources:
- Claidière & Sperber (2007), *The Role of Attraction in Cultural Evolution*, Journal of Cognition and Culture 7:89–111.
- Buskell (2017), *What are cultural attractors?*, Biology & Philosophy 32. DOI: https://doi.org/10.1007/s10539-017-9570-6

**Classification**
- Recurrent variants and transformation toward attractors: **Not a distinction.**
- Fixed-prior limiting distribution on a trajectory-specific surviving support: **Possible formal specialization; no comparative theorem yet.**
- Generalization to culture: **Hypothesis, not established application.**

### 2.6 Recursive model collapse and self-training

Model-collapse research studies degradation when models are trained on recursively generated data. Shumailov et al. (2024) report loss of tails of the original distribution and increasing degradation over generations in specified training regimes. This is relevant because it also studies recursive feedback and loss of alternatives.

But the mechanisms are not interchangeable. Model collapse involves parameter estimation/training on generated data and data-distribution changes. Restorage Drift's §5 model does not train parameters; it updates a probability distribution over a fixed candidate universe and removes candidates under a specified threshold. Similar-looking trajectories do not establish the same mechanism.

The manuscript's current claim that model-collapse generations use a fresh fine-tune from a frozen base model needs source-by-source checking: training procedures differ across papers and experiments. Do not make a universal statement about the whole model-collapse literature.

**Required test:** identify one precisely specified model-collapse process and compare it with the Restorage Drift recursion at the level of state variables and update operators. Otherwise retain “analogy” and avoid claiming a mechanistic distinction beyond the fact that the current equations model different objects.

Source:
- Shumailov et al. (2024), *AI models collapse when trained on recursively generated data*, Nature 631:755–759. DOI: https://doi.org/10.1038/s41586-024-07566-y

**Classification**
- Recursive degradation / tail loss: **Established in model-collapse literature; not a Restorage Drift distinction.**
- Candidate removal under a relative-mass floor rather than parameter training: **Different formal mechanism.**
- AI application of Restorage Drift: **Hypothesis until a direct instantiation is tested.**

### 2.7 Information bottleneck and rate-distortion

The Resource Constraint Principle states, in broad terms, that when state complexity exceeds preservation capacity, systems increasingly rely on compression and reconstruction. This is compatible with information-bottleneck and rate-distortion perspectives; it is not a distinct explanatory principle. The current manuscript (§2 and §5.7) already calls it a motivating hypothesis, not a derived law.

The manuscript's own scope conditions say that the mapping from resource budget (W) to (ho_x(W)), (alpha), and (eta) is not established. Without a measurable mapping and a prediction that differs from existing rate-distortion or semantic-compression models, “Resource Constraint Principle” overstates what has been derived.

**Required action:** keep the motivating-hypothesis wording and do not present it as an independent principle without a measurable budget mapping and discriminating prediction.

**Classification:** **Not established as a distinct principle.**

---

## 3. The model-specific mathematical contribution

The present model can be described without novelty inflation:

1. A finite candidate universe (X).
2. A representational inventory (K_n) with irreversible removal.
3. A latent evidence quantity (E_n(x)), monotonically non-increasing under the stipulated multiplicative rule.
4. An active set (A_n = {x in K_n : E_n(x) > arepsilon}).
5. A reconstructed distribution (S_n) over active candidates.
6. A fixed prior (P).
7. A strict relative-mass removal rule (S_n(x) < 	heta max_y S_n(y)).
8. A power-weighted update (S_{n+1}(x) propto S_n(x)^alpha P(x)^eta).

From these assumptions, the paper derives nested support, finite support stabilization, convergence on stable support, and a prior cutoff for terminal support under the additional conditions of Proposition 4.

This is a conditional result about the specified recursion. It does not establish:
- that the recursion is a realistic model of human memory;
- that (E_n) corresponds to a separately measurable psychological quantity;
- that resource constraints generate the chosen parameter values;
- that the model is not reducible to an existing absorbing Markov process;
- that the model's predictions differ empirically from semantic compression or iterated learning;
- that the broad cross-domain framework is validated.

### The key formal comparison: status

Construct the transition system induced by §5 and compare it with:
- a finite Markov chain with absorbing states;
- iterated Bayesian learning with a restricted/absorbing hypothesis space;
- repeated application of the Nagy et al. semantic-compression operator;
- a baseline with no explicit evidence variable;
- a baseline with no relative-mass removal rule.

**Status on the audit branch:** `FORMAL-BASELINE-COMPARISON.md` documents the Markov, generalized-Bayes, no-evidence and no-floor comparisons, and `baseline_experiments.py` with `BASELINE-ABLATION-RESULTS.md` adds matched deterministic ablations. An abstract finite-state repeated semantic-compression surrogate is implemented in `semantic_compression_comparator.py` and documented in `SEMANTIC-COMPRESSION-COMPARATOR.md`: its full-support stochastic encoder–decoder keeps every candidate reachable, and its deterministic MAP–MAP policy collapses support without deriving Proposition 4's cutoff. That surrogate is not a reproduction of the 2020 neural model, so formal non-equivalence with Nagy et al.'s actual operator remains unresolved. The remaining question is whether the proposed decomposition yields a result, prediction, or identifiable quantity that the baselines cannot reproduce without adding an equivalent assumption.

If no such difference is found, the honest contribution is still potentially useful: a compact synthesis, explicit decomposition, and derivation for a specified update rule. It should simply be presented as that.

---

## 4. Required changes to the current manuscript

| Location | Current problem | Required v1.5.0 disposition |
|---|---|---|
| Abstract | Calls the work a theoretical contribution while implying a broad process novelty not yet established. | State it is a proposed formal model; name the exact conditional support-cutoff result; say multi-cycle empirical validation has not been performed. |
| §1 gap statement | Implies repeated compression/reconstruction is relatively absent from prior work. | Narrow to the exact joint formalization not found in the reviewed neighbours, and qualify the search scope. |
| §1 coined phenomenon | Re-storage is presented as the defining novelty. | Define the term descriptively; do not imply the re-storage loop alone is new. |
| §2 Resource Constraint Principle | Already downgraded to a motivating hypothesis in §2/§5.7; still lacks a measurable budget-to-operator mapping or distinct prediction. | Keep the motivating-hypothesis wording; do not present it as an independent principle without a mapping. |
| §3 worked examples | Specific historical causal paths are narrated without direct evidence. | Retain only as explicitly hypothetical illustrations or remove. |
| §4 iterated learning | “No learner–teacher boundary” overstates the distinction. | Replace with a precise comparison of transition/state-space assumptions. |
| §4 semantic compression | Single-pass contrast is too weak to establish novelty. | Acknowledge iterative application as an obvious baseline and test it. |
| §4 reconsolidation | Risks portraying reconsolidation as a one-episode account. | Describe the different explanatory level and avoid an exclusivity claim. |
| §4 cultural attraction | Shared attractor terminology may obscure different concepts. | Distinguish population-level cultural attractors from the model's limiting distribution. |
| §4 model collapse | Training-regime claims are too broad if generalized across papers. | Verify each cited paper's training procedure; keep as analogy. |
| §5 formal results | Theorem may be mistaken for empirical mechanism. | Keep assumptions adjacent; explicitly say the propositions establish properties of the recursion only. |
| §6 cross-domain applications | Human, cultural, organizational and AI applicability is not demonstrated. | Label each as a research hypothesis and avoid implying common mechanism. |

---

## 5. Novelty-claim decisions

| Proposed claim | Decision | Permitted wording |
|---|---|---|
| Repeated reconstruction can change later stored representations. | Established broad idea; not novel by itself. | “The model formalizes one proposed form of repeated state updating.” |
| Prior structure can shape systematic memory distortion. | Established. | Cite semantic compression, reconstructive memory and Bayesian accounts. |
| Repeated Bayesian learning can converge toward a prior. | Established. | Explicitly attribute to iterated-learning literature. |
| Restorage Drift separates candidate removal, latent evidence decay, and reconstructed probability. | Distinction in this model's specification; empirical status unresolved. | “The present model explicitly represents these as separate state variables/processes.” |
| The terminal support is a prior-mass upper set under the relative floor. | Derived conditional result of this model. | State all assumptions; do not call it a general law of memory. |
| The model introduces a new general theory of memory drift. | Not established. | Do not claim. |
| Resource Constraint Principle is a new principle. | Not established; the manuscript treats it as a motivating hypothesis. | Keep as motivating hypothesis; do not claim as an independent principle without operationalization. |
| The framework explains the Mandela Effect. | Not established. | “The Mandela Effect motivates examples; the examples do not test the model.” |
| The framework applies to AI, culture, organizations, and human memory. | Hypotheses. | Present as candidate domains for future testing. |

---

## 6. Open questions that block a stronger novelty claim

1. Can the §5 transition system be represented exactly as an absorbing finite Markov chain or a special case of iterated Bayesian learning?
2. Does the relative-mass removal floor produce a prediction that cannot be obtained from repeated semantic compression without adding an equivalent threshold?
3. Can (E_n) be measured independently of (S_n), response frequency, and the scoring procedure used to define candidate support?
4. Can an experiment distinguish direct removal from evidence-threshold loss, rather than observing only the final response distribution?
5. Does the resource budget (W) determine any of (ho_x), (alpha), or (eta) through a defensible, independently measurable relationship?
6. Are the proposed landmarks (T_A), (T_d), and (T_o) empirically distinguishable and robust to threshold choices?
7. Which claims remain true if candidates can be regenerated, priors change, evidence is replenished, or an external record is consulted?

Until these questions are answered, the broad theory-level novelty claim should remain unestablished.

---

## 7. Source ledger and verification status

The following sources were inspected at abstract/accessible-page level for this audit. This is not a complete reference audit; exact bibliographic details and the manuscript's additional citations still require a separate source-by-source check.

1. **Griffiths, T. L., & Kalish, M. L. (2007).** Language Evolution by Iterated Learning With Bayesian Agents. *Cognitive Science, 31*(3), 441–480. https://doi.org/10.1080/15326900701326576  
   Relevant finding: posterior-sampling iterated learning converges to a distribution determined by the learner prior; MAP dynamics depend on prior and transmitted information.

2. **Kalish, M. L., Griffiths, T. L., & Lewandowsky, S. (2007).** Iterated learning: intergenerational knowledge transmission reveals inductive biases. *Psychonomic Bulletin & Review, 14*, 288–294. https://doi.org/10.3758/BF03194066  
   Relevant finding: human iterated-function-learning experiment reported convergence consistent with inductive biases.

3. **Nagy, D. G., Török, B., & Orbán, G. (2020).** Optimal Forgetting: Semantic Compression of Episodic Memories. *PLOS Computational Biology, 16*(10), e1008367. https://doi.org/10.1371/journal.pcbi.1008367  
   Relevant finding: generative semantic compression under resource constraints produces systematic memory distortions across three datasets.

4. **Nader, K., Schafe, G. E., & LeDoux, J. E. (2000).** Fear memories require protein synthesis in the amygdala for reconsolidation after retrieval. *Nature, 406*, 722–726. https://doi.org/10.1038/35021052  
   Relevant finding: reactivated consolidated fear memories can become labile and require protein synthesis for reconsolidation in the studied animal model.

5. **Claidière, N., & Sperber, D. (2007).** The Role of Attraction in Cultural Evolution. *Journal of Cognition and Culture, 7*, 89–111.  
   Relevant finding: cultural variants can be transformed during acquisition and probabilistically attracted toward recurrent forms; attraction and selection are distinct influences.

6. **Buskell, A. (2017).** What are cultural attractors? *Biology & Philosophy, 32*. https://doi.org/10.1007/s10539-017-9570-6  
   Relevant finding: clarifies the explanatory status and meaning of cultural attractors.

7. **Shumailov, I., et al. (2024).** AI models collapse when trained on recursively generated data. *Nature, 631*, 755–759. https://doi.org/10.1038/s41586-024-07566-y  
   Relevant finding: recursive training on generated data can cause distributional tail loss and model degradation under the studied regimes.

8. **Suchow, J. W., Bourgin, D. D., & Griffiths, T. L. (2017).** The manuscript cites this work for a within-mind evolutionary analogy. Its exact title, publication details, and the scope of the result must be verified before the current claim is retained.
9. **Zhou, H., Nagy, D. G., Dayan, P., & Wu, C. M. (2026).** Path-dependent program induction under resource constraints explains human sequence learning. arXiv:2606.20623 [preprint]. https://arxiv.org/abs/2606.20623
   Relevant finding: hierarchical Adaptor Grammar with local and global libraries, memory/computation constraints, online library updating, and an online human melodic sequence-learning experiment; experience order shapes later abstractions.

### Search limitations

This audit did not exhaustively search all relevant literatures, including repeated memory retrieval, rehearsal, reconsolidation, dynamical systems, absorbing Markov chains, sequential Bayesian updating, information bottleneck, rate-distortion, and recursive self-training. Therefore, it cannot establish priority or prove that no equivalent model exists.

---

## 8. Release recommendation

Do not yet describe v1.5.0 as a newly established theory or as a validated account of memory drift.

A defensible v1.5.0 can be a rigorous theoretical preprint if it:
- states that the paper proposes a formal model;
- narrows novelty to the exact state decomposition and conditional result;
- acknowledges the established prior-convergence and semantic-compression results;
- removes unsupported causal narratives from the worked examples;
- treats the Resource Constraint Principle as an assumption unless formalized;
- keeps empirical and cross-domain claims explicitly provisional;
- distinguishes mathematical validity from construct validity and empirical adequacy;
- includes a completed formal-baseline comparison or transparently states that non-equivalence remains unresolved.

**Updated verdict (after the v1.5.0 audit work):** the manuscript has a potentially useful formalization and a conditionally sound Proposition 4, but its broad novelty claim is not established. The formal baseline comparison is now documented; deterministic matched ablations verify that the implementation can separately express evidence-threshold unavailability and relative-mass removal under constructed settings. The 2025 adaptive-compression literature further narrows the defensible scope. The semantic-compression model of Nagy et al. (2020) has been recovered at the architectural level but not reproduced; an abstract finite-state repeated encode–decode surrogate has been run, but a faithful neural comparator has not been implemented. The manuscript has been revised on the audit branch to state these limits. Remaining release gates include independent mathematical review, faithful reproduction or an explicit unresolved status for the semantic-compression baseline, full source/reference audit, and reproducible build and deposit-integrity checks. A more polished narrative cannot substitute for these gates.


## 9. Literature update: adaptive compression and online structure learning (2025)

A directly relevant post-2020 publication must be added to the comparison:

**Nagy, D. G., Orbán, G., & Wu, C. M. (2025).** Adaptive compression as a unifying framework for episodic and semantic memory. *Nature Reviews Psychology, 4*, 484–498. https://doi.org/10.1038/s44159-025-00458-6

This is a Perspective, not a new single computational experiment. Its central proposal is that memory should be understood as online structure learning: the generative model of environmental regularities is itself continually learned, while semantic memory and episodic memory play complementary roles. Semantic memory supports efficient compression using the current model; episodic memory preserves selected, relatively raw or surprising experiences that may later reveal that the current structural hypothesis is inadequate. The paper discusses path dependence, curriculum effects, prioritized replay, and variable-rate encoding.

### Implications for Restorage Drift

This work is closer to the broad narrative of iterative compression and evolving memory than the 2020 semantic-compression paper alone. It makes any claim that Restorage Drift is the first or general theory of resource-constrained iterative memory transformation especially untenable. It also sharpens the distinction between two modelling targets:

- **Adaptive compression / online structure learning:** the generative model or structural hypothesis changes as experience accumulates; episodic traces can preserve information that the current model would otherwise discard.
- **Current Restorage Drift instantiation:** the prior is fixed; there is no generative-model learning, structural-hypothesis revision, or episodic reserve; a finite candidate support is subject to irreversible removal and a separately specified evidence-threshold process; the reconstruction update has a conditional terminal-support theorem.

The latter may be a useful formal subsystem or stylized limiting case, but it is not a replacement for the broader adaptive-compression account. The 2025 Perspective does not, on the material inspected, derive the exact relative-mass removal rule or the same terminal-support cutoff. This difference is a candidate formal distinction, not evidence of priority or empirical superiority.

### Consequence for v1.5.0

The manuscript's related-work section now includes this 2025 account and explicitly narrows the claim. Future novelty language should be restricted to the specified candidate-level recursion and its conditional support result. The paper should not claim novelty for iterative compression, adaptive memory, online updating, path dependence, resource-constrained memory, or cross-system recurrence in general.

**Source inspected:** Nature Reviews Psychology article landing-page metadata and abstract, plus the author-hosted PDF's accessible text. This is not a full systematic review. Full bibliographic metadata verified from the publisher listing: published 5 June 2025, volume 4, pages 484–498, DOI 10.1038/s44159-025-00458-6.



## Comparator addendum — 20 December 2026

The repeated semantic-compression question has advanced from a proposed operator to an abstract finite-state surrogate. See `SEMANTIC-COMPRESSION-COMPARATOR.md` and `semantic_compression_comparator.py`.

The surrogate defines a fixed probabilistic encoder–decoder and its induced Markov kernel. With full decoder support, every candidate is regenerated with positive probability and support does not shrink. A deterministic MAP–MAP policy for the same toy model maps A and B to A, and C and D to D; this is many-to-one quantization, not the Proposition 4 prior-mass cutoff. The result is policy-dependent and is not a reproduction of the 2020 trained VAEs.

A second, more consequential literature point is Nagy, Orbán, and Wu (2025), who explicitly develop adaptive semantic compression, online structure learning, episodic support for reinterpretation, and path-dependent memory. Iterative/adaptive compression and path dependence therefore cannot be claimed as novel in themselves. Their Perspective is not a unique executable algorithm, and no direct implementation-level equivalence with Restorage Drift has been shown.

**Updated classification:** the possible formal contribution is the exact combination of absorbing candidate inventory, separate latent evidence state, relative-mass removal, and power-prior reconstruction. Novelty, empirical relevance, and non-equivalence to existing models remain unestablished. C13 remains Not established.


## Literature update: resource-constrained path-dependent program induction (2026 preprint)

Zhou, H., Nagy, D. G., Dayan, P., & Wu, C. M. (2026), *Path-dependent program induction under resource constraints explains human sequence learning* (arXiv:2606.20623, submitted 26 May 2026; preprint, not peer reviewed in the inspected record), integrates rate–distortion theory with hierarchical Adaptor Grammar program induction. It maintains distinct local (within-task) and global (across-task) libraries under memory and computation constraints, updates reusable structures online, and reports simulations plus an online human melodic sequence-learning experiment. The order of experience shapes the abstractions a learner builds, making learning path-dependent and resource-constrained.

### Implications for Restorage Drift

This preprint formalizes resource constraints, evolving representational structures, and path dependence in a neighbouring framework. Restorage Drift therefore cannot claim those themes as new general principles, and the Resource Constraint Principle (C14) remains a motivating hypothesis rather than an established distinct principle. The preprint does not specify a finite candidate inventory with irreversible removal, a separate non-increasing evidence state, a relative-mass removal floor, or Proposition 4's terminal-support cutoff. That leaves the exact formal combination as a candidate model-specific distinction, not evidence of novelty or equivalence.

**Source inspected:** arXiv abstract and HTML/landing-page metadata for arXiv:2606.20623 (v1, 26 May 2026). This is a preprint; claims that would depend on peer review remain provisional. C13 remains Not established.


## Open independent-review gates — 20 December 2026

The following are deliberately **open**, not inferred as complete from the internal audit work:

1. **External mathematical review:** Proposition 4 has an internal proof audit and computational boundary checks, but no independent second-mathematician verification is recorded. The review must inspect the assumptions, support definition, strict inequality at the removal floor, the post-initial-removal support condition, and the terminal-support derivation.
2. **Full source/reference audit:** the literature comparison above is scoped and partly based on accessible abstracts/landing pages. It is not a complete source-by-source audit of every manuscript citation, nor a systematic search establishing priority. Each manuscript reference still needs bibliographic verification and claim-to-source checking against the cited source itself.

Neither gate is closed by the finite-state comparator, the build checks, or the mutation harness. C13 remains **Not established**; C14 remains a motivating hypothesis. These gates must remain open in any release-readiness summary until evidence of their completion is recorded.
