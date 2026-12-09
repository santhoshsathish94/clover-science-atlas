---
schema_version: '2.1'
id: PMC-4477726
kind: solved_problem
title: 'Parton distributions in the LHC era: MMHT 2014 PDFs'
year: 2015
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 609d5e62d08948f6542cf70e5444a1eca6a1d3f04bfbc251713a7acc87021574
one_sentence_insight: MMHT2014 improved proton parton distribution functions by fitting
  new LHC, Tevatron, and HERA data while refining the gluon parameterization and treating
  key nuisance parameters as free variables.
the_trick: The analysis gave the gluon distribution a second parameterization term
  with a different small-x power, greatly increasing flexibility across the full x
  range. It also freed the D→μ branching ratio and let the data determine deuteron
  corrections rather than fixing them, reducing systematic bias in the global fit.
counterfactual: Without the new LHC datasets and the improved theoretical treatments,
  the global fit would have remained at MSTW2008 quality, leaving large uncertainties
  in the gluon and sea quark distributions and failing to describe high-energy scattering
  data accurately.
enabling_conditions:
- Availability of extensive new LHC data on W, Z, Drell-Yan, tt-bar, and jet production
- Combined HERA H1+ZEUS data on total and charm structure functions providing strong
  small-x constraints
- Updated Tevatron data supplementing fixed-target and DIS measurements
- Flexible two-term gluon parameterization with seven free parameters (equivalent
  to five Chebyshev polynomials)
