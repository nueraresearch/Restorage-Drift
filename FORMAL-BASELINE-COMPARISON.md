# Formal Baseline Comparison — Restorage Drift v1.4.1

**Audit branch:** `audit/v1.5.0-integrity-gate`  
**Target:** the §5 recursion in the v1.4.1 manuscript and its implementation in `simulation.py`.  
**Status:** formal comparison plus deterministic matched ablations, and a finite-state repeated-semantic-compression surrogate (`SEMANTIC-COMPRESSION-COMPARATOR.md`); the Nagy et al. semantic-compression architecture has been recovered from the article, but its trained models/results have not been reproduced and no faithful neural repeated-compression comparator has been run. This is not a systematic review or a proof of priority.

## Executive result

The comparison does **not** establish that Restorage Drift is a mathematically distinct class of dynamical system from iterated Bayesian updating or Markov-state evolution.

It does establish a more precise result:

1. The model's complete state is not just its finite candidate support. It includes a continuously valued probability vector (and, in the full model, evidence values). Consequently, the exact process is not a finite-state Markov chain merely because the candidate universe is finite.
2. The reconstruction step is exactly expressible as a generalized Bayesian update with a state-dependent pseudo-likelihood and a power-transformed prior. The relative-mass removal rule is an additional support-truncation operator.
3. The relative-mass floor is what creates the terminal-support cutoff in Proposition 4. Removing that floor removes the cutoff mechanism; the surviving support is then fixed by whatever other removal or evidence-threshold process is present.
4. In the published sweep, evidence decay is inactive. That sweep therefore cannot demonstrate an independent contribution from the evidence variable. The variable is part of the broader specification, but its distinct effect must be demonstrated with a separate evidence-crossing analysis.
5. A valid comparison with Nagy et al. cannot be claimed from a newly invented “semantic compression” operator. Their operator must be recovered from the paper/code and implemented faithfully, or the comparison must remain explicitly unresolved.

The defensible contribution after this pass is therefore **a specified decomposition and a conditional theorem for a relative-mass support-truncation rule**, not a demonstrated new general theory of repeated reconstruction.

---

## 1. Model under comparison

Let the candidate universe be finite, (X={1,ldots,m}). At cycle (n):

- (K_nsubseteq X) is the set not directly removed;
- (E_n(x)) is the evidence state;
- (A_n={xin K_n:E_n(x)>arepsilon}) is the available set;
- (S_n) is a probability distribution over the currently available candidates;
- (P(x)>0) is the fixed prior;
- (alpha,eta>0), and (0<	heta<1).

The removal rule deletes a candidate whose current probability is strictly below (	heta) times the current leader's probability. The reconstruction update is

[
S_{n+1}(x)=
rac{1[xin A_{n+1}],S_n(x)^{\alpha}P(x)^{\beta}}
{\sum_{y\in A_{n+1}}S_n(y)^{\alpha}P(y)^{\beta}}.
]

The evidence update is separately specified as (E_{n+1}(x)=\rho_x(W)E_n(x)), with (0<\rho_x(W)\leq1). The exact support transition therefore depends on both the relative-mass removal rule and any evidence-threshold crossings.

## 2. Baseline A: finite absorbing Markov chain

### 2.1 What is and is not finite-state

The candidate universe is finite, so there are finitely many possible supports (A_n) (at most (2^m)). The support is nested under irreversible removal. But support alone is not generally a sufficient state variable: two trajectories can have the same active set and different (S_n), and those different probability vectors can produce different removal decisions on the next cycle.

The exact Markov state must include at least ((A_n,S_n)), and in the full model ((A_n,E_n,S_n)). Since (S_n) and (E_n) are continuous-valued, this is generally an uncountable state space, not a finite-state Markov chain.

### 2.2 Exact Markov representation

The process can be written as a deterministic Markov transition on the augmented state:

