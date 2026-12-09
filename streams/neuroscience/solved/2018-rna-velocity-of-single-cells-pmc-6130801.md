---
schema_version: '2.1'
id: PMC-6130801
kind: solved_problem
title: RNA velocity of single cells
year: 2018
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: CC-OA-PMC
source_sha256: 40a42589aa63c3c576a1adc0c9acb69779cb39636a5ef3f5d4c8c2af0c0ed6c3
one_sentence_insight: The ratio of unspliced to spliced mRNA in a single-cell snapshot
  encodes whether a gene is being induced or repressed, yielding a velocity vector
  that predicts future cell state.
the_trick: During a dynamic process, transcription rate changes cause unspliced mRNA
  to rise or fall rapidly before spliced mRNA follows, creating a measurable imbalance.
  At steady state, unspliced and spliced abundances satisfy a fixed-slope relationship
  u = γs; deviations from this equilibrium line directly indicate the direction and
  rate of change of gene expression without any time-series measurement.
counterfactual: Without separating unspliced from spliced reads, a static snapshot
  of total mRNA abundance carries no directional information about whether expression
  is rising or falling, making time-resolved analysis of developmental processes impossible.
enabling_conditions:
- Common single-cell RNA-seq protocols (oligo-dT priming) incidentally capture 15–25%
  unspliced intronic reads alongside spliced reads
- mRNA half-lives (hours) are comparable to differentiation timescales, so kinetic
  disequilibrium is observable within biological processes
- A three-rate kinetic model (transcription α, splicing β, degradation γ) admits a
  closed-form steady-state relation u = γs that serves as a reference line
- Gene-specific degradation rate γ can be robustly estimated by regression on extreme
  expression quantiles even when most cells are far from equilibrium
problem_structure:
  objects: Per-cell, per-gene pair of non-negative real-valued abundances (u, s) representing
    unspliced and spliced mRNA counts, embedded in a high-dimensional gene-expression
    space across thousands of cells.
  unknown: The time-derivative vector (RNA velocity) for each cell in gene-expression
    space, encoding the future trajectory of spliced mRNA abundance for every gene
    simultaneously.
  constraints: Steady-state abundances must satisfy u = γs for a gene-specific degradation
    rate γ; deviations from this line encode directionality. Velocity is determined
    by the balance βu − γs. Linear extrapolation is valid only over short timescales
    where the expression manifold is approximately flat.
  objective: Estimate a high-dimensional velocity vector per cell that predicts future
    gene-expression state, enabling orientation of lineage trees and prediction of
    fate decisions at branching points.
  regime: Single-cell resolution with thousands of cells, each measured once; dynamic
    processes unfolding over hours to days, comparable to mRNA half-lives; high-dimensional
    sparse count data per cell.
  invariants: The gene-specific degradation rate γ is constant across cells and defines
    the equilibrium slope u = γs; at steady state the velocity βu − γs equals zero,
    providing a fixed reference point for all cells.
failed_attempts:
- approach: Treating all oligo-dT-enriched reads as a static measurement of mature
    spliced transcripts only, discarding intronic reads as noise
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: All common single-cell RNA-seq protocols rely on oligo-dT primers,
    and the resulting data was treated as a static measurement of mature spliced transcripts
    only, discarding the 15–25% of reads containing unspliced intronic sequences as
    noise rather than recognizing them as a directional signal.
  span: s:003
- approach: Metabolic labelling approaches for measuring RNA turnover in bulk tissue
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Metabolic labelling approaches existed in bulk but could not be applied
    to individual cells at scale, leaving single-cell temporal resolution unaddressed.
  span: s:002
- approach: Reconstructing lineage trees topologically from static gene-expression
    snapshots without directional information
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Researchers could observe where cells were in gene expression space
    but had no way to determine which direction they were moving or where they were
    headed along a differentiation trajectory, so lineage trees could be reconstructed
    topologically but not oriented, and fate decisions at branching points remained
    opaque.
  span: s:027
