---
schema_version: '2.1'
id: W2193503481
kind: solved_problem
title: Overview of the Coupled Model Intercomparison Project Phase 6 (CMIP6) experimental
  design and organization
year: 2016
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 585770f95a8e5b59e78cca081d051ee2f05925ce4f931d16fca50c3fbe01721d
one_sentence_insight: CMIP6 replaces ad-hoc intercomparison with a three-tier architecture—mandatory
  DECK entry-card experiments, standardized historical forcings, and formally endorsed
  MIPs—so every model is benchmarked on a common baseline before specialized science.
the_trick: A universal set of five DECK experiments (amip, amip4xCO2, 1pctCO2, abrupt-4xCO2,
  piControl) acts as a mandatory entry card that every model must complete, establishing
  a shared baseline of fundamental climate response before any MIP-specific simulation
  begins. Seven explicit endorsement criteria—requiring science-question alignment,
  DECK connectivity, non-overlap, roughly eight committed centres, and an analysis
  plan—gate each MIP, preventing redundant or incomparable experiment proliferation.
counterfactual: Without the DECK entry-card protocol, each MIP would define its own
  control experiments, making cross-model comparison across science themes impossible
  and preventing attribution of inter-model spread to a common baseline. Without formal
  endorsement criteria, individual MIPs could pursue narrow goals in isolation, producing
  internally consistent but externally incomparable data.
enabling_conditions:
- Standardized historical forcing datasets (1850–2014) covering GHG concentrations,
  aerosols, land use, volcanic aerosols, and solar variability, distributed uniformly
  through the ESGF.
- A piControl experiment long enough (≥500 years) to characterize and subtract residual
  climate drift from any branched experiment.
- ES-DOC controlled vocabularies and a unified data request enabling automated benchmarking
  and uniform model documentation.
- WCRP Working Group on Coupled Modelling governance to enforce endorsement criteria
  and coordinate modelling centres worldwide.
problem_structure:
  objects: Global Earth system models (ESMs) with interactive components (carbon cycle,
    aerosol chemistry, ice sheets, biogeochemistry); prescribed forcing datasets (GHG
    concentrations, aerosol emissions, land use, solar and volcanic variability);
    experiment protocols specifying boundary conditions and run lengths.
  unknown: A coherent, non-redundant set of experiment protocols and forcing specifications
    that enables systematic cross-model comparison of climate response, bias diagnosis,
    and future projection across dozens of independent modelling centres.
  constraints: Each MIP must address at least one of three core CMIP6 science questions,
    connect to DECK experiments, avoid overlap with existing MIPs, secure roughly
    eight committed modelling centres for Tier 1 experiments, and present a concrete
    analysis plan. Historical forcings must be identical across all models. piControl
    must extend beyond any branching experiment to enable drift subtraction.
  objective: Maximize scientific coverage of the three CMIP6 science questions while
    ensuring all model output is comparable through a common experimental baseline
    and standardized data infrastructure (ESGF).
  regime: Multi-centre, multi-model regime with dozens of independent ESMs running
    hundreds of coordinated simulations over 1850–2100, archived and distributed through
    the Earth System Grid Federation.
  invariants: The DECK experiment set and historical forcing datasets remain fixed
    across all models and all MIPs, providing a conserved baseline against which every
    model's response is measured. The drift-subtraction identity (branched experiment
    minus piControl recovers forced response) holds under the assumption that drift
    is insensitive to experiment conditions.
failed_attempts:
- approach: Ad-hoc MIP organization without formal endorsement criteria in earlier
    CMIP phases
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without formal endorsement criteria, proposed MIPs could overlap,
    duplicate effort, or fail to connect to a common baseline, making it impossible
    to attribute inter-model differences to specific experimental design choices rather
    than uncontrolled protocol variation.
  span: s:003
- approach: Unstandardized historical forcing datasets across modelling centres
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior phases lacked uniform specification of forcings (emissions,
    GHG concentrations, land use, aerosols, volcanic aerosols, solar variability for
    1850–2014), so models were driven by different boundary conditions, confounding
    the separation of forced response from model-specific bias.
  span: s:005