[
Z_n=(A_n,E_n,S_n),qquad Z_{n+1}=F(Z_n;P,\alpha,\beta,\theta,\rho,\varepsilon).
]

A deterministic transition is a Markov kernel with point mass (Q(z,\cdot)=\delta_{F(z)}). This is a representation, not a novelty result: any deterministic state recursion admits it.

The support component has absorbing behaviour in the limited sense that once a candidate is removed it cannot re-enter. The **full state** does not become constant when support stabilizes; the probability vector can continue changing until it converges. Thus “absorbing support” should not be confused with an absorbing full Markov state.

### 2.3 What a finite-chain comparison can test

A finite Markov chain can be obtained only after discretizing probability/evidence values or defining a finite abstraction. Such a discretization is approximate and its bins can alter strict threshold decisions. It should not be described as an exact representation unless a finite sufficient state encoding is proved.

**Finding:** the finite absorbing-chain baseline captures nested support and absorbing candidate loss, but does not by itself reproduce the continuous probability recursion. Restorage Drift is not distinguished from Markov dynamics in the broad sense; its potentially useful specification is the particular transition rule and state decomposition.

---

## 3. Baseline B: generalized Bayesian update and iterated learning

The reconstruction equation has an exact generalized-Bayes form. Define

[
\pi(x) = \frac{P(x)^\beta}{\sum_{y\in A_{n+1}}P(y)^\beta},
\qquad
L_n(x)=S_n(x)^\alpha.
]

Then, on the post-removal active set,

[
S_{n+1}(x) \propto L_n(x)\pi(x).
]

Equivalently, it is a Bayesian-style posterior update using a power prior and a pseudo-likelihood generated from the previous state. The support truncation is performed separately by the relative-mass floor and evidence availability.

This is an exact algebraic representation of the reconstruction step, but it is not automatically the same generative model as Griffiths and Kalish's iterated-learning process. In particular:

- the pseudo-likelihood is endogenous: it is a deterministic function of the previous distribution;
- no learner-generated observation is required by this algebraic rewriting;
- candidate removal is an additional irreversible truncation step;
- the evidence state is not represented by the pseudo-likelihood unless an explicit mapping is added.

The appropriate conclusion is not “Restorage Drift is just iterated learning.” It is: **the power-prior reconstruction operator is a generalized Bayesian update, while the full model adds a specified endogenous recursion and irreversible support-truncation rule.** Whether that combination yields a distinctive explanatory or empirical prediction remains a separate question.

### 3.1 Baseline with no removal floor

Set the relative-mass floor to zero (or disable direct removal). If no evidence crosses its threshold, all initially available candidates remain available. The recursion still changes their relative probabilities and, for (0<\alpha<1), converges to the power-weighted prior on the full available support:

[
S_\infty(x) \propto P(x)^{\beta/(1-\alpha)}.
]

This baseline preserves prior-shaped convergence but removes the Proposition 4 terminal support cutoff. Thus the cutoff is not a consequence of prior influence or repeated updating alone; it depends on the support-truncation rule.

### 3.2 Baseline with removal floor

With the relative-mass floor restored and evidence support stable, Proposition 4 gives the terminal subset determined by the prior cutoff. The contrast between these two variants isolates the mathematical role of the floor.

**Finding:** prior-driven convergence is not a novel distinction. The model-specific result is the conditional support-selection theorem induced by the chosen relative-mass truncation rule.

---

## 4. Ablation C: remove the separate evidence variable

There are two distinct comparisons, and they should not be conflated.

### C1. Stable-evidence regime

If every initially available candidate remains above (\varepsilon) for the entire analysed horizon, the evidence variable has no effect on the observed trajectory. This is the regime used by the current parameter sweep: the script comments that evidence decay is inactive and availability is lost through removal alone.

In this regime, removing (E_n) changes no simulated result. Proposition 4 is already conditional on stable evidence support. It therefore cannot be presented as evidence that the separate evidence variable is necessary for the terminal-support result.

