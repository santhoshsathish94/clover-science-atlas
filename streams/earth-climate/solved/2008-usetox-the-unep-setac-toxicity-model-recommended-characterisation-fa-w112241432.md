---
schema_version: '2.1'
id: W112241432
kind: solved_problem
title: 'USEtox—the UNEP-SETAC toxicity model: recommended characterisation factors
  for human toxicity and freshwater ecotoxicity in life cycle impact assessment'
year: 2008
streams:
- earth-climate
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 603b470b9f982fcd2df8638649b5fdf7e7d36f599dbe353497999355d49297ed
one_sentence_insight: USEtox harmonised seven divergent toxicity models into one consensus
  model, cutting inter-model variability by two to three orders of magnitude while
  staying within every original model's range.
the_trick: Developers ran systematic comparison workshops on seven existing models,
  identifying which specific structural choices—soil compartment setup, sedimentation
  formulations, open vs. closed system boundaries—drove the massive divergence in
  characterisation factors. They then built a parsimonious matrix-algebra framework
  decomposing each factor into fate, exposure, and effect components, keeping only
  the indispensable elements so the consensus result fell within the range of all
  originals at minimum complexity.
counterfactual: Without this harmonisation, practitioners would continue facing characterisation
  factors varying by six to ten orders of magnitude between models for freshwater
  ecotoxicity and twelve orders of magnitude across chemicals, making comparative
  risk assessment and level-playing-field product comparisons practically impossible.
enabling_conditions:
- Seven existing models available for systematic comparison on a shared test set of
  45 organics
- Matrix-algebra decomposition separating fate, exposure, and effect into independently
  parameterised factors
- UNEP-SETAC Life Cycle Initiative providing institutional mandate and expert workshop
  infrastructure since 2002
- Comprehensive chemical databases for physico-chemical properties, toxicological
  effects, and ecotoxicological effects compiled under predefined quality criteria
- Ability to classify factors as recommended versus interim based on data reliability
  thresholds
problem_structure:
  objects: Chemical emission-to-impact chains modelled as matrix products of fate
    factors (FF, days), exposure factors (XF, day⁻¹), and effect factors (EF, cases/kg
    intake or PAF·m³/kg) across environmental compartments for organic substances.
  unknown: A single set of toxicity characterisation factors (CFs) for human toxicity
    and freshwater ecotoxicity that best represents scientific consensus across seven
    divergent models for each of ~1000–1300 organic substances.
  constraints: The consensus model must be mimetic—differing from each original model
    no more than those models differ among themselves. It must use minimum complexity
    (parsimony). Input data must be held constant across model comparisons to isolate
    structural divergence from data uncertainty.
  objective: Minimise inter-model variability in characterisation factors while maintaining
    coverage within the full range of all seven original models, achieving precision
    within a factor of 100–1000 for human health and 10–100 for freshwater ecotoxicity.
  regime: Steady-state multimedia mass-balance regime for organic chemicals in freshwater
    and continental environments, with linear dose-response assumptions for human
    health effects and bioavailability corrections for ecological exposure.
  invariants: Mass balance of chemical across environmental compartments; linearity
    of dose-response for human effect factors (EF = 0.5/ED50); dissolved fraction
    as the sole ecological exposure multiplier; additive combination of characterisation
    factors weighted by emitted mass across emission scenarios.
failed_attempts:
- approach: CalTOX standalone fate-exposure-effect model
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: CalTOX made specific structural choices about soil compartment setup
    and process formulations that differed from other models, producing characterisation
    factors that diverged by six to ten orders of magnitude from other models for
    freshwater ecotoxicity, making it impossible to identify which model's answer
    was correct.
  span: s:007
- approach: IMPACT 2002 midpoint-to-endpoint model
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: IMPACT 2002 adopted different process formulations for sedimentation
    and intermittent rain compared to other models, contributing to structural divergence
    that practitioners could not resolve without a principled comparison framework.
  span: s:021
- approach: USES-LCA multimedia fate model
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: USES-LCA defined its environment as a closed system while other models
    used open system boundaries, creating structural differences in fate modelling
    that produced incompatible characterisation factors without a way to determine
    which boundary condition was more appropriate.
  span: s:021
