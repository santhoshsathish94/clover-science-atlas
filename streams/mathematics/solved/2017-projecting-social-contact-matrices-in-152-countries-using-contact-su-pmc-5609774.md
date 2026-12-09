---
schema_version: '2.1'
id: PMC-5609774
kind: solved_problem
title: Projecting social contact matrices in 152 countries using contact surveys and demographic data
year: 2017
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6182002a38d30ced27a60fc2628897d7c9cad1d80786bc6c43128e4d3575a393
one_sentence_insight: Age-specific social contact matrices for 152 countries can be projected from just
  eight European surveys by matching demographic and economic indicators to household structure data.
the_trick: The authors decompose contact rates into per-capita contact rates (estimated from POLYMOD diaries
  via hierarchical Bayesian inference) and country-specific household age matrices (projected from population
  pyramids via similarity matching on economic and demographic indicators). Home contacts are then the
  element-wise product of these two components, while workplace and school contacts are scaled by labor-force
  participation and school-age population ratios, respectively.
counterfactual: Without this decomposition, epidemic models for 95.9% of the world's population would
  have to rely on crude age-profile adjustments of European contact data, ignoring household structure,
  workforce composition, and school participation patterns that critically shape transmission dynamics.
enabling_conditions:
- Availability of widely-collected demographic indicators (population pyramids, fertility, mortality,
  urbanization) for nearly all countries
- Existence of POLYMOD contact diaries providing per-capita contact rate parameters across four location
  types