### C2. Evidence-crossing regime

To test the evidence variable's distinct role, construct matched trajectories with identical (P,S_0,\alpha,\beta,\theta), and vary only (\rho_x(W)) so that one or more candidates cross (\varepsilon). Compare:

- the full model, in which evidence crossing removes availability;
- an ablation in which evidence is held above threshold;
- a direct-removal-only model with the same initial support.

Pre-register the evidence-crossing candidates and cycle, and report the first cycle of evidence unavailability separately from the first direct-removal cycle. Otherwise the two loss mechanisms cannot be attributed. A deterministic matched demonstration has now been added in `baseline_experiments.py`: with the same initial state and parameters, candidate B crosses the evidence threshold at cycle 8 when its retention is 0.80, while it remains active when retention is held at 1.00. No direct removal occurs in that contrast.

**Finding:** the evidence pathway is computationally separable from direct removal under the constructed settings. This does not establish empirical identifiability, realistic parameter values, or substantive relevance in any application.

---

## 5. Ablation D: remove the relative-mass removal floor

Disable direct removal while retaining the reconstruction update. If evidence support is held fixed, all candidates remain available and the distribution converges to the power-weighted prior on that fixed support. There is no prior-induced terminal subset selection because no candidate can be deleted by relative mass.

This comparison isolates the floor's function. A deterministic matched demonstration has now been added: with evidence held constant, the floor removes candidate D at cycle 0 when θ=0.20, whereas the no-floor ablation retains all four candidates. This verifies the implementation's direct support-truncation behaviour under the selected example; it is not an empirical finding.

| Component | With component | Ablated |
|---|---|---|
| Reconstruction (S_n^\alpha P^\beta) | Probability mass changes and converges toward a power-weighted prior | Same |
| Relative-mass floor | Candidates can be irreversibly removed; terminal support is restricted | No direct support loss |
| Evidence decay and threshold | Candidates can become unavailable independently of relative mass | No evidence-mediated support loss if (E) is removed or held above threshold |

The model's terminal-support cutoff is therefore a consequence of **combining** a relative-mass deletion rule with the power-prior recursion under stable evidence support. It is not a generic consequence of iterative compression or Bayesian updating.

---

## 6. Baseline E: repeated semantic compression

The faithful 2020 neural baseline is **not yet implemented**; an abstract finite-state surrogate is implemented separately in `semantic_compression_comparator.py` (see `SEMANTIC-COMPRESSION-COMPARATOR.md`). The source method has been recovered from the 2020 article at the architectural level. Nagy et al. use a learned generative model of environmental statistics, approximate posterior inference over latent variables, and decoder-based reconstruction. Their implementations include a chess β-VAE, a text β-VAE, and a context-conditioned Sketch-RNN VAE. The text implementation uses a bag-of-words input, 100-dimensional latent space, sampled latent representations, and a distinct-word constraint in generated word lists. The article's rate–distortion interpretation links β to compression strength.

The Restorage Drift update must not be substituted and relabelled “semantic compression”; doing so would make the comparison circular. The article does not test repeated re-encoding of each reconstruction. Iterating a fixed encoder–decoder would be a new extension, requiring explicit decisions about latent sampling, decoder sampling/MAP, fixed versus updated weights, and cycle-wise distortion metrics. The present repository has not obtained or validated the authors' trained weights, complete preprocessing pipeline, or reference implementation, and has not reproduced a published result. The faithful neural baseline therefore remains empirically unimplemented.

Required procedure:

1. Recover the paper's actual operator and any public implementation or supplementary methods.
2. Reproduce its published single-pass results on at least one original task/domain.
3. Define repeated application without adding a support floor or latent evidence variable unless those are part of the source model.
4. Compare the repeated baseline against Restorage Drift under matched candidate representations, initial state, and resource/iteration budget.
5. Report whether repeated application alone produces irreversible support loss, a prior-cutoff terminal set, or the same transient landmarks.

