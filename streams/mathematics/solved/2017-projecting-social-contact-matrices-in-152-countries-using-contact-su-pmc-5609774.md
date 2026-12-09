---
schema_version: '2.1'
id: PMC-5609774
kind: solved_problem
title: Projecting social contact matrices in 152 countries using contact surveys and
  demographic data
year: 2017
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6182002a38d30ced27a60fc2628897d7c9cad1d80786bc6c43128e4d3575a393
one_sentence_insight: Age-specific social contact matrices for 152 countries can be
  projected from eight European surveys by decomposing contacts into location-specific
  channels, each driven by a different demographic variable.
the_trick: 'Split the contact matrix into four location-specific channels—home, work,
  school, and other—and assign each channel its own demographic driver: household
  age composition for home contacts, labor-force participation rates for work contacts,
  and population age structure for school and other contacts. This lets each channel
  scale independently according to the real-world mechanism that governs it, rather
  than forcing a single blanket rescaling across all contact types.'
counterfactual: Without channel decomposition, one would naively rescale POLYMOD contacts
  by population age-profile alone, which ignores that household composition, workforce
  participation, and school enrollment vary independently with a country's development
  stage and demographic transition. The resulting matrices would systematically misrepresent
  contact structure in countries whose social organization differs from the European
  baseline.
enabling_conditions:
- POLYMOD diary-based contact surveys providing location-specific contact rates across
  eight EU countries with a validated hierarchical Bayesian model
- Widely available demographic and socioeconomic indicators (fertility, mortality,
  labor-force participation, household structure from DHS) spanning 152 countries
- Ability to identify demographically similar countries via weighted distance on development
  indicators, enabling household-structure transfer
- Leave-one-out and external validation datasets (POLYMOD/DHS internal, five low-
  and middle-income country surveys external) to verify projection fidelity
problem_structure:
  objects: Age-and-location-specific social contact rate matrices (λ^L_{a,α}) indexed
    by age group pairs and contact location (home, work, school, other), household
    age-structure matrices (h_{c,a,α}), population age pyramids (P_{c,a}), labor-force
    participation rates (w_{c,a}), and a set of demographic/development indicators
    per country.
  unknown: The projected contact matrix m^L_{c,a,α} for each country c, age group
    a, and contact partner age group α, decomposed into four location-specific channels.
  constraints: Each channel must use a different demographic driver; household projections
    require mapping from population age pyramids through a similarity-weighted nearest-country
    transfer; contact matrices must remain symmetric; the projection must reduce to
    empirical POLYMOD values for the eight source countries.
  objective: Produce validated approximations of age-and-location-specific contact
    rates for countries with zero empirical contact data, maximizing coverage (95.9%
    of world population) while maintaining fidelity to known contact patterns.
  regime: Finite-country regime with sparse empirical contact data (8 of 152 countries
    measured); demographic indicators are complete but contact data is maximally missing;
    validation relies on leave-one-out reconstruction and external spot-checks in
    five additional countries.
  invariants: The POLYMOD baseline contact rates λ^L_{a,α} are held fixed as the source
    template; the decomposition into four location channels is preserved; symmetry
    of contact matrices is maintained; the projection formula for each channel is
    multiplicative (baseline rate times demographic scaling factor).
failed_attempts:
- approach: Naive rescaling of POLYMOD contact matrices by population age-profile
    differences alone
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A single blanket rescaling by age-profile treats all contacts as
    one undifferentiated pool, but contact patterns differ dramatically by location—home
    contacts are driven by household composition, work contacts by labor-force participation,
    and school contacts by enrollment patterns—so a uniform age-profile adjustment
    cannot capture the structural heterogeneity that varies independently across countries
    at different stages of development.
  span: s:003