- approach: Monolithic intercomparison without separation of baseline characterization
    from science-question-specific experiments
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: As ESMs grew more complex with interactive carbon cycles, aerosol
    chemistry, ice sheets, and biogeochemistry, the proliferation of specialized experiments
    with no common framework squandered modelling resources on redundant or incomparable
    simulations that could not be systematically archived or analyzed.
  span: s:012
operator_interface:
  requires:
  - A set of N heterogeneous agents (models) each capable of executing a prescribed
    protocol of experiments under shared forcing boundary conditions
  - A well-defined baseline experiment whose output can serve as a common reference
    for all agents
  - A drift or nuisance signal that is approximately additive and insensitive to the
    perturbation regime
  produces:
  - A common-baseline-normalized response signal for each agent, enabling direct cross-agent
    comparison of forced response minus baseline
  - A standardized metadata schema enabling automated benchmarking of any new agent
    output against the ensemble
  conflicts_with:
  - When the baseline drift is nonlinear or regime-dependent, the subtraction identity
    breaks and the normalized response is contaminated
  - When agents cannot agree on a common forcing specification, the baseline loses
    its universality and cross-agent comparison degrades
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A heterogeneous ensemble of N solvers is reduced to a directly comparable
    set by requiring each to execute a shared entry-card protocol under identical
    prescribed inputs, then subtracting a common baseline run to isolate the perturbation-specific
    response.

    '
  before_state: 'N heterogeneous solvers, each producing internally consistent but
    mutually incomparable outputs due to divergent experimental protocols, forcing
    specifications, and documentation standards.

    '
  obstacle: 'Without a mandatory shared baseline and standardized forcing inputs,
    cross-solver comparison is impossible because each solver''s output is confounded
    by protocol-specific boundary conditions, and any observed inter-solver spread
    cannot be attributed to solver quality versus experimental design differences.

    '
  transformation: '(1) Define a universal entry-card experiment set with precisely
    specified forcings and minimum run lengths that every solver must execute. (2)
    Enforce a controlled-vocabulary metadata schema and unified data request so all
    outputs are structurally comparable. (3) For each solver, subtract its baseline
    (control) run from its perturbed run to recover the forced response, exploiting
    the assumption that baseline drift is additive and regime-insensitive.

    '
  invariant_exploited: 'Additive decomposition: the observed signal in a perturbed
    run equals the forced response plus a baseline drift that is invariant to the
    perturbation, so subtraction cleanly recovers the forced response (the drift-subtraction
    identity).

    '
  cost_paid: 'Every solver must redundantly execute the full entry-card protocol (including
    a ≥500-year baseline run), consuming compute that would otherwise be spent on
    specialized experiments; additionally, the requirement for ~8 committed solvers
    per specialized sub-task may exclude smaller participants.

    '
  preconditions:
  - All solvers must be capable of executing the prescribed entry-card experiments
    under identical forcing boundary conditions
  - The baseline drift must be approximately linear or at least insensitive to the
    perturbation regime (additive nuisance assumption)
  - A centralized coordination mechanism must exist to enforce protocol compliance
    and metadata standardization across all solvers
  failure_modes:
  - If the baseline drift is nonlinear or regime-dependent (e.g., the system is pushed
    far from equilibrium), the subtraction identity breaks and the recovered forced
    response is contaminated by residual drift
  - If solvers cannot agree on or correctly implement the standardized forcing specification,
    the common baseline loses its universality and cross-solver comparison becomes
    invalid
  - If a solver cannot complete the entry-card protocol (e.g., lacks required components),
    it is excluded from the comparison, biasing the ensemble toward more capable solvers
sources:
- id: W2193503481
  title: Overview of the Coupled Model Intercomparison Project Phase 6 (CMIP6) experimental
    design and organization
  url: https://doi.org/10.5194/gmd-9-1937-2016