- approach: EDIP, WATSON, and EcoSense models
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These models each made independent choices about human exposure pathways,
    toxic effect characterization, and data-gap handling, compounding the structural
    divergence so that characterisation factors for individual chemicals spanned twelve
    orders of magnitude across all seven models.
  span: s:022
- approach: Ad-hoc model selection by practitioners
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without identifying which specific model elements drove divergence,
    practitioners had no principled way to choose between models or understand their
    uncertainty, leaving toxicity assessment inconsistent across LCA studies and preventing
    level-playing-field comparisons.
  span: s:018
operator_interface:
  requires:
  - A set of N competing models producing scalar outputs that diverge by orders of
    magnitude on a shared test set
  - A shared parameterization (physico-chemical or equivalent) enabling all models
    to be evaluated on identical inputs
  - A decomposable cause-effect chain expressible as a product of independent factor
    matrices
  - Sufficient expert elicitation capacity to rank model components by divergence
    contribution
  produces:
  - A single consensus scalar output per input that lies within the range of all N
    original models
  - Characterisation factors with residual error reduced by 2–3 orders of magnitude
    relative to inter-model spread
  - A parsimonious matrix-algebra representation (FF × XF × EF) replacing N bespoke
    model structures
  conflicts_with:
  - Input categories where the shared parameterization is incomplete (e.g., speciation-dependent
    classes)
  - Endpoints where no experimental effect data exists for any model
  - Domains requiring sub-factor-of-10 precision (consensus precision floor is ~factor
    10–100)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'N structurally divergent models sharing a decomposable multiplicative
    factor chain are reduced to a single parsimonious consensus model whose output
    lies within the intersection of all N original outputs, achieved by identifying
    and retaining only the factor-chain components that are indispensable for matching
    the full output range.

    '
  before_state: 'N competing models, each with its own structural choices (compartment
    setup, process formulations, boundary conditions), produce scalar outputs for
    identical inputs that diverge by 6–12 orders of magnitude, with no principled
    way to select among them.

    '
  obstacle: 'Structural divergence among models without a clear decomposition of which
    components are indispensable versus which introduce unnecessary complexity; practitioners
    cannot identify which model elements drive disagreement, making selection arbitrary.

    '
  transformation: '(1) Evaluate all N models on a shared test set spanning the input
    domain. (2) Decompose each model''s output into a product of independent factor
    matrices (fate × exposure × effect). (3) Identify which factor-level parameters
    cause the largest divergence via systematic comparison of intermediate outputs.
    (4) Construct a consensus model retaining only the minimal factor structure needed
    to reproduce the full output range, discarding components that do not reduce inter-model
    variance. (5) Classify outputs by data reliability into recommended vs. interim
    tiers.

    '
  invariant_exploited: 'Multiplicative factor-chain decomposability: the total output
    is a product of independent sub-factors (FF, XF, EF), so divergence in the total
    can be attributed to divergence in individual factors, enabling component-wise
    consensus without requiring full structural agreement.

    '
  cost_paid: '(1) Expert elicitation overhead across multiple workshops to rank divergence
    sources. (2) Loss of model-specific mechanistic detail not shared across all N
    models. (3) Interim classification for input categories where the shared parameterization
    is incomplete, reducing coverage. (4) Residual uncertainty still spans 2–4 orders
    of magnitude (not eliminated, only reduced).

    '
  preconditions:
  - All N models must share a common input parameterization (same physico-chemical
    or equivalent property set)
  - The cause-effect chain must be decomposable into a product of independent factor
    matrices
  - A shared test set spanning the input domain must be constructible
  - Expert panels must be available to adjudicate which factor-level parameters drive
    divergence
  failure_modes:
  - Input categories where the shared parameterization is fundamentally incomplete
    (e.g., speciation-dependent classes) yield only interim factors, not recommended
    ones
  - Endpoints with zero experimental data across all N models cannot be consensus-harmonised
  - If models are structurally non-decomposable (non-multiplicative coupling), the
    factor-chain decomposition does not apply
  - Consensus precision is bounded below by the narrowest inter-model disagreement;
    sub-factor-of-10 precision is unachievable
