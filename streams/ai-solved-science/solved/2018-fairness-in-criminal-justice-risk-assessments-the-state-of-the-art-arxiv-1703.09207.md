---
schema_version: '2.1'
id: ARXIV-1703.09207
kind: solved_problem
title: 'Fairness in Criminal Justice Risk Assessments: The State of the Art'
year: 2018
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4e0eceba39c48576ca3e441c91efbda1c81848fd9a8ba3e9fdb3e4f4b44ceb51
one_sentence_insight: At least six formally defined kinds of fairness in criminal
  justice risk assessments are mathematically incompatible with each other and with
  accuracy, making simultaneous maximization impossible except in trivial cases.
the_trick: Decompose fairness into six formally defined criteria (base rate, prediction
  distribution, overall procedure error, conditional procedure error, conditional
  use error, cost ratio) grounded in a 2×2 confusion table, then demonstrate through
  hypothetical tables that changing only the base rate across protected groups while
  holding false positive and false negative rates constant forces divergent cost ratios,
  prediction distributions, and error proportions. This makes the incompatibility
  arithmetically visible rather than rhetorical.
counterfactual: Without formal decomposition into confusion-table metrics, fairness
  debates remain rhetorical exercises where rhetoric substitutes for careful analysis
  and few minds are changed, because participants lack shared definitions to reason
  about tradeoffs.
enabling_conditions:
- A 2×2 confusion table framework that reduces all fairness notions to arithmetic
  on four cell counts
- Availability of base rate differences across legally protected groups as the key
  complicating factor
- Existence of formal statistical and computer science definitions of fairness that
  can be translated to the criminal justice context
- Ability to construct hypothetical tables that isolate the effect of base rate changes
  while holding other metrics constant
problem_structure:
  objects: A 2×2 confusion table cross-tabulating actual outcome Y (failure/success)
    by predicted outcome Ŷ (failure/success) with cell counts a, b, c, d, plus a joint
    probability distribution P(Y, L, S) where L are legitimate predictors and S are
    protected attributes.
  unknown: Whether a single classification procedure can simultaneously satisfy all
    six fairness criteria (calibration, false positive rate parity, false negative
    rate parity, prediction distribution parity, cost ratio parity, overall error
    parity) across groups with different base rates.
  constraints: Base rates of actual outcomes differ across legally protected groups;
    false positive and false negative rates are conditional on actual outcome; the
    true response surface f(L,S) is unobservable and fitted values ŷ are almost certainly
    biased estimates; each observation is assumed randomly realized from a single
    distribution which may not hold for real criminal justice data.
  objective: Prove that except in trivial cases it is impossible to maximize accuracy
    and fairness simultaneously, and impossible to satisfy all kinds of fairness at
    once, by demonstrating arithmetic tradeoffs among the six criteria.
  regime: Finite-population regime with fixed base rates per group; the framework
    operates on observed or hypothetical confusion tables rather than asymptotic limits,
    though the bias in fitted values from algorithms like decision tree ensembles
    introduces regime-dependent breakdowns.
  invariants: The confusion table cell counts a, b, c, d fully determine all six fairness
    metrics; changing the base rate while holding false positive and false negative
    rates fixed necessarily changes cost ratios, prediction distributions, and conditional
    use errors across groups.
failed_attempts:
- approach: Rhetorical fairness debates without formal definitions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Discussions lacked conceptual precision, with rhetoric substituting
    for careful analysis, making it impossible to reconcile competing claims or develop
    remedies because participants had no shared formal definitions of what fairness
    means in each contested sense.
  span: s:001
- approach: Attempting to maximize accuracy and fairness simultaneously without acknowledging
    incompatibility
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Except in trivial cases it is impossible to maximize accuracy and
    fairness at the same time, and impossible simultaneously to satisfy all kinds
    of fairness, yet prior approaches did not recognize these mathematical incompatibilities
    as structural constraints.
  span: s:002
- approach: Removing protected attributes from risk assessment predictors to avoid
    unfairness
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Even without direct indicators of protected group membership, associations
    between risk assessment measures and legitimate predictors can bake in unfairness,
    because an offender's prior criminal record carries forward earlier unjust treatment
    by criminal justice actors and other social institutions.
  span: s:004
- approach: Translating formal statistical definitions of fairness into philosophical
    or jurisprudential notions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The multidisciplinary conversation between formal fairness definitions
    and jurisprudential notions was just beginning, and the authors explicitly avoided
    this translation due to lack of expertise in philosophy and law, leaving a gap
    between mathematical precision and normative applicability.
  span: s:009
