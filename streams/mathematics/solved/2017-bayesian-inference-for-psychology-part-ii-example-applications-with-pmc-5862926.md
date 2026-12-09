---
schema_version: '2.1'
id: PMC-5862926
kind: solved_problem
title: 'Bayesian inference for psychology. Part II: Example applications with JASP'
year: 2017
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 39045b6305c9d57c1e17742b9a4b29a5c5b49887a43f8bea79c2ccb98e0d1264
raw_observation:
  what_was_getting_in_the_way: Bayesian hypothesis tests for standard statistical problems—t-tests, ANOVA,
    correlation, regression, contingency tables—had well-developed theoretical foundations but had never
    been implemented in any user-friendly software, making it difficult for researchers to transition
    from Bayesian theory to Bayesian practice [s:002][s:004].
  what_changed: The authors developed JASP, an open-source, cross-platform graphical software package
    that implements Bayesian hypothesis tests for standard statistical problems through a drag-and-drop
    GUI, with default priors that users can modify [s:005][s:008].
  what_moved: Researchers can now obtain Bayes factors, posterior distributions, credible intervals, proportion
    wheels, robustness checks, and sequential analyses for standard tests without writing code or learning
    statistical programming, verified across five concrete examples including BF₁₀ = 6.33 for the presidents
    correlation and BF₀₁ = 3.71 for the kitchen roll replication [s:005][s:019][s:011][s:036].
one_sentence_insight: The bottleneck was never Bayesian theory itself but the absence of accessible software
  to run standard Bayesian tests on everyday data.
the_trick: Build a GUI that wraps existing, already-validated R packages (BayesFactor, conting) into drag-and-drop
  panels with dynamically updated output, sensible default priors, and progressive disclosure of options.
  This eliminates the programming barrier without reinventing any statistical machinery—the inferential
  engine delegates to proven R implementations while the C++/HTML/JavaScript front-end handles usability.
counterfactual: Without JASP, researchers would continue relying solely on classical p-value inference,
  unable to quantify evidence for the null hypothesis or monitor evidence as data accumulate. The gap
  between published Bayesian formulas and a point-and-click interface would remain unclosed, leaving few
  researchers enticed to learn Bayesian inference and few teachers enticed to teach it [s:003][s:004].
enabling_conditions:
- Existing validated R packages (BayesFactor by Morey & Rouder, conting by Overstall & King) already implemented
  the core Bayesian computations [s:009][s:014]
- A cross-platform GUI framework (C++, HTML, JavaScript) capable of dynamically updating output in response
  to user input [s:009]
- Sensible default priors (Cauchy width r = 0.707 for t-tests, uniform for correlations) that work out
  of the box but remain user-modifiable [s:032][s:024]
- Familiar SPSS-like interaction paradigm so researchers face no new learning curve for the interface
  itself [s:005]
problem_structure:
  objects: Standard statistical hypothesis tests (t-tests, ANOVA, correlation, regression, contingency
    tables, binomial tests) each paired with a Bayesian hypothesis-testing formulation (Bayes factor,
    posterior distribution, credible interval).
  unknown: The Bayes factor (BF₁₀ or its inverse BF₀₁) quantifying relative evidence for null versus alternative
    hypothesis, along with posterior distributions and robustness of the evidence to prior specification.
  constraints: Prior distributions must be specified (default Cauchy or uniform); the Cauchy prior width
    r is a subjective choice that materially affects the Bayes factor; the prior location under H₁ is
    fixed at δ = 0, limiting flexibility [s:032].
  objective: Deliver accurate, reproducible Bayes factors and posterior summaries for standard tests through
    an accessible GUI, verified against published results from Part I of the tutorial series.
  regime: Standard sample sizes encountered in psychological experiments (tens to hundreds of participants);
    finite-sample Bayesian inference with conjugate or near-conjugate priors; no asymptotic approximations
    required.
  invariants: The proportion wheel identity proportion = BF₁₀ / (1 + BF₁₀) maps any positive Bayes factor
    to a unique point in (0, 1); the Savage-Dickey density ratio provides a consistent method for computing
    Bayes factors in nested models; the sequential Bayes factor updates monotonically as data accumulate
    under a fixed prior.
failed_attempts:
- approach: Direct programming of Bayesian analyses in R or another statistical language by individual
    researchers
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Most psychologists and students were neither trained nor motivated to program Bayesian
    analyses themselves, creating a wall between published Bayesian formulas and actual practice [s:004].
  span: s:004