- approach: Direct application of POLYMOD contact matrices to non-European countries
    without adjustment
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Empirical contact data existed for only eight EU countries, leaving
    contact patterns unmeasured for the vast majority of the world's population, and
    the logistical challenges of conducting diary-based surveys—especially in low-income
    countries bearing most of the infectious disease burden—meant no new population-based
    contact matrices had been published a decade after POLYMOD.
  span: s:002
operator_interface:
  requires:
  - A baseline rate matrix estimated from a source domain with known structure
  - A decomposition of the target quantity into location-specific or channel-specific
    sub-problems
  - For each channel, a distinct demographic or structural driver variable available
    for the target domain
  - A similarity metric over a multi-dimensional indicator space to identify analog
    source domains
  produces:
  - A projected rate matrix for each channel in the target domain, preserving channel-specific
    structure
  - Validated approximations covering a vastly larger domain than the empirical baseline
  conflicts_with:
  - Target domain has structural features (e.g., multi-generational household topologies)
    absent from any source domain
  - No reliable similarity metric exists over the indicator space (e.g., missing or
    non-comparable demographic data)
  - Channel decomposition is not identifiable from available data (e.g., location
    labels missing or ambiguous)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a single aggregate rate matrix into channel-specific sub-matrices,
    each scaled by a distinct structural driver variable, then recombine to produce
    a projected matrix for an unmeasured target domain.

    '
  before_state: 'A single empirical rate matrix from a small source domain and a large
    target domain with zero empirical measurements but available aggregate demographic
    indicators.

    '
  obstacle: 'A naive single-factor rescaling (e.g., by population age profile alone)
    conflates heterogeneous sub-processes whose structural drivers vary independently
    across domains, producing systematically biased projections.

    '
  transformation: '(1) Partition the aggregate rate matrix into K channel-specific
    sub-matrices indexed by location or context. (2) For each channel k, identify
    the dominant structural driver variable d_k (e.g., household composition, participation
    rate, population age structure). (3) For channels requiring a structural analog,
    compute a weighted distance over a multi-dimensional indicator space and select
    the most similar source-domain analog. (4) Scale each sub-matrix element-wise
    by the target domain''s driver variable: m^k_{c,a,α} = λ^k_{a,α} · d^k_{c,a,α}.
    (5) Recombine sub-matrices into the full projected matrix.

    '
  invariant_exploited: 'Channel-wise separability: the total contact rate between
    two age groups decomposes additively over location-specific sub-processes, each
    governed by a structurally independent driver, so that scaling one channel does
    not contaminate another.

    '
  cost_paid: 'Requires a curated multi-dimensional indicator space for analog matching
    (arbitrary selection of indicators); assumes channel decomposition is exhaustive
    and mutually exclusive; inherits all bias from the source-domain baseline; excludes
    domains with missing indicator data.

    '
  preconditions:
  - A reliable baseline rate matrix from at least one well-measured source domain
  - Channel decomposition of the rate matrix into identifiable, non-overlapping sub-processes
  - At least one structural driver variable per channel available for the target domain
  - A multi-dimensional indicator space with sufficient coverage to compute meaningful
    pairwise distances between source and target domains
  failure_modes:
  - Target domain possesses structural features (e.g., multi-generational co-residence
    topologies) entirely absent from all source domains, causing analog matching to
    select a poor proxy
  - The chosen indicator set for similarity matching is incomplete or arbitrarily
    weighted, leading to misidentification of the nearest analog
  - Channel decomposition is non-exhaustive (missing a relevant location or context),
    causing systematic underestimation of total contact rates
  - Source-domain baseline itself is biased or non-representative, propagating error
    into all projected domains
sources:
- id: PMC-5609774
  title: Projecting social contact matrices in 152 countries using contact surveys
    and demographic data
  url: https://doi.org/10.1371/journal.pcbi.1005697
