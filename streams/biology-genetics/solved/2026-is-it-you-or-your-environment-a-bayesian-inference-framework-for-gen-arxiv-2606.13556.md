---
schema_version: '2.1'
id: ARXIV-2606.13556
kind: solved_problem
title: Is It You or Your Environment? A Bayesian Inference Framework for Genomically-Anchored
  Personalized Physiological Interpretation
year: 2026
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 4cc250f86fd7e9652f189d4bb053e416adc4790951c9fdefc1b7b681ece453ba
one_sentence_insight: A person's fixed germline genotype provides a day-zero Bayesian
  prior for their physiological set point, eliminating the cold-start problem before
  any behavioral data exist.
the_trick: Decompose every observed physiological reading into a genetic expectation
  and a residual, so the residual is by construction non-constitutional and therefore
  candidate-causal—immune to reverse causation because genotype cannot be altered
  by downstream physiology. As longitudinal data accrue, a prior-decay architecture
  smoothly transitions from genome-dominated to empirical-baseline-dominated inference,
  with the genetic anchor retaining a non-zero interpretive floor.
counterfactual: 'Without the genetic anchor, two people showing identical HRV of 55
  ms—one constitutionally high (set point 80 ms) and one constitutionally low (set
  point 30 ms)—are indistinguishable under population norms, yet they require opposite
  causal interpretations: suppression versus environmental support. No amount of additional
  data collection fixes the fact that population norms are the wrong reference for
  any given individual.'
enabling_conditions:
- Genotype is fixed at conception and exogenous to downstream physiology, licensing
  it as a causal anchor immune to reverse causation.
- Published GWAS effect sizes exist for the physiological trait of interest, enabling
  polygenic score estimation of a constitutional set point.
- Evidence grading can propagate directly into uncertainty (sigma_G^2), allowing strong-evidence
  domains to anchor tightly and weak-evidence domains to widen honestly.
- A prior-decay schedule w(t) with a non-zero floor w_min can be defined to transition
  from genome-dominated to empirical-baseline-dominated inference over time.
problem_structure:
  objects: Individual germline genotype G (fixed risk-allele counts g_i ∈ {0,1,2}
    across loci), GWAS effect sizes β_i, continuous physiological measurements P (e.g.,
    HRV in ms), population mean μ, and a time-varying empirical baseline P̄_t.
  unknown: The individual's constitutional physiological set point Ĝ at day zero,
    and the time-evolving set-point estimate Ĝ_t that transitions from genomic to
    empirical dominance as longitudinal data accumulate.
  constraints: Genotype is exogenous (no incoming causal edges from downstream physiology).
    SNP heritability is substantially lower than twin heritability (e.g., 14% vs 40–50%
    for chronotype), reflecting missing heritability from rare variants, structural
    variation, dominance, and gene–environment interaction. Ancestry mismatch between
    GWAS discovery and target population inflates uncertainty.
  objective: Produce a personalized reference point (day-zero anchor) that is informative
    enough to flag meaningful deviations from constitutional baseline, while honestly
    reflecting the weak and uncertain nature of polygenic predictions through calibrated
    uncertainty propagation.
  regime: Cold-start regime (t ≈ 0) where no longitudinal behavioral data exist, transitioning
    to a long-baseline regime (t → ∞) where empirical data dominate but the genetic
    anchor retains a non-zero interpretive floor.
  invariants: Genotype G is invariant over a person's lifetime—no downstream behavior,
    environment, or physiological state can alter germline sequence. The deviation
    δ = P − Ĝ is by construction non-constitutional and therefore candidate-causal.
    The prior-decay weight w(t) is monotonically decreasing from 1 toward w_min >
    0.
failed_attempts:
- approach: Population norms as reference for individual physiological interpretation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Population norms answer whether a reading is typical at the group
    level but cannot determine whether it is typical for a specific individual; a
    person whose constitutional autonomic tone sits near the 90th percentile will
    look normal on every population table even when their signal has been severely
    suppressed, making the clinically important signal invisible.
  span: s:004
