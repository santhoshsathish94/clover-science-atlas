---
schema_version: '2.1'
id: W2148539882
kind: solved_problem
title: Parton distributions for the LHC run II
year: 2015
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 8d30a581edeff65cf9f5a3419a3da6eb0532c475bfb2a4934e8d6c4368f69d91
one_sentence_insight: NNPDF3.0 eliminated procedural uncertainty in parton distribution functions through
  rigorous closure testing, reducing it to a negligible level compared to data and theory uncertainties.
the_trick: The team employed a Monte Carlo methodology using neural networks as interpolating functions,
  validated through extensive closure tests that confirmed training efficiency, parametrization basis
  independence, and robustness of PDF uncertainties across multiple independent checks. By incorporating
  a more general parametrization basis and improved preprocessing exponent handling, they demonstrated
  that methodological choices did not artificially inflate or deflate uncertainty estimates.
counterfactual: Without closure testing, PDF uncertainties would remain partially contaminated by uncontrolled
  procedural artifacts, making it impossible to confidently compare PDF sets or project reliable cross-sections
  for LHC Run II at 13 TeV.
enabling_conditions:
- Availability of abundant and precise experimental data from HERA, ATLAS, and CMS
- More accurate theoretical calculations at NNLO perturbative order in QCD
- Neural network-based Monte Carlo methodology capable of flexible parametrization
- Systematic closure test framework with multiple independence checks (basis, architecture, training fraction,
  input PDF set)
- Inclusion of electroweak corrections via FEWZ3.1 and DYNNLO cross-checks for LHC vector boson data
problem_structure:
  objects: Parton distribution functions (PDFs) as functions of momentum fraction x and factorization
    scale, represented as replica sets of neural network parametrizations fitted to collider and deep-inelastic
    scattering data.
  unknown: The full set of PDFs at LO, NLO, and NNLO in QCD, along with their uncertainty decomposition
    into data, functional, and extrapolation components, free from procedural contamination.
  constraints: PDFs must be consistent across perturbative orders using the same methodology; results
    must be independent of parametrization basis choice, neural network architecture, and training fraction;
    kinematic regions where approximate threshold C-factors deviate significantly from exact calculations
    require exclusion cuts.
  objective: Demonstrate that PDF uncertainties are fully understood from a statistical point of view
    by proving procedural uncertainty is negligible relative to data and theory uncertainties.
  regime: NNLO perturbative QCD regime at LHC center-of-mass energies of 7–13 TeV, with data spanning
    HERA inclusive DIS, ATLAS/CMS vector boson production, jet measurements, and top quark pair production.
  invariants: The same validated methodology and parametrization framework must apply consistently across
    all perturbative orders (LO, NLO, NNLO) and all dataset subsets, ensuring that PDF comparisons and
    uncertainty projections remain internally consistent.
failed_attempts:
- approach: Prior PDF determinations without systematic closure testing of procedural uncertainties
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Procedural uncertainty could not be reliably quantified or eliminated because methodological
    choices—such as parametrization basis, preprocessing exponents, and neural network architecture—could
    artificially inflate or deflate uncertainty estimates, making it impossible to demonstrate that these
    choices did not contaminate the final PDF uncertainty budget.
  span: s:005
- approach: Earlier neural network-based Monte Carlo PDF extractions lacking basis-independence and preprocessing
    exponent improvements
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Several improvements became necessary to ensure full independence of procedural uncertainties,
    including a more general way to define basis PDFs to test basis-independence in closure tests and
    an improved way to handle preprocessing exponents introduced as part of the PDF parametrization.
  span: s:006