solves:
- P-projecting-social-contact-matrices-in-152-countries-usin
uses:
- hierarchical-bayes-smoothness-priors
- nearest-neighbor-demographic-analog
- element-wise-rate-times-structure-scaling
breaks_obstacle:
- sparse-empirical-coverage-gap
- heterogeneous-channel-confounding
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dfb143b771df
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 68.27
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Age-specific social contact matrices for 152 countries covering 95.9% of the world's population can be projected from just eight European contact surveys by combining demographic indicators, household structure similarity, and labor-force participation rates into a structured projection framework [s:002].
- **The Trick:** Decompose contacts into four location-specific channels (home, work, school, other) and project each channel using a different demographic driver—household age matrix for home, labor-force participation for work, population age structure for school and other—rather than applying a single blanket rescaling [s:006][s:007].
- **Counterfactual:** Without this decomposition, one would naively rescale POLYMOD contacts by population age-profile alone, which ignores the fact that household composition, workforce participation, and school enrollment vary independently with a country's development stage and demographic transition [s:003].

## 1. What Was the Problem?
Heterogeneities in contact networks determine whether a pathogen becomes epidemic or persists at endemic levels, yet empirical contact data existed for only eight European Union countries (Belgium, Germany, Finland, UK, Italy, Luxembourg, Netherlands, Poland) from the POLYMOD study conducted between May 2005 and September 2006 [s:001][s:005]. In large swathes of the world, contact patterns were unmeasured, making it impossible to build accurate mathematical or computer models of disease spread and control for the vast majority of countries [s:002]. The logistical challenges of conducting such diary-based surveys—particularly in low-income countries that account for most of the global infectious disease burden—meant that a decade after POLYMOD, no new population-based contact matrices had been published for countries outside those eight EU nations [s:003][s:014]. The core problem was: how to produce validated approximations of age-and-location-specific contact rates for countries with zero empirical contact data, using only demographic and socioeconomic indicators that are widely available [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The obvious approach—adjusting POLYMOD estimates based on differences in age-profiles between countries—was too crude because it treated all contacts as a single undifferentiated pool [s:003]. In reality, contact patterns differ dramatically by location: home contacts are driven by household composition, work contacts by labor-force participation, and school contacts by enrollment patterns [s:006]. A country with a young age-profile does not simply have proportionally more contacts with younger people; the *structure* of those contacts (who lives with whom, who works together, who attends school together) changes in ways that a simple age-profile rescaling cannot capture [s:003]. Furthermore, the POLYMOD survey collected information on where each contact occurred, revealing that a more refined projection requires incorporating data on household structures, labor-force participation rates, and other demographic variables that vary systematically across countries at different stages of development [s:003]. No existing framework combined these heterogeneous data sources into a unified projection method validated across diverse global settings [s:002].

## 3. What Solution Worked
The authors developed a multi-step projection framework that decomposes contacts into four location-specific channels and uses different demographic drivers for each [s:004][s:006]. For home contacts, they projected household age matrices for countries without empirical household data by identifying the most similar countries (from POLYMOD and DHS datasets) using a weighted combination of demographic and development indicators (fertility, mortality, growth, health expenditure, income, internet penetration, urbanization), then mapping from population age pyramids to household structure [s:007][s:017]. For work contacts, they used labor-force participation rates from the International Labor Organization to compute a joint distribution of the working population [s:007]. For school contacts, they scaled by population age structure ratios [s:008]. For other-location contacts, they applied a population age-structure ratio to POLYMOD estimates [s:008]. The hierarchical Bayesian model underlying the POLYMOD analysis used JAGS for MCMC estimation with smoothness priors across adjacent age groups [s:006]. The result: validated contact matrices for 152 countries covering 95.9% of the world's population [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Extract POLYMOD baseline:** Analyze contact diaries from 7,290 participants across 8 EU countries to estimate location-specific contact rate parameters λ^L_{a,α} using a hierarchical Bayesian model with smoothness priors across adjacent age groups, estimated via MCMC in JAGS [s:005][s:006].
2. **Project household age matrices:** For countries without household data, compute pairwise distances between countries using a weighted combination of demographic/development indicators, select the most similar POLYMOD/DHS country, and map its household structure to the target country's population age pyramid [s:007][s:017].
3. **Compute home contacts:** Multiply projected household age matrix h_{c,a,α} by POLYMOD home contact rate λ^H_{a,α} to get m^H_{c,a,α} = λ^H_{a,α} · h_{c,a,α} [s:007].
4. **Compute work contacts:** Use ILO labor-force participation rates w_{c,a} to construct a joint working-population distribution, then scale POLYMOD work contact rates accordingly [s:007].
5. **Compute school contacts:** Scale POLYMOD school contact rates by the ratio of country population age structure to POLYMOD population age structure: m^S_{c,a,α} = λ^S_{a,α} · (P_{c,a} / P^{POLYMOD}_{a}) · S_{c,a,α} [s:008].
6. **Compute other-location contacts:** Apply the same population age-structure ratio: m^O_{c,a,α} = λ^O_{a,α} · (P_{c,a} / P^{POLYMOD}_{a}) [s:008].
7. **Validate:** Perform leave-one-out validation on POLYMOD/DHS countries and external validation against contact surveys from five low- and middle-income countries [s:008][s:012].

## 5. Concrete Walkthrough / Core Equation
Let's verify the home contact projection formula m^H_{c,a,α} = λ^H_{a,α} · h_{c,a,α} with a tiny 3-age-group toy example [d:toy_check]. Suppose we have three age groups (0–17, 18–49, 50+), a POLYMOD-derived home contact rate matrix λ^H, and a projected household age matrix h for a hypothetical country. The formula says: the projected home contact rate between age groups a and α equals the POLYMOD baseline rate times the household co-presence probability. We verify this element-wise multiplication produces the correct matrix.

```python
# [d:toy_check]
import numpy as np

# POLYMOD baseline home contact rates (3 age groups)
lambda_H = np.array([
    [0.5, 0.2, 0.05],
    [0.2, 0.4, 0.15],
    [0.05, 0.15, 0.3]
])

# Projected household age matrix (co-presence probabilities)
h_projected = np.array([
    [0.8, 0.1, 0.1],
    [0.1, 0.7, 0.2],
    [0.1, 0.2, 0.7]
])

# Apply formula: m^H = lambda_H * h_projected (element-wise)
m_H = lambda_H * h_projected

# Verify a specific element: age group 0 contacting age group 1
# m_H[0,1] should equal lambda_H[0,1] * h_projected[0,1]
assert np.isclose(m_H[0, 1], 0.2 * 0.1), "Element-wise product failed"

# Verify diagonal: self-contacts within age group 0
assert np.isclose(m_H[0, 0], 0.5 * 0.8), "Diagonal element failed"

# Verify symmetry is preserved (both matrices are symmetric)
assert np.allclose(m_H, m_H.T), "Symmetry not preserved"

print("Toy check passed: m^H_{c,a,α} = λ^H_{a,α} · h_{c,a,α}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The authors performed two forms of internal validation: leave-one-out reconstruction of household age matrices for POLYMOD and DHS countries (treating each as unknown and projecting from the others), and treating POLYMOD countries as if they were Rest-of-World countries to compare projections against empirical data [s:008]. The empirical household age-structures for POLYMOD and DHS countries were reconstructed with high fidelity, as measured by median correlation between inferred and empirical structures [s:012]. External validation compared projected matrices to recently conducted contact surveys in five low- and middle-income countries [s:008]. However, the approach has clear limitations: it excludes several small countries with missing demographic information, covering 4.1% of the world's population [s:017]. The demographic indicators used to identify similar countries were arbitrarily selected to span health, social structure, and development measures [s:017]. Critically, contact studies in Asia, Latin America, and Sub-Saharan Africa found tertiary diagonals reflecting three-generation households that European data cannot fully represent, highlighting the limitations of using European data to model non-European societies even with adjustments [s:016].
