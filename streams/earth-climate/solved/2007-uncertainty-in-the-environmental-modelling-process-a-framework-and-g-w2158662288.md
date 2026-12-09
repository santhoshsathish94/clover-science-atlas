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
one_sentence_insight: Uncertainty in environmental modelling must be tracked systematically across every
  stage of the process using a structured matrix of sources, types, and natures mapped to complementary
  methodologies.
the_trick: Decompose uncertainty along three orthogonal axes—source, type, and nature (epistemic vs. stochastic)—forming
  a matrix whose cells each map to one or more of 14 specific assessment methodologies. This ensures no
  source is silently ignored and the choice of method is principled rather than arbitrary, with assessment
  applied iteratively across all five modelling steps rather than deferred to the end.
counterfactual: Without the structured matrix, modellers default to end-of-pipe uncertainty analysis after
  calibration, missing sources identified during problem framing and model development. The dialogue between
  modellers, managers, and stakeholders lacks a common language, so robust decision-making becomes impossible.
enabling_conditions:
- A taxonomy of uncertainty sources exists and is mutually exclusive (context, input, model structure,
  parameter, technical)
- The distinction between epistemic and stochastic uncertainty is operationally meaningful for each source
- A curated suite of 14 complementary methodologies covers the full matrix with at least partial overlap
- The modelling process is decomposed into discrete steps where uncertainty can be assessed iteratively
- Stakeholders and modellers share a common communication platform for uncertainty dialogue
problem_structure:
  objects: Environmental simulation models (e.g., water quality, hydrological), their inputs (climate
    data, land-use maps, pollution sources), parameter sets, structural assumptions, and output predictions
    used to inform water management decisions under regulatory frameworks.
  unknown: The full characterisation of uncertainty—its sources, magnitudes, types, and natures—propagated
    through every stage of the modelling process from problem definition to decision support.
  constraints: No single methodology covers all cells of the uncertainty matrix; error propagation requires
    Gaussianity and small relative uncertainty (σ/μ < 0.3); inverse modelling is limited to a single model
    structure; sensitivity analysis via differential methods is valid only near-hyperplanar output spaces.
  objective: Systematically identify, classify, and quantify all relevant uncertainty sources across the
    full modelling lifecycle so that model results support robust, transparent decision-making through
    structured dialogue among modellers, managers, and stakeholders.
  regime: Complex environmental models with multiple uncertain inputs, structural simplifications, and
    parameters calibrated to finite observational datasets, operating under regulatory decision-support
    requirements.
  invariants: The five-step modelling process structure (problem definition, data collection, model construction,
    calibration/validation, application) remains fixed; the three-axis uncertainty taxonomy (source ×
    type × nature) is exhaustive and mutually exclusive within each axis.
failed_attempts:
- approach: End-of-pipe uncertainty analysis performed only after model calibration and validation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Uncertainties arising from problem framing, context, input data, and model structure
    were never systematically identified or tracked because the analysis was deferred until after model
    set-up was complete, making early-stage sources invisible.
  span: s:003
- approach: Error propagation equations applied as a general-purpose uncertainty method
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Error propagation equations assume Gaussian distributions, small relative uncertainties
    (σ/μ < 0.3), and no significant covariance—conditions that seldom hold for complex environmental models,
    causing the method to break down outside its narrow validity regime.
  span: s:008
- approach: Inverse modelling for parameter estimation as a complete uncertainty treatment
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Inverse modelling is limited to a single model structure, so structural errors are wrongly
    allocated to parameter uncertainties and do not compensate adequately when the model predicts conditions
    beyond the calibration basis.
  span: s:009
- approach: Ad hoc selection of individual uncertainty methods without a unifying framework
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Fourteen distinct methodologies existed but practitioners had no principled way to decide
    which method to apply, when, or for which type of uncertainty, leading to arbitrary choices and systematic
    omission of uncertainty sources.
  span: s:007