operator_interface:
  requires:
  - A heterogeneous dataset ensemble with known statistical and systematic covariance per dataset
  - A flexible non-parametric interpolating function class (e.g., neural network) with tunable architecture
    hyperparameters
  - A perturbative expansion with a controlled truncation order and computable higher-order ratio corrections
  - A closure-test harness capable of generating synthetic pseudo-data from a known ground-truth input
  produces:
  - A set of parton distribution replicas whose ensemble spread captures data, functional, and extrapolation
    uncertainties with negligible procedural contamination
  - Validated independence of uncertainty estimates from parametrization basis, network architecture,
    and training fraction
  - Cross-order consistency (LO, NLO, NNLO) under a single unified methodology
  conflicts_with:
  - Kinematic regions where approximate threshold corrections deviate significantly from exact higher-order
    calculations, requiring exclusion cuts
  - Datasets whose systematic uncertainties are not properly decorrelated, inflating or deflating the
    ensemble spread
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'A flexible parametric model is fitted to heterogeneous noisy data via Monte Carlo replica
    sampling, and its procedural (methodological) uncertainty is demonstrated to concentrate negligibly
    by systematically varying every methodological degree of freedom—basis, architecture, training fraction,
    input set—and verifying that the replica ensemble spread remains invariant under these variations
    through closure tests against synthetic ground-truth data.

    '
  before_state: 'A noisy, heterogeneous dataset ensemble with known per-dataset covariance, and a parametric
    model class flexible enough to interpolate the data but whose uncertainty decomposition (data vs.
    functional vs. extrapolation vs. procedural) is not yet validated.

    '
  obstacle: 'Procedural uncertainty—the component of total uncertainty attributable to the extraction
    methodology itself (choice of basis, architecture, training protocol)—cannot be reliably quantified
    or eliminated, contaminating the uncertainty budget and making it impossible to distinguish genuine
    physical uncertainty from methodological artifacts.

    '
  transformation: '(1) Parametrize the target function with a flexible interpolating class (neural network)
    and sample a large ensemble of replicas from the data likelihood. (2) Systematically vary each methodological
    degree of freedom (parametrization basis, network architecture, training fraction, maximum generations,
    input PDF set). (3) Run closure tests: generate synthetic pseudo-data from a known ground-truth input,
    re-extract, and verify that the replica ensemble recovers the ground truth with correct uncertainty
    decomposition. (4) Confirm that the replica spread is invariant under all methodological variations,
    thereby demonstrating that procedural uncertainty has concentrated to a negligible level.

    '
  invariant_exploited: 'Invariance of the replica ensemble spread under changes to the parametrization
    basis and network architecture: if the data-constrained degrees of freedom dominate the posterior,
    the methodological choices become irrelevant, and the uncertainty concentrates onto the data-driven
    subspace.

    '
  cost_paid: 'Computational cost of generating and fitting a large ensemble of replicas (O(100) fits per
    PDF set); cost of extensive closure-test campaigns across multiple methodological variations; approximation
    cost of using ratio-based (C-factor) corrections for higher-order kinematics, which breaks down in
    threshold regions requiring exclusion cuts in phase space.

    '
  preconditions:
  - The data ensemble must be sufficiently constraining that data-driven uncertainty dominates over methodological
    choice.
  - A closure-test harness must exist that can generate synthetic data from a known ground-truth function
    in the same parametric class.
  - The perturbative expansion must be controlled enough that higher-order ratio corrections are approximately
    constant across the relevant kinematic range.
  - Per-dataset systematic uncertainties must be properly decorrelated or parameterized to avoid spurious
    ensemble inflation.
  failure_modes:
  - In kinematic regions where approximate threshold corrections deviate significantly from exact calculations,
    the C-factor approximation fails and exclusion cuts are required, reducing dataset coverage.
  - If the data ensemble is too sparse or too weakly constraining in certain kinematic regions, methodological
    choices can leak into the uncertainty budget, breaking the invariance guarantee.
  - If the flexible interpolating class is under-trained (insufficient optimization generations or training
    fraction), the replica ensemble does not converge and closure tests fail.
sources:
- id: W2148539882
  title: Parton distributions for the LHC run II
  url: https://doi.org/10.1007/jhep04(2015)040
solves:
- P-parton-distributions-for-the-lhc-run-ii
uses:
- closure-test-validation
- neural-network-parametrization
- perturbative-ratio-correction
- multi-dataset-global-fit
breaks_obstacle:
- procedural-uncertainty-contamination
- parametrization-basis-dependence
depends_on:
- id: ARXIV-1007.2241
  span: s:006
  reason: NNPDF3.0 explicitly builds on the prior CT10 neural-network Monte Carlo PDF methodology, noting
    that "several improvements became necessary" to the existing approach to achieve full procedural-uncertainty
    independence.
combines_with:
- PMC-6323986
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 46.89
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The NNPDF3.0 collaboration demonstrated that parton distribution function uncertainties can be fully understood from a statistical point of view by eliminating procedural (methodological) uncertainty through rigorous closure testing, thereby reducing it to a negligible level compared to data and theory uncertainties [s:005].
- **The Trick:** The team employed a Monte Carlo methodology using neural networks as interpolating functions, validated through extensive closure tests that confirmed training efficiency, parametrization basis independence, and robustness of PDF uncertainties across multiple independent checks [s:006].
- **Counterfactual:** Without closure testing, PDF uncertainties would remain partially contaminated by uncontrolled procedural artifacts, making it impossible to confidently compare PDF sets or project reliable cross-sections for LHC Run II at 13 TeV [s:005].