sources:
- id: W112241432
  title: 'USEtox—the UNEP-SETAC toxicity model: recommended characterisation factors
    for human toxicity and freshwater ecotoxicity in life cycle impact assessment'
  url: https://doi.org/10.1007/s11367-008-0038-4
solves:
- P-usetox-the-unep-setac-toxicity-model-recommended-charact
uses:
- multiplicative-factor-chain-decomposition
- consensus-model-intersection
breaks_obstacle:
- structural-divergence-among-competing-models
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e71dd9a14667
  domain_engineer:
    role: eng-07
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 62.4
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-10
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** USEtox solved the problem of wildly divergent toxicity characterisation factors in Life Cycle Impact Assessment by building a scientific consensus model from seven existing models, reducing inter-model variability by two to three orders of magnitude while maintaining parsimony and transparency [s:007][s:024].
- **The Trick:** The developers identified key sources of divergence through systematic model comparison workshops, then constructed a matrix-algebra framework linking emissions to impacts through fate, exposure, and effect steps, producing characterisation factors that fall within the range of all original models while using minimum complexity [s:011][s:018].
- **Counterfactual:** Without this harmonisation process, practitioners would continue facing characterisation factors varying by 12 orders of magnitude between chemicals and 6–10 orders of magnitude between models for freshwater ecotoxicity, making comparative risk assessment practically impossible [s:020][s:022].