- DHS household age matrices available for a subset of countries to anchor the projection
- Labor-force participation rates from the International Labor Organization for scaling workplace contacts
- Hierarchical Bayesian model with smoothness priors enabling stable MCMC estimation of contact rate parameters
problem_structure:
  objects: Age-and-location-specific social contact matrices (home, work, school, other) indexed by age
    group pairs; household age matrices derived from population pyramids; per-capita contact rate tensors
    from survey diaries; demographic and economic indicator vectors for similarity matching.
  unknown: The full contact matrix for each of 152 countries, decomposed into home, work, school, and
    other location components, each indexed by ordered pairs of age groups.
  constraints: Contact matrices must be symmetric (contacts between age groups α and α' are reciprocal);
    row sums must scale proportionally to household size or population structure; per-capita rates are
    assumed transferable across countries while household structure varies; smoothness priors enforce
    continuity across adjacent age groups.
  objective: Reconstruct accurate age-and-location-specific contact matrices for countries with no direct
    survey data, validated by leave-one-out reconstruction fidelity and external comparison against independent
    contact surveys in low- and middle-income countries.
  regime: Global cross-country regime spanning diverse stages of demographic transition, from high-fertility
    low-income countries to low-fertility high-income countries, with population coverage of 95.9% of
    humanity.
  invariants: Symmetry of contact matrices is preserved through the element-wise product construction;
    linearity of scaling ensures that doubling household size doubles home contacts; per-capita contact
    rates from POLYMOD serve as a fixed anchor while country-specific structure varies multiplicatively.
failed_attempts:
- approach: Direct adjustment of POLYMOD contact estimates based solely on differences in age profiles
    between countries
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: This approach ignores that contact patterns depend critically on household structure,
    labor-force participation, and school enrollment, all of which vary dramatically across countries
    at different stages of demographic transition, and thus cannot capture structural differences like
    three-generation households observed in Asian countries.
  span: s:003
- approach: Conducting new contact surveys in every country to obtain direct empirical measurements
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Conducting contact surveys everywhere is logistically infeasible, particularly in low-income
    countries that account for most of the infectious disease burden, leaving contact patterns unmeasured
    for the vast majority of the world's population.
  span: s:003
operator_interface:
  requires:
  - A small reference set of directly observed structured matrices (source domain)
  - A larger target set with shared demographic/economic indicator vectors but no direct matrix observations
  - A factorizable generative model where each matrix entry decomposes into a per-capita rate (from source)
    times a structural quantity (projectable from indicators)
  - A similarity metric on indicator vectors that is validated to correlate with structural similarity
    of the target matrices
  produces:
  - A full structured matrix for each target unit, decomposed by sub-domain (e.g., location type), with
    entries equal to source-derived rate times projected structure
  - Uncertainty quantification via bootstrap or posterior sampling over the similarity-matching step
  conflicts_with:
  - Target units whose structural patterns are driven by factors absent from the indicator vector space
    (e.g., cultural practices not captured by demographic/economic proxies)
  - Target units with missing or low-quality indicator data preventing reliable similarity matching
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A sparse set of directly observed structured matrices is extended to a much larger set
    of target units by factorizing each matrix into a transferable per-unit-rate component (estimated
    from the source set) and a projectable structural component (predicted from widely available indicator
    vectors via similarity matching), thereby reducing the problem of direct observation to a problem
    of indicator-based nearest-neighbor projection composed with element-wise rate-structure multiplication.

    '
  before_state: 'A collection of structured matrices observed for only a small fraction of target units;
    the remaining units have no direct observations but possess indicator vectors (demographic, economic,
    social) in a shared feature space.

    '
  obstacle: 'Direct observation of the full matrix is infeasible for most units (logistical cost, coverage
    gap), and naive scaling by aggregate differences ignores the multi-component structure of the matrix—different
    sub-domains depend on different structural drivers that vary independently across units.

    '
  transformation: '(1) Factorize each observed matrix into per-capita rate parameters (estimated via hierarchical
    Bayesian model with smoothness priors) and structural quantities (e.g., household composition, workforce
    distribution). (2) For each unobserved unit, compute a weighted distance in indicator-vector space
    to all observed units; select the most similar unit(s) via bootstrap-optimized weights maximizing
    correlation between projected and observed structures. (3) Project the structural quantity from the
    matched unit, adjusted by the target unit''s own indicator values for that sub-domain (e.g., labor-force
    participation rate, school-age ratio). (4) Reconstruct the full matrix as the element-wise product
    of the transferred rate and the projected structure for each sub-domain.

    '
  invariant_exploited: 'Multiplicative separability of the matrix into rate × structure, where the rate
    component is approximately invariant across units (captured by the hierarchical prior) while the structure
    component varies with observable indicators; additionally, the assumption that indicator-vector proximity
    implies structural proximity (validated empirically via leave-one-out and external surveys).

    '
  cost_paid: '(1) Bootstrap optimization of similarity-metric weights (10,000 resamples) to avoid arbitrary
    weighting. (2) Exclusion of units with missing indicator data (4.1% of global population). (3) Inability
    to capture structural patterns absent from both the source set and the indicator space—cultural or
    organizational structures unique to unsurveyed regions are invisible to the projection. (4) Hierarchical
    Bayesian MCMC fitting on the source set is computationally intensive but amortized across all target
    units.

    '
  preconditions:
  - At least a small reference set of directly observed matrices spanning meaningful structural diversity
  - A set of indicator vectors available for all target units that are correlated with the structural
    components of the matrix
  - The matrix must be factorizable into a rate component (approximately transferable) and a structure
    component (projectable from indicators)
  - Sub-domain-specific scaling factors (e.g., participation rates) must be available for each target
    unit
  failure_modes:
  - Target units whose dominant structural patterns are orthogonal to the indicator space (e.g., cultural
    contact norms not reflected in demographic or economic data)
  - Indicator vectors with missing or noisy entries, causing similarity matching to select poor donor
    units
  - Rate non-invariance: if the per-capita rate varies substantially across units in ways uncorrelated
      with available indicators, the multiplicative transfer introduces systematic bias
  - Small or outlier units whose indicator vectors are unrepresentative, leading to nearest-neighbor matching
    to a structurally dissimilar donor
sources:
- id: PMC-5609774
  title: Projecting social contact matrices in 152 countries using contact surveys and demographic data
  url: https://doi.org/10.1371/journal.pcbi.1005697
