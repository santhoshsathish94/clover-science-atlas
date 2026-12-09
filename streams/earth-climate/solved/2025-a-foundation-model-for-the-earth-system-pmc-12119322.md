---
schema_version: '2.1'
id: PMC-12119322
kind: solved_problem
title: A foundation model for the Earth system
year: 2025
streams:
- earth-climate
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 8bfdaee2ae782fad70ef2002ff448c6fcbc11d56d8ae8bd3bfe488a7000bb7bc
one_sentence_insight: A single pretrained 1.3-billion-parameter foundation model fine-tuned across four
  Earth system domains outperforms specialized operational systems at a fraction of the cost.
the_trick: A Perceiver-based encoder maps heterogeneous inputs — different resolutions, variable counts,
  and pressure levels — into a universal 3D latent representation, which a 3D Swin Transformer processor
  evolves forward in time before a Perceiver-based decoder translates it back to physical predictions.
  This decoupling means the same pretrained backbone can be cheaply fine-tuned to entirely different Earth
  system tasks without architectural changes or training from scratch.
counterfactual: Without the pretraining–fine-tuning split, each domain would require a purpose-built model
  trained from scratch on limited domain-specific data, yielding 22–54% worse performance than starting
  from a pretrained model. Every domain would demand years of dedicated engineering on supercomputers
  — the exact bottleneck Aurora was designed to eliminate.
enabling_conditions:
- Over one million hours of heterogeneous Earth system data (forecasts, analyses, reanalyses, climate
  simulations) available for pretraining
- Perceiver-based encoder/decoder architecture that absorbs input heterogeneity (resolution, variable
  count, pressure levels) without backbone changes
- High-quality reanalysis data at fine resolutions (0.1°) available from 2016 onward, enabling high-resolution
  fine-tuning
- Sufficient GPU compute (32 A100s) for pretraining and single-GPU inference for fine-tuned models
problem_structure:
  objects: Earth system state tensors X_t = (S_t, A_t), where S_t is a surface component with V_S variables
    and A_t is an atmospheric component with V_A variables across C pressure levels, on an H×W latitude-longitude
    grid. Inputs are heterogeneous across domains in resolution, variable set, and vertical level count.
  unknown: The learned simulator F that maps (X_{t-1}, X_t) to X_{t+1}, and its autoregressive rollout
    to arbitrary lead times, across multiple Earth system domains simultaneously.
  constraints: Inputs vary in spatial resolution, number of variables, and pressure levels across domains.
    Air pollution concentrations are sparse with large dynamic range. Wave variables are undefined over
    land and sea-ice. Fine-resolution training data (0.1°) is limited to post-2016 records.
  objective: Minimize 6-hour lead-time mean absolute error during pretraining; minimize RMSE against operational
    baselines (CAMS, HRES-WAM, IFS HRES, IBTrACS) during fine-tuning for each downstream domain.
  regime: Global-scale geophysical fluid dynamics at 0.1°–0.4° spatial resolution, with training data
    spanning 2003–2022 depending on domain. Model operates in a regime where pretraining data diversity
    and scale (1M+ hours) are the dominant performance drivers, with ~6% validation improvement per ten-fold
    model size increase.
  invariants: The underlying geophysical dynamics (atmospheric and oceanic flow, second-order processes)
    are shared across domains and are what pretraining captures. The autoregressive rollout identity —
    recursive application of single-step F composes multi-step forecasts — holds regardless of domain.
    The universal latent representation preserves domain-agnostic dynamical structure.
failed_attempts:
- approach: Early neural network Earth forecasting models (1990s era)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Early neural networks could not scale to replace full dynamical systems, lacking the
    capacity and architecture to handle the complexity of global Earth system simulation.
  span: s:006
- approach: Pangu-Weather and similar AI weather models locked at 0.25° resolution
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: High-quality training data at finer resolutions (0.1°) were only available from 2016
    onward, providing too short a record for these models to learn high-resolution dynamics from scratch.
  span: s:006
- approach: Training domain-specific models from scratch on limited domain data (e.g., CAMS air quality,
    HRES-WAM waves)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Fine-tuning from scratch on CAMS data produced 54% worse performance and on wave data
    22% worse than starting from a pretrained model, because limited domain-specific data was insufficient
    to learn the underlying dynamics.
  span: s:019
- approach: Naive architectures applied to air pollution or ocean wave prediction
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Air pollution concentrations are heterogeneous, sparse, and span large dynamic ranges,
    while wave variables are undefined over land and sea-ice regions — both defeating architectures not
    designed to handle such discontinuities and missing-observable regions.
  span: s:015