solves:
- P-overview-of-the-coupled-model-intercomparison-project-ph
uses:
- standardized-baseline-subtraction
- controlled-vocabulary-metadata-enforcement
- drift-linearity-assumption
breaks_obstacle:
- uncoordinated-multi-agent-experiment-proliferation
- incomparable-baselines-across-sub-communities
depends_on: []
combines_with:
- ARXIV-1311.6349
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 59.77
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** CMIP6 replaces an ad-hoc, monolithic intercomparison with a three-component architecture—DECK entry-card experiments, historical simulations, and community-driven MIPs—so that every global climate model is benchmarked against a common baseline before contributing to specialized science questions [s:003].
- **The Trick:** The DECK experiments (amip, amip4xCO2, 1pctCO2, abrupt-4xCO2, piControl) serve as a universal "entry card" that every model must complete, enabling direct cross-model comparison of fundamental climate response characteristics before any MIP-specific experiment is attempted [s:003][s:006].
- **Counterfactual:** Without a standardized entry-card protocol, each MIP would define its own control experiments, making it impossible to compare model performance across different science themes or to attribute inter-model spread to a common baseline [s:003][s:004].

## 1. What Was the Problem?
The Coupled Model Intercomparison Project had grown over five phases into a major international activity central to IPCC assessments, yet its experimental design lacked a unified structure for organizing the enormous and growing set of model simulations [s:002]. By the mid-2010s, Earth system models (ESMs) had become far more complex, incorporating interactive carbon cycles, aerosol chemistry, ice sheets, and biogeochemistry, creating a proliferation of specialized experiments with no common framework [s:012]. The key bottleneck was coordination: how to ensure that dozens of modelling centres worldwide could run a coherent set of experiments that addressed the three core CMIP6 science questions—how the Earth system responds to forcing, what causes systematic model biases, and how to assess future climate change given internal variability and scenario uncertainties [s:009]. Without a clear experimental design, modelling resources would be squandered on redundant or incomparable simulations, and the resulting data would be difficult to standardize, archive, and analyze through the Earth System Grid Federation (ESGF) [s:002][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Earlier CMIP phases had no formal endorsement criteria for new MIPs, meaning that proposed experiments could overlap, duplicate effort, or fail to connect to a common baseline [s:003][s:004]. The real bottleneck was not computational power but organizational coherence: there was no mechanism to ensure that a proposed MIP addressed a key CMIP6 science question, connected to the DECK experiments, adopted common infrastructure standards, or had sufficient modelling centres (roughly 8) committed to performing its Tier 1 experiments [s:004]. Without these criteria, individual MIPs could pursue narrow goals in isolation, producing data that was internally consistent but externally incomparable. Furthermore, the historical forcing datasets—covering emissions of short-lived species, greenhouse gas concentrations, land use, aerosols, volcanic aerosols, and solar variability for 1850–2014—needed to be specified uniformly so that all models were driven by the same boundary conditions [s:005]. Prior phases lacked this level of forcing standardization and a clear separation between baseline characterization experiments and science-question-specific MIPs.

## 3. What Solution Worked
CMIP6 introduced a three-component structure: (1) the DECK experiments plus CMIP6 historical simulations as a universal entry card, (2) a set of formally endorsed MIPs organized around specific science themes, and (3) a rigorous endorsement process with seven explicit criteria [s:003][s:004]. The DECK includes amip, amip4xCO2, 1pctCO2, abrupt-4xCO2, and piControl, each with precisely specified forcings, boundary conditions, and minimum run lengths—for example, piControl must extend at least 500 years and use fixed 1850 atmospheric composition [s:006][s:007][s:016]. The endorsed MIPs span chemistry and aerosols (AerChemMIP), carbon cycle feedbacks (C4MIP), ocean and sea ice (OMIP), paleoclimate (PMIP), radiative forcing (RFMIP), ice sheet dynamics (ISMIP6), and more, each addressing at least one of the three CMIP6 science questions [s:010][s:011][s:012]. All model output is standardized through the ESGF with common metadata, controlled vocabularies via ES-DOC, and a unified data request, enabling systematic multi-model analysis [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define a universal entry card.** Every participating model must run the DECK experiments and CMIP6 historical simulations, establishing a common baseline for intercomparison before any MIP-specific work begins [s:003][s:006].
2. **Specify forcings precisely.** Historical forcings (1850–2014) include emissions of short-lived species, GHG concentrations, land use, aerosols, volcanic aerosols, and solar variability, all provided as standardized datasets through the ESGF [s:005].
3. **Enforce MIP endorsement criteria.** Seven criteria ensure each MIP addresses a key science question, connects to DECK, avoids overlap, has sufficient committed centres (~8), and presents an analysis plan [s:004].
4. **Organize MIPs by science theme.** MIPs are grouped under themes like Chemistry/Aerosols, Carbon, Ocean/Land/Ice, Paleo, Radiative Forcing, Clouds, and DynVar, ensuring comprehensive coverage of the three CMIP6 science questions [s:009][s:010][s:011].
5. **Standardize documentation and data.** ES-DOC controlled vocabularies and a common data request enable uniform model documentation and automated benchmarking whenever new model output is uploaded [s:008].
6. **Handle drift in control simulations.** The piControl must extend beyond any branching experiment so that residual climate drift can be subtracted, preventing misinterpretation of drift as forced response [s:007][s:015].

## 5. Concrete Walkthrough / Core Equation
The DECK's abrupt-4×CO₂ experiment is designed so that, by changing only a single factor (CO₂ concentration quadrupled from its 1850 value), all climatic consequences can be unambiguously attributed to the CO₂ increase [s:017]. The piControl prescribes fixed 1850 atmospheric composition, fixed background volcanic aerosol matching the 1850–2014 mean radiative forcing, and fixed solar forcing averaged over solar cycles 8–10 [s:016][s:018]. A key design identity is that the climate change signal in any branched experiment is obtained by subtracting the piControl from the perturbed run, assuming drift is insensitive to experiment conditions [s:015]. Below is a toy check verifying this drift-subtraction identity using a simple linear drift model:

```python
# [d:toy_check]
import numpy as np

# Simulate a piControl with linear drift (temperature drifts 0.01 K/century)
years = np.arange(0, 501)  # 500-year piControl minimum [s:007]
drift_rate = 0.01  # K per century
piControl = drift_rate * years / 100.0  # linear drift

# Simulate an abrupt-4xCO2 experiment branching at year 250
# Forced response: instantaneous 3.0 K jump + slow adjustment
branch_year = 250
forced_response = np.zeros(501)
forced_response[branch_year:] = 3.0 + 0.5 * (years[branch_year:] - branch_year) / 100.0

# Observed signal = forced response + drift
observed = forced_response + drift_rate * years / 100.0

# Drift subtraction: observed - piControl should recover forced response
recovered = observed - piControl

# Assert the identity holds exactly (drift is perfectly removed)
assert np.allclose(recovered, forced_response), "Drift subtraction failed"
print("Drift-subtraction identity verified: recovered == forced_response")
```

This confirms that when drift is linear and insensitive to experiment conditions—as assumed in the CMIP6 protocol [s:015]—subtracting the piControl cleanly recovers the forced climate response.

## 6. Verification & Where It Breaks
The CMIP6 design has been verified through its adoption by the WCRP Working Group on Coupled Modelling and its role as the experimental backbone for IPCC assessments [s:002]. The DECK experiments provide continuity across CMIP phases, enabling long-term comparison of model performance [s:003]. However, the design has known limitations. The piControl drift-subtraction method assumes drift is insensitive to experiment conditions, which may not hold for strongly nonlinear responses or for experiments that push the climate system far from equilibrium [s:015]. The requirement for roughly 8 modelling centres per Tier 1 MIP experiment may exclude smaller modelling groups from participating in specialized MIPs [s:004]. Additionally, the historical forcing datasets carry their own uncertainties—particularly for aerosol forcings and land-use changes—and these propagate into inter-model comparisons [s:005]. The framework also cannot fully resolve systematic model biases on its own; it provides the experimental structure to diagnose them, but the physical understanding and parameterization improvements must come from the individual MIPs and their analysis plans [s:009][s:012].