operator_interface:
  requires:
  - A multi-step process decomposable into ordered stages with identifiable inputs, structural choices,
    parameters, and technical implementation details
  - A set of candidate assessment methodologies (>=2) each valid for a different subset of uncertainty
    sources
  - Ability to classify each uncertainty source along at least two orthogonal axes (source and nature)
  produces:
  - A structured matrix mapping each uncertainty cell to one or more applicable assessment methods
  - An iterative tracking protocol ensuring no identified uncertainty source is silently dropped between
    stages
  - A common vocabulary enabling structured dialogue between domain experts and decision-makers
  conflicts_with:
  - Single-method regimes where only one uncertainty assessment technique is available or permitted
  - Contexts where uncertainty sources cannot be decomposed along orthogonal axes (e.g., fully entangled
    epistemic-stochastic sources)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Decompose a heterogeneous uncertainty landscape along orthogonal axes (source, type,
    nature), map each resulting cell to one or more of a curated suite of complementary assessment methodologies,
    and apply the selected methods iteratively across all stages of a multi-step process rather than as
    a single terminal analysis.

    '
  before_state: 'A multi-step process with heterogeneous uncertainty sources arising at different stages,
    where individual assessment methods exist but no principled criterion governs which method to apply,
    when, or for which source; uncertainty analysis is deferred to a single terminal step after all other
    work is complete.

    '
  obstacle: 'The combinatorial explosion of (source × type × nature) cells versus available methods means
    no single technique covers all cells; practitioners default to end-of-pipe analysis, silently dropping
    sources identified early in the process, and lack a common language to communicate uncertainty across
    stakeholder groups.

    '
  transformation: 'Construct a three-axis classification matrix (source, type, nature) that partitions
    the uncertainty landscape into discrete cells; review a curated suite of N candidate methodologies
    and map each to the subset of cells it can address; select a complementary combination of methods
    covering all non-empty cells; apply the selected methods iteratively at every stage of the process,
    using the matrix as a live tracking instrument.

    '
  invariant_exploited: 'Orthogonal decomposition of the uncertainty space: by factoring sources along
    independent axes, each cell becomes a well-defined sub-problem to which at least one existing method
    applies, making the coverage gap visible and the method-selection problem tractable.

    '
  cost_paid: 'Requires disciplined project management to apply multiple complementary methods iteratively
    across all stages; the matrix classification itself relies on expert judgement and yields primarily
    qualitative insight; different expert panels may classify the same source differently, introducing
    inter-analyst variability.

    '
  preconditions:
  - The process must be decomposable into ordered stages with distinguishable uncertainty sources at each
    stage
  - At least two complementary assessment methodologies must be available, each valid for a different
    subset of uncertainty cells
  - Uncertainty sources must be classifiable along at least two axes that are approximately orthogonal
    (not fully entangled)
  failure_modes:
  - When only a single assessment method is available, the matrix cannot provide principled method selection
    beyond that method
  - When uncertainty sources are fully entangled across axes (e.g., epistemic and stochastic uncertainty
    are inseparable for a given source), the orthogonal decomposition breaks down
  - When the number of uncertainty cells is very large relative to the number of available methods, many
    cells remain uncovered, reducing the framework to a checklist rather than a solution
  - When expert judgement diverges significantly across analysts, the matrix classification becomes unstable
    and inter-analyst reproducibility degrades
sources:
- id: W2158662288
  title: Uncertainty in the environmental modelling process – A framework and guidance
  url: https://doi.org/10.1016/j.envsoft.2007.02.004
solves:
- P-uncertainty-in-the-environmental-modelling-process-a-fra
uses:
- uncertainty-source-typology-matrix
- complementary-method-selection
- iterative-uncertainty-tracking
breaks_obstacle:
- unstructured-end-of-pipe-uncertainty-analysis
- missing-principled-method-selection
depends_on: []
combines_with:
- W2148539882
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 68.32
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Uncertainty in environmental modelling must be treated as an ongoing, structured theme from problem definition through to decision-making—not as an afterthought bolted on at the end—because a three-dimensional matrix of uncertainty sources, types, and natures (epistemic vs. stochastic) combined with a curated suite of 14 complementary methodologies can systematically track and characterise every relevant source of uncertainty across the full modelling process. [s:003] [s:006] [s:007]
- **The Trick:** Decompose uncertainty along three orthogonal axes—source (context, input, model structure, parameter, technical), type, and nature (epistemic vs. variability)—and then map each cell of the resulting matrix to one or more of 14 specific assessment methodologies, so that no source is silently ignored and the choice of method is principled rather than arbitrary. [s:006] [s:007] [s:013]
- **Counterfactual:** Without this structured framework, modellers default to "end of pipe" uncertainty analysis after calibration, which misses uncertainties identified early in problem framing, forgets sources flagged during model development, and fails to support the structured dialogue between water managers, modellers, and stakeholders that robust decision-making requires. [s:003] [s:012]

