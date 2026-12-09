---
schema_version: '2.1'
id: ARXIV-1007.2241
kind: solved_problem
title: New parton distributions for collider physics
year: 2010
streams:
- physics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 3d97204b52f2e3754bde9de19258ab5362786b6a7a16cf66a9383e23a5f890f6
one_sentence_insight: CT10 replaced arbitrary dataset weights with a bicameral penalty
  system that gives every experiment a veto at 90% confidence level, preventing any
  single dataset from being sacrificed in the global PDF fit.
the_trick: The authors introduced a normalized per-experiment deviation variable S_n
  (chi-squared divided by number of data points) and added a high-power penalty term
  P proportional to max(0, S_n)^16 to the log-likelihood. This penalty is negligible
  in the bulk of the allowed region but explodes superlinearly once any experiment
  drifts beyond its 90% CL boundary, effectively giving each experiment a Senate-style
  veto over the eigenvector excursions used to estimate PDF uncertainties.
counterfactual: Without the bicameral penalty, the global chi-squared minimization
  would average away or ignore smaller but critical datasets—such as the DØ Run-II
  lepton asymmetry data—to satisfy the bulk of fixed-target DIS data, producing an
  unstable PDF set that fails to describe W boson physics accurately.
enabling_conditions:
- Normalization uncertainties treated algebraically so they can vary freely during
  eigenvector generation without adding free parameters
- Per-experiment chi-squared normalized by number of data points N_n so each dataset
  has equal voting power regardless of size
- High-power exponent k=16 chosen to create a sharp threshold that is negligible in
  the bulk but explosive at the boundary
- Algebraic normalization reduces free parameters by 30-40, making the eigenvector
  uncertainty exploration tractable
problem_structure:
  objects: Parton distribution functions (PDFs) parameterized at an initial scale
    mu_0 = 1.3 GeV, experimental datasets from DIS, Drell-Yan, and collider asymmetry
    measurements, per-experiment normalization factors, and eigenvector displacement
    directions in PDF parameter space.
  unknown: The optimal PDF parameterization (central fit) and its uncertainty eigenvector
    set, such that every included experiment is described within its 90% confidence
    level simultaneously.
  constraints: Each experiment must satisfy its own 90% CL boundary independently;
    normalization factors must be treated as nuisance parameters that float during
    uncertainty exploration; PDF functional forms are fixed at the initial scale with
    specific parametric shapes for quarks, antiquarks, and gluons.
  objective: Minimize a modified log-likelihood (global chi-squared plus bicameral
    penalty P) over PDF parameters and algebraic normalization factors, then generate
    eigenvector sets that do not violate any single experiment's confidence boundary.
  regime: Global QCD analysis at next-to-leading order (NLO) in perturbative QCD,
    operating across a wide kinematic range of Bjorken-x and momentum-transfer Q^2,
    with data from fixed-target DIS, HERA, and Tevatron collider experiments spanning
    roughly 1970-2009.
  invariants: The total momentum sum rule constrains the gluon and sea-quark distributions;
    the algebraic normalization procedure preserves the chi-squared minimization condition
    for each experiment independently; the penalty threshold at S_n approximately
    1.3 corresponds to the 90% CL boundary for each dataset regardless of its size.
failed_attempts:
- approach: 'Artificial weight inflation: assigning weights greater than 1 to specific
    datasets (e.g., DØ Run-II) to force agreement in prior CTEQ analyses like CTEQ6.6'
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Assigning arbitrary weights greater than 1 to selected datasets was
    time-consuming and varied depending on which experiments were included and what
    tensions were observed, giving some experiments disproportionate influence and
    potentially distorting the global fit to satisfy a small subset of data points.
  span: s:005
- approach: Frozen normalization factors during eigenvector uncertainty exploration
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior methods froze experimental normalization factors during the
    uncertainty exploration, which led to an underestimation of PDF uncertainties
    because the normalizations could not absorb systematic shifts that should have
    been reflected in the eigenvector sets.
  span: s:012
