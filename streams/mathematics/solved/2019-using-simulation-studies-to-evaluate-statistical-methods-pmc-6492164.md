---
schema_version: '2.1'
id: PMC-6492164
kind: solved_problem
title: Using simulation studies to evaluate statistical methods
year: 2019
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: c787580c6e39310fc915af515377270de2bc46ccbe957ee9129f190e06a17539
raw_observation:
  what_was_getting_in_the_way: Simulation studies were widely used but treated as informal computational
    checks rather than formal experiments, with practitioners failing to acknowledge Monte Carlo uncertainty
    or apply experimental design principles, leading to uncritical use and interpretation of results [s:003][s:007].
  what_changed: The authors introduced a structured "ADEMP" planning framework (Aims, Data-generating
    mechanisms, Estimands, Methods, Performance measures) requiring explicit design before execution,
    and provided unified practical guidance for analysis and reporting [s:008][s:016].
  what_moved: Systematic evaluation of 199 simulation studies in Statistics in Medicine Volume 34 identified
    specific design flaws—only 51 of 64 studies targeting estimands explicitly stated what the estimand
    was, and only 27 of 97 parametric studies based parameter values on data—and established reporting
    standards with Monte Carlo standard error estimation [s:013][s:011][s:035][s:029].
one_sentence_insight: Simulation studies are empirical experiments requiring the same design rigor, uncertainty
  quantification, and reporting standards as physical experiments, not ad-hoc computational checks [s:003].
the_trick: Decompose every simulation study into five explicit planning components—Aims, Data-generating
  mechanisms, Estimands, Methods, and Performance measures—before any code is written [s:016]. This forces
  upfront consideration of what quantity is being estimated, which factors interact, and how much simulation
  noise contaminates each performance measure, preventing the silent conflation of methods targeting different
  estimands and the omission of Monte Carlo standard errors.
counterfactual: Without ADEMP structure, researchers continue varying factors one-at-a-time from arbitrary
  base cases, missing interactions and producing incomparable results across studies [s:024][s:027]. They
  also fail to report Monte Carlo standard error, leaving readers unable to distinguish real method differences
  from simulation noise [s:007][s:011].
enabling_conditions:
- True parameter values are known from the data-generating process, enabling direct bias and coverage
  assessment [s:002]
- Computational resources permit factorial or fractional factorial designs across multiple factors [s:024][s:026]
- All compared methods target the same estimand, making performance differences interpretable [s:039]
- Sufficient simulation repetitions are run to yield Monte Carlo standard errors small enough for meaningful
  comparisons [s:011]
problem_structure:
  objects: Statistical estimators, data-generating mechanisms (parametric models or resampling schemes),
    performance measures (bias, empirical standard error, coverage, mean squared error), and simulation
    repetition counts.
  unknown: The finite-sample properties of candidate statistical methods—bias, precision, variance estimation
    accuracy, and robustness to model misspecification—under specified data-generating conditions.
  constraints: Monte Carlo noise from finite simulation repetitions; computational budget limiting full
    factorial exploration; requirement that all compared methods target the same estimand; known ground-truth
    parameter values from the data-generating process.
  objective: Accurate, reproducible, and comparable assessment of method performance across systematically
    varied data-generating scenarios, with quantified simulation uncertainty.
  regime: Finite-sample regime where analytic results are intractable; simulation repetition count determines
    Monte Carlo standard error magnitude.
  invariants: True parameter values are fixed and known from the data-generating mechanism; the estimand
    definition must remain constant across all compared methods; performance measures are computed identically
    across all data-generating scenarios.
failed_attempts:
- approach: Informal simulation as ad-hoc computational check without experimental design principles
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Statisticians treated simulation studies as informal checks rather than formal experiments,
    failing to apply experimental design principles that would be standard for physical experiments, which
    led to uncritical use and interpretation of results [s:003].
  span: s:003
