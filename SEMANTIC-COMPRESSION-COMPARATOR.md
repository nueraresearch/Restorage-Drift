# Finite-State Repeated Semantic-Compression Surrogate: Encoder–Decoder Operator and Limits

**Branch:** `audit/v1.5.0-integrity-gate`  
**Status:** finite-state encoder–decoder surrogate implemented; assertions and unit tests pass. This is **not** a reproduction of Nagy, Török, and Orbán (2020), their trained VAEs, datasets, or results.

## Executive result

The comparison produces three findings.

1. A fixed probabilistic encoder–decoder induces a Markov kernel over candidate representations:
   [
   T(x,x')=\sum_z q(z\mid x)p(x'\mid z).
   ]
   Re-encoding each reconstruction is repeated application of this kernel.

2. Repeated semantic compression does **not necessarily** produce absorbing support loss or Proposition 4's prior-mass cutoff. In the stochastic example below, every candidate has positive probability of being reconstructed from every current candidate. Support is regenerated rather than monotonically removed. A deterministic MAP–MAP version collapses four inputs to two canonical outputs, but that collapse follows from a many-to-one encoder/decoder decision rule, not a separate evidence threshold or relative-mass removal rule.

3. The broader claim that iterative/adaptive semantic compression is new is untenable. Nagy, Orbán, and Wu (2025) explicitly propose adaptive compression in which semantic models are learned and refined online, with path-dependent interactions between semantic and episodic memory. Their work is a Perspective/framework, not an executable implementation of the exact finite-state kernel here or of Restorage Drift's equations. It nevertheless pre-empts novelty claims about iterative compression or path dependence by themselves.

**Remaining candidate distinction:** the specific formal combination of irreversible candidate inventory (K_n), separately represented non-increasing evidence (E_n(x)), relative-mass removal, and power-prior reconstruction. Whether that combination is novel, useful, or empirically identifiable remains unresolved.

## 1. Scope of reconstruction

Nagy, Török, and Orbán (2020) model semantic compression through a learned generative model of environmental statistics. Their computational implementations use variational autoencoders in chess, text, and sketch domains. At a high level, an episode is encoded through an approximate posterior (q_\phi(z\mid x)) and reconstructed through a decoder (p_\theta(x\mid z)), with rate–distortion settings varied through the β-VAE objective.

The 2020 paper demonstrates encoding and reconstruction at selected settings; it does not report repeatedly re-encoding each reconstruction as a multi-cycle experiment. The repeated fixed-operator process below is an explicit extension, not an experiment attributable to the authors.

The repository does not contain verified author-trained weights, the complete training pipeline, all preprocessing assets, or an independently validated reproduction of the 2020 results. A finite-state surrogate is therefore used to inspect the operator, not to claim a neural-model reproduction.

## 2. Repeated fixed encoder–decoder

Let (X=\{A,B,C,D\}) be four observable representations and (Z=\{z_1,z_2\}) two latent gist states.

Encoder:

| Input | (q(z_1\mid x)) | (q(z_2\mid x)) |
|---|---:|---:|
| A | 0.90 | 0.10 |
| B | 0.70 | 0.30 |
| C | 0.30 | 0.70 |
| D | 0.10 | 0.90 |

Decoder:

| Latent | (p(A\mid z)) | (p(B\mid z)) | (p(C\mid z)) | (p(D\mid z)) |
|---|---:|---:|---:|---:|
| (z_1) | 0.75 | 0.20 | 0.04 | 0.01 |
| (z_2) | 0.01 | 0.04 | 0.20 | 0.75 |

The induced transition matrix is:

| Current state | Next A | Next B | Next C | Next D |
|---|---:|---:|---:|---:|
| A | 0.676 | 0.184 | 0.056 | 0.084 |
| B | 0.528 | 0.152 | 0.088 | 0.232 |
| C | 0.232 | 0.088 | 0.152 | 0.528 |
| D | 0.084 | 0.056 | 0.184 | 0.676 |

For a distribution μ over candidates, repeated stochastic reconstruction is:
[
\mu_{n+1}(x')=\sum_{x\in X}\mu_n(x)T(x,x').
]

### 2.1 Stochastic policy

Starting from μ₀ = (0.60, 0.16, 0.14, 0.10):

- First transition: (0.53096, 0.15264, 0.08736, 0.22904).
- After 40 transitions: approximately (0.38000001, 0.12000000, 0.12000000, 0.37999999).
- The minimum entry in the transition matrix is 0.056.
- Support remains {A, B, C, D} at every cycle.

Because every entry of the transition matrix is positive, every candidate is reachable from every current candidate in one step. The operator does not implement nested, monotonically shrinking support. A candidate absent from the current state can be regenerated if the decoder assigns it positive probability.

This is a counterexample to the claim that repeated application of a probabilistic encoder–decoder necessarily produces absorbing candidate loss. It is not a counterexample to Restorage Drift's theorem, which assumes an explicit absorbing removal rule.