- approach: Pure global chi-squared minimization without per-experiment constraints
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Standard global chi-squared minimization risked averaging out or
    completely ignoring specific potentially critical datasets—especially those with
    fewer data points—if doing so lowered the total chi-squared significantly, with
    no mechanism to enforce individual experiment confidence levels.
  span: s:022
operator_interface:
  requires:
  - A global objective decomposable into per-subset chi-squared (or log-likelihood)
    contributions
  - Each subset has a known or estimable size N_n enabling per-subset normalization
  - Nuisance parameters (e.g., normalization factors) enter additively or multiplicatively
    so they can be profiled algebraically
  - A confidence-level threshold S_max is specified per subset (e.g., 90% CL boundary)
  produces:
  - A constrained optimum where no single subset deviates beyond its confidence threshold
  - Eigenvector uncertainty sets that respect per-subset confidence boundaries
  - A penalty landscape that is flat in the bulk and steep at boundaries (sharp veto)
  conflicts_with:
  - When subsets are physically incompatible beyond stated error bars (no compromise
    exists)
  - When the parametrization of the model space is too rigid to accommodate any tension
  - When the number of subsets is so large that the high-power penalty dominates the
    global chi-squared and over-constrains the fit
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A global minimization over a shared parameter space is augmented
    with a high-power penalty term that activates independently for each data subset
    whose normalized deviation exceeds a confidence threshold, effectively giving
    every subset a veto and preventing the global objective from sacrificing any single
    subset.

    '
  before_state: 'A global objective (e.g., chi-squared) is minimized over a shared
    parameter space, but subsets of varying size contribute unequally: small but critical
    subsets can be ignored if their exclusion lowers the global objective, and manual
    re-weighting is arbitrary and unstable.

    '
  obstacle: 'Global minimization of a summed objective allows large subsets to dominate,
    causing small but physically critical subsets to be averaged out or violated;
    manual weight inflation to fix this is arbitrary, non-reproducible, and distorts
    the fit.

    '
  transformation: '(1) Profile out per-subset nuisance parameters algebraically at
    each optimization step, reducing free parameters and allowing nuisances to float
    during uncertainty exploration. (2) Define a normalized deviation statistic S_n
    = f(chi2_n / N_n) for each subset n. (3) Add a penalty term P = sum_n [max(0,
    S_n)]^k with high power k (e.g., k=16) to the global objective, creating a near-flat
    landscape in the bulk that spikes sharply when any single subset exceeds its confidence
    boundary.

    '
  invariant_exploited: 'The per-subset normalized deviation S_n is invariant to subset
    size N_n, so each subset''s "vote" carries equal structural weight regardless
    of data-point count; the high-power k ensures the penalty is negligible in the
    bulk (S_n < threshold) and explosive at the boundary, creating a hard-constraint-like
    veto without explicit Lagrange multipliers.

    '
  cost_paid: 'The high power k=16 creates a very steep but smooth penalty, which can
    slow gradient-based convergence near the boundary; the threshold is set at a fixed
    confidence level (90% CL) rather than being adaptively tuned, so it may be overly
    permissive or restrictive depending on the true tension structure; algebraic profiling
    of nuisances assumes they enter in a form amenable to closed-form elimination.

    '
  preconditions:
  - The global objective must decompose into per-subset contributions that can be
    individually normalized by subset size
  - Nuisance parameters must be algebraically eliminable (e.g., linear or multiplicative
    normalization factors)
  - A meaningful confidence-level threshold must be definable for each subset's deviation
    statistic
  - The model parametrization must be flexible enough that a compromise solution exists
    within the parameter space
  failure_modes:
  - If two subsets are physically incompatible beyond their error bars, no parameter
    point satisfies both vetoes simultaneously, and the penalty landscape becomes
    infeasible
  - If the model parametrization is too rigid (wrong functional form), the penalty
    forces the fit into a corner of parameter space that is statistically acceptable
    but physically biased
  - If the number of subsets is very large, the cumulative penalty from many near-threshold
    subsets can dominate the global objective, effectively over-constraining the fit
    and inflating uncertainties