- approach: Reliance on classical p-value inference as the default analytical framework
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Classical p-value testing cannot quantify evidence for the null hypothesis, cannot update
    evidence as data accumulate, and draws conclusions about hypothetical replications rather than the
    specific case under consideration [s:003].
  span: s:003
- approach: Teaching Bayesian inference without accompanying accessible software tools
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Without software, few researchers feel enticed to learn Bayesian inference and few teachers
    feel enticed to teach it, leaving the gap between Bayesian theory and Bayesian practice wide [s:004].
  span: s:004
operator_interface:
  requires:
  - A well-defined hypothesis pair (H₀ vs H₁) with a known likelihood model for the data
  - A pre-existing validated computational backend (e.g., R package) implementing the target statistical
    tests
  - A default or user-specified prior distribution over the nuisance/alternative parameter space
  produces:
  - A Bayes factor (BF₁₀ or BF₀₁) quantifying relative evidence for each hypothesis
  - A proportion-wheel visual mapping BF to [0,1] via p = BF/(1+BF)
  - Posterior distributions, credible intervals, and robustness curves over prior-width variation
  - Sequential evidence trajectories as data accumulate
  conflicts_with:
  - When the prior width r is set too small, H₀ and H₁ become nearly indistinguishable and evidence cannot
    accumulate in either direction
  - When the prior location under H₁ is fixed at a single point (e.g., δ=0), researchers needing a shifted
    alternative cannot use the operator without backend modification
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Wrap a validated computational backend into a unified interactive interface with sensible
    defaults, progressive disclosure, and dynamically updated output, thereby reducing the adoption barrier
    from "write custom code" to "select from menu."

    '
  before_state: 'A set of well-theorized analytical methods (closed-form or algorithmic solutions to hypothesis-testing
    problems) exists in the literature but is accessible only to practitioners who can implement each
    method from scratch in a programming language. No single entry point connects a user with a data matrix
    and a hypothesis pair to a computed answer.

    '
  obstacle: 'The gap between published formulas and point-and-click usability: each method requires bespoke
    coding, prior specification, and output formatting, creating a combinatorial implementation burden
    that blocks non-programmer adoption even when the theory is mature.

    '
  transformation: '(1) Identify a validated computational backend that already implements the target methods.
    (2) Expose each method as a parameterized panel in a GUI, binding inputs (data columns, hypothesis
    type, prior parameters) to backend calls. (3) Supply domain-informed default priors so that a user
    can obtain a result with zero configuration. (4) Render output (test statistics, visual summaries,
    robustness curves) dynamically as options change. (5) Provide progressive-disclosure controls for
    advanced overrides.

    '
  invariant_exploited: 'The mathematical correctness of each method is already established in the backend;
    the interface layer is a pure composition/adapter that does not alter the underlying computation,
    so correctness is inherited without re-verification.

    '
  cost_paid: 'Engineering cost of building and maintaining the interface layer; loss of flexibility for
    users who need methods not yet wrapped; dependence on the backend remaining stable and correct; default
    priors encode a normative choice that may mislead users who never inspect them.

    '
  preconditions:
  - A validated computational backend implementing the target statistical methods exists and is callable
    programmatically
  - The target methods have canonical default parameter values (priors, test types) that serve as sensible
    starting points
  - The user population shares a common data format (e.g., tabular variables) that the GUI can parse
  failure_modes:
  - If the backend package is deprecated or produces different results across versions, the GUI silently
    propagates errors
  - If a user's problem falls outside the pre-wrapped set of methods, the interface provides no escape
    hatch without returning to code
  - Default priors may encode a normative choice (e.g., r=0.707) that materially affects conclusions;
    users who never override defaults may over-trust a subjective parameterization
sources:
- id: PMC-5862926
  title: 'Bayesian inference for psychology. Part II: Example applications with JASP'
  url: https://doi.org/10.3758/s13423-017-1323-7