operator_interface:
  requires:
  - A two-state observable where one state is a direct precursor of the other via
    a known kinetic rate
  - Ability to classify each observation as precursor-state or product-state (not
    merely aggregate abundance)
  - At least one gene/unit observed across a range of non-equilibrium conditions to
    calibrate the degradation coefficient
  - Sufficient dynamic range so that some observations deviate measurably from steady-state
    equilibrium
  produces:
  - A signed velocity vector per observation in the high-dimensional observable space,
    indicating direction and rate of future change
  - An oriented trajectory field over a static snapshot, enabling root-to-tip direction
    assignment without time-series data
  conflicts_with:
  - Systems where the precursor and product states are kinetically coupled on timescales
    much faster than the process of interest (quasi-steady-state collapse)
  - Observations exclusively far from equilibrium where the degradation coefficient
    cannot be calibrated
  - Extrapolation beyond short timescales where the expression manifold is strongly
    curved and linear projection fails
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'A static two-channel measurement (precursor abundance vs. product
    abundance) is converted into a directional time-derivative estimate by exploiting
    the known kinetic equilibrium ratio between the two channels as an internal reference,
    so that deviation from equilibrium encodes the sign and magnitude of future change
    without any time-series sampling.

    '
  before_state: 'A population of observations, each described by a scalar abundance
    in two coupled channels (precursor and product), with no temporal ordering or
    external clock; the system is at an unknown point along a dynamic trajectory.

    '
  obstacle: 'The aggregate product-channel abundance is a scalar snapshot that is
    identical whether the underlying rate is increasing or decreasing; without a second,
    kinetically offset channel, the time-derivative is structurally unidentifiable
    from a single measurement.

    '
  transformation: '(1) Classify each observation into precursor-state or product-state
    counts. (2) Estimate the equilibrium slope γ by robust regression on extreme quantiles
    of the product channel. (3) For each observation, compute the deviation of the
    precursor count from γ times the product count. (4) Map this deviation through
    the kinetic rate equations to yield a signed velocity (time derivative of the
    product channel). (5) Extrapolate forward by integrating the ODE system for each
    observation.

    '
  invariant_exploited: 'At steady state the precursor-to-product ratio equals a fixed
    constant γ determined by the degradation rate; this equilibrium line is invariant
    across the population, so any deviation from it is a direct, sign-resolving proxy
    for the instantaneous rate of change—functioning as an internal interferometric
    reference arm that requires no external time-series.

    '
  cost_paid: 'Requires dual-channel (precursor + product) readout rather than a single
    aggregate; the degradation coefficient γ must be estimated per unit from extreme
    quantiles, which is sensitive to sampling noise when few observations populate
    the tails; linear extrapolation is valid only over short timescales before manifold
    curvature invalidates the projection.

    '
  preconditions:
  - Two kinetically coupled channels must be separately resolvable (not collapsed
    into a single aggregate)
  - The equilibrium relationship between channels must be approximately linear with
    a gene-specific constant
  - Some observations must be in non-equilibrium states to calibrate the equilibrium
    slope
  - The kinetic timescale of the precursor-product coupling must be comparable to
    the timescale of the process under study
  failure_modes:
  - If all observations are at or near equilibrium, the deviation signal vanishes
    and velocity is zero by construction (no dynamic information)
  - If the precursor and product channels are kinetically too fast relative to the
    process, the system is always at quasi-steady-state and the deviation is unresolvable
  - If observations are exclusively far from equilibrium with no intermediate states,
    robust regression on extreme quantiles cannot separate the equilibrium slope from
    the non-equilibrium offset
  - Linear extrapolation fails on strongly curved manifolds beyond short timescales,
    producing trajectories that leave the feasible state space
sources:
- id: PMC-6130801
  title: RNA velocity of single cells
  url: https://doi.org/10.1038/s41586-018-0414-6
solves:
- P-rna-velocity-of-single-cells
uses:
- steady-state-ratio-as-derivative-proxy
- robust-regression-on-extreme-quantiles
- forward-extrapolation-in-embedding-space
breaks_obstacle:
- static-snapshot-lacks-temporal-direction
- intronic-reads-discarded-as-noise
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 60.26
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
- **One-Sentence Insight:** RNA velocity—the time derivative of the gene expression state—can be directly estimated by distinguishing unspliced and spliced mRNAs in common single-cell RNA sequencing protocols, yielding a high-dimensional vector that predicts the future state of individual cells on a timescale of hours [s:001].
- **The Trick:** During a dynamic process, an increase in transcription rate α causes unspliced mRNA to rise rapidly before spliced mRNA follows; the excess or deficit of unspliced mRNA relative to the equilibrium slope γ directly indicates whether a gene is being induced or repressed, encoding future state without any time-series measurement [s:011].
- **Counterfactual:** Without separating unspliced from spliced reads, a static snapshot of total mRNA abundance carries no directional information about whether expression is rising or falling, making time-resolved analysis of developmental processes impossible [s:001].

## 1. What Was the Problem?
Single-cell RNA sequencing captures only a static snapshot of RNA abundance at a point in time, posing a fundamental challenge for analyzing time-resolved phenomena such as embryogenesis or tissue regeneration [s:001]. Differentiation occurs on a timescale of hours to days, comparable to the typical half-life of mRNA, yet standard protocols collapse all temporal information into a single measurement [s:002]. The bottleneck was that researchers could observe where cells were in gene expression space but had no way to determine which direction they were moving or where they were headed along a differentiation trajectory [s:001]. This meant lineage trees could be reconstructed topologically but not oriented, and fate decisions at branching points remained opaque [s:027].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core obstacle was that all common single-cell RNA-seq protocols rely on oligo-dT primers to enrich for polyadenylated mRNA, and the resulting data was treated as a static measurement of mature (spliced) transcripts only [s:003]. Although 15–25% of reads actually contained unspliced intronic sequences—consistent with prior bulk observations of 14.6% and single-cell observations of ~20%—these intronic reads were discarded as noise rather than recognized as a signal [s:003]. Without exploiting the ratio of nascent (unspliced) to mature (spliced) mRNA, there was no way to estimate the rate and direction of change of the entire transcriptome during dynamic processes [s:002]. Metabolic labelling approaches existed in bulk but could not be applied to individual cells at scale [s:002].