- approach: One-at-a-time factor variation from an arbitrary base case
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Researchers varied factors one-at-a-time from a base case rather than using factorial
    designs, preventing exploration of interactions between factors like sample size and true parameter
    values, and producing results incomparable across studies [s:024][s:027].
  span: s:024
- approach: Omission of Monte Carlo standard error in performance reporting
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Studies failed to report Monte Carlo standard error despite this being essential uncertainty
    from using a finite number of simulation repetitions, leaving readers unable to assess whether observed
    differences between methods were real or just simulation noise [s:007][s:011].
  span: s:007
- approach: Comparing methods that target different estimands without recognition
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: When comparing methods, studies sometimes compared methods targeting different estimands
    without recognizing this, leading to incorrect conclusions about bias because the methods were answering
    different questions [s:039].
  span: s:039
- approach: Subtle errors in data generation using tricks with unintended side effects
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Without structured planning, researchers made subtle errors in data generation, such
    as using tricks that produced unintended side effects in resulting data, corrupting the evaluation
    silently [s:028].
  span: s:028
operator_interface:
  requires:
  - A known data-generating mechanism with ground-truth parameters available for comparison
  - A clearly specified estimand (parameter, hypothesis, or prediction target) before method selection
  - Computational budget sufficient to run multiple repetitions across factor combinations
  produces:
  - Structured simulation study design with explicit ADEMP components (Aims, Data-generating mechanisms,
    Estimands, Methods, Performance measures)
  - Quantified Monte Carlo standard error for all reported performance measures
  - Reproducible and comparable evaluation across multiple methods and data-generating scenarios
  conflicts_with:
  - Computational constraints that make factorial designs infeasible and fractional factorial or validation
    strategies unavailable
  - Methods targeting different estimands compared without postprocessing to ensure comparability
operator_card:
  operator_class: randomized_or_monte_carlo_sampling
  abstract_form: 'Decompose an informal computational evaluation into a structured experimental design
    with explicit aims, data-generating mechanisms, estimands, methods, and performance measures, then
    execute via repeated stochastic sampling with quantified Monte Carlo uncertainty.

    '
  before_state: 'An ad-hoc computational evaluation where factors are varied one-at-a-time from arbitrary
    base cases, no Monte Carlo standard error is reported, estimands are implicit, and results are incomparable
    across studies.

    '
  obstacle: 'Informal simulation studies lack experimental design rigor—practitioners fail to acknowledge
    Monte Carlo uncertainty, vary factors systematically, or define estimands explicitly, leading to uncritical
    interpretation and irreproducible conclusions.

    '
  transformation: 'Impose a five-component planning framework (ADEMP) before execution: (1) state specific
    aims, (2) define data-generating mechanisms with factorial variation of factors, (3) explicitly define
    estimands, (4) select methods targeting the same estimand, (5) list performance measures with Monte
    Carlo standard error estimation. Execute via repeated stochastic sampling across the full factor grid.

    '
  invariant_exploited: 'The law of large numbers guarantees that performance measure estimates converge
    to their population values as simulation repetitions increase, and the Monte Carlo standard error
    (sd/√n_sim) quantifies the residual uncertainty from finite repetitions.

    '
  cost_paid: 'Computational cost of running multiple repetitions across a factorial grid of data-generating
    mechanisms; requires careful bookkeeping of Monte Carlo standard errors for every reported performance
    measure.

    '
  preconditions:
  - A known data-generating mechanism with ground-truth parameters is available
  - The estimand is explicitly definable before method selection
  - Computational resources permit multiple repetitions across factor combinations
  failure_modes:
  - Computational constraints make full factorial designs infeasible and fractional factorial or validation
    strategies unavailable
  - Compared methods target different estimands, making bias comparisons invalid without postprocessing
  - Nonconvergence or separation issues create ambiguity in defining what "the method" is when analysts
    would try alternatives rather than accept failure
sources:
- id: PMC-6492164
  title: Using simulation studies to evaluate statistical methods
  url: https://doi.org/10.1002/sim.8086
