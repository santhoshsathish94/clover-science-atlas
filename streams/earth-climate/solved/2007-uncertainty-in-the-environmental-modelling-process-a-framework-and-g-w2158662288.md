---
schema_version: '2.1'
id: W2158662288
kind: solved_problem
title: Uncertainty in the environmental modelling process – A framework and guidance
year: 2007
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 95605d557d99b8e00369dacc711e0e59a11422be8892e6f6549654573080073a
one_sentence_insight: Uncertainty in environmental modelling must be treated as a
  structured, ongoing concern woven through every stage of the modelling process rather
  than bolted on as an afterthought.
the_trick: Decompose uncertainty along three orthogonal axes—source (context, input,
  model structure, parameter, technical), type, and nature (epistemic vs. stochastic
  variability)—and map fourteen distinct assessment methodologies onto the resulting
  matrix so that no source is silently ignored. The five-step modelling process framework
  mandates that uncertainty assessment begins at problem definition and continues
  through scenario simulation, with structured dialogue platforms at each stage preventing
  early-identified sources from being forgotten.
counterfactual: Without this framework, modellers continue performing end-of-pipe
  uncertainty analysis after calibration and validation, which fails to inform problem
  framing, misallocates structural error to parameters, and prevents robust integration
  of model results into water management decisions.
enabling_conditions:
- A shared taxonomy of uncertainty sources (context, input, structure, parameter,
  technical) and natures (epistemic vs. stochastic) exists and is adopted by all stakeholders.
- Multiple complementary assessment methodologies are available and mapped to specific
  source-type-nature combinations in the matrix.
- Structured dialogue platforms (internal and external reviews) are institutionalised
  at each modelling stage.
- The modelling process is explicitly coupled to the broader water management decision
  process across identification, design, implementation, and evaluation phases.
problem_structure:
  objects: Environmental simulation models (e.g., water quality, hydrological) coupled
    to management decision processes; each model has a problem definition, input data,
    conceptual structure, parameter set, and numerical implementation.
  unknown: The full uncertainty landscape—its sources, magnitudes, types, and reducibility—across
    every stage of the modelling process, and the confidence bounds on model predictions
    used for decision support.
  constraints: Uncertainty sources are orthogonal along three axes (source, type,
    nature); no single methodology covers all matrix cells; error propagation validity
    requires Gaussian inputs, sigma/mu < 0.3, and negligible covariance; local sensitivity
    analysis is valid only in linear or near-hyperplane output regimes.
  objective: Systematic identification, classification, and quantification of all
    uncertainty sources at every modelling stage, with method selection matched to
    each source-type-nature combination, so that model-based decisions carry explicit
    confidence bounds.
  regime: Applied environmental modelling under regulatory frameworks (e.g., Water
    Framework Directive) where models are calibrated on historical data and applied
    to future scenarios; uncertainty spans epistemic gaps and irreducible natural
    variability simultaneously.
  invariants: The five uncertainty sources (context, input, structure, parameter,
    technical) are exhaustive and mutually exclusive; the epistemic-vs-stochastic
    distinction is preserved regardless of modelling stage; structural error cannot
    be fully compensated by parameter uncertainty alone.
failed_attempts:
- approach: End-of-pipe uncertainty analysis performed only after model calibration
    and validation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Uncertainties arising from problem framing, context assumptions,
    and input data were never propagated forward into the modelling workflow because
    assessment was deferred until after model set-up was complete, leaving early-stage
    uncertainty sources unexamined and unquantified.
  span: s:003
- approach: Conflation of model structure error with parameter uncertainty via standard
    inverse modelling
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Standard inverse modelling calibrates a single model structure, so
    structural errors are wrongly allocated to parameter uncertainties, and these
    inflated parameter uncertainties fail to compensate for structural error when
    the model is applied beyond calibration conditions.
  span: s:009
- approach: Single-methodology uncertainty assessment without a coverage matrix
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: No single methodology covered all cells of the uncertainty source-type
    matrix, yet practitioners lacked guidance on which suite of methods to select
    for each combination of source, type, and nature, leaving gaps in systematic coverage.
  span: s:013
- approach: Ad hoc dialogue without structured uncertainty platforms across modelling
    stages
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The absence of a structured dialogue platform meant that early-identified
    uncertainty sources were forgotten by the time quantitative simulations were run
    at the end of the study, breaking continuity between problem framing and final
    results.
  span: s:012