## 1. What Was the Problem?
Parton distribution functions are currently one of the major sources of uncertainty in processes at hadron colliders, specifically at the LHC [s:005]. PDF uncertainties stem from three distinct sources: the underlying data affected by statistical and systematic errors, the theory used to describe them based on truncation of a perturbative expansion, and the procedure used to extract PDFs from the data [s:005]. The procedural uncertainty was the most elusive, and until very recently it was thought that PDF uncertainties were not yet understood from a statistical point of view [s:005]. As data became more abundant and precise, and theoretical calculations more accurate, a full characterization of all uncertainty sources became essential for reliable physics predictions [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was that procedural uncertainty could not be reliably quantified or eliminated [s:005]. Previous PDF determinations used neural network-based Monte Carlo approaches, but several improvements became necessary to ensure full independence of procedural uncertainties [s:006]. The methodology required a more general way to define basis PDFs to test basis-independence in closure tests, and an improved way to handle preprocessing exponents introduced as part of the PDF parametrization [s:006]. Without these improvements, it was impossible to demonstrate that methodological choices did not artificially inflate or deflate uncertainty estimates [s:005].

## 3. What Solution Worked
The NNPDF collaboration introduced a comprehensive methodology with extensive closure testing to validate that procedural uncertainties are negligible [s:002]. The solution included a more general parametrization basis, improved preprocessing exponent handling, and systematic validation through Level 0 closure tests that verified training methodology efficiency [s:006]. The team performed multiple independence checks including maximum number of GA generations, training fraction dependence, parametrization basis independence, neural network architecture redundancy, and robustness with respect to input PDF set choice [s:003]. This enabled determination of PDFs at different perturbative orders using a variety of experimental datasets from HERA-only up to global sets including latest LHC results, all using precisely the same validated methodology [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The team incorporated new experimental data including HERA Run II inclusive cross-sections, ATLAS and CMS vector boson production, jet measurements, and top quark pair production data [s:008].
2. They computed NNLO C-factors as ratios of NNLO to NLO calculations for fixed NNLO PDFs, enabling approximate treatment of jets at higher perturbative order [s:015].
3. Electroweak corrections were included for all LHC vector boson production data through C-factors computed with FEWZ3.1 and cross-checked against DYNNLO [s:016].
4. Closure tests validated that training efficiency was sufficient, PDF uncertainties had correct data, functional, and extrapolation components, and results were independent of parametrization basis and neural network architecture [s:003].
5. The final NNPDF3.0 set was delivered at LO, NLO, and NNLO in QCD theory, for various values of αs and active flavor numbers, with multiple dataset subsets for specific applications [s:007].

## 5. Concrete Walkthrough / Core Equation
The C-factor computation for NNLO jet corrections uses the ratio of partonic cross sections convolved with parton luminosities [d:toy_check]. For a toy example, consider computing the C-factor ratio for a simplified case where we have NLO and NNLO cross sections for a single partonic channel. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy C-factor calculation: C = (σ_NNLO ⊗ L_NNLO) / (σ_NLO ⊗ L_NNLO)
# Simplified to single-channel convolution
sigma_nlo = np.array([1.0, 0.8, 0.6, 0.4])  # NLO cross sections at different x
sigma_nnlo = np.array([1.1, 0.85, 0.62, 0.38])  # NNLO cross sections
l_nnlo = np.array([0.5, 0.3, 0.15, 0.05])  # NNLO parton luminosities

# Convolution (simplified discrete sum)
convolution_nlo = np.sum(sigma_nlo * l_nnlo)
convolution_nnlo = np.sum(sigma_nnlo * l_nnlo)

# C-factor
c_factor = convolution_nnlo / convolution_nlo

# Verify C-factor is close to 1 (NNLO correction is small)
assert 0.9 < c_factor < 1.1, f"C-factor {c_factor} outside expected range"
print(f"Toy C-factor: {c_factor:.4f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The methodology was verified through extensive closure tests showing training methodology efficiency, PDF uncertainty validation, and independence from parametrization basis and neural network architecture [s:003]. The approach breaks down for certain kinematic regions where approximate threshold C-factors deviate significantly from exact calculations, requiring exclusion cuts in the (y, pT) plane for jet data [s:022]. For example, ATLAS 7 TeV jets require excluding all pT bins for |y| > 0.8, and CMS jets 2011 require excluding pT < 272 GeV for 1.0 < |y| < 1.5 [s:022]. The approximation works well when deviations between exact and threshold C-factors remain below conservative cutoffs, but fails in regions where higher-order corrections become large [s:018].