## 1. What Was the Problem?
Environmental models are routinely used to support water management decisions under the EU Water Framework Directive and similar planning processes, yet uncertainty assessments were typically performed as an "end of pipe" analysis carried out only after model set-up, calibration, and validation were completed. [s:003] This meant that uncertainties arising from problem framing, context, input data, model structure, parameters, and technical implementation were not systematically identified or tracked throughout the modelling process. [s:006] The broader water management process—encompassing identification, designing, implementing, and evaluation of measures—demands that model results feed into robust decisions, but without a common language and structured methodology for uncertainty, modellers and managers could not communicate effectively about what the model results actually mean or how reliable they are. [s:004] [s:005] The paper's objective was to analyse the need and role for uncertainty analyses at each stage of the modelling process and to provide a practical framework and guidance for selecting among available methods. [s:003]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was not a lack of individual uncertainty methods but the absence of a unifying framework to organise them. Fourteen distinct methodologies existed—ranging from error propagation equations and Monte Carlo analysis to expert elicitation, inverse modelling, sensitivity analysis, and NUSAP pedigree analysis—but practitioners had no principled way to decide which method to apply, when, or for which type of uncertainty. [s:007] [s:013] Each method covered only a subset of the uncertainty landscape: for instance, error propagation equations assume Gaussian distributions, small relative uncertainties (standard deviation divided by mean less than 0.3), and no significant covariance—conditions that seldom hold for complex environmental models. [s:008] Inverse modelling for parameter estimation is limited to a single model structure, so structural errors are wrongly allocated to parameter uncertainties and do not compensate adequately when the model is used for prediction beyond the calibration basis. [s:009] Without a matrix linking sources and types of uncertainty to applicable methods, no single technique could cover all cells, and studies routinely ignored sources identified early in the process. [s:013] [s:012]

## 3. What Solution Worked
The paper presents a two-part solution. First, it establishes a terminology and typology of uncertainty organised as a matrix with three dimensions: source (context, input, model structure, parameter, technical), type, and nature (epistemic vs. variability/stochastic). [s:006] [s:007] Second, it reviews 14 specific methodologies—Data Uncertainty Engine (DUE), error propagation equations, expert elicitation, extended peer review, inverse modelling for parameter estimation, inverse modelling for predictive uncertainty, Monte Carlo analysis, multiple model simulation, and others—and maps each to the cells of the uncertainty matrix it can address. [s:007] [s:013] The key insight is that no single method covers all cells, so a suite of complementary methods must be selected and applied across the five steps of the modelling process, with uncertainty assessment treated as an ongoing theme rather than a final step. [s:013] [s:003] The framework also embeds uncertainty analysis into the broader water management process, creating a platform for structured dialogue between modellers, managers, reviewers, and stakeholders. [s:004] [s:012]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the modelling context and objectives** within the broader water management process (Step 1), identifying context uncertainty from external economic, environmental, political, social, and technological circumstances. [s:004] [s:006]
2. **Classify all uncertainty sources** using the matrix: context, input (driving forces, land use maps, pollution sources, climate data), model structure (conceptual simplifications), parameter values, and technical (numerical approximations, resolution, software bugs). [s:006]
3. **Categorise the nature** of each uncertainty as epistemic (reducible through more knowledge) or stochastic/variability (irreducible inherent randomness), recognising these are not mutually exclusive with the type categories. [s:006] [s:007]
4. **Select complementary methodologies** from the 14 reviewed methods by mapping each uncertainty cell to applicable tools—for example, Monte Carlo for parameter uncertainty propagation, expert elicitation where empirical data are scarce, NUSAP pedigree for qualitative strength assessment, and sensitivity analysis (local or global) to apportion output variance to input sources. [s:007] [s:008] [s:010] [s:011]
5. **Apply uncertainty assessment iteratively** across all five modelling steps, not just at the end, using the uncertainty matrix as an interactive tracking tool so that sources identified early are not forgotten by the time simulations are run. [s:003] [s:012]
6. **Communicate results** through structured dialogue platforms involving water managers, modellers, reviewers, and stakeholders, ensuring that uncertainty information supports robust decision-making rather than being buried in technical reports. [s:004] [s:012]