- Freedom to vary the D→μ branching ratio and deuteron correction factor as fit parameters
problem_structure:
  objects: Parton distribution functions (PDFs) of the proton — probability densities
    describing momentum fractions carried by quarks, antiquarks, and gluons at a reference
    scale Q₀², evolved via DGLAP to other scales.
  unknown: The full set of PDF parameterization coefficients (at LO, NLO, NNLO) for
    up/down/strange/charm/gluon distributions, plus nuisance parameters such as the
    D→μ branching ratio and deuteron correction factors.
  constraints: PDFs must satisfy momentum conservation, positivity, and produce physically
    consistent cross-sections across all included datasets; perturbative QCD orders
    (LO/NLO/NNLO) and their associated K-factors must be consistently applied.
  objective: Minimize the global χ² across all hard-scattering datasets (DIS, Drell-Yan,
    W/Z, tt-bar, jets) as a function of PDF parameters, with uncertainties determined
    by profiling or Hessian methods.
  regime: Full kinematic range of x (roughly 10⁻⁶ to 1) and Q² (a few GeV² to tens
    of thousands of GeV²), spanning data from HERA, Tevatron, and LHC experiments.
  invariants: Momentum sum rule (quarks + gluons carry the proton's momentum), baryon
    number conservation, and the DGLAP evolution equations governing scale dependence.
failed_attempts:
- approach: MSTW2008 global PDF analysis using pre-LHC data only
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The MSTW2008 analysis was limited by the absence of extensive LHC
    measurements, leaving the gluon and sea quark distributions poorly constrained
    at small and large x, and its single-term gluon parameterization lacked the flexibility
    to capture global fit behavior across all x values.
  span: s:002
- approach: Fixed NuTeV branching ratio B_μ for D→μ decay in dimuon production analysis
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Using a fixed branching ratio from NuTeV introduced dependencies
    on assumptions in that analysis and on the strange quark parameterization and
    perturbative QCD order, confounding the extraction of the strange quark distribution
    and its uncertainty.
  span: s:008
- approach: Single-term gluon parameterization in MSTW2008
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The single-term gluon parameterization was not flexible enough to
    capture the global fit behavior across all x values, limiting the quality of the
    fit to combined datasets spanning HERA, Tevatron, and fixed-target experiments.
  span: s:004
- approach: Ignoring or fixing deuteron correction factors in nuclear target analyses
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Many groups did not include deuteron corrections at all, and where
    corrections were applied they were not well determined in certain kinematic regions,
    introducing uncontrolled systematic biases into the extracted PDFs.
  span: s:006
operator_interface:
  requires:
  - A global fit framework with a parametric functional form for the target quantity
  - A diverse set of heterogeneous observational datasets spanning different kinematic
    or parameter regimes
  - At least one nuisance parameter that can be promoted from fixed to free without
    breaking fit convergence
  - A baseline parameterization that is demonstrably too rigid for the full data range
  produces:
  - A refined parametric representation with reduced chi-squared across all included
    datasets
  - Tightened uncertainty bands on previously poorly constrained components
  - A validated parameterization whose flexibility is justified by data-driven improvement
    in fit quality
  conflicts_with:
  - When the enriched parameterization introduces degeneracies that prevent unique
    determination of free parameters
  - When the K-factor or perturbative order is inconsistent across datasets, making
    simultaneous fitting unreliable
  - When the parameterization at extreme parameter boundaries is unconstrained by
    any dataset, leading to unphysical extrapolation
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: multi_term_parameterization_with_nuisance_freeing
  abstract_form: 'Enrich a rigid parametric model by (a) adding a second functional
    term with distinct asymptotic scaling exponents to capture behavior across the
    full parameter range, and (b) promoting previously fixed nuisance parameters to
    free fit parameters, then re-fit globally against all available heterogeneous
    data to reduce systematic bias and uncertainty.

    '
  before_state: 'A parametric model with a single-term functional form per component,
    fixed external nuisance parameters, and constraints derived from a limited and
    outdated dataset, yielding poor fit quality at kinematic extremes and large uncertainties
    on weakly constrained components.

    '
  obstacle: 'The single-term parameterization cannot simultaneously capture asymptotic
    behavior at both extremes of the domain, and fixed nuisance parameters introduce
    unquantified systematic bias that propagates into correlated components, inflating
    or distorting their uncertainties.

    '
  transformation: '(1) Augment each underconstrained component''s parameterization
    with a second additive term possessing a distinct large exponent that concentrates
    its contribution at the previously poorly-fit asymptotic regime, effectively acting
    as a localized basis enrichment. (2) Promote externally fixed nuisance parameters
    to free parameters in the global fit, allowing the data to determine their values
    jointly with the target quantities. (3) Re-perform the global fit incorporating
    all newly available heterogeneous datasets.

    '
  invariant_exploited: 'The additive separability of parameterized components in the
    fit basis: distinct exponent pairs produce terms with disjoint dominance regions
    in the parameter domain, so the enriched basis remains numerically well-conditioned
    and each term''s contribution is identifiable from data in its dominant regime.

    '
  cost_paid: 'Additional free parameters (increasing the fit dimensionality and computational
    cost of the global fit); potential for parameter degeneracy between the two terms
    in intermediate regimes; reliance on the quality and coverage of the expanded
    dataset to constrain the additional degrees of freedom.

    '
  preconditions:
  - The target quantity admits a parametric functional form with tunable asymptotic
    exponents
  - Sufficient heterogeneous data exists across the full parameter domain to constrain
    the enriched parameterization
  - Nuisance parameters, though externally measured, have dependencies on the target
    quantities that justify joint fitting
  - The fit framework supports simultaneous variation of all parameters with proper
    uncertainty propagation
  failure_modes:
  - When the enriched parameterization introduces near-degeneracies between the two
    terms, making individual parameters poorly determined even if the total function
    is well constrained
  - When the perturbative or theoretical order is inconsistent across included datasets,
    the global fit cannot simultaneously satisfy all constraints
  - When the parameterization at domain boundaries is unconstrained by any dataset,
    the enriched form may produce unphysical extrapolation beyond the data-covered
    range
  - When a nuisance parameter's value is strongly correlated with a target component,
    freeing it may shift the target in a way that is degenerate with the nuisance
    variation
sources:
- id: PMC-4477726
  title: 'Parton distributions in the LHC era: MMHT 2014 PDFs'
  url: https://doi.org/10.1140/epjc/s10052-015-3397-6
