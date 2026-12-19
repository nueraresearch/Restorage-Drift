# Matched Baseline Ablations and Semantic-Compression Operator Recovery

**Branch:** `audit/v1.5.0-integrity-gate`  
**Purpose:** execute transparent, deterministic ablations of the §5 recursion and document what can—and cannot—be recovered from Nagy, Török, and Orbán (2020).  
**Status:** illustrative code-level demonstrations passed their stated assertions. They are not empirical validation, parameter estimation, or a faithful reproduction of the Nagy et al. model.

## 1. Matched ablation implementation

The script `baseline_experiments.py` implements the manuscript's update order:

1. Compute the active set (A_n=\{x\in K_n:E_n(x)>\varepsilon\}\).
2. Apply the relative-mass removal rule to (S_n) on (A_n), using a strict inequality.
3. Update evidence for candidates retained in (K_{n+1}).
4. Recompute (A_{n+1}) using the strict (E_{n+1}>\varepsilon) rule.
5. Reconstruct and re-store (S_{n+1}) on (A_{n+1}).

The same initial state, prior, α, β, ε, and horizon are used within each matched contrast. The experiment is deterministic.

Shared settings:

| Quantity | Value |
|---|---:|
| Candidate labels | A, B, C, D |
| Prior (P) | (0.25, 0.30, 0.25, 0.20) |
| Initial state (S_0) | (0.60, 0.16, 0.14, 0.10) |
| Initial evidence (E_0) | (1, 1, 1, 1) |
| α | 0.50 |
| β | 0.30 |
| ε | 0.20 |
| Horizon | 40 transitions |

### 1.1 Evidence-pathway contrast

Set θ = 0.10. In the full arm, only candidate B has retention ρ = 0.80; all other candidates have ρ = 1.00. In the matched evidence-held arm, all ρ values equal 1.00. A no-floor control repeats the full evidence arm with direct removal disabled.

| Arm | First direct removal | First evidence unavailability | Terminal active set | Terminal (S) (A, B, C, D) |
|---|---|---|---|---|
| Full: θ=.10, ρ_B=.80 | None | B at cycle 8 | A, C, D | (0.347864, 0, 0.347864, 0.304273) |
| Evidence held: θ=.10, all ρ=1 | None | None | A, B, C, D | (0.250608, 0.279579, 0.250608, 0.219205) |
| No-floor control: same evidence as full | None | B at cycle 8 | A, C, D | (0.347864, 0, 0.347864, 0.304273) |

The evidence recurrence gives (E_8(B)=0.8^8=0.16777216\leq0.20), while (E_7(B)=0.2097152>0.20). B therefore becomes unavailable at cycle 8. No candidate is directly removed in this contrast. The evidence-held arm retains B, so this constructed trajectory demonstrates that the evidence-threshold pathway can independently change support under the model's rules.

The no-floor control matches the full arm because the relative floor is inactive for this particular trajectory. This is a useful control against attributing B's loss to the direct-removal rule; it is not a general claim that the floor is redundant.

### 1.2 Relative-mass-floor contrast

Set θ = 0.20 and hold all evidence constant (ρ=1). Compare the full rule with the direct-removal floor disabled.

| Arm | First direct removal | First evidence unavailability | Terminal active set | Terminal (S) (A, B, C, D) |
|---|---|---|---|---|
| Floor enabled | D at cycle 0 | None | A, B, C | (0.320965, 0.358069, 0.320965, 0) |
| Floor disabled | None | None | A, B, C, D | (0.250608, 0.279579, 0.250608, 0.219205) |

At cycle 0, the leading mass is 0.60 and the floor is 0.12. D begins at 0.10 and is removed because (0.10<0.20\times0.60). Evidence remains above threshold for every candidate. Disabling the floor preserves D. This isolates the support effect of the relative-mass rule in the chosen example.

## 2. Test result and interpretation

The assertions in `baseline_experiments.py --check` encode the expected event attribution and terminal supports. An independent execution of the same recurrence passed all five arm checks:

- evidence arm: B crosses at cycle 8, with no direct removal;
- evidence-held arm: no evidence crossing, all four candidates remain;
- no-floor evidence control: same evidence-mediated loss as the full evidence arm;
- floor arm: D is directly removed at cycle 0, with no evidence crossing;
- floor-disabled arm: all four candidates remain.

**Interpretation is deliberately narrow.** The simulations verify that the implementation can express and distinguish the two support-loss pathways under selected settings. They do not show that the parameters are realistic, that the latent evidence variable is empirically identifiable, that these mechanisms occur in human memory, or that the combined model is novel. These are deterministic constructed examples, not a parameter sweep or inferential study.