## 5. Concrete Walkthrough / Core Equation
Consider a simple linear error propagation scenario for a model output $y = a \cdot x$, where $x$ has mean $\mu_x$ and standard deviation $\sigma_x$, and $a$ is a known constant. [d:toy_check] The paper states that error propagation equations are valid when uncertainties have Gaussian distributions, relative uncertainty $\sigma_x / \mu_x < 0.3$, and no significant covariance. [s:008] Under these conditions, the propagated standard deviation is $\sigma_y = |a| \cdot \sigma_x$. [d:toy_check] We verify this identity with a concrete numerical example: let $a = 3.5$, $\mu_x = 10$, $\sigma_x = 2.0$ (so $\sigma_x / \mu_x = 0.2 < 0.3$, satisfying the validity condition). [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Model: y = a * x, with x ~ N(mu_x, sigma_x)
a = 3.5
mu_x = 10.0
sigma_x = 2.0

# Check validity condition from s:008: sigma_x / mu_x < 0.3
assert sigma_x / mu_x < 0.3, "Relative uncertainty exceeds 0.3 threshold"

# Error propagation for linear model: sigma_y = |a| * sigma_x
sigma_y_formula = abs(a) * sigma_x

# Monte Carlo verification (deterministic seed for reproducibility)
np.random.seed(42)
x_samples = np.random.normal(mu_x, sigma_x, size=1_000_000)
y_samples = a * x_samples
sigma_y_mc = np.std(y_samples, ddof=1)

# Assert agreement within 1% tolerance
assert abs(sigma_y_mc - sigma_y_formula) / sigma_y_formula < 0.01, \
    f"MC sigma_y={sigma_y_mc:.4f} vs formula={sigma_y_formula:.4f}"
```
The Monte Carlo estimate of $\sigma_y$ agrees with the closed-form $|a| \cdot \sigma_x = 7.0$ to within 1%, confirming the linear error propagation identity under the paper's stated validity conditions. [d:toy_check] [s:008]

## 6. Verification & Where It Breaks
The framework's validity rests on several conditions that can break down in practice. Error propagation equations require Gaussian distributions, small relative uncertainties ($\sigma / \mu < 0.3$), and no significant covariance—assumptions that "seldom hold, especially not for complex calculations," making them suitable only for preliminary screening. [s:008] Inverse modelling for parameter uncertainty is fundamentally limited because calibration is based on a single model structure; structural errors are wrongly allocated to parameter uncertainties, and these do not compensate adequately when the model predicts conditions beyond the calibration basis. [s:009] The uncertainty matrix itself "strongly relies on expert judgement and mainly yields qualitative insight," which means different expert panels may classify the same uncertainty differently. [s:012] NUSAP pedigree analysis provides insight on spread and strength but explicitly notes that "neither spread alone nor strength alone is a sufficient measure for quality." [s:010] Sensitivity analysis via differential analysis is valid only for linear or near-hyperplanar output spaces; for non-linear models, local SA results "may apply only to a narrow range of the output space." [s:011] The paper acknowledges that no single method covers all cells of the uncertainty matrix, so practitioners must select and apply a suite of methods—a practical burden that requires disciplined project management. [s:013] Finally, the framework's subjective interpretation of uncertainty as a "state of confidence" of the decision maker may conflict with alternative views that treat uncertainty as a property of the available body of knowledge. [s:014]