solves:
- P-using-simulation-studies-to-evaluate-statistical-methods
uses:
- monte-carlo-standard-error-quantification
- factorial-design-factor-interaction-exploration
breaks_obstacle:
- unstructured-simulation-study-design
depends_on: []
combines_with:
- W2162739315
provenance:
  memory_snapshot_sha: 6d2568f28720
  domain_engineer:
    role: eng-00
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 61.39
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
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
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Simulation studies were widely used but often poorly designed, analyzed, and reported, with practitioners failing to acknowledge Monte Carlo uncertainty or apply experimental design principles, leading to uncritical use and interpretation of results [s:003][s:007].
- **What Changed:** The authors introduced a structured "ADEMP" planning framework (Aims, Data-generating mechanisms, Estimands, Methods, Performance measures) and provided unified practical guidance for execution, analysis, and reporting [s:008][s:016].
- **What Moved:** Systematic evaluation of simulation study quality across 199 articles in Statistics in Medicine Volume 34, identifying specific design flaws and establishing reporting standards with Monte Carlo standard error estimation [s:013][s:011].
- **One-Sentence Insight:** Simulation studies are empirical experiments requiring the same rigor as physical experiments, not ad-hoc computational checks [s:003].
- **The Trick:** Decompose simulation design into five explicit planning components (ADEMP) before execution, forcing consideration of estimands, performance measures, and data-generating mechanisms upfront [s:016].
- **Counterfactual:** Without ADEMP structure, researchers continue varying factors one-at-a-time from arbitrary base cases, missing interactions and producing incomparable results across studies [s:024][s:027].