operator_interface:
  requires:
  - A binary classification task with a well-defined 2×2 confusion table (actual outcome
    × predicted outcome) partitionable by at least one protected attribute
  - Known or estimable base rates (prior outcome probabilities) for each protected
    group
  - A fitted prediction function Ŷ = h(L, S) producing discrete predictions from legitimate
    predictors L and protected attributes S
  produces:
  - A set of formally defined, mutually exclusive fairness metrics (false positive
    rate, false negative rate, prediction distribution, cost ratio, conditional use
    error) computable from the confusion table
  - Proof-of-impossibility demonstrations showing that satisfying any two of these
    metrics generally violates at least one other when base rates differ across groups
  conflicts_with:
  - When the joint distribution P(Y, L, S) is non-stationary (e.g., statutes, judge
    composition, or enforcement practices shift), the single-distribution assumption
    underlying the confusion-table decomposition breaks down
  - When the fitted response surface ŷ is a biased estimate of the true response surface
    f(L, S) due to greedy fitting or regularization, the arithmetic identities among
    fairness metrics no longer reflect the underlying generative process
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Decompose a monolithic normative concept ("fairness") into a finite
    set of formally defined, mutually exclusive quantitative criteria derived from
    a 2×2 confusion table, then demonstrate through arithmetic identities that these
    criteria are generally incompatible when base rates differ across subpopulations,
    reducing an intractable philosophical debate to a tractable multi-objective tradeoff
    analysis.

    '
  before_state: 'A contested normative judgment about whether a binary classification
    procedure treats subpopulations equitably, with no shared formal vocabulary, no
    agreed-upon metrics, and no way to adjudicate competing claims.

    '
  obstacle: 'Multiple legitimate fairness criteria (equal false positive rate, equal
    false negative rate, equal prediction distribution, equal cost ratio) are simultaneously
    satisfiable only in trivial cases where base rates are identical across groups;
    without formal definitions, debates remain rhetorical and unresolvable.

    '
  transformation: '(1) Construct a 2×2 confusion table per subpopulations from actual
    outcome Y and predicted outcome Ŷ. (2) Extract six canonical metrics (base rate,
    prediction distribution, overall error, false negative rate, false positive rate,
    cost ratio) as functions of the four cell counts. (3) Show algebraically that
    holding any subset of these metrics constant across groups while varying base
    rates forces violation of at least one remaining metric, thereby proving incompatibility
    and mapping the Pareto frontier of achievable fairness-accuracy tradeoffs.

    '
  invariant_exploited: 'The arithmetic identity linking cell counts: given fixed false
    positive rate c/(c+d) and false negative rate b/(a+b), the cost ratio b/c and
    prediction distribution (a+c)/(a+b+c+d) are fully determined by the base rate
    (a+b)/(a+b+c+d); therefore varying the base rate necessarily shifts these downstream
    metrics, making simultaneous satisfaction of all criteria impossible except at
    trivial base-rate equality.

    '
  cost_paid: 'The decomposition is exhaustive but not constructive: it proves impossibility
    of simultaneous satisfaction but does not identify which criterion to prioritize,
    leaving the normative choice (which fairness notion to enforce) outside the formal
    framework. Additionally, the single-distribution assumption P(Y, L, S) may not
    hold for real data subject to institutional or temporal drift.

    '
  preconditions:
  - A binary outcome with a well-defined positive (failure) and negative (success)
    class
  - At least one protected attribute partitioning the population into subgroups with
    potentially different base rates
  - A deterministic or probabilistic binary classifier producing predictions Ŷ ∈ {0,
    1}
  - Sufficient sample size per subgroup for confusion-table cell counts to be stable
    estimates
  failure_modes:
  - When base rates are identical across all subpopulations, all fairness criteria
    are simultaneously satisfiable and the impossibility result is vacuous
  - When the fitted model ŷ is a biased estimator of the true response surface f(L,
    S) (e.g., due to greedy tree fitting or regularization), the confusion-table arithmetic
    reflects model artifacts rather than ground-truth fairness properties
  - When the underlying data-generating process is non-stationary (statutes, enforcement
    practices, or population composition shift over time), the assumption of a single
    joint distribution P(Y, L, S) is violated and the decomposition loses interpretive
    validity
  - When the outcome is multi-class or continuous, the 2×2 confusion table must be
    extended, and the clean incompatibility identities no longer hold in the same
    form
sources:
- id: ARXIV-1703.09207
  title: 'Fairness in Criminal Justice Risk Assessments: The State of the Art'
  url: https://doi.org/10.1177/0049124118782533