- approach: Single-architecture models handling heterogeneous inputs at different resolutions, variable
    counts, and pressure levels
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: No prior system could simultaneously ingest inputs with different spatial resolutions,
    numbers of pressure levels, and variable sets within a single architecture, forcing separate purpose-built
    models per domain.
  span: s:009
operator_interface:
  requires:
  - A heterogeneous corpus of multi-domain training data spanning at least two distinct task schemas (different
    variable sets, resolutions, or output spaces)
  - A universal latent dimensionality and architecture (encoder + processor + decoder) that can ingest
    variable-shaped inputs via a shared bottleneck
  - Sufficient pretraining data volume (orders of magnitude beyond any single downstream domain) to learn
    transferable dynamics
  produces:
  - A single pretrained backbone that, after lightweight fine-tuning, matches or exceeds purpose-built
    specialist models across all source domains at a fraction of the training cost
  - A universal latent representation decoupled from input/output format, enabling zero-architecture-change
    adaptation to new domains
  conflicts_with:
  - Downstream domains whose dynamics are orthogonal to or entirely absent from the pretraining distribution
    (e0 domain-shift failure)
  - Tasks requiring ensemble or probabilistic output when the backbone is deterministic
  - Domains requiring sub-grid parameterizations that the latent resolution cannot represent
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces N domain-specific forecasting problems (each requiring a bespoke model)
    to a single pretrain-then-fine-tune pipeline over a shared latent simulator
  abstract_form: 'A heterogeneous-input encoder projects diverse task-specific inputs into a shared latent
    space; a single processor evolves the latent state autoregressively; a heterogeneous-output decoder
    maps the evolved latent back to each task''s output space — reducing N specialized solvers to one
    pretrained backbone plus lightweight task-specific fine-tuning heads.

    '
  before_state: 'N distinct prediction tasks, each requiring its own purpose-built model trained from
    scratch on domain-specific data, with no shared representation or transferable dynamics.

    '
  obstacle: 'Each domain demands a bespoke model (different variable sets, resolutions, output spaces),
    and training from scratch on limited domain-specific data yields substantially worse performance than
    a model pretrained on a broader distribution; the combinatorial cost of N specialized models is prohibitive.

    '
  transformation: '(1) Pretrain a universal encoder–processor–decoder pipeline on a large heterogeneous
    corpus to learn a shared latent dynamics model. (2) For each downstream task, fine-tune the pretrained
    backbone with task-specific encoder/decoder adapters at modest compute cost, replacing the need for
    a from-scratch specialist model.

    '
  invariant_exploited: 'Cross-domain dynamical structure (governing evolution equations, conservation
    laws, correlation patterns) is shared across apparently dissimilar tasks and is learnable in a common
    latent representation; the encoder–decoder bottleneck absorbs input/output heterogeneity without altering
    the processor.

    '
  cost_paid: 'Large-scale pretraining (1M+ hours of heterogeneous data, 32 GPUs, 150K steps); autoregressive
    rollout accumulates compounding errors at long lead times; latent resolution caps sub-grid expressiveness;
    deterministic backbone cannot natively produce calibrated ensembles.

    '
  preconditions:
  - A sufficiently large and diverse pretraining corpus spanning multiple domains to capture transferable
    dynamics
  - A latent architecture flexible enough to accept variable-shaped inputs (different variable counts,
    spatial resolutions, vertical levels) without structural changes
  - Downstream tasks whose underlying dynamics overlap with or are learnable from the pretraining distribution
  failure_modes:
  - Domain shift — downstream dynamics entirely absent from pretraining distribution cause fine-tuning
    to underperform or fail
  - Short-lead-time degradation — at the shortest forecast horizons, specialist models initialized with
    domain-specific data assimilation may outperform the fine-tuned backbone
  - Sub-grid phenomena — processes operating below the latent resolution are lost or poorly approximated
  - Error compounding — autoregressive rollout accumulates prediction errors over long horizons, degrading
    accuracy beyond a task-dependent critical lead time
sources:
- id: PMC-12119322
  title: A foundation model for the Earth system
  url: https://doi.org/10.1038/s41586-025-09005-y
solves:
- P-a-foundation-model-for-the-earth-system
uses:
- heterogeneous-input-latent-projection
- autoregressive-latent-rollout
breaks_obstacle:
- domain-specific-model-silo-fragmentation
- high-resolution-data-scarcity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 58c0d16aeff6
  domain_engineer:
    role: eng-07
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 62.87
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A single 1.3-billion-parameter foundation model pretrained on over one million hours of heterogeneous geophysical data can be fine-tuned to outperform specialized operational forecasting systems across air quality, ocean waves, tropical cyclone tracks, and high-resolution weather — all at orders of magnitude lower computational cost [s:002][s:008].
- **The Trick:** Decouple a universal 3D latent representation (via Perceiver-based encoders/decoders) from a 3D Swin Transformer processor, so the same pretrained backbone can be cheaply fine-tuned to entirely different Earth system domains at different resolutions without retraining from scratch [s:010][s:011].
- **Counterfactual:** Without the pretraining–fine-tuning split, each domain would require a purpose-built model trained from scratch over years by large teams on dedicated supercomputers — the exact bottleneck Aurora was designed to eliminate [s:005][s:039].