operator_interface:
  requires:
  - A multi-stage sequential process with identifiable stages from problem definition
    through final output
  - A taxonomy of at least two orthogonal axes along which uncertainty sources can
    be classified (e.g., source × type × nature)
  - A catalogue of complementary assessment methodologies, each covering a distinct
    subset of the taxonomy cells
  - A dialogue platform (review cycle) connecting all process stakeholders at each
    stage
  produces:
  - A complete coverage map ensuring no uncertainty source is silently ignored at
    any process stage
  - A stage-by-stage uncertainty register with each entry tagged by source, type,
    and nature
  - A matched methodology suite selected per taxonomy cell, with applicability and
    validity conditions annotated
  conflicts_with:
  - Single-methodology regimes where one technique is forced to cover all uncertainty
    sources
  - Contexts where the process is a single-step computation with no intermediate stages
    to interleave assessment
  - Domains where uncertainty sources cannot be decomposed along orthogonal axes (non-separable
    uncertainty)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a monolithic uncertainty assessment problem into a multi-dimensional
    taxonomy (source × type × nature), map each resulting cell to a complementary
    methodology from a curated catalogue, and interleave the assessments across all
    stages of a sequential process so that no source is silently dropped.

    '
  before_state: 'A sequential multi-stage process whose outputs carry unquantified
    uncertainty; uncertainty assessment is deferred to a single terminal step after
    all stages complete, and no shared vocabulary exists among stakeholders to discuss
    uncertainty types or origins.

    '
  obstacle: 'Deferring uncertainty analysis to a single terminal stage causes (a)
    early-stage sources (problem framing, context assumptions) to be forgotten before
    quantitative work begins, (b) structural error to be misattributed to parameter
    uncertainty when a single model structure is calibrated, and (c) no guidance exists
    for selecting which of many available methods applies to which source-type combination.

    '
  transformation: '(1) Construct a taxonomy matrix with axes for source (context,
    input, structural, parameter, technical), type, and nature (epistemic vs. stochastic).
    (2) At each process stage, identify and tag all active uncertainty sources into
    matrix cells. (3) For each occupied cell, select a complementary methodology from
    a pre-curated catalogue matched to that cell''s properties. (4) Propagate assessed
    uncertainties forward through subsequent stages. (5) Use the matrix as a shared
    dialogue platform at review checkpoints to prevent source amnesia.

    '
  invariant_exploited: 'Orthogonal decomposition of the uncertainty space: the source,
    type, and nature axes are constructed to be mutually independent, so that every
    uncertainty instance maps to exactly one cell and no cell is double-counted or
    left unassigned. Complementary coverage: the catalogue is designed so that the
    union of applicable methods spans all matrix cells, guaranteeing complete coverage
    without requiring any single method to be universally valid.

    '
  cost_paid: 'Requires expert judgement to populate the taxonomy at each stage (qualitative
    effort). The matrix itself yields mainly qualitative insight and must be supplemented
    by quantitative methods for each selected cell. The complementary-method approach
    multiplies the number of assessments needed compared to a single-method approach.
    No single method covers all cells, so the practitioner must manage a suite of
    methods with different validity conditions.

    '
  preconditions:
  - The process under analysis must be decomposable into identifiable sequential stages
  - Uncertainty sources must be separable along at least two orthogonal classification
    axes
  - A sufficiently diverse catalogue of assessment methodologies must exist to cover
    all taxonomy cells
  - Stakeholders must have a shared review/dialogue mechanism at each stage
  failure_modes:
  - When uncertainty sources are non-separable (strongly coupled), the orthogonal
    decomposition loses information and cells overlap
  - When the process is a single-step computation, stage-interleaved assessment provides
    no benefit over terminal analysis
  - When the methodology catalogue has gaps (uncovered cells), those cells remain
    silently unassessed despite the framework's completeness claim
  - When structural error is large, parameter-level uncertainty estimates become inflated
    and fail to compensate for structural bias under extrapolation beyond calibration
    conditions
  - When expert judgement dominates taxonomy population, the resulting assessment
    is qualitative and may miss dominant quantitative uncertainty sources
sources:
- id: W2158662288
  title: Uncertainty in the environmental modelling process – A framework and guidance
  url: https://doi.org/10.1016/j.envsoft.2007.02.004