## 3. What Solution Worked
The solution was to build a kinetic model of transcriptional dynamics with three rates—transcription (α), splicing (β), and degradation (γ)—governing the production of unspliced (u) and spliced (s) mRNA [s:005]. At steady state, unspliced and spliced abundances satisfy a fixed-slope relationship u = γs; deviations from this equilibrium line indicate whether a gene is being induced (excess unspliced) or repressed (deficit unspliced) [s:010]. The gene-specific equilibrium coefficient γ was estimated by regression on extreme expression quantiles, ensuring robustness even when most cells are far from steady state [s:019]. Velocity vectors were then computed by solving the differential equations for each gene, extrapolating each cell's future expression state [s:012]. This was implemented as two complete pipelines, velocyto.R and velocyto.py [s:037].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Separate spliced and unspliced counts** by annotating reads: a molecule is spliced if all supporting reads map only to exonic regions; unspliced if at least one read spans an exon-intron boundary or maps to an intron; ambiguous molecules are discarded [s:040][s:041][s:042].
2. **Fit the kinetic model** with transcription rate α, splicing rate β, and degradation rate γ, where steady-state abundances satisfy u = γs [s:005][s:010].
3. **Estimate γ robustly** by regression on extreme expression quantiles, accommodating genes observed far from equilibrium [s:019].
4. **Compute velocity** as the time derivative of spliced mRNA abundance, determined by the balance between production from unspliced mRNA and degradation [s:010].
5. **Extrapolate future states** by solving the differential equations for each gene, projecting cells forward in expression space [s:012].
6. **Visualize** by either jointly embedding observed and extrapolated states in a common low-dimensional space (e.g., PCA) or projecting velocities onto existing embeddings like t-SNE [s:019].
7. **Orient lineage trees** by applying a Markov random walk model on the velocity field, automatically identifying terminal and root states without prior knowledge [s:027].

## 5. Concrete Walkthrough / Core Equation
Consider a single gene with degradation rate γ = 0.5 h⁻¹. At steady state, unspliced mRNA u and spliced mRNA s satisfy u = γs [s:010]. Suppose a cell has s = 10 and u = 8 (excess unspliced relative to γs = 5), indicating induction [s:011]. The velocity of spliced mRNA change is dv/dt = βu − γs, where β is the splicing rate. With β = 1.0, the velocity is 1.0 × 8 − 0.5 × 10 = 3.0, meaning spliced mRNA is increasing [s:010]. After a short time step, s grows while u begins to decline toward equilibrium [s:011].

```python
# [d:toy_check]
import numpy as np

# Parameters [d:toy_check]
gamma = 0.5   # degradation rate [s:010]
beta = 1.0    # splicing rate [s:005]

# Steady-state check: u = gamma * s [s:010]
s_eq = 10.0
u_eq = gamma * s_eq  # = 5.0
assert np.isclose(u_eq, 5.0), "Steady-state relation u = gamma*s must hold"

# Induced state: excess unspliced mRNA [s:011]
s_induced = 10.0
u_induced = 8.0  # > gamma * s = 5.0, so gene is being induced
velocity_induced = beta * u_induced - gamma * s_induced
assert velocity_induced > 0, "Induced state must have positive velocity"
assert np.isclose(velocity_induced, 3.0), "Velocity should be 3.0"

# Repressed state: deficit of unspliced mRNA [s:011]
s_repressed = 10.0
u_repressed = 2.0  # < gamma * s = 5.0, so gene is being repressed
velocity_repressed = beta * u_repressed - gamma * s_repressed
assert velocity_repressed < 0, "Repressed state must have negative velocity"
assert np.isclose(velocity_repressed, -3.0), "Velocity should be -3.0"

# Steady state: velocity is zero [s:010]
velocity_eq = beta * u_eq - gamma * s_eq
assert np.isclose(velocity_eq, 0.0), "Steady-state velocity must be zero"
```

## 6. Verification & Where It Breaks
RNA velocity was validated across multiple datasets and platforms: SMART-seq2, STRT/C1, inDrop, and 10x Chromium [s:003]. In mouse chromaffin cells, velocity estimates accurately recapitulated transcriptional dynamics including movement toward chromaffin fate and cell-cycle dynamics, with extrapolation times of 2.5–3.8 hours consistent with EdU pulse-labelling [s:013][s:020]. In the developing mouse hippocampus (n=18,213 cells), the velocity field correctly oriented a branching lineage tree, identifying radial glia as the root and automatically resolving fate decisions at branch points [s:022][s:027]. In human embryonic forebrain (n=1,720 cells), predicted markers were confirmed by multiplexed in situ hybridization [s:029]. Estimates were robust to variation of model parameters and gene/cell subsampling [s:021]. However, failures occurred for genes observed exclusively far from equilibrium, and the predictive timescale depends on the curvature of the expression manifold—linear extrapolation works only over short timescales [s:020][s:021].