solves:
- P-bayesian-inference-for-psychology-part-ii-example-applic
uses:
- bayesian-posterior-updating-over-world-models
breaks_obstacle:
- inaccessible-bayesian-inference-for-standard-tests
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b73710700fd5
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 62.3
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
    exec_on: eng-03
    box: BoxA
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
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Bayesian hypothesis tests for standard statistical problems—t-tests, ANOVA, correlation, regression, contingency tables—had not been implemented in any user-friendly software, making it difficult for researchers to transition from Bayesian theory to Bayesian practice [s:002][s:004].
- **What Changed:** The authors developed JASP, an open-source, cross-platform graphical software package that implements Bayesian hypothesis tests for standard statistical problems through a drag-and-drop GUI, with default priors that users can modify [s:005][s:008].
- **What Moved:** Researchers can now obtain Bayes factors, posterior distributions, credible intervals, proportion wheels, robustness checks, and sequential analyses for standard tests without writing code or learning statistical programming [s:005][s:019].
- **One-Sentence Insight:** The bottleneck was never Bayesian theory itself but the absence of accessible software to run standard Bayesian tests on everyday data [s:004].
- **The Trick:** Build a GUI that wraps existing R packages (BayesFactor, conting) into drag-and-drop panels with dynamically updated output, default priors, and progressive disclosure [s:008][s:009].
- **Counterfactual:** Without JASP, researchers would continue relying solely on classical p-value inference, unable to quantify evidence for the null hypothesis or monitor evidence as data accumulate [s:003][s:004].

## 1. What Was the Problem?