### 2.2 Deterministic MAP–MAP policy

Choose (z=\arg\max_z q(z\mid x)), then (x'=\arg\max_u p(u\mid z)). The mapping is:

[
A\mapsto A,\quad B\mapsto A,\quad C\mapsto D,\quad D\mapsto D.
]

The image after one application is {A, D} and remains {A, D}. This is many-to-one collapse without a separate relative-mass floor. But it is not Proposition 4's cutoff:
- the mapping follows encoder/decoder argmax choices;
- it does not depend on a prior-mass threshold;
- it has no separate evolving (E_n(x));
- it does not require gradual relative-mass crossing;
- the surviving set is not selected by (P(x)\geq\theta^{(1-\alpha)/\beta}P^*).

Thus support loss alone is not a unique signature of Restorage Drift. The exact transition rule and its predictions matter.

## 3. Comparison with a Restorage Drift example

The script runs the Restorage Drift recursion with constant evidence, reusing the five-configuration matched ablation's delayed-removal setting:
- (P=(0.25,0.30,0.25,0.20));
- (S_0=(0.27,0.26,0.25,0.22));
- α = 0.50, β = 0.30, θ = 0.80, ε = 0.20.

At cycle 0 the floor is 0.80 × 0.27 = 0.216, and all four candidates clear it (D is at 0.22). After reconstruction updates, D falls below the relative-mass floor and is removed at cycle 2. Terminal support is {A, B, C}. The independently computed Proposition 4 cutoff is θ^((1−α)/β) P* = 0.80^((1−0.50)/0.30) × 0.30 ≈ 0.2068; A (0.25), B (0.30), and C (0.25) are at or above it, while D (0.20) is below. The simulated terminal support and the analytic support agree. The analytic helper is fixture-specific: it takes the initial state as defining the post-initial-removal support and uses the comparator's fixed `PRIOR`. It is not a general independent implementation of Proposition 4 for arbitrary evidence histories or candidate sets.

| Property | Stochastic semantic compression | Deterministic MAP–MAP compression | Restorage Drift |
|---|---|---|---|
| Update | Markov kernel (T) | Deterministic map (f(x)) | Updates (K_n,E_n,S_n) |
| Support in example | All four remain reachable | Collapses to A and D | D removed at cycle 2 by relative-mass floor |
| Can absent candidate reappear? | Yes, with positive decoder probability | No, outside map image | No, after irreversible removal |
| Separate latent evidence | No | No | Yes |
| Relative-mass floor | No | No | Yes |
| Proposition 4 cutoff | Not implied | Not implied | Derived under theorem assumptions |

These are not matched empirical models. They share an illustrative finite candidate alphabet, but their state variables and semantics differ. This is a comparison of formal properties, not predictive performance.

## 4. The 2025 adaptive-compression framework

Nagy, Orbán, and Wu (2025), *Adaptive compression as a unifying framework for episodic and semantic memory*, argues that semantic memory is continually learned and refined, frames memory as an online structure-learning problem, and proposes that episodic memory preserve selected relatively raw or surprising experiences for later reinterpretation and structural revision. It explicitly discusses path-dependent effects of learning and memory distortion.

This materially narrows the possible novelty claim. Restorage Drift cannot claim that iterative/adaptive semantic compression, an evolving generative model, or path dependence in memory is itself new.

Limits of the comparison:
- The 2025 article is a Perspective / normative framework, not a single fully specified executable transition operator.
- It emphasizes online learning of the semantic model and the complementary role of episodic memory. Restorage Drift instead stipulates a fixed prior (P), irreversible candidate inventory (K_n), separate evidence state (E_n), and a relative-mass removal rule.
- The 2025 work does not, on the source examined here, derive Proposition 4's exact terminal-support cutoff.
- No direct implementation-level equivalence or non-equivalence has been demonstrated.

The 2025 work narrows the contribution; it does not refute the conditional mathematics of Proposition 4.

A further relevant preprint is Zhou, Nagy, Dayan, and Wu (2026), *Path-dependent program induction under resource constraints explains human sequence learning* (arXiv:2606.20623). It formalizes resource-constrained sequence learning with local and global libraries in a hierarchical Adaptor Grammar, with memory and computation constraints and human sequence-learning evidence. It shares evolving representational structures and path dependence, so those themes are not new in general. It does not specify Restorage Drift's candidate inventory, separate evidence state, relative-mass removal rule, or Proposition 4 terminal-support cutoff. It is a preprint and is included as a conceptual and formal neighbour, not as an equivalent operator.

## 5. What this comparison does and does not establish

**Established by this audit and surrogate**
- A fixed stochastic encoder–decoder induces a Markov kernel.
- A full-support stochastic operator does not produce monotonically shrinking candidate support.
- A deterministic MAP–MAP operator can collapse support by quantization, without deriving the prior-mass cutoff.
- Adaptive compression and path-dependent memory are already explicit topics in the 2025 literature.

**Not established**
- Faithful reproduction of the 2020 text-VAE, chess β-VAE, or Sketch-RNN model.
- Behaviour of the trained 2020 models under repeated re-encoding.
- Faithful executable reconstruction of the 2025 adaptive-compression framework.
- Empirical superiority, inferiority, or fit of either model.
- Proof of Restorage Drift's novelty relative to all prior work.
- General Proposition 4 verification for arbitrary evidence histories or candidate sets; the analytic helper is fixture-specific.
- Psychological identification of (E_n(x)), or evidence that a real memory system follows the Restorage Drift update.

## 6. Next decisive work

1. Obtain a verified implementation, model weights or reproducible training pipeline, preprocessing, and evaluation details for one 2020 domain (text is a plausible starting point).
2. Reproduce at least one published single-pass result before running repeated re-encoding.
3. Freeze whether each cycle uses posterior sampling, posterior mean, decoder sampling, or MAP; these choices define different operators.
4. Apply the frozen encoder–decoder repeatedly without retraining, then separately test any online-retrained variant.
5. Compare fixed-model and online-adaptive conditions with Restorage Drift using independently defined observables: candidate recoverability, feature support, distributional mass, diversity, and cycle-wise transitions.
6. Treat the 2025 framework as a conceptual comparator until its algorithmic choices are made explicit by its authors or by a separately labelled reconstruction.

Do not impose Restorage Drift's absorbing support on the semantic-compression baseline by construction. Conversely, do not credit Restorage Drift with a distinct mechanism merely because its implementation explicitly names a removal set.

**Decision:** the repeated fixed semantic-compression operator has been reconstructed at the abstract finite-state level only. The actual neural comparator and adaptive 2025 comparator remain open. C13 remains **Not established**.

## References

- Nagy, D. G., Török, B., & Orbán, G. (2020). Optimal forgetting: Semantic compression of episodic memories. *PLOS Computational Biology, 16*(10), e1008367. https://doi.org/10.1371/journal.pcbi.1008367
- Nagy, D. G., Orbán, G., & Wu, C. M. (2025). Adaptive compression as a unifying framework for episodic and semantic memory. *Nature Reviews Psychology, 4*, 484–498. https://doi.org/10.1038/s44159-025-00458-6
- Zhou, H., Nagy, D. G., Dayan, P., & Wu, C. M. (2026). Path-dependent program induction under resource constraints explains human sequence learning. arXiv:2606.20623 [preprint]. https://arxiv.org/abs/2606.20623
- Griffiths, T. L., & Kalish, M. L. (2007). Language evolution by iterated learning with Bayesian agents. *Cognitive Science, 31*(3), 441–480. https://doi.org/10.1080/15326900701326576


## 7. Text-VAE reconstruction readiness from the 2020 methods

The published methods specify a substantially more concrete text model than a generic VAE description:

- training examples are Wikipedia excerpts subsampled to 40 words;
- input is a bag-of-words count vector over the vocabulary (the paper describes a vocabulary of about 50,000 words), so word order is discarded;
- encoder and decoder each use two dense hidden layers of 2,000 units with sigmoid nonlinearities;
- the latent space is continuous, 100-dimensional, with a diagonal Gaussian prior;
- the decoder generates words independently through a learned semantic embedding matrix and softmax, rather than an autoregressive language model;
- repeated word generation is possible under the factorized likelihood, so reconstruction applies a distinct-word constraint;
- the text model uses Adam with learning rate 10^-5 and batch size 100;
- the paper reports β=0.1 for the Wikipedia-trained model at the immediate-recall reference setting and β=0.5 for the synthetic-data model.

The paper also describes a synthetic corpus: a 1,000-word vocabulary, 10 LDA topics, word and topic concentration parameters of 0.1, and 20,000 sampled documents. This is a promising reproducibility route because its generative source is specified more tightly than the Wikipedia corpus. The paper does not fully specify all choices needed to recreate the original run, including the complete corpus snapshot/tokenization/vocabulary ordering, exact number of optimization steps or stopping rule for the text model, all random seeds, and checkpoint selection.

These details are recoverable from the published methods. They support an architecture-level reconstruction and a controlled synthetic-data replication, but not a claim of exact reproduction. The targeted source search did not identify a verified author code repository or trained checkpoint; that is a search result, not proof that no such code exists.

**Implication for the next implementation:** implement the described bag-of-words Text-VAE and first validate it on the paper's synthetic LDA corpus with every unreported choice listed in a deviation register. Then run the fixed-model repeated encoder–decoder operator under separately frozen stochastic and deterministic policies. Only after the synthetic pipeline is stable should the Wikipedia-based reproduction be attempted.