## 3. Recovery of the Nagy et al. semantic-compression procedure

The primary source is:

Nagy, D. G., Török, B., & Orbán, G. (2020). *Optimal forgetting: Semantic compression of episodic memories*. PLOS Computational Biology, 16(10), e1008367. https://doi.org/10.1371/journal.pcbi.1008367

The article's semantic-compression account is not a simple candidate-probability reweighting rule. It proposes compression through a learned probabilistic generative model of environmental statistics. Its computational implementations use variational autoencoders (VAEs), including β-VAEs, to approximate this process.

At the level of the general method, the pipeline is:

1. Learn a generative model (p_\theta(x\mid z)) and an approximate inference model (q_\phi(z\mid x)) from a domain dataset.
2. Encode a presented episode (x) by inferring a posterior distribution over latent variables (z).
3. Store or condition reconstruction on the latent representation rather than preserving the complete original observation.
4. Decode from the latent representation using the learned generative model, yielding a reconstruction that can omit details and supplement them with features consistent with learned environmental statistics.
5. Vary the rate–distortion trade-off through the β-VAE regularization parameter (or model capacity) to change how much episode-specific information is retained.

The paper demonstrates this approach in three domains:

- **Chess:** a β-VAE over board configurations; the inference network encodes the board and the decoder produces a MAP reconstruction.
- **Text:** a bag-of-words text-VAE with a 100-dimensional latent space; the posterior representation is sampled and the generative model synthesizes a word list. The paper imposes a distinct-word constraint in reconstruction.
- **Sketches:** a Sketch-RNN VAE; context-specific conditional models infer latent representations and decode drawings under the corresponding category condition.

This is enough to identify the relevant compression–reconstruction architecture and its assumptions. It is not enough to reproduce the published computational results. The article specifies architectures and selected training details, but the present audit has not obtained and validated the authors' trained weights, full training pipeline, all preprocessing, or a reference implementation. No code repository or archived executable model has been verified in this pass.

### 3.1 Critical distinction for a fair comparison

The 2020 paper evaluates encoding and reconstruction under trained generative models, including comparisons across capacity settings and tasks. It does not establish the repeated re-encoding of each reconstruction as an iterated multi-cycle process of the kind specified by Restorage Drift.

A repeated semantic-compression comparator would therefore be an explicit extension:

[
x_{n+1}=C_{\beta,\theta,\phi}(x_n),
]

where (C) means inference through the encoder followed by reconstruction through the decoder. To make that extension reproducible, the protocol must state:

- whether (z) is sampled from (q_\phi(z\mid x_n)), set to its posterior mean, or chosen by another estimator;
- whether the decoder output is sampled or converted by MAP/argmax;
- whether the same trained model and fixed β are used at every cycle;
- whether the model is retrained or updated between cycles (which would be a different intervention);
- how output is mapped back into the input domain and normalized;
- how stochastic variation is separated from systematic drift;
- what observation-level distortion and retained-information metrics are measured.

Repeatedly applying a fixed encoder–decoder is not automatically the same as the original authors' experiment. It is a legitimate proposed comparator only when identified as an extension, not attributed to the 2020 paper.

### 3.2 What remains unresolved

A faithful reproduction still requires the domain-specific model, data preprocessing, training split, training procedure, and evaluation pipeline. The article's text-VAE is potentially the most tractable route for a first reproduction, but it still requires access to the vocabulary, corpus processing, trained or trainable model, and exact reconstruction settings. The current repository does not contain those assets.

**Decision:** do not claim that Restorage Drift outperforms, subsumes, or is mechanistically distinct from Nagy et al.'s semantic-compression model. The manuscript may accurately describe the neighbouring architecture and state that repeated application is a proposed extension awaiting reproduction and matched comparison.

## 4. Required next work

1. Choose one domain (text is likely the most practical) and recover a reproducible implementation or reconstruct the architecture from the paper with documented deviations.
2. Reproduce one published single-pass result before iterating the operator.
3. Freeze the encoder/decoder, β, stochasticity policy, preprocessing and evaluation before multi-cycle testing.
4. Compare repeated semantic compression with Restorage Drift under matched inputs and an explicitly justified common outcome representation.
5. Report reconstruction distortion, support/feature availability, diversity, and cycle-wise transition metrics. Do not force a candidate-support interpretation onto a VAE output unless the mapping is defined independently.

Until this work is complete, the semantic-compression comparison remains open.