Bayesian hypothesis testing offers concrete advantages over classical p-value testing: the ability to quantify evidence for both null and alternative hypotheses, to update evidence as data come in, and to draw conclusions about the specific case under consideration rather than averaging across hypothetical replications [s:003]. Despite these advantages, Bayesian tests are reported relatively rarely in psychology research [s:002]. The core problem is not theoretical but practical: for standard statistical problems that confront psychologists in almost every experiment—the t-test, ANOVA, correlation, regression, and contingency tables—Bayesian hypothesis tests had not been implemented in any software, let alone user-friendly software [s:002][s:004]. Without software, few researchers feel enticed to learn Bayesian inference and few teachers feel enticed to teach it [s:004]. The gap between Bayesian theory and Bayesian practice remained wide, blocking widespread adoption of methods that yield intuitive and rational conclusions within a flexible framework of information updating [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was purely one of implementation accessibility, not statistical theory. Bayesian hypothesis tests for standard problems (t-tests, ANOVA, correlation, contingency tables) had well-developed theoretical foundations—Jeffreys's Cauchy prior tests, Rouder et al.'s default Bayes factors, Ly et al.'s correlation tests—but these had never been packaged into software that a typical researcher could use [s:002][s:014]. Researchers who wanted Bayesian answers to standard questions faced a wall: they would need to program the analyses themselves in R or another language, which most psychologists and students were neither trained nor motivated to do [s:004]. The authors note that both pragmatic researchers (who prefer reporting classical and Bayesian results together) and hardcore Bayesian advocates face the same hurdle: the difficulty in transitioning from Bayesian theory to Bayesian practice [s:004]. This is not a mathematical impossibility but an engineering and usability gap—no one had built the bridge from published Bayesian formulas to a point-and-click interface [s:004][s:005].

## 3. What Solution Worked

The authors developed JASP, an open-source, cross-platform statistical software program with a graphical user interface that allows users to conduct both classical and Bayesian analyses by dragging and dropping variables into analysis panels [s:005]. The GUI is familiar to users of SPSS and was programmed in C++, HTML, and JavaScript, with the inferential engine based on R and specifically the BayesFactor package (Morey & Rouder) and the conting package (Overstall & King) [s:009]. JASP comes with default priors on parameters that can be changed when desired, and output is dynamically updated as the user selects input options [s:005][s:008]. The software implements Bayesian versions of t-tests, ANOVA, correlation, regression, contingency tables, binomial tests, and more, with key references for each implementation grounded in published statistical work [s:014][s:015]. Output includes Bayes factors (BF₁₀ and its inverse), proportion wheels visualizing evidence strength, posterior distributions, credible intervals, and Savage-Dickey density ratio plots [s:016][s:017][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Wrap existing R packages into a GUI.** The inferential engine uses R and the BayesFactor package for Bayesian t-tests, correlations, and ANOVA, and the conting package for contingency tables, so the statistical machinery was already validated [s:009][s:014].
2. **Provide default priors with user override.** For the Bayesian t-test, JASP uses a Cauchy prior centered on 0 with width r = 0.707 (the BayesFactor default), which users can adjust; for correlation, the default is a uniform prior from −1 to 1 (Jeffreys's proposal) [s:032][s:024].
3. **Output Bayes factors with proportion wheels.** The proportion wheel transforms BF₁₀ to the 0–1 interval (e.g., BF₁₀ = 6.33 → proportion 6.33/7.33 ≈ 0.86) and plots it as a circular area, giving an intuitive visual impression of evidence strength [s:020].
4. **Enable robustness checks on prior width.** Users can tick a box to see how the Bayes factor changes as the Cauchy prior width r varies from 0 to "ultrawide," quantifying the evidential impact of prior specification [s:041].
5. **Enable sequential analysis.** Users can monitor the Bayes factor as data accumulate, visualizing the evidential flow—demonstrated in the kitchen roll replication where the preregistered stopping criterion (BF₀₊ > 10) was crossed at about 55 participants [s:042].
6. **Support order-restricted hypotheses.** Users can specify directional hypotheses (e.g., "Group one > Group two"), which increases evidence in the predicted direction: in the kitchen roll example, the Bayes factor rose from 3.71 (two-sided) to 7.74 (one-sided in the observed direction) [s:038].

## 5. Concrete Walkthrough / Core Equation

The proportion wheel transforms a Bayes factor into a visual proportion on [0, 1] using the formula: proportion = BF₁₀ / (1 + BF₁₀). For BF₁₀ = 6.33, this gives 6.33 / 7.33 ≈ 0.86, meaning 86% of the circle is red (support for H₁) and 14% is white (support for H₀) [s:020]. For BF₁₀ = 3, the proportion is 3/4 = 0.75, leaving 25% white area for the null [s:022]. Below is a deterministic check of this identity:

```python
# [d:toy_check]
import numpy as np

def bf_to_proportion(bf10):
    """Transform Bayes factor to proportion on [0,1] for the proportion wheel."""
    return bf10 / (1.0 + bf10)

# Presidents example: BF10 = 6.33
p_presidents = bf_to_proportion(6.33)
assert abs(p_presidents - 6.33 / 7.33) < 1e-10, f"Expected ~0.8636, got {p_presidents}"

# Figure 3 example: BF10 = 3
p_three = bf_to_proportion(3.0)
assert abs(p_three - 0.75) < 1e-10, f"Expected 0.75, got {p_three}"

# Kitchen roll two-sided: BF10 = 0.27 (BF01 = 3.71)
bf10_kitchen = 1.0 / 3.71
p_kitchen = bf_to_proportion(bf10_kitchen)
assert abs(p_kitchen - (1/3.71) / (1 + 1/3.71)) < 1e-10

# Edge case: BF10 = 1 (no evidence)
p_null = bf_to_proportion(1.0)
assert abs(p_null - 0.5) < 1e-10, f"Expected 0.5, got {p_null}"

# Verify proportion is always in (0, 1) for positive BF
for bf in [0.01, 0.1, 1, 10, 100, 1e6]:
    p = bf_to_proportion(bf)
    assert 0 < p < 1, f"Proportion {p} out of range for BF={bf}"

print("All proportion wheel identity checks passed.")
```

## 6. Verification & Where It Breaks

The authors demonstrate the software through five concrete examples with real data, verifying that JASP reproduces published Bayesian results: the presidents correlation yields BF₁₀ = 6.33 (two-sided) matching Part I [s:011], and the kitchen roll replication yields BF₀₁ = 3.71 (two-sided) and BF₀₊ = 7.74 (one-sided) [s:036][s:038]. Robustness checks confirm that over a wide range of plausible Cauchy prior widths (r = 0 to ultrawide), the data provide moderate to strong evidence in favor of the null hypothesis, with BF₀₊ ranging from 7.73 (r = 0.707) to 15.04 (ultrawide) [s:041]. The sequential analysis reveals that the original replication team did not adhere to their preregistered stopping rule: the Bayes factor crossed BF₀₊ > 10 at about 55 participants but data collection continued [s:042]. Where the approach breaks: the Cauchy prior width r is a subjective choice that materially affects the Bayes factor, and the authors acknowledge that reducing r too much makes H₀ and H₁ resemble each other, making it difficult to obtain compelling evidence either way [s:032]. The software currently fixes the prior location under H₁ at δ = 0, limiting flexibility for researchers who wish to shift the prior away from zero [s:032].