Until steps 1–4 are completed, claims that Restorage Drift differs from Nagy et al.'s repeated semantic compression remain **unresolved**; the finite-state surrogate in `SEMANTIC-COMPRESSION-COMPARATOR.md` is not a reproduction of that operator.

---

## 7. Comparative verdict

| Question | Result | Confidence / limitation |
|---|---|---|
| Is the exact process a finite-state Markov chain because (X) is finite? | No. The probability and evidence state are continuous. | Direct consequence of the state specification. |
| Can the process be represented as Markovian? | Yes, on the augmented state ((A,E,S)). | General representation; not a novelty distinction. |
| Is reconstruction algebraically Bayesian-like? | Yes: power prior times an endogenous pseudo-likelihood. | Exact algebraic identity; not equivalence to every iterated-learning generative model. |
| Does prior-driven convergence distinguish the model? | No. | Established neighbouring result and also follows directly from the recursion. |
| Does the relative-mass floor produce a distinct conditional support result? | Yes, within the specified update rule. | Proposition 4; does not establish a new general theory. |
| Does the evidence variable contribute to the current sweep? | No. | Evidence decay is inactive in `simulation.py`. |
| Is the semantic-compression baseline defeated? | No. A finite-state surrogate is policy-dependent; the faithful 2020 operator is not reproduced. | Stochastic surrogate keeps full support; MAP–MAP collapses without the prior-mass cutoff. Neural comparator and 2025 executable reconstruction remain outstanding. |

## 8. Implications for v1.5.0

The manuscript should not claim that the comparisons establish a novel general theory. A defensible formulation is:

> Restorage Drift is a proposed formal model that separates probability reconstruction from two routes to candidate unavailability: relative-mass removal and evidence-threshold crossing. Under stable evidence support and a specified relative-mass removal rule, the model yields a conditional terminal-support cutoff. The reconstruction step is expressible as a generalized Bayesian update; the proposed contribution is the explicit combination and analysis of this update with irreversible support truncation, not prior-driven convergence itself.

Even this formulation should be treated as a **model-specific contribution**, not a priority claim. The faithful semantic-compression comparison and broader priority search remain unresolved.

### Next tests: status

- Done: a matched evidence-crossing experiment in `baseline_experiments.py` reports evidence unavailability separately from direct removal.
- Done: an explicit no-floor ablation with the same initial state and parameters is included there and in the matched five-configuration ablation.
- Done: exact trajectories, terminal supports and removal cycles are reported in `BASELINE-ABLATION-RESULTS.md`, including the parameter grid and analytic-cutoff checks.
- Done: a finite-state fixed encoder–decoder surrogate is implemented in `semantic_compression_comparator.py` and documented in `SEMANTIC-COMPRESSION-COMPARATOR.md`; its stochastic policy retains all candidates and its MAP–MAP policy collapses support without deriving Proposition 4's cutoff.
- Outstanding: recover and implement Nagy et al.'s actual neural semantic-compression operator and compare its repeated trajectories before making a direct claim about it. Reconstruct or explicitly label any executable form of the 2025 adaptive-compression framework.
- Outstanding: broaden the priority search. Keep the Markov and generalized-Bayes representations in the paper's limitations/related-work discussion, not as evidence that the model is wholly reducible or wholly novel.

## 9. Sources and scope

- Griffiths, T. L., & Kalish, M. L. (2007). “Language Evolution by Iterated Learning With Bayesian Agents.” *Cognitive Science*, 31(3), 441–480. DOI: 10.1080/15326900701326576.
- Nagy, D. G., Török, B., & Orbán, G. (2020). “Optimal Forgetting: Semantic Compression of Episodic Memories.” *PLOS Computational Biology*, 16(10), e1008367. DOI: 10.1371/journal.pcbi.1008367.
- The v1.4.1 manuscript, §5; `simulation.py`; and `PROPOSITION-4-MATHEMATICAL-AUDIT.md`.