sources:
- id: ARXIV-1007.2241
  title: New parton distributions for collider physics
  url: https://doi.org/10.1103/physrevd.82.074024
solves:
- P-new-parton-distributions-for-collider-physics
uses:
- algebraic-profile-minimization
- per-dataset-normalized-deviation-statistic
- high-power-threshold-penalty
breaks_obstacle:
- global-fit-averages-out-small-critical-subsets
- arbitrary-manual-weight-tuning-for-conflicting-subsets
- frozen-nuisance-parameters-underestimate-uncertainty
depends_on: []
combines_with:
- ARXIV-1911.00945
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 53.12
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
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
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The CT10 parton distribution function extraction solved the problem of conflicting collider data by introducing a bicameral penalty system that enforces 90% confidence-level agreement with every individual experiment simultaneously, rather than relying solely on a global $\chi^2$ minimization that could ignore small but critical data sets [s:022].
- **The Trick:** The authors replaced arbitrary data-set weights with a high-power penalty term $P$ based on a normalized variable $S_n$, which acts like a "Senate" veto to halt eigenvector excursions if any single experiment deviates beyond its 90% confidence limit [s:020][s:022].
- **Counterfactual:** Without this specific penalty structure, the global fit would likely have sacrificed the high-luminosity DØ Run-II lepton asymmetry data to satisfy the bulk of the fixed-target DIS data, or vice versa, leading to an unstable PDF set that fails to describe $W$ boson physics accurately [s:008].