## 1. What Was the Problem?
Life Cycle Impact Assessment (LCIA) needed toxicity indicators for human health and ecosystem quality to enable comparative risk assessment and LCA applications for chemicals and emission scenarios [s:009]. However, different methods often failed to arrive at the same toxicity characterisation score for a substance, creating a fundamental barrier to consistent environmental assessment [s:009]. The UNEP-SETAC Life Cycle Initiative launched in 2002 aimed to establish recommended methodologies and guidelines for different impact categories, but toxicity characterisation remained problematic [s:008]. Seven existing models—CalTOX, IMPACT 2002, USES-LCA, BETR, EDIP, WATSON, and EcoSense—produced characterisation factors that differed substantially, with freshwater ecotoxicity factors varying by six to ten orders of magnitude before harmonisation [s:007][s:020]. This variation made it impossible for practitioners to select reliable factors or compare products and technologies on a level playing field [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was structural divergence among models without a clear understanding of which model components were indispensable versus which introduced unnecessary complexity [s:007]. Each of the seven models made different choices about soil compartment setup, process formulations like sedimentation and intermittent rain, and whether to define closed or open system environments [s:021]. These structural differences, combined with varying approaches to fate modelling, human exposure pathways, and toxic effect characterization, produced characterisation factors spanning 12 orders of magnitude for individual chemicals [s:022]. The models also differed in how they handled data gaps, route-to-route extrapolation, and the distinction between recommended versus interim factors for metals, dissociating substances, and amphiphilics [s:015]. Without identifying which specific model elements drove these differences, practitioners had no principled way to choose between models or understand their uncertainty [s:018].

## 3. What Solution Worked
USEtox emerged as a scientific consensus model built through systematic comparison of seven existing models in three expert workshops [s:007][s:010]. The developers identified the most influential parameters causing divergence, then constructed a parsimonious matrix-algebra framework where characterisation factors are calculated as the product of fate factors (FF in days), exposure factors (XF in day⁻¹ for human toxicity), and effect factors (EF in cases/kg intake for human toxicity or PAF·m³/kg for ecotoxicity) [s:011]. The model calculates characterisation factors for 991 organic substances for human toxicity (plus 260 interim CFs) and 1299 organic substances for freshwater ecotoxicity (plus 1247 interim CFs) [s:021]. Crucially, USEtox's results fall within the range of all original models while using minimum complexity, satisfying the principle that it should be mimetic—differing from original models no more than they differ among themselves [s:018]. The model achieved precision within a factor of 100–1000 for human health and 10–100 for freshwater ecotoxicity, representing a two to three order of magnitude improvement over pre-harmonisation variability [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Systematic model comparison identified divergence sources:** Seven models were compared on a test set of 45 organics covering a wide range of property combinations, with developers identifying key fate, exposure, and effect issues through comparison of final characterisation factors and intermediate outputs [s:007][s:010].

2. **Matrix-algebra framework linked emissions to impacts:** The cause-effect chain was modelled using matrices populated with fate factors (FF), exposure factors (XF), and effect factors (EF), combining into intake fraction matrices that describe the fraction of emission taken in by exposed populations [s:011][s:012].

3. **Human effect factors used linear dose-response:** Under the assumption of a linear dose-response function for each disease endpoint and intake route, human effect factors were calculated as 0.5/ED50, where ED50 is the lifetime daily dose resulting in a probability of effect of 0.5 [s:012].

4. **Ecological exposure accounted for bioavailability:** The ecological exposure factor equals the dissolved fraction of a chemical (dimensionless), converting fate factors from total concentration to dissolved concentration to account for bioavailability [s:012].

5. **Comprehensive chemical database with quality criteria:** Three datasets were compiled—physico-chemical properties, toxicological effect data on laboratory animals, and ecotoxicological effect data for freshwater organisms—with existing reviewed databases selected based on predefined criteria [s:013].

6. **Interim vs. recommended factors distinguished by reliability:** Characterisation factors for metals, dissociating substances, and amphiphilics were classified as interim due to high uncertainty, with dissociative substances identified systematically using pKa values [s:015][s:016].

7. **Route-to-route extrapolation flagged when uncertain:** Factors based on extrapolation from ingestion to inhalation were marked interim when the expected fraction absorbed via inhalation was a factor of 1000 higher than via ingestion [s:017].

8. **Harmonisation reduced residual error:** The harmonisation process reduced the residual error (standard error of the log of estimates) for aquatic ecotoxicity characterisation factors by a factor of two to three, narrowing variation within the 95% confidence interval to two to four orders of magnitude instead of six to ten [s:019][s:020].

## 5. Concrete Walkthrough / Core Equation
Let's verify the human toxicity impact score calculation from Section 6.1 using benzo[a]pyrene as an example [d:toy_check]. The paper states: ISt = CFhum-tox-benzo[a]pyrene-to-cont-air × 0.1kg + CFhum-tox-benzo[a]pyrene-to-cont-freshwater × 0.2kg = 3.01E-6 CTUh × 0.1kg + 1.26E-5 CTUh × 0.2kg = 2.82E-6 CTUh/kg [s:025]. This demonstrates the linear summation of characterisation factors weighted by emitted mass across different emission scenarios.

```python
# [d:toy_check]
import numpy as np

# Benzo[a]pyrene characterisation factors from paper [s:025]
cf_air = 3.01e-6  # CTUh per kg
cf_freshwater = 1.26e-5  # CTUh per kg

# Emission masses per functional unit [s:025]
mass_air = 0.1  # kg
mass_freshwater = 0.2  # kg

# Calculate impact score using linear summation formula
impact_score = cf_air * mass_air + cf_freshwater * mass_freshwater

# Verify against paper's stated result: 2.82E-6 CTUh/kg
expected = 2.82e-6
assert np.isclose(impact_score, expected, rtol=1e-2), f"Expected {expected}, got {impact_score}"
```

## 6. Verification & Where It Breaks
USEtox's precision was verified through residual error analysis comparing harmonised models, showing the model falls within the range of all original models while being less complex [s:018][s:024]. The estimated precision is within a factor of 100–1000 for human health and 10–100 for freshwater ecotoxicity, significantly better than the 12 orders of magnitude variation between chemicals [s:022]. However, the model has clear limitations: missing data on human toxicity, ecotoxicity, biotransfer, and degradation forces reliance on QSAR methods with intrinsic uncertainties [s:023]. Certain human exposure routes like indoor air and dermal exposure are currently not included [s:023]. The model breaks down for metals, dissociating substances, and amphiphilics, which receive only interim characterisation factors due to high uncertainty in fate and human exposure modelling [s:015]. Marine and terrestrial ecosystem endpoints lack experimental data entirely [s:023]. The uncertainty estimates do not include parameter uncertainties attached to input data, as input data was kept constant across model comparisons [s:022]. Future work must address chronic data inclusion, metals accommodation, indoor emissions, and terrestrial/marine ecotoxicity endpoints [s:026][s:027].