solves:
- P-projecting-social-contact-matrices-in-152-countries-usin
uses:
- hierarchical-bayesian-smoothness-priors
- similarity-matching-on-indicator-vectors
- rate-times-structure-decomposition
- leave-one-out-validation
breaks_obstacle:
- sparse-survey-coverage-gap
- structural-heterogeneity-blind-scaling
depends_on: []
combines_with:
- PMC-5515236
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 63.6
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Age-specific social contact matrices for 152 countries—covering 95.9% of the world's population—can be projected from just eight European contact surveys by combining demographic indicators, household structure data, and labor-force participation rates through a hierarchical Bayesian model [s:002].
- **The Trick:** Rather than requiring direct contact surveys everywhere, the authors reverse-engineer household age matrices from population pyramids using a similarity-matching procedure on economic and demographic indicators, then scale POLYMOD-derived per-capita contact rates by each country's household structure, workforce composition, and school-age population [s:007] [s:008].
- **Counterfactual:** Without this projection framework, epidemic models for the vast majority of countries would have to rely on crude adjustments of European contact data based solely on age-profile differences, ignoring household structure, workplace composition, and school participation patterns that critically shape transmission [s:003].

## 1. What Was the Problem?
Heterogeneities in contact networks determine whether a pathogen becomes epidemic or persists at endemic levels, yet contact patterns have only been empirically measured in a small number of countries [s:001]. The POLYMOD study collected detailed contact diaries from 7,290 participants across just eight EU countries (Belgium, Germany, Finland, UK, Italy, Luxembourg, Netherlands, and Poland) between May 2005 and September 2006 [s:005]. In large swathes of the world—particularly low-income countries that account for most of the infectious disease burden—contact patterns remain unmeasured, making it challenging to build mathematical or computer models of disease spread and control [s:002]. The core problem is projecting age-and-location-specific contact rates (home, work, school, other) for countries where no contact survey exists, using only demographic and socioeconomic data that are widely available.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
A decade after POLYMOD, age-structured contact matrices based on random population-based samples had been published for only a limited spectrum of countries [s:014]. The obvious approach—adjusting POLYMOD estimates based on differences in age profiles between countries—ignores that contact patterns depend critically on household structure, labor-force participation, and school enrollment, all of which vary dramatically across countries at different stages of demographic transition [s:003]. For instance, Asian countries in DHS samples showed noticeable tertiary diagonals reflecting three-generation households, highlighting the limitations of using European data to represent non-European societies without structural adjustments [s:016]. Conducting new contact surveys everywhere is logistically infeasible, particularly in low-income countries [s:003]. The bottleneck was the absence of a principled method to map widely-available demographic indicators (population pyramids, labor-force participation, school enrollment) onto the full contact matrix structure that epidemic models require.