solves:
- P-fairness-in-criminal-justice-risk-assessments-the-state-
uses:
- confusion_table_decomposition
- base_rate_conditioning
breaks_obstacle:
- fairness_rhetoric_without_formal_definitions
- incompatible_fairness_criteria_tradeoff
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f665b61ce90e
  domain_engineer:
    role: eng-02
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 64.17
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-10
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** There are at least six kinds of fairness in criminal justice risk assessments, some of which are mathematically incompatible with one another and with accuracy, making it impossible to maximize both accuracy and fairness simultaneously except in trivial cases [s:001][s:002].
- **The Trick:** Decompose fairness into formally defined, mutually exclusive criteria grounded in a 2×2 confusion table, then demonstrate through hypothetical tables that changing only the base rate across protected groups forces tradeoffs among false positive rates, false negative rates, prediction distributions, and cost ratios [s:010][s:016][s:018][s:024].
- **Counterfactual:** Without this formal decomposition, debates about fairness in risk assessments remain rhetorical exercises where rhetoric substitutes for careful analysis and few minds are changed [s:001][s:006].

## 1. What Was the Problem?

Discussions of fairness in criminal justice risk assessments lacked conceptual precision, with rhetoric too often substituting for careful analysis [s:001]. Risk assessments derived from machine learning and conventional methods raised intense scrutiny from media, government agencies, foundations, and academics [s:003][s:004]. Even when direct indicators of protected group membership such as race and gender are not included as predictors, associations between these measures and legitimate predictors can "bake in" unfairness [s:004]. An offender's prior criminal record, for example, can carry forward earlier unjust treatment not just by criminal justice actors but by an array of other social institutions [s:004]. Critics argued that punishment profiling exacerbates disparities because risk assessments include many race-correlated variables, sending the toxic message that the state considers certain groups dangerous based on their identity [s:005]. On normative grounds these concerns can be broadly legitimate, but without far more conceptual precision it is difficult to reconcile competing claims and develop appropriate remedies [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was that different kinds of fairness can conflict with one another and with accuracy, yet discussions typically lacked formal definitions [s:001][s:007]. Except in trivial cases, it is impossible to maximize accuracy and fairness at the same time, and impossible simultaneously to satisfy all kinds of fairness [s:002]. A major complication is different base rates across different legally protected groups [s:002]. Prior debates became rhetorical exercises where few minds were changed because participants lacked shared formal definitions [s:006]. The perspectives needed were found primarily in statistics and computer science because those disciplines are the source of modern risk assessment tools used to inform criminal justice decisions [s:008]. No effort had been made to translate formal definitions of fairness into philosophical or jurisprudential notions because that multidisciplinary conversation was just beginning [s:009].

## 3. What Solution Worked