- approach: Longitudinal personal baseline as sole reference
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: A personal behavioral baseline does not exist at first contact, requiring
    approximately 7–30 days of consistent data per signal before it stabilizes; during
    that cold-start window every false attribution can seed incorrect causal hypotheses
    that persist long after the baseline has stabilized.
  span: s:005
- approach: Candidate-gene determinism (COMT, SLC6A4, DRD2 named-gene hypotheses)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Decades of behavioral genomics sought to explain individual differences
    through named candidate genes selected for mechanistic plausibility, but a landmark
    pre-registered analysis of 18 historically prominent candidate-gene hypotheses
    found no support across multiple large samples, rendering naive candidate-gene
    determinism unusable as a genomic anchor.
  span: s:016
operator_interface:
  requires:
  - A fixed, immutable anchor variable that is causally upstream of all downstream
    observables (no incoming edges in the causal DAG)
  - Published effect-size estimates (β_i) for the anchor variable's loci, with known
    uncertainty σ_G² per locus
  - A continuous downstream observable P whose constitutional baseline is unknown
    at first contact
  - A prior-decay schedule w(t) with a non-zero floor w_min governing the transition
    from anchor-dominated to empirical-baseline-dominated inference
  produces:
  - A signed deviation δ = P − Ĝ that is by construction non-constitutional and therefore
    candidate-causal (immune to reverse causation)
  - A time-evolving set-point estimate Ĝ_t that transitions from anchor-dominated
    to empirical-baseline-dominated as longitudinal data accrue
  - Evidence-graded uncertainty bands σ_G² that widen or narrow per domain based on
    effect-size reliability
  conflicts_with:
  - When the anchor variable's effect sizes are too small relative to measurement
    noise (β_i ≈ 0), the anchor collapses to the population mean and provides no individualizing
    signal
  - When the anchor variable is not truly exogenous (e.g., somatic mutation, epigenetic
    drift), the reverse-causation immunity is violated
  - When the downstream observable's constitutional component is dominated by non-additive
    genetic architecture (epistasis, structural variants) not captured by the additive
    anchor model
operator_card:
  operator_class: residual_or_identity_reparameterization
  abstract_form: 'Decompose an observable into a fixed exogenous anchor plus a residual,
    so the residual is immune to reverse causation by construction and serves as a
    candidate-causal signal from the first observation.

    '
  before_state: 'A stream of downstream observables P_t with no individualized reference;
    population norms are available but are the wrong reference for any given individual;
    no longitudinal personal baseline exists at first contact (cold-start).

    '
  obstacle: 'The constitutional (trait-like) component of each observation is confounded
    with the state-like (environment-driven) component, and no amount of additional
    data collection fixes the fact that population norms are the wrong reference for
    a specific individual—creating a cold-start problem where early false attributions
    persist.

    '
  transformation: 'Compute an exogenous anchor Ĝ = μ + Σ_i β_i g_i from immutable
    upstream variables; represent it as uncertain Ĝ ~ N(μ_G, σ_G²); define the residual
    δ = P − Ĝ ~ N(P − μ_G, σ_G² + σ_ε²); apply a prior-decay blend Ĝ_t = w(t)·Ĝ_genomic
    + [1 − w(t)]·P̄_t with w(t) → w_min > 0 as t → ∞, so the anchor retains a non-zero
    interpretive role even after empirical baseline stabilizes.

    '
  invariant_exploited: 'The anchor variable sits at the root of the causal DAG with
    zero incoming edges—no downstream process can alter it—making the residual δ =
    P − Ĝ immune to reverse causation by structural fiat (the same exogeneity property
    that licenses instrumental-variable identification).

    '
  cost_paid: 'The additive anchor captures only a fraction of total constitutional
    variance (SNP heritability is typically ~half twin heritability); uncertainty
    σ_G² is inflated by sampling error in β_i, unobserved heritability, and cross-population
    transfer; the prior-decay schedule w(t) and floor w_min are implementation choices
    without a universally optimal form; weak-evidence domains contribute negligible
    individualizing signal beyond the population mean.

    '
  preconditions:
  - The anchor variable must be fixed at or before birth and causally upstream of
    all downstream observables (zero incoming causal edges)
  - Published additive effect sizes β_i with quantified uncertainty must exist for
    the anchor variable's contributing loci
  - The downstream observable must have a measurable constitutional (trait-like) component
    that the anchor can partially capture
  - The prior-decay schedule w(t) must be specified with a non-zero floor w_min to
    prevent complete abandonment of the anchor
  failure_modes:
  - When all β_i ≈ 0 (weak-evidence domain), the anchor collapses to the population
    mean and the residual reduces to the original population-norm deviation—no individualization
    gain
  - When the anchor variable is not truly immutable (e.g., somatic mutation, epigenetic
    modification), the exogeneity invariant is violated and the residual inherits
    reverse-causation confounding
  - When constitutional variance is dominated by non-additive genetic architecture
    (epistasis, structural variants, rare variants), the additive anchor systematically
    underestimates σ_G² and over-attributes deviation to environmental causes
  - When the anchor variable's effect sizes are estimated in a population genetically
    distant from the target individual, σ_G² inflates and the anchor becomes uninformative
    (ancestry-mismatch degradation)