This document does not claim to have reproduced either cited paper's full model. The Bayesian form above is an algebraic representation of the Restorage Drift reconstruction step. The faithful semantic-compression baseline remains pending; the finite-state surrogate is not a reproduction of it.

---

## 10. Cross-framework comparison table (review M09)

Cells follow each framework's stated scope. An entry does not claim that no variant of a framework could reproduce a result under another representation. This table establishes neither novelty nor priority; the external literature gate remains open.

| Dimension | Iterated Bayesian learning | Semantic compression (2020) | Adaptive compression (2025) | Cultural attraction | Reconsolidation | Recursive model collapse | Information bottleneck / rate–distortion | Restorage Drift (§5 instantiation) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **State representation** | Hypotheses with a probability distribution | Latent posterior plus generative decoder | Semantic and episodic representations with an online learned generative model | Cultural variants and cognitive or ecological biases | Biological memory trace and consolidation state | Generative model parameters and training distribution | Compressed representation and task-relevant variable | Finite candidate inventory `K_n`, latent evidence `E_n`, probability `S_n`, fixed prior `P` |
| **Compression** | Bayesian posterior update per transmission | Lossy encoder–decoder inference | Variable-rate encoding with online structure learning | Reconstructive transformation under bias | Retrieval-induced destabilization | Recursive training on self-generated data | Rate–distortion trade-off | Relative-mass removal (§5.2) and evidence decay or threshold (§5.3) |
| **Evidence** | Likelihood from observed data | Approximate posterior from observations | Semantic and episodic evidence with surprise | Contextual cues and prior biases | Biological consolidation and retrieval cues | Training samples from generated data | Task relevance under a distortion bound | Separate latent `E_n` with availability threshold `ε` |
| **Support** | Hypothesis space usually fixed | Continuous latent space | Evolving library or structure | Variants can recur | Memory can be updated after retrieval | Diversity loss; no finite absorbing candidate support | Representation support, not a candidate inventory | Nested `A_n`; removed candidates cannot reappear (§5.4) |
| **Reconstruction** | Posterior or prior update | Decoder reconstruction from latent | Generative reconstruction with a learned model | Biased reconstruction of a variant | Reconsolidated trace | Learned model generation | Decoding under a distortion constraint | Power-prior reweighting on the active set (§5.4) |
| **Iteration** | Repeated transmission or learning | Single-pass in the 2020 study; repetition is a new comparator | Online continual learning | Repeated cultural transmission | Repeated retrieval and reconsolidation | Recursive generations | Not inherently iterative | Explicit cycle recursion (§1) |
| **Terminal behavior** | Prior convergence (Griffiths & Kalish, 2007) | No Proposition 4 cutoff claimed | Adaptive equilibrium; no candidate cutoff | Attractors without a formal terminal-support result | No analytic terminal-support result | Collapse or diversity regimes; no prior-mass cutoff | Trade-off curve; no candidate cutoff | Proposition 4 prior-mass cutoff under the floor and stable evidence; closed-form cycle while one leader holds |
| **Empirical status** | Theory, experiments and simulations in the cited literature | Trained VAE demonstrations, not repeated re-encoding | Perspective, not a test of §5 | Theory with empirical cases | Established biological research | Empirical and simulation reports | Theory and applications | Theory, internal proof audit, finite-state surrogate and matched ablations; faithful neural comparator absent; external proof review open |

**Acknowledged overlaps.** The power-prior convergence is a generalized Bayesian update and is not claimed as a distinction. Theorem 4's cutoff depends on the specified relative-mass floor. The evidence pathway is separable in the constructed ablation, but the current sweep holds evidence stable and does not show an independent behavioural contribution. If a neighbouring framework reproduces a Restorage Drift result under a suitable representation, that belongs in the open literature review; this table does not rule it out.