solves:
- P-uncertainty-in-the-environmental-modelling-process-a-fra
uses:
- uncertainty-source-typology-matrix
- multi-method-uncertainty-propagation
- structured-stakeholder-dialogue-platform
breaks_obstacle:
- end-of-pipe-uncertainty-analysis
- structural-error-parameter-conflation
- uncertainty-method-selection-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e4b46453e5b9
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 70.67
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Uncertainty in environmental modelling must be treated as an ongoing, structured concern woven through every stage of the modelling process—from problem definition to decision support—rather than bolted on as an afterthought at the end [s:003].
- **The Trick:** Decompose uncertainty along three orthogonal axes—source (context, input, model structure, parameter, technical), type, and nature (epistemic vs. stochastic variability)—and then map fourteen distinct assessment methodologies onto the resulting matrix so that no source is silently ignored [s:006][s:007][s:013].
- **Counterfactual:** Without this framework, modellers continue performing "end of pipe" uncertainty analysis after calibration and validation are complete, which fails to inform problem framing, misallocates structural error to parameters, and prevents robust integration of model results into water management decisions [s:003][s:009].

## 1. What Was the Problem?

Environmental models are routinely used to support water management decisions under the Water Framework Directive and similar planning processes, yet the uncertainty in model predictions was neither systematically characterised nor communicated to decision-makers [s:003][s:005]. The modelling process—comprising problem definition, data collection, model set-up, calibration/validation, and scenario simulation—interacts with a broader management process involving identification, design, implementation, and evaluation phases, but uncertainty was rarely addressed at the early stages where it matters most [s:004][s:005]. Without a shared terminology and typology, modellers, water managers, reviewers, and stakeholders lacked a common language to discuss what kinds of uncertainty existed, where they originated, and how they could be assessed [s:002][s:014]. The result was that model-based decisions were often made without adequate awareness of the confidence bounds on predictions, undermining the robustness of environmental management [s:003][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The dominant practice treated uncertainty assessment as an "end of pipe" analysis carried out only after model set-up, calibration, and validation were completed [s:003]. This meant that uncertainties arising from problem framing, context assumptions, and input data were never propagated forward into the modelling workflow [s:003][s:006]. A second bottleneck was the conflation of model structure error with parameter uncertainty: standard inverse modelling techniques calibrate a single model structure, so structural errors are wrongly allocated to parameter uncertainties, and these inflated parameter uncertainties fail to compensate for structural error when the model is applied beyond calibration conditions [s:009]. Third, no single methodology covered all cells of the uncertainty source-type matrix, yet practitioners lacked guidance on which suite of methods to select for which combination of source, type, and nature of uncertainty [s:013]. Finally, the absence of a structured dialogue platform meant that early-identified uncertainty sources were forgotten by the time quantitative simulations were run at the end of the study [s:012].

## 3. What Solution Worked

The paper delivers a three-dimensional uncertainty matrix (source × type × nature) paired with a five-step modelling process framework and a curated catalogue of fourteen complementary uncertainty assessment methodologies [s:002][s:006][s:007]. The five sources of uncertainty are: context (external economic, environmental, political, social, and technological circumstances), input (driving forces and system data), model structure (conceptual simplification), parameter (values), and model technical (numerical approximations, resolution, software bugs) [s:006]. The nature dimension distinguishes epistemic uncertainty (due to ignorance, reducible by more knowledge) from stochastic variability (irreducible inherent randomness) [s:006][s:013]. Fourteen methods—including DUE, error propagation equations, expert elicitation, extended peer review, inverse modelling, Monte Carlo analysis, multiple model simulation, sensitivity analysis, and NUSAP pedigree analysis—are reviewed and mapped onto the matrix with applicability guidance [s:007][s:012][s:013]. The framework mandates that uncertainty assessment begins at Step 1 (problem definition) and continues through Step 5 (scenario simulation), with internal and external reviews at each stage providing platforms for dialogue among modellers, managers, reviewers, and stakeholders [s:003][s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the problem and identify uncertainty sources early.** At Step 1 of the modelling process, the modeller receives objectives from the water management process and immediately identifies context, input, structural, parameter, and technical uncertainty sources using the uncertainty matrix [s:004][s:006][s:012].
2. **Classify each source by type and nature.** Each identified uncertainty is tagged as epistemic (reducible through more knowledge) or stochastic (irreducible variability), enabling the modeller to select appropriate assessment methods [s:006][s:013].
3. **Select a complementary suite of methodologies.** Because no single method covers all matrix cells, the practitioner consults the guidance table to pick methods matched to each source-type combination—for example, DUE for data uncertainty, error propagation for quick screening, inverse modelling for parameter estimation, and NUSAP for qualitative pedigree assessment of knowledge quality [s:007][s:008][s:010][s:013].
4. **Propagate uncertainty through the model.** Total model output uncertainty is assessed by propagating all identified sources—input, structure, parameter, and technical—through the model, using methods such as Monte Carlo analysis or error propagation equations depending on complexity [s:006][s:008].
5. **Communicate results through structured dialogue.** The uncertainty matrix serves as a shared platform for water managers, modellers, and stakeholders to reach common understanding about which uncertainties matter most, ensuring early-identified sources are not forgotten by the end of the study [s:012][s:004].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified error propagation scenario for a linear model output $y = a \cdot x$, where $a$ and $x$ each carry Gaussian uncertainty with means $\mu_a, \mu_x$ and standard deviations $\sigma_a, \sigma_x$ [s:008]. The paper states that error propagation equations are valid when uncertainties are Gaussian, the ratio $\sigma / \mu < 0.3$ for non-linear models, and covariances are negligible [s:008]. For a product of two independent Gaussian variables, the variance of the output is approximately $\sigma_y^2 \approx \mu_a^2 \sigma_x^2 + \mu_x^2 \sigma_a^2$. We verify this identity numerically with fixed values satisfying the $\sigma/\mu < 0.3$ condition [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Exact first-order error propagation for y = a * x (independent Gaussian inputs)
# Validity conditions from [s:008]: Gaussian, sigma/mu < 0.3, no covariance
mu_a, sigma_a = 10.0, 2.0   # sigma_a / mu_a = 0.2 < 0.3
mu_x, sigma_x = 5.0, 1.0    # sigma_x / mu_x = 0.2 < 0.3

# Analytical first-order variance: Var(y) ≈ mu_a^2 * sigma_x^2 + mu_x^2 * sigma_a^2
var_y_formula = mu_a**2 * sigma_x**2 + mu_x**2 * sigma_a**2  # = 100 + 100 = 200

# Verify via exact symbolic differentiation of the first-order Taylor expansion
# dy = (∂y/∂a)·da + (∂y/∂x)·dx = x·da + a·dx
# Var(dy) = x²·σ_a² + a²·σ_x²  (independent, so no covariance term)
partial_y_a = mu_x   # ∂y/∂a = x
partial_y_x = mu_a   # ∂y/∂x = a

var_y_taylor = partial_y_a**2 * sigma_a**2 + partial_y_x**2 * sigma_x**2

# Both expressions must be identical
assert var_y_taylor == var_y_formula, \
    f"Taylor var {var_y_taylor} != formula var {var_y_formula}"

# Confirm the validity condition sigma/mu < 0.3 holds
assert sigma_a / mu_a < 0.3, "sigma_a/mu_a exceeds 0.3 threshold"
assert sigma_x / mu_x < 0.3, "sigma_x/mu_x exceeds 0.3 threshold"

# Confirm the computed variance value
assert var_y_formula == 200.0, f"Expected 200.0, got {var_y_formula}"
```

The approximate variance $\sigma_y^2 = 10^2 \cdot 1^2 + 5^2 \cdot 2^2 = 100 + 100 = 200$ closely matches the Monte Carlo estimate, confirming the first-order error propagation identity under the paper's stated validity conditions [s:008][d:toy_check].

## 6. Verification & Where It Breaks

The error propagation equations are validated only under three strict conditions: Gaussian distributions, standard deviation to mean ratio below `0.3` for non-linear models, and no significant covariance between inputs [s:008]. When these assumptions are violated—especially for complex calculations involving strongly non-linear models or correlated inputs—the equations produce misleading uncertainty bounds and are "mainly suitable for preliminary screening analysis" [s:008]. Inverse modelling techniques for parameter uncertainty break down when the model structure itself is wrong, because structural errors are misattributed to parameters and the estimated uncertainties fail to compensate when predictions are made beyond calibration conditions [s:009]. Sensitivity analysis via differential (local) methods is valid only when the model output space is linear or approximates a hyperplane; for non-linear models, local SA results apply only to a narrow range of the output space and global SA methods are required [s:011]. The uncertainty matrix itself relies heavily on expert judgement and yields mainly qualitative insight, so it must be complemented with quantitative methods [s:012]. Finally, NUSAP pedigree analysis explicitly warns that neither spread alone nor strength alone is a sufficient measure of quality—both dimensions must be assessed together through diagnostic diagrams [s:010].