solves:
- P-parton-distributions-in-the-lhc-era-mmht-2014-pdfs
uses:
- multi-term-parameterization-flexibility-enrichment
- nuisance-parameter-freeing
- global-fit-data-integration
breaks_obstacle:
- insufficient-parameterization-flexibility
- fixed-nuisance-parameter-bias
- stale-data-constraint-staleness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 53cade8a7b10
  domain_engineer:
    role: eng-04
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 56.04
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The MMHT2014 analysis produced a complete set of LO, NLO, and NNLO parton distribution functions for the proton by performing a global fit to all available hard scattering data, superseding the MSTW2008 sets while remaining within the same basic theoretical framework [s:001].
- **The Trick:** The authors significantly improved the fit quality by incorporating a wide variety of new data sets from the LHC, updated Tevatron data, and combined HERA data, while simultaneously refining the theoretical framework—most notably by allowing the gluon distribution to have a second parameterization term with a different small-$x$ power and by treating the $D \to \mu$ branching ratio as a free parameter [s:001], [s:004], [s:008].
- **Counterfactual:** Without the inclusion of these new LHC datasets and the improved theoretical treatments, the global fit would have remained stuck at the quality of the MSTW2008 analysis, failing to accurately describe the high-energy scattering data and leaving large uncertainties in the gluon and sea quark distributions [s:002], [s:011].