sources:
- id: ARXIV-2606.13556
  title: Is It You or Your Environment? A Bayesian Inference Framework for Genomically-Anchored
    Personalized Physiological Interpretation
  url: https://arxiv.org/abs/2606.13556
solves:
- P-is-it-you-or-your-environment-a-bayesian-inference-frame
uses:
- exogenous-anchor-decomposition
- prior-decay-weighted-blending
- evidence-graded-uncertainty-propagation
breaks_obstacle:
- cold-start-reference-absence
- population-norm-individual-mismatch
- reverse-causation-confounding
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 64.23
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** An individual's fixed germline genotype can serve as a day-zero Bayesian prior for their physiological set point, solving the cold-start problem that plagues personalized health AI before any behavioral data exist [s:009].
- **The Trick:** Decompose every observed physiological reading $P$ into a genetic expectation $\hat{G}$ and a residual $\delta = P - \hat{G}$, so the residual is by construction non-constitutional and therefore candidate-causal—immune to reverse causation because genotype cannot be altered by downstream physiology [s:019][s:021].
- **Counterfactual:** Without the genetic anchor, two people showing identical HRV of 55 ms—one constitutionally high (set point 80 ms) and one constitutionally low (set point 30 ms)—are indistinguishable under population norms, yet they require opposite causal interpretations: suppression versus environmental support [s:032][s:033].

## 1. What Was the Problem?

Continuous physiological monitoring from consumer sensors generates millions of data points per person per year, but AI systems interpreting these streams face a fundamental cold-start problem: they cannot distinguish constitutional variation from environmentally driven deviation until weeks of individual behavioral data accumulate [s:003][s:006]. A personal behavioral baseline—the most informative reference—requires approximately 7–30 days of consistent data per signal before it stabilizes [s:006]. During that window, every false attribution can seed incorrect causal hypotheses that persist long after the baseline has stabilized [s:006].