## 1. What Was the Problem?
Simulation studies are computer experiments using pseudo-random sampling to evaluate statistical methods when analytic results are difficult or impossible to obtain [s:002][s:004]. They are invaluable because "truth" is known from the data-generating process, allowing direct assessment of properties like bias [s:002]. However, despite appearing in 75% of research articles in Statistics in Medicine Volume 34 (199 of 264 articles), simulation studies were frequently poorly designed and reported [s:013]. Practitioners lacked understanding to execute studies with confidence, while others were overconfident and failed to think carefully about design [s:003]. The field failed to follow good practice regarding design, analysis, presentation, and reporting, with few reports acknowledging that Monte Carlo procedures give different results with different random numbers [s:007]. This lack of rigor led to uncritical use and interpretation of simulation studies throughout the statistical literature [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Statisticians treated simulation studies as informal checks rather than formal experiments, failing to apply experimental design principles that would be standard for physical experiments [s:003]. Researchers varied factors one-at-a-time from a "base case" rather than using factorial designs, preventing exploration of interactions between factors like sample size and true parameter values [s:024]. Studies failed to report Monte Carlo standard error, despite this being essential uncertainty from using a finite number of simulation repetitions [s:007][s:011]. The distinction between proof-of-concept studies (showing a method works) and stress tests (identifying where methods fail) was often blurred, with researchers not clarifying their aims [s:019]. When comparing methods, studies sometimes compared methods targeting different estimands without recognizing this, leading to incorrect conclusions about bias [s:039]. Without structured planning, researchers made subtle errors in data generation, such as using tricks that produced unintended side effects in resulting data [s:028].

## 3. What Solution Worked
The authors developed a comprehensive ADEMP framework requiring explicit planning of five components before simulation execution [s:016]. **Aims** must be clearly stated, whether investigating bias, precision, variance estimation, or robustness to misspecification [s:018]. **Data-generating mechanisms** should use factorial designs when feasible, varying factors like sample size and parameter values systematically rather than one-at-a-time [s:024]. **Estimands** must be explicitly defined—whether a parameter, a null hypothesis, a model selection criterion, or a prediction target [s:030][s:032]. **Methods** to be evaluated must be identified, ensuring all serious contenders are included and that they target the same estimand [s:036][s:039]. **Performance measures** must be listed with justification for relevance to the estimand, including bias, empirical standard error, coverage, and Monte Carlo standard error [s:042][s:011]. The framework also provides guidance on coding, tabular/graphical presentation, and reporting standards [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define specific aims** in relation to estimator properties: large- or small-sample bias, precision relative to other methods, variance estimation, or robustness to misspecification [s:018].
2. **Choose data-generating mechanism(s)** based on aims: parametric simulation from known models or resampling from datasets, with factorial variation of factors like sample size and true parameter values [s:022][s:024].
3. **Use factorial designs** when computationally feasible to explore interactions between factors; if infeasible, use fractional factorial designs or validate predictions at unexplored factor combinations [s:024][s:026].
4. **Explicitly define estimands** (parameters of interest) or targets (null hypotheses, model selection, prediction) before choosing methods, ensuring all compared methods target the same estimand [s:030][s:032][s:039].
5. **Select methods** that are serious contenders for the specified estimand, excluding methods already shown to be flawed or targeting different estimands [s:036][s:037][s:039].
6. **List performance measures** with explicit formulae for less-used measures, including bias, empirical standard error, mean squared error, coverage, and Monte Carlo standard error [s:042][s:011].
7. **Estimate and report Monte Carlo standard error** for all performance measures to quantify uncertainty from finite simulation repetitions [s:011].
8. **Structure presentation** using tabular and graphical formats that clearly show results across data-generating mechanisms and performance measures [s:011].
9. **Report using ADEMP structure** to ensure transparency and reproducibility of the simulation study [s:011].

## 5. Concrete Walkthrough / Core Equation
Consider a simple simulation study evaluating bias of an estimator $\hat{\theta}$ for a true parameter $\theta$. The bias is defined as $\text{Bias} = E[\hat{\theta}] - \theta$, estimated empirically as $\overline{\hat{\theta}} - \theta$ where $\overline{\hat{\theta}}$ is the mean across $n_{sim}$ repetitions [s:015][d:toy_check].

```python
# [d:toy_check]
import numpy as np

# True parameter value (known from data-generating mechanism)
theta_true = 2.5

# Simulated estimates from 1000 repetitions (fixed seed for reproducibility)
np.random.seed(42)
theta_hat = np.random.normal(loc=theta_true, scale=0.3, size=1000)

# Calculate empirical bias
empirical_bias = np.mean(theta_hat) - theta_true

# Calculate Monte Carlo standard error of the bias estimate
# SE of mean = sd / sqrt(n_sim)
mc_se = np.std(theta_hat, ddof=1) / np.sqrt(len(theta_hat))

# Verify bias calculation matches manual computation
assert abs(empirical_bias - (np.mean(theta_hat) - theta_true)) < 1e-10
assert abs(mc_se - np.std(theta_hat, ddof=1) / np.sqrt(1000)) < 1e-10
```

The Monte Carlo standard error quantifies uncertainty in the bias estimate due to using a finite number of simulation repetitions [s:011]. Without reporting this, readers cannot assess whether observed bias is practically meaningful or just simulation noise [s:007].

## 6. Verification & Where It Breaks
The review of 199 simulation studies in Statistics in Medicine Volume 34 revealed widespread deficiencies: only 51 of 64 studies targeting estimands explicitly stated what the estimand was [s:035]. Of 97 studies using parametric models, only 27 based parameter values on data, while 69 used no data at all [s:029]. Fully factorial designs were most frequent among multi-factor studies, but none used the fractional factorial or prediction-validation approaches the authors recommend [s:029]. The framework breaks down when computational constraints make factorial designs infeasible and researchers cannot implement fractional factorial designs or validation strategies [s:025][s:026]. It also becomes complex when methods target different estimands, requiring careful postprocessing to ensure comparability [s:039][s:040]. Nonconvergence and separation issues create conceptual problems in defining what "the method" is, since analysts would try alternative models rather than accept failure [s:041]. The approach assumes researchers have knowledge of previous work to identify serious contender methods, which may not hold in emerging areas [s:037].