## 1. What Was the Problem?
The problem was to determine accurate parton distribution functions (PDFs) of the proton from global analyses of available hard scattering data, particularly in the new era of LHC data [s:001]. More than 5 years had elapsed since the MSTW2008 global PDF analysis, during which significant improvements in data occurred, especially measurements made at the LHC [s:002]. The goal was to present a new global PDF analysis within the MSTW framework, denoted MMHT2014, to supersede the older parton sets [s:001]. This required incorporating a variety of new data sets from the LHC, updated Tevatron data, and the HERA combined H1 and ZEUS data on total and charm structure functions [s:001]. The analysis also needed to improve the theoretical framework of the previous analysis to better fit the data and reduce uncertainties [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The previous MSTW2008 analysis was limited by the data available at the time, which did not include the extensive measurements from the LHC [s:002]. Furthermore, the theoretical framework had certain bottlenecks. For instance, in the dimuon production analysis, the previous approach used a fixed value for the branching fraction $B_\mu \equiv B(D \to \mu)$ obtained by the NuTeV collaboration, which required a simultaneous fit of the dimuon data and the branching ratio that could be dependent on assumptions made in the analysis [s:008]. Additionally, the gluon distribution parameterization in the previous analysis only used a single term, which might not have been flexible enough to capture the global fit behavior across all $x$ values [s:004]. The deuteron correction factor was also not well determined in some regions, and many other groups did not include deuteron corrections at all [s:006].

## 3. What Solution Worked
The solution was the MMHT2014 analysis, which incorporated new data sets and improved the theoretical framework [s:001]. Key improvements included allowing the gluon distribution to have a second term with a different small-$x$ power, giving the gluon seven free parameters, which is equivalent to using five Chebyshev polynomials [s:004]. The analysis also allowed the data to determine the deuteron correction factor with an uncertainty determined by the quality of the fit, rather than fixing it [s:006]. Furthermore, the treatment of the $D \to \mu$ branching ratio was improved by allowing it to vary, which significantly affected the strange quark distribution and its uncertainty [s:008], [s:011]. The new analysis included LHC data on $W$, $Z$, and Drell-Yan production, as well as $t\bar{t}$ pair production and jet data [s:012], [s:015], [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Incorporating New Data:** The analysis included new data from the LHC (ATLAS, CMS, LHCb), updated Tevatron data, and combined HERA data [s:001]. This provided stronger constraints on the PDFs, particularly the gluon and sea quarks [s:011].
2.  **Improving Gluon Parameterization:** The gluon distribution was given a second term with a different small-$x$ power, $xg(x, Q_0^2) = A_g(1-x)^{\eta_g}x^{\delta_g}(...) + A'_g(1-x)^{\eta'_g}x^{\delta'_g}$, where $\eta'_g$ is quite large [s:004]. This improved the global fit considerably [s:004].
3.  **Refining Deuteron Corrections:** The analysis allowed the data to determine the deuteron correction factor, rather than assuming a fixed form or ignoring it [s:006]. This was done using a parameterization with four parameters, and the fit quality for deuteron structure function data was improved [s:005].
4.  **Treating Branching Ratios:** The branching ratio $B_\mu$ for $D \to \mu$ decay was treated as a parameter in the fit rather than a fixed value [s:008]. This accounted for dependencies on the strange quark parameterization and the order of perturbative QCD [s:008].
5.  **Validating with LHC Data:** The inclusion of LHC data on $W$, $Z$, and Drell-Yan production significantly improved the $\chi^2$ values for these data sets compared to fits without LHC data [s:012]. For example, at NNLO, the $\chi^2$ for ATLAS $W^+, W^-, Z$ data dropped from 53 (no LHC) to 39 (with LHC) [s:012].

## 5. Concrete Walkthrough / Core Equation
The gluon parameterization in MMHT2014 uses a two-term form to better fit the data across different $x$ ranges [s:004]. The first term dominates at large $x$, while the second term, with a large $\eta'_g$, concentrates its effect towards small $x$ [s:004]. This is equivalent to using a polynomial in $\sqrt{x}$ [s:004].

```python
# [d:toy_check]
import numpy as np

# Parameters for the gluon distribution at Q0^2
# Based on the form: xg(x) = A_g * (1-x)^eta_g * x^delta_g + A'_g * (1-x)^eta'_g * x^delta'_g
# We use a simplified version without Chebyshev polynomials for this check.

A_g = 1.0
eta_g = 5.0
delta_g = -0.5

A_g_prime = 2.0
eta_g_prime = 10.0 # "quite large" as per text
delta_g_prime = -1.0

x = np.array([0.01, 0.1, 0.5, 0.9])

# Calculate the two terms
term1 = A_g * (1 - x)**eta_g * x**delta_g
term2 = A_g_prime * (1 - x)**eta_g_prime * x**delta_g_prime

# Total gluon distribution (unnormalized for this check)
xg_total = term1 + term2

# Check that term2 dominates at small x (x=0.01)
# term1 at x=0.01: 1.0 * (0.99)^5 * (0.01)^-0.5 ≈ 1.0 * 0.95 * 10 = 9.5
# term2 at x=0.01: 2.0 * (0.99)^10 * (0.01)^-1.0 ≈ 2.0 * 0.90 * 100 = 180
assert term2[0] > 10 * term1[0], "Second term should dominate at small x"

# Check that term1 dominates at large x (x=0.9)
# term1 at x=0.9: 1.0 * (0.1)^5 * (0.9)^-0.5 ≈ 1e-5 * 1.05 = 1.05e-5
# term2 at x=0.9: 2.0 * (0.1)^10 * (0.9)^-1.0 ≈ 2e-10 * 1.11 = 2.22e-10
assert term1[3] > 100 * term2[3], "First term should dominate at large x"
```

## 6. Verification & Where It Breaks
The MMHT2014 PDFs were verified by comparing the fit quality ($\chi^2$) to various data sets before and after their inclusion in the global fit [s:012]. For instance, the inclusion of ATLAS $W^+, W^-, Z$ data at NNLO improved the $\chi^2$ from 53 to 39 [s:012]. The fit to $t\bar{t}$ data also showed improvement, with $\chi^2$ dropping from 11 to 8 at NNLO when LHC data were included [s:018]. However, the treatment of jet data at NNLO was problematic; the LHC jet data were not included in the final NNLO MMHT global fit due to issues with the $K$-factor and the quality of the fit [s:019]. The analysis also noted that the uncertainty on the very small-$x$ gluon distribution was reduced by including combined HERA data [s:011]. The deuteron correction factor was found to be much as expected theoretically [s:005], but the uncertainty is limited by the form of the parameterization at $x \gtrsim 0.75$ [s:006].