## 3. What Solution Worked
The authors developed a multi-step projection framework with three tiers of data availability [s:004]. For POLYMOD countries, contact rates were estimated directly from survey diaries using a hierarchical Bayesian model with MCMC inference in JAGS [s:006]. For DHS countries, household age matrices were available from Demographic and Health Surveys, and contact rates at home were computed as $m^H_{c,\alpha,\alpha'} = \lambda^H_{\alpha,\alpha'} \cdot h_{c,\alpha,\alpha'}$, where $\lambda$ comes from POLYMOD and $h$ is the country-specific household matrix [s:007]. For the remaining 152 countries (ROW), household age matrices were projected by identifying the most similar POLYMOD/DHS country using a weighted combination of demographic and economic indicators (fertility, mortality, growth, health expenditure, income, internet penetration, urbanization), then applying a mapping from population age pyramids to household structure [s:017]. Work and school contacts were scaled by labor-force participation rates from the International Labor Organization and school-age population ratios, respectively [s:007] [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Estimate per-capita contact rates from POLYMOD:** A hierarchical Bayesian model with smoothness priors across adjacent age groups was fitted via MCMC (JAGS) to produce location-specific contact rate parameters $\lambda^L_{\alpha_i, \alpha}$ for home, work, school, and other locations [s:006].
2. **Project household age matrices for ROW countries:** For countries without household data, a similarity metric was constructed from economic and demographic indicators. The authors generated 10,000 bootstrap samples of pairwise distances between countries and selected the combination maximizing correlation between projected and observed household age matrices [s:007].
3. **Compute home contacts:** For DHS and ROW countries, age-specific home contacts are set to $m^H_{c,\alpha,\alpha'} = \lambda^H_{\alpha,\alpha'} \cdot h_{c,\alpha,\alpha'}$, scaling POLYMOD per-capita rates by the projected household age matrix [s:007].
4. **Compute workplace contacts:** Workplace contacts depend on the joint distribution of the working population, constructed from labor-force participation rates $w^c_a$ obtained from the International Labor Organization [s:007].
5. **Compute school contacts:** School contacts are scaled by the ratio of the country's school-age population to the POLYMOD countries' school-age population, applied to the POLYMOD school contact matrix [s:008].
6. **Compute other-location contacts:** Contacts at non-home, non-school, non-work locations are obtained by multiplying POLYMOD estimates by the ratio of population age structures: $m^O_{c,\alpha,\alpha'} = \lambda^O_{\alpha,\alpha'} \cdot \frac{P^c_\alpha}{P^{\text{POLYMOD}}_\alpha}$ [s:008].
7. **Validate via leave-one-out and external surveys:** Leave-one-out validation reconstructed household age matrices of held-out POLYMOD/DHS countries with high fidelity. External validation compared projections against contact surveys in five low- and middle-income countries [s:008].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with three age groups (0–17, 18–49, 50+) and two countries: a "POLYMOD" country and a "ROW" country. The core equation for home contacts is $m^H_{c,\alpha,\alpha'} = \lambda^H_{\alpha,\alpha'} \cdot h_{c,\alpha,\alpha'}$ [s:007]. We verify that multiplying a POLYMOD-derived rate matrix by a household age matrix produces a contact matrix whose row sums scale proportionally to household size. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# POLYMOD per-capita home contact rate matrix (symmetric, 3 age groups)
lambda_H = np.array([
    [0.5, 0.3, 0.05],
    [0.3, 0.4, 0.2],
    [0.05, 0.2, 0.3]
])

# Household age matrix for a ROW country (fraction of cohabitants by age pair)
h_ROW = np.array([
    [0.4, 0.1, 0.0],
    [0.1, 0.3, 0.1],
    [0.0, 0.1, 0.2]
])

# Core equation: m^H = lambda_H * h_ROW (element-wise product)
m_H = lambda_H * h_ROW

# Verify: the contact matrix is element-wise product of rate and household structure
assert np.allclose(m_H, lambda_H * h_ROW), "Element-wise product failed"

# Verify: diagonal dominance (people contact their own age group most at home)
assert np.all(np.diag(m_H) >= np.max(m_H, axis=1) * 0.5), "Diagonal not dominant"

# Verify: symmetry is preserved since both inputs are symmetric
assert np.allclose(m_H, m_H.T), "Symmetry broken"

# Verify: scaling household matrix by factor 2 doubles all home contacts
h_double = h_ROW * 2
m_H_double = lambda_H * h_double
assert np.allclose(m_H_double, 2 * m_H), "Scaling not linear"

print("All assertions passed. Core equation m^H = lambda_H * h verified.")
```

[d:toy_check]

## 6. Verification & Where It Breaks
The authors performed two forms of internal validation: leave-one-out reconstruction of household age matrices for POLYMOD and DHS countries (achieving high median correlation between inferred and empirical structures), and a procedure treating POLYMOD countries as ROW countries to compare projections against empirical contact data [s:008]. External validation compared projected matrices to recently conducted contact surveys in five low- and middle-income countries [s:008]. The approach breaks down for small countries with missing demographic or economic indicator data—these were excluded, covering 4.1% of the world's population [s:017]. The variables used for similarity matching were arbitrarily selected to span health, social structure, and development measures, and the scree plot of eigenvalue decomposition suggested a limited number of meaningful dimensions [s:017]. The method also cannot capture cultural contact patterns unique to regions without POLYMOD or DHS data—such as tertiary diagonals from three-generation households observed in Asian countries [s:016]—unless those patterns are already reflected in the household structure data from DHS surveys.