## 1. What Was the Problem?
The extraction of accurate Parton Distribution Functions (PDFs) for the proton faced a significant crisis due to conflicting experimental data from high-energy colliders [s:002]. Specifically, the high-luminosity DØ Run-II $W$ lepton asymmetry data ($A_{\ell}$) exhibited tension with previous fixed-target deep-inelastic scattering (DIS) data sets [s:008]. Standard global QCD analyses struggled to reconcile these datasets because they often relied on a global $\chi^2$ minimization [s:005]. This approach risked "averaging out" or completely ignoring specific, potentially critical datasets—especially those with fewer data points—if doing so lowered the total $\chi^2$ significantly [s:022]. The problem was not just finding a fit, but finding a fit that respected the statistical validity of *every* included experiment, particularly when precise new data from the Tevatron contradicted older constraints [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous CTEQ analyses (like CTEQ6.6) attempted to force agreement with specific experiments by assigning artificial weights greater than 1 to those datasets [s:005]. This method was "time-consuming" and arbitrary, varying depending on the selection of experiments and the specific tensions observed [s:016]. It gave some experiments disproportionate influence, potentially distorting the global fit to satisfy a small subset of points [s:016]. Furthermore, prior methods froze experimental normalization factors during the uncertainty exploration (eigenvector sets), which led to an underestimation of PDF uncertainties [s:012]. The bottleneck was the lack of a rigorous, automated mechanism to ensure that no individual experiment violated its confidence level during the uncertainty calculation, without manually tweaking weights for every new dataset combination [s:022].

## 3. What Solution Worked
The solution involved implementing a "bicameral" $\chi^2$ structure [s:022]. First, the authors treated normalization uncertainties algebraically, allowing them to vary during the fit to improve uncertainty estimates [s:004][s:012]. Second, they assigned a weight of 1 to all experiments but introduced a specific penalty term $P$ to the log-likelihood function [s:017]. This penalty term relies on a variable $S_n$, which normalizes the $\chi^2$ of each dataset by its number of points $N_n$ [s:018]. The penalty $P$ is designed to be negligible in the bulk of the allowed region but grows rapidly (using a power $k=16$) if any single experiment exceeds its 90% confidence level boundary [s:020]. This effectively creates a "Senate" where each experiment has a veto, ensuring that the global fit does not drift into a region where any specific dataset is badly described [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Algebraic Normalization:** The fit procedure calculates the best-fit normalization for each experiment algebraically at every step, rather than searching for it numerically [s:012]. This reduces the number of free parameters (by 30-40) and allows normalizations to float during uncertainty estimation [s:004].
2.  **Variable Definition:** For each experiment $n$, the variable $S_n$ is defined based on the $\chi^2$ contribution relative to the number of points $N_n$ [s:018]. This normalizes the "vote" of each experiment regardless of its size [s:022].
3.  **Penalty Construction:** A penalty term $P$ is added to the total $\chi^2$ [s:019]. It applies only when $S_n > 0$ (indicating deviation) and uses a high power $k=16$ to create a sharp threshold [s:020].
4.  **Enforcing Constraints:** During the minimization and eigenvector generation, if an experiment's $S_n$ exceeds the threshold (approx 1.3 for 90% CL), the penalty $P$ spikes, halting the displacement along that eigenvector direction [s:021].
5.  **Result:** This ensures that the final PDF uncertainty sets (eigenvectors) do not contain any solution that violates the 90% CL agreement with *any* individual experiment, effectively solving the conflict between DØ and fixed-target data by forcing a compromise that satisfies both within their statistical limits [s:022].

## 5. Concrete Walkthrough / Core Equation
We verify the behavior of the penalty term $P$ described in [s:020]. The penalty is designed to be negligible for small deviations but explode as the deviation $S_n$ approaches the 90% CL boundary (approx 1.3). The formula is $P \propto [\max(0, S_n)]^{16}$.

```python
# [d:toy_check]
import numpy as np

# Parameters from the text [s:020]
k = 16
# Scenario A: Small deviation (e.g., 68% CL, S approx 1.0)
S_small = 1.0
# Scenario B: Boundary deviation (90% CL, S approx 1.3 as per [s:018])
S_boundary = 1.3
# Scenario C: Large deviation (violation)
S_large = 1.5

# Calculate Penalty P = S^k (assuming S > 0)
P_small = S_small**k
P_boundary = S_boundary**k
P_large = S_large**k

# Verify the "Senate Veto" behavior:
# 1. P_small should be relatively small (negligible in bulk)
# 2. P_boundary should be significantly larger (triggering the halt)
# 3. The growth must be super-linear (convex)

assert P_small <= 1.0, f"Penalty at 1.0 should be small, got {P_small}"
assert P_boundary > 40.0, f"Penalty at 1.3 should be large, got {P_boundary}"
assert P_large > 400.0, f"Penalty at 1.5 should be huge, got {P_large}"

# Verify the sharpness of the transition
# The ratio of penalties between boundary and small deviation
ratio = P_boundary / P_small
assert ratio > 40.0, f"Ratio should be steep, got {ratio}"

print(f"Penalty at S=1.0: {P_small:.4f}")
print(f"Penalty at S=1.3: {P_boundary:.4f}")
print(f"Penalty at S=1.5: {P_large:.4f}")
print("Verification passed: The penalty function acts as a sharp veto.")
```

## 6. Verification & Where It Breaks
The CT10 fit was verified by comparing the resulting PDFs against the combined HERA-1 data, showing a $\chi^2/N \approx 1.18$ for the neutral-current data, which describes the overall data well without obvious systematic discrepancies [s:033]. The "bicameral" penalty system was verified to be effective: the $S_n$ penalties were found to be important for about half of the final eigenvector sets, proving that the global $\chi^2$ alone was insufficient to constrain all directions [s:022]. However, the solution relies on the assumption that the data tensions are statistical or systematic in nature that can be balanced. It does not resolve fundamental disagreements if the data are physically incompatible beyond their error bars. Additionally, the fit assumes specific functional forms for the PDFs at the initial scale $\mu_0 = 1.3$ GeV; if the true physics requires a shape significantly different from the parametrization (e.g., specific $x^{-a_7}$ behavior for gluons), the fit might be biased by the parametrization choice [s:014].
