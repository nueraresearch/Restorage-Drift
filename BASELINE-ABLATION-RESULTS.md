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

### 1.3 Five-configuration matched ablation

All five configurations share the prior (P=(0.25,0.30,0.25,0.20)), α=0.50, β=0.30, ε=0.20, θ=0.80 and a 40-cycle horizon. Configurations 1, 2, 3 and 5 hold evidence constant (ρ=1) to isolate the removal rule. Configuration 4 varies only evidence retention (ρ_B=0.80) with the relative floor disabled. Configuration 1 uses (S_0=(0.27,0.26,0.25,0.22)); configuration 5 uses the different record (S_0=(0.25,0.25,0.25,0.25)). Both records keep all four candidates above the floor when removal first reads the state, so both have (B=A_N^+=\{A,B,C,D\}).

Direct removal cycle is the cycle (n) whose removal step removes the candidate. Evidence-unavailability cycle is the first cycle at which (E_n(x)\leq\varepsilon). The two are reported separately from terminal support:

| Configuration | Changed rule | (B=A_N^+) | Terminal support | Direct removal cycle | Evidence-unavailability cycle |
|---|---|---|---|---|---|
| 1 Full model | Relative-mass floor + power update | A, B, C, D | A, B, C | D at cycle 2 | None |
| 2 Power update without floor | No removal rule | n/a | A, B, C, D | None | None |
| 3 Outcome-matched fixed-(k) comparator, (k=3) | Top-3 selection at cycle 0, then power update | n/a | A, B, C | D at cycle 0 | None |
| 4 Evidence threshold without floor | Floor disabled, (\rho_B=0.80) | n/a | A, C, D | None | B at cycle 8 |
| 5 Full model, varied record | Same rule as 1, uniform starting record | A, B, C, D | A, B, C | D at cycle 4 | None |

At the 40-cycle horizon, the stored distributions are: configurations 1, 3 and 5 end at (S_{40}=(0.320965, 0.358069, 0.320965, 0)); configuration 2 ends at (S_{40}=(0.250608, 0.279579, 0.250608, 0.219205)); configuration 4 ends at (S_{40}=(0.347864, 0, 0.347864, 0.304273)). These are horizon-end values, not definitions of the limit. The Proposition 3 analytic limits on the same surviving supports are identical at the reported precision for all five configurations. The script keeps both vectors unrounded internally and checks normalization and agreement on those unrounded values. Across the five configurations, the largest total-variation and maximum absolute differences are about 2.28e-14; rounding to 12 decimal places for display gives 0.0.

What each comparison shows:

- **Floor versus no floor (1 vs 2):** Without the floor, all four candidates survive. The terminal cutoff requires a removal rule (Proposition 4 assumes the relative floor).
- **Floor versus fixed-(k) (1 vs 3):** Both end with support A, B, C, but D is removed at cycle 0 by fixed-(k) and at cycle 2 by the relative floor. Terminal support alone does not separate the two rules; the removal cycle does. This fixed-(k) configuration is an outcome-matched illustrative comparator: (k=3) was chosen so that terminal support matches the full model in this setting. The comparison does not show that the full model is superior to fixed-(k), or that fixed-(k) is inadequate generally.
- **Evidence only (4):** With the floor disabled, candidate B becomes unavailable at cycle 8 through evidence decay alone. This shows the evidence pathway can change terminal support without direct removal.
- **Varied starting record, same (B) (5 vs 1):** Both records keep all four candidates in (B) and end with the same terminal support and terminal distribution. D is removed at cycle 4 from the uniform record and at cycle 2 from the first record. This is the conditional path-independence pattern: with (B) fixed, terminal membership does not depend on the subsequent starting distribution, while removal timing still does.

The assertions in `baseline_experiments.py --check` verify all five configurations and the cross-configuration comparisons. For each configuration with the relative floor, the check independently computes (A_\infty=\{x\in B:P(x)\geq\theta^{(1-\alpha)/\beta}P^*\}) from (B), the prior and the parameters, and asserts that it equals the observed terminal support. These are constructed deterministic demonstrations, not empirical tests or parameter estimates.

### 1.4 Small parameter grid for the five-configuration ablation

To check that the separation in §1.3 is not specific to one constructed setting, the same five configurations were run on an eight-point grid: θ ∈ {0.65, 0.68}, α ∈ {0.45, 0.50}, β ∈ {0.25, 0.30}. The grid uses prior (P=(0.22,0.40,0.23,0.15)), evidence held constant except in configuration 4, starting record (S_0=(0.27,0.26,0.25,0.22)) for configurations 1–4, and the varied record (S_0=(0.25,0.25,0.25,0.25)) for configuration 5. All other settings match §1.3.

Across all eight settings:

- Configuration 1 (full model): terminal support A, B, C; D is removed after cycle 0; (B=\{A,B,C,D\}).
- Configuration 2 (no floor): terminal support A, B, C, D; no direct removal.
- Configuration 3 (fixed-(k), (k=3)): terminal support A, B, C; D is removed at cycle 0.
- Configuration 4 (evidence only): terminal support A, C, D; no direct removal; B becomes unavailable at cycle 8.
- Configuration 5 (varied record): terminal support A, B, C; same (B) and same terminal distribution as configuration 1; D is removed after cycle 0.

Removal-cycle detail for the full model and the varied-record pair:

| θ | α | β | Full: D removal cycle | Varied record: D removal cycle | Fixed-(k): D removal cycle |
|---:|---:|---:|---:|---:|---:|
| 0.65 | 0.45 | 0.25 | 4 | 5 | 0 |
| 0.65 | 0.45 | 0.30 | 2 | 3 | 0 |
| 0.65 | 0.50 | 0.25 | 3 | 4 | 0 |
| 0.65 | 0.50 | 0.30 | 2 | 2 | 0 |
| 0.68 | 0.45 | 0.25 | 2 | 3 | 0 |
| 0.68 | 0.45 | 0.30 | 2 | 2 | 0 |
| 0.68 | 0.50 | 0.25 | 2 | 3 | 0 |
| 0.68 | 0.50 | 0.30 | 2 | 2 | 0 |

The terminal support and removal-cycle separation holds in every grid setting: full and fixed-(k) share terminal support A, B, C while differing in removal cycle (after cycle 0 versus cycle 0), and the full model differs from the no-floor configuration in terminal support. The varied-record pair shares (B), terminal support and terminal distribution in every setting; its removal timing differs from the full model in 5 of the 8 settings and coincides in 3, which is consistent with terminal membership being independent of the subsequent starting distribution while timing remains trajectory-dependent. At every grid point, `baseline_experiments.py --check` independently computes the Proposition 4 support (A_\infty=\{x\in B:P(x)\geq\theta^{(1-\alpha)/\beta}P^*\}) and asserts that it equals the observed terminal support. It also computes both (S_{40}) and the Proposition 3 analytic limit for every configuration from unrounded vectors; across the grid the largest total-variation difference is about 7.62e-14 and the largest maximum absolute difference is about 7.61e-14. Vectors and distances are rounded only when serialized for display.

**Scope of the grid.** This is an eight-point parameter grid with one fixed prior and one fixed four-candidate universe. It varies θ, α and β only. It is a robustness check for these parameter changes, not a broad survey of priors, candidate counts, or candidate structures, and not a general robustness claim.

## 2. Test result and interpretation

The assertions in `baseline_experiments.py --check` encode the expected event attribution and terminal supports. An independent execution of the same recurrence passed the legacy pathway checks and the five-configuration matched ablation:

- evidence arm: B crosses at cycle 8, with no direct removal;
- evidence-held arm: no evidence crossing, all four candidates remain;
- no-floor evidence control: same evidence-mediated loss as the full evidence arm;
- floor arm: D is directly removed at cycle 0, with no evidence crossing;
- floor-disabled arm: all four candidates remain;
- five-configuration ablation: terminal support and removal cycle are reported separately for every configuration, and the varied-record pair shares (B) and terminal support while differing in removal cycle;
- eight-point parameter grid: the same terminal-support and removal-cycle separation holds in every setting; observed terminal support matches the independently computed Proposition 4 cutoff, and horizon distributions match Proposition 3 limits within 1e-13 total variation on unrounded vectors.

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

Until this faithful neural work is complete, the comparison with Nagy et al.'s semantic-compression model remains unresolved; the finite-state surrogate in §5 does not close it.


## 5. Repeated semantic-compression operator surrogate

A finite-state fixed encoder–decoder surrogate is now implemented in `semantic_compression_comparator.py`, with executable assertions under `--check` and unit tests in `tests/test_semantic_compression_comparator.py`. The induced stochastic Markov kernel has full positive support and therefore regenerates all four candidate states at every cycle. A deterministic MAP–MAP policy maps A,B to A and C,D to D, producing a two-state image by many-to-one quantization. Neither variant derives the Proposition 4 prior-mass cutoff.

The operator and results are documented in `SEMANTIC-COMPRESSION-COMPARATOR.md`. Its Restorage Drift example reuses the five-configuration delayed-removal setting: candidate D is removed at cycle 2, terminal support is A, B, C, and the independently computed Proposition 4 cutoff gives the same terminal support. This is an abstract finite-state surrogate, not a trained-VAE reproduction. In addition, Nagy, Orbán, and Wu (2025) provide a conceptual adaptive-compression comparator involving online semantic-model refinement and path-dependent memory, and Zhou, Nagy, Dayan, and Wu (2026) preprint formalizes resource-constrained, path-dependent program induction with evolving libraries; no executable implementation of either framework is claimed. The trained 2020 neural comparator and a separately specified 2025/2026 algorithmic reconstruction remain outstanding.