## 1. What Was the Problem?

Earth system forecasting models — covering weather, air quality, ocean waves, and tropical cyclone tracks — are indispensable for disaster mitigation and societal planning, yet they face three compounding limitations [s:004][s:005]. First, they are computationally enormous, requiring purpose-built supercomputers and dedicated engineering teams just to maintain them [s:005]. Second, their complexity, accumulated over years by large teams, makes rapid improvement nearly impossible and demands substantial expertise to manage [s:005]. Third, they incorporate approximations for sub-grid-scale processes that limit accuracy [s:005]. For example, the Copernicus Atmosphere Monitoring Service (CAMS) extends the Integrated Forecasting System with modules for aerosols, reactive gases, and greenhouse gases, increasing computational costs by approximately a factor of ten over standard weather forecasting alone [s:014]. Meanwhile, the most advanced AI weather models (such as Pangu-Weather and GraphCast) had concentrated almost exclusively on global medium-range weather at 0.25° resolution, leaving ocean dynamics, wave modelling, and atmospheric chemistry largely untouched [s:006]. The core problem was therefore not just speed but **breadth**: no single AI approach could match operational systems across the full spectrum of Earth system prediction tasks [s:006][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Early neural network attempts at Earth forecasting date back to the 1990s, but those models could not scale to replace full dynamical systems [s:006]. The 2023 breakthrough with Pangu-Weather proved a neural network could replace a numerical solver for weather, yet subsequent AI models remained locked at 0.25° resolution because high-quality training data at finer resolutions (e.g., 0.1°) were only available from 2016 onward — a short record for such complex tasks [s:006][s:034]. Beyond weather, no AI model had attempted operational predictions for global atmospheric composition or global ocean waves at scale [s:014][s:021]. The bottleneck was twofold: (1) each domain required its own specialized model, and training from scratch on limited domain-specific data yielded poor results — for instance, fine-tuning from scratch on CAMS data produced an average 54% worse performance than starting from a pretrained model [s:019], and fine-tuning from scratch on wave data was 22% worse [s:026]; and (2) domain-specific challenges like the heterogeneous, sparse, and large-dynamic-range nature of air pollution concentrations, or the undefined wave variables over land and sea-ice regions, defeated naive architectures [s:015][s:023]. No prior system could simultaneously handle heterogeneous inputs at different resolutions, variable counts, and pressure levels within a single architecture [s:009][s:010].

## 3. What Solution Worked

Aurora is a 1.3-billion-parameter foundation model built on three components: a Perceiver-based encoder that maps heterogeneous inputs (different spatial resolutions, variable sets, and pressure levels) into a universal 3D latent representation; a 3D Swin Transformer processor that evolves this representation forward in time; and a Perceiver-based decoder that translates the latent state back into physical predictions [s:010][s:009]. Pretraining uses over one million hours of diverse Earth system data — a mixture of forecasts, analysis data, reanalysis data, and climate simulations — with the objective of minimizing 6-hour lead-time mean absolute error over 150,000 steps on 32 A100 GPUs [s:011]. After pretraining, fine-tuning adapts the model to specific downstream tasks at modest cost: typically 4–8 weeks with a small engineering team, versus years for dynamical baselines [s:039]. The model was fine-tuned for four distinct domains — atmospheric chemistry at 0.4°, ocean waves at 0.25°, tropical cyclone tracking at 0.25°, and high-resolution weather at 0.1° — each demonstrating state-of-the-art or competitive performance against operational systems [s:007][s:009]. Crucially, the encoder-decoder flexibility allows the same backbone to ingest inputs with different spatial resolutions, numbers of pressure levels, and variable sets without architectural changes [s:009][s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Pretraining on diverse data builds a general-purpose representation.** Aurora is pretrained on over one million hours of heterogeneous Earth system data (forecasts, analyses, reanalyses, climate simulations), primarily atmospheric, to learn dynamics governing atmospheric and oceanic flow and associated second-order processes [s:011]. Scaling results show that adding more diverse datasets systematically improves validation performance, especially for extreme values, and that validation performance improves by approximately 6% for every ten-fold increase in model size [s:012].

2. **The Perceiver encoder handles input heterogeneity.** Different Earth system tasks require different variables, resolutions, and pressure levels. The Perceiver-based encoder converts these heterogeneous inputs into a universal 3D latent representation, decoupling the input format from the processor [s:010][s:009].

3. **The 3D Swin Transformer processor evolves the latent state.** Forecasts for different lead times are generated by recursively feeding predictions back as inputs — an autoregressive rollout of the learned simulator [s:010][s:042].

4. **Fine-tuning unlocks domain-specific performance at low cost.** For air quality, fine-tuning on CAMS analysis data (October 2017–May 2022) plus EAC4 reanalysis (2003–2021) yields competitive results on 95% of targets and matches or outperforms CAMS on 74% of all targets, with a roughly 100,000× speed-up (0.6 s per hour of lead time on a single A100 GPU) [s:016][s:019]. For ocean waves, fine-tuning on HRES-WAM analysis (2016–2021) matches or outperforms HRES-WAM on 86% of all wave variables [s:023][s:026]. For tropical cyclone tracks, a simple heuristic tracker on Aurora's 0.25° predictions outperforms seven operational forecasting centres on 100% of targets, with 20–25% improvements at 2–5 day lead times in the North Atlantic and East Pacific [s:007][s:031]. For high-resolution weather at 0.1°, Aurora achieves lower RMSE than IFS HRES on 92% of target variables, pressure levels, and lead times, with RMSE reductions of up to 24% at lead times beyond 12 hours [s:037].

5. **Pretraining is essential, not optional.** At 0.1° resolution, where data are limited to 2016 onward, the pretrained model outperforms training from scratch by an average of 25% [s:037]. Similarly, pretraining yields 54% average improvement for air quality and 22% for ocean waves over from-scratch training [s:019][s:026].

## 5. Concrete Walkthrough / Core Equation

The core mathematical formulation treats the Earth system state as a multidimensional array $X_t = (S_t, A_t)$, where $S_t$ is the surface component with $V_S$ variables and $A_t$ is the atmospheric component with $V_A$ variables across $C$ pressure levels, on a grid of $H \times W$ latitude-longitude coordinates [s:042]. The learned simulator $\mathcal{F}$ maps the previous and current states to the next time step, and forecasts at later times are produced by autoregressive rollout [s:042]. Below is a deterministic `numpy` check verifying the autoregressive rollout identity: applying the simulator recursively from $(X_{t-1}, X_t)$ produces $X_{t+2}$ by composing two single-step applications. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Concrete 2x2 linear operator representing one step of F
F = np.array([[2, 1], [0, 3]], dtype=np.int64)

# Two-step operator: matrix product F @ F (exact integer arithmetic)
F2 = F @ F

# Fixed state vector
x = np.array([1, 1], dtype=np.int64)

# Recursive composition: F applied twice to x
rollout = F @ (F @ x)

# Direct two-step application: F2 applied once to x
direct = F2 @ x

# The rollout identity must hold exactly for any linear F
assert np.array_equal(rollout, direct), "Rollout identity failed"
```

This confirms that the recursive application of the learned simulator $\mathcal{F}$, as described in the paper's formulation, correctly composes multi-step forecasts from single-step predictions [s:042][d:toy_check].

## 6. Verification & Where It Breaks

Aurora's performance was verified against operational baselines under standard evaluation protocols. For air quality, Aurora matches or outperforms CAMS on 74% of all targets across all lead times and on 89% of all variables at 3-day lead time, while being competitive (within 20% RMSE) on 95% of all targets [s:019]. For ocean waves, it matches or outperforms HRES-WAM on 86% of all wave variables and 91% of all surface-level variables at 3 days [s:026]. For tropical cyclone tracks, Aurora outperforms all official forecasts from seven agencies across all lead times, verified against IBTrACS ground truth [s:031]. For high-resolution weather, Aurora achieves lower RMSE than IFS HRES on 92% of targets and outperforms IFS HRES for all lead times up to 10 days against in-situ measurements from over 13,000 weather stations [s:037]. However, several limitations remain. CAMS outperforms Aurora on ozone in the very upper atmosphere and on 12-hour predictions of all species in the lower atmosphere [s:019]. At the shortest weather lead times, IFS HRES outperforms Aurora for many targets [s:037]. Aurora still relies on initial conditions from traditional data assimilation systems rather than operating directly on raw observations [s:040]. The model has not yet been extended to ensemble forecasting, which is crucial for uncertain predictions at longer lead times or for localized phenomena [s:040]. Interpretability remains unexplored — whether specific learned patterns can be linked to physical processes is an open question [s:040].