The solution was to provide an integrated examination drawing on existing literatures in criminology, computer science, and statistics to formally define at least six kinds of fairness using a 2×2 confusion table structure [s:001][s:008]. The approach introduced precise definitions for base rate, prediction distribution, overall procedure error, conditional procedure error (false negative rate and false positive rate), conditional use error, and cost ratio [s:013][s:014][s:015][s:016]. Through three hypothetical confusion tables comparing women and men on parole outcomes, the paper demonstrated how changing only the base rate while holding false negative and false positive rates constant still produces different prediction error proportions, different prediction distributions, and different cost ratios across groups [s:016][s:018][s:024]. The paper then showed that tuning classification procedures to correct for one kind of unfairness inevitably creates tradeoffs with other kinds of fairness [s:025][s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Establish the confusion table framework:** Define a 2×2 cross-tabulation of actual outcome Y by predicted outcome Ŷ with cell counts a, b, c, d, where "failure" is a positive and "success" is a negative [s:010][s:011][s:012].

2. **Extract key metrics from the table:** Compute base rate (a+b)/(a+b+c+d), prediction distribution (a+c)/(a+b+c+d), overall procedure error (b+c)/(a+b+c+d), false negative rate b/(a+b), false positive rate c/(c+d), conditional use error c/(a+c) and b/(b+d), and cost ratio b/c or c/b [s:013][s:014][s:015][s:016].

3. **Demonstrate base rate effects with hypothetical tables:** Table 2 shows women with success base rate .50, cost ratio 1:1, and false negative/positive rates of .40 [s:016][s:017][s:018]. Table 3 shows men with success base rate .33 (changed by multiplying top row by 2.0), same false negative/positive rates of .40, but cost ratio 2:1 and different prediction distributions [s:018][s:019][s:020][s:024].

4. **Show incompatible fairness tradeoffs:** When comparing Tables 2 and 3, failure prediction error drops from .40 to .25 for men while success prediction error increases from .40 to .57, creating disparate prediction errors by gender [s:021]. The proportion of men predicted to succeed (.47) substantially overestimates the actual proportion (.33), sacrificing a kind of accuracy [s:023].

5. **Demonstrate tuning tradeoffs:** Table 4 shows men tuned to achieve cost ratio 1:1 and prediction distribution matching base rate, but this reduces false negative rate for men to .20 from .40, making the algorithm perform better for men on that measure [s:025][s:026][s:027].

6. **Formalize the population model:** Define joint probability distribution P(Y,L,S) where Y is outcome, L includes legitimate predictors, S includes protected predictors, with true response surface f(L,S) = E(Y|L,S) and fitted values Ŷ from fitting procedure h(L,S) [s:032][s:033][s:034][s:035].

## 5. Concrete Walkthrough / Core Equation

Consider the hypothetical parole scenario from Tables 2 and 3 where we verify the cost ratio calculation and prediction error proportions [d:toy_check]. For women (Table 2): 1000 total, 500 succeed, 500 fail, with false negative rate .40 and false positive rate .40, giving cost ratio 200/200 = 1:1 [s:016][s:017][s:018]. For men (Table 3): 1500 total, 500 succeed, 1000 fail, with same false negative/positive rates .40, but cost ratio 400/200 = 2:1 [s:018][s:019][s:024]. The key identity is that cost ratio = (false negatives)/(false positives) = b/c, and when base rates differ but false negative/positive rates are equal, cost ratios diverge [s:016][s:024].

```python
# [d:toy_check]
import numpy as np

# Table 2: Women - 1000 total, 500 succeed, 500 fail
# False negative rate = 0.40, False positive rate = 0.40
women_fail = 500
women_succeed = 500
women_fn_rate = 0.40
women_fp_rate = 0.40

# Calculate cell counts for women
women_a = women_fail * (1 - women_fn_rate)  # True positives (fail predicted as fail)
women_b = women_fail * women_fn_rate  # False negatives (fail predicted as succeed)
women_c = women_succeed * women_fp_rate  # False positives (succeed predicted as fail)
women_d = women_succeed * (1 - women_fp_rate)  # True negatives (succeed predicted as succeed)

# Table 3: Men - 1500 total, 500 succeed, 1000 fail
# Same false negative/positive rates
men_fail = 1000
men_succeed = 500
men_fn_rate = 0.40
men_fp_rate = 0.40

men_a = men_fail * (1 - men_fn_rate)
men_b = men_fail * men_fn_rate
men_c = men_succeed * men_fp_rate
men_d = men_succeed * (1 - men_fp_rate)

# Verify cost ratios
women_cost_ratio = women_b / women_c
men_cost_ratio = men_b / men_c

# Verify: women cost ratio = 1:1, men cost ratio = 2:1
assert np.isclose(women_cost_ratio, 1.0), f"Women cost ratio should be 1:1, got {women_cost_ratio}"
assert np.isclose(men_cost_ratio, 2.0), f"Men cost ratio should be 2:1, got {men_cost_ratio}"

# Verify base rates
women_base_rate = women_succeed / (women_fail + women_succeed)
men_base_rate = men_succeed / (men_fail + men_succeed)

assert np.isclose(women_base_rate, 0.50), f"Women base rate should be 0.50, got {women_base_rate}"
assert np.isclose(men_base_rate, 0.33, atol=0.01), f"Men base rate should be ~0.33, got {men_base_rate}"
```

## 6. Verification & Where It Breaks

The paper's formal framework successfully demonstrates that different kinds of fairness are mathematically incompatible, verified through precise calculations of false positive rates, false negative rates, prediction distributions, and cost ratios across hypothetical confusion tables [s:016][s:018][s:024][s:027]. The approach works because it grounds fairness discussions in arithmetically-based notation that facilitates accessibility [s:042]. However, the framework breaks down when attempting to translate formal definitions into philosophical or jurisprudential notions, which the authors explicitly avoid due to lack of expertise and because that multidisciplinary conversation is just beginning [s:009]. The joint probability distribution P(Y,L,S) assumes each observation is randomly realized from a single distribution, which may not make sense for real data without substantive knowledge about how data were actually produced [s:031][s:037][s:039]. For example, one would need to argue that for a given year there were no meaningful changes in governing statutes, composition of judges, mix of felons, and practices of police, prosecutors, and defense attorneys [s:039]. Additionally, fitted values ŷ from fitting procedure h(L,S) will almost certainly be a biased estimate of the true response surface f(L,S), and algorithms themselves will rarely provide even asymptotically unbiased estimates due to technical reasons like greedy fitting procedures in decision tree ensembles [s:036].