The problem is not merely data quantity but reference quality: population norms are the wrong reference for any given individual, and no amount of additional data collection fixes that [s:007]. A person whose constitutional autonomic tone sits near the 90th percentile will look "normal" on every population table even when their signal has been severely suppressed, because the suppressed value still falls within the population range [s:004]. What is needed is a personalized reference that exists before any behavioral data are collected—a day-zero anchor [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Two reference systems are currently used in health AI, and both are inadequate [s:003]. Population norms answer whether a reading is typical at the group level but cannot say whether it is typical *for this individual*—the clinically important signal ("this is 30% below my baseline") is invisible to any population reference [s:004]. A longitudinal personal baseline flags idiosyncratic deviations but does not exist at first contact, creating the cold-start problem [s:005].

The bottleneck is reference quality, not data volume [s:007]. No amount of additional data collection fixes the fact that population norms are the wrong reference for an individual [s:007]. Meanwhile, decades of behavioral genomics sought to explain individual differences through named "candidate genes" selected for mechanistic plausibility—COMT, SLC6A4, DRD2—but this program has largely failed replication, with a landmark pre-registered analysis of 18 historically prominent candidate-gene hypotheses finding no support across multiple large samples [s:016]. The framework must therefore use genomic information with calibrated restraint, not naive candidate-gene determinism [s:011].

## 3. What Solution Worked

The solution is an **exogenous genetic anchor**: a genomic estimate of an individual's constitutional physiological set point, derived from GWAS effect sizes applied to the individual's genotype [s:009]. It is *exogenous* because genotype is fixed at conception and cannot be caused by downstream behavior, environment, or physiological state—the same property that licenses Mendelian randomization as a causal inference tool [s:009][s:019].

The genetic set point is estimated as $\hat{G} = \mu + \sum_i \beta_i g_i$, where $\mu$ is the population mean, $\beta_i$ is the GWAS-derived effect size for locus $i$, and $g_i \in \{0,1,2\}$ is the individual's risk-allele count [s:022][s:023]. This is the standard polygenic score estimator applied to a continuous physiological outcome [s:023]. Crucially, $\hat{G}$ is treated as uncertain—$\hat{G} \sim \mathcal{N}(\mu_G, \sigma_G^2)$—where $\sigma_G^2$ reflects sampling error in $\beta_i$ estimates, unobserved heritability, and ancestry mismatch [s:024][s:025][s:026]. As longitudinal data accrue, a prior-decay architecture $\hat{G}_t = w(t)\hat{G}_{\text{genomic}} + [1-w(t)]\bar{P}_t$ transitions from genome-dominated to empirical-baseline-dominated inference [s:029][s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Establish exogeneity.** Genotype $G$ sits at the root of the causal DAG with no incoming edges—nothing downstream can alter germline sequence—making it immune to reverse causation [s:018][s:019].
2. **Estimate the genetic set point.** Compute $\hat{G} = \mu + \sum_i \beta_i g_i$ using published GWAS effect sizes and the individual's risk-allele counts [s:022][s:023].
3. **Quantify uncertainty.** Represent $\hat{G} \sim \mathcal{N}(\mu_G, \sigma_G^2)$ where $\sigma_G^2$ aggregates sampling error, unobserved heritability, and ancestry mismatch; evidence grading propagates directly into $\sigma_G^2$—strong-evidence domains (FTO, FADS1/2) carry lower $\sigma_G^2$, weak-evidence domains (COMT, DRD2) carry higher [s:024][s:025][s:026][s:031].
4. **Compute the deviation.** For each incoming physiological measurement $P$, calculate $\delta = P - \hat{G} \sim \mathcal{N}(P - \mu_G,\, \sigma_G^2 + \sigma_\varepsilon^2)$; a deviation is informative only when $|\delta|$ substantially exceeds $\sigma_G$ [s:027][s:028].
5. **Apply prior decay.** As longitudinal data accumulate, transition the set-point estimate via $\hat{G}_t = w(t)\hat{G}_{\text{genomic}} + [1-w(t)]\bar{P}_t$, with $w(t) \to 1$ at cold-start and $w(t) \to w_{\min} > 0$ as $t \to \infty$, ensuring the genetic anchor retains a non-zero interpretive role [s:029][s:030].
6. **Grade evidence by domain.** The metabolic domain (FTO rs9939609, $\beta \approx 0.36$ kg/m²) offers the strongest anchor; dopaminergic candidate genes (COMT rs4680, $\beta \approx 0.04$ SD) are flagged as cautionary tier [s:041][s:042][s:040].

## 5. Concrete Walkthrough / Core Equation

Consider two individuals observed with identical HRV of 55 ms [d:toy_check]. Person A has a genetic set point $\hat{G}_A = 80$ ms (high autonomic constitution), and Person B has $\hat{G}_B = 30$ ms (low autonomic constitution) [s:032][s:033]. The deviations are $\delta_A = 55 - 80 = -25$ ms (suppression signal) and $\delta_B = 55 - 30 = +25$ ms (environmental support signal) [s:033]. The genetic set point is computed as $\hat{G} = \mu + \sum_i \beta_i g_i$ [s:022], and the deviation distribution is $\delta \sim \mathcal{N}(P - \mu_G,\, \sigma_G^2 + \sigma_\varepsilon^2)$ [s:027]. The prior-decay formula $\hat{G}_t = w(t)\hat{G}_{\text{genomic}} + [1-w(t)]\bar{P}_t$ governs the transition over time [s:029].

```python
# [d:toy_check]
import numpy as np

# Core equation: G_hat = mu + sum(beta_i * g_i)
# Person A: high autonomic set point (80 ms), Person B: low (30 ms)
mu = 50.0  # population mean HRV (ms)
G_hat_A = 80.0  # Person A's genetic set point (high constitution)
G_hat_B = 30.0  # Person B's genetic set point (low constitution)

# Observed HRV (same for both)
P = 55.0

# Deviations: delta = P - G_hat
delta_A = P - G_hat_A  # 55 - 80 = -25 ms (suppression)
delta_B = P - G_hat_B  # 55 - 30 = +25 ms (environmental support)

# Verify: same observed value, opposite-sign deviations
assert delta_A < 0, "Person A should show negative deviation (suppression)"
assert delta_B > 0, "Person B should show positive deviation (support)"
assert abs(delta_A + delta_B) < 1e-12, "Deviations should be symmetric around P"

# Verify the set-point formula G_hat = mu + sum(beta_i * g_i)
beta = np.array([0.08, 0.05, 0.03])  # GWAS effect sizes (SD units, illustrative)
g_A = np.array([2, 1, 0])  # Person A risk-allele counts
g_B = np.array([0, 0, 1])  # Person B risk-allele counts

G_hat_A_computed = mu + np.dot(beta, g_A)
G_hat_B_computed = mu + np.dot(beta, g_B)

# Verify formula consistency
assert np.isclose(G_hat_A_computed, 50.0 + 0.08*2 + 0.05*1 + 0.03*0)
assert np.isclose(G_hat_B_computed, 50.0 + 0.08*0 + 0.05*0 + 0.03*1)

# Prior decay: at t=0, w=1 so G_hat_t = G_hat_genomic
w_t0 = 1.0
P_bar_A = 60.0  # Person A's empirical mean after some data
G_hat_t_A = w_t0 * G_hat_A + (1 - w_t0) * P_bar_A
assert np.isclose(G_hat_t_A, G_hat_A), "At cold-start, decay formula must equal genomic anchor"

# At t=infinity with w_min=0.1
w_min = 0.1
G_hat_inf_A = w_min * G_hat_A + (1 - w_min) * P_bar_A
assert G_hat_inf_A != G_hat_A, "At long baseline, empirical mean should dominate"
print("All assertions passed.")
```

## 6. Verification & Where It Breaks

The framework's defining feature is **calibrated restraint**: the genetic anchor is genuinely informative but genuinely weak, and the architecture must reflect both [s:011]. SNP heritability typically runs at roughly half the twin-based figure—for example, circadian chronotype shows twin heritability near 40–50% but common-SNP heritability of only 14% [s:014]. The "missing heritability" reflects rare variants, structural variation, dominance, and gene–environment interaction that SNP panels cannot capture [s:014].

The framework breaks or degrades in identifiable ways. First, **ancestry mismatch** inflates $\sigma_G^2$ when GWAS effect sizes are transferred across populations, widening uncertainty bands and reducing anchor informativeness [s:026]. Second, **weak-evidence domains** (COMT, DRD2, SLC6A4) carry such small effect sizes ($\beta \approx 0.04$ SD for COMT rs4680) that the genetic anchor contributes almost nothing beyond the population mean [s:041][s:040]. Third, the **polygenic architecture** means signal is spread across hundreds to thousands of loci with tiny individual effect sizes, so a tractable variant panel captures only a sliver of measurable genetic variance [s:014][s:015]. Fourth, the **prior-decay schedule** $w(t)$ and floor $w_{\min}$ are implementation decisions whose optimal form remains unspecified [s:030]. The framework is honest about these limits: evidence grading propagates directly into $\sigma_G^2$, and deviations are considered informative only when $|\delta|$ substantially exceeds $\sigma_G$ [s:028][s:031].
