---
schema_version: '2.1'
id: PMC-4448847
kind: solved_problem
title: An investigation of the false discovery rate and the misinterpretation of p -values
year: 2014
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: a67bb1ea0541b4cdb5da9649ea5716a2851e576d5545a9de2d2aa6cf09c901d6
raw_observation:
  what_was_getting_in_the_way: The standard teaching approach—stressing the formal definition of a p-value
    while warning against its misinterpretation—had been "an abysmal failure," leaving researchers to
    conflate the 5% false-positive rate under the null with the probability that a significant result
    is actually real [s:003].
  what_changed: The author drew an explicit structural analogy between diagnostic screening tests and
    significance tests, then built tree diagrams and ran 100,000 simulated t-tests to compute the actual
    false discovery rate (FDR) conditional on a positive result [s:007] [s:026].
  what_moved: The demonstrated FDR at p=0.05 with 10% prevalence of real effects and 80% power is 36%,
    not 5%—and drops further with underpowered studies [s:024] [s:035].
one_sentence_insight: A p-value of 0.05 tells you nothing about the probability your discovery is real;
  you must also know the prevalence of true effects and the test's power to compute the false discovery
  rate [s:006]
the_trick: Apply the same conditional-probability tree-diagram logic used for diagnostic screening (prevalence,
  sensitivity, specificity) to significance testing (prevalence of real effects, power, α), yielding a
  concrete FDR number [s:007] [s:010]. The key move is recognizing that a p-value answers "how surprising
  is this result if nothing is happening?" but the question researchers actually need answered is "how
  likely is this result to be wrong given what I observed?"—and bridging those two requires knowing how
  often real effects exist and how often the test catches them.
counterfactual: Without this framing, researchers continue to interpret p=0.05 as a 5% chance of being
  wrong, when in reality they are wrong at least 30% of the time and most of the time in underpowered
  experiments [s:002]. The irreproducibility crisis persists because the gap between what p-values measure
  and what researchers believe they measure remains unbridged.
enabling_conditions:
- A known or estimable prevalence of real effects among all tests performed in a field
- A known or calculable test power (probability of detecting a real effect when one exists)
- A fixed significance threshold α (e.g., 0.05) with well-defined false-positive rate under the null
- Ability to simulate or analytically compute conditional probabilities via tree diagrams or Monte Carlo
  methods
problem_structure:
  objects: Hypothesis tests producing p-values, each test being either a true-null (no real effect) or
    true-alternative (real effect exists); a population of tests with a mixture proportion (prevalence)
    of real effects.
  unknown: The false discovery rate (FDR)—the conditional probability that a test with p ≤ α is actually
    a false positive, given the prevalence of real effects and the test's power.
  constraints: The p-value is defined only under the null hypothesis; it carries no information about
    the probability of the null being true. Computing FDR requires three independent quantities (prevalence,
    power, α) that are not jointly determined by the p-value alone. Test assumptions (normality, proper
    randomization) must hold for the model to be exact [s:014] [s:018].
  objective: Compute or bound the FDR as a function of prevalence, power, and α, demonstrating that FDR
    can far exceed α and is highly sensitive to prevalence and power.
  regime: Finite-sample regime with normally distributed data; the analysis holds exactly when t-test
    assumptions are perfectly met and becomes approximate (worse) under real-world violations [s:018].
  invariants: Under the null, p-values are uniformly distributed on [0,1] regardless of sample size [s:028]
    [s:029]; the false-positive rate under the null is always exactly α regardless of prevalence or power.
failed_attempts:
- approach: Standard pedagogical approach of teaching the formal definition of a p-value and issuing verbal
    warnings against misinterpretation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Researchers knew p=0.05 meant a 5% false-positive rate under the null, but lacked the
    framework to compute the probability that a significant result is actually a false positive—because
    that probability is not identifiable from the p-value alone without knowing prevalence and power [s:015]
    [s:016] [s:019].
  span: s:003
- approach: Relying on the p-value as a standalone measure of evidence or reproducibility
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The p-value alone cannot tell you your long-run chance of making a fool of yourself,
    because sometimes there really is an effect, and the p-value carries no information about the prevalence
    of real effects or the test's power—both of which are necessary observables for computing FDR [s:019].
  span: s:016
operator_interface:
  requires:
  - A known or estimable prevalence (base rate) of true effects among all tests performed
  - A known or estimable power (sensitivity) of the test under the alternative hypothesis
  - A fixed significance threshold α controlling the false-positive rate under the null
  produces:
  - A concrete false discovery rate (FDR) — the conditional probability that a significant result is a
    false positive given prevalence, power, and α
  - A tree-diagram or simulation-based decomposition of positive results into true and false components
  conflicts_with:
  - When the prevalence of true effects is unknown or unestimable, the FDR cannot be computed and the
    operator degenerates to a parametric family of possible values
  - When test assumptions (e.g., distributional form, independence) are violated, the simulated or analytic
    FDR is unreliable
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: base_rate_conditional_decomposition
  abstract_form: 'Map a conditional-probability tree from a well-understood domain (diagnostic screening
    with prevalence, sensitivity, specificity) onto a structurally isomorphic but misinterpreted domain
    (significance testing with effect prevalence, power, α), then compute the conditional probability
    of a false positive given a positive result by decomposing the positive-result population into true
    and false components weighted by their respective base rates.

    '
  before_state: 'A decision-making framework where a single scalar statistic (analogous to a p-value)
    is routinely misread as the posterior probability that a finding is real, despite the statistic being
    defined only under the null hypothesis. The population of tests contains an unknown mixture of null
    and alternative cases, and no decomposition of positive results into true/false components is performed.

    '
  obstacle: 'The conditional probability P(real effect | significant result) is not computable from the
    null-conditional statistic alone; it requires the prior prevalence of real effects and the test''s
    power under the alternative. Without these two additional quantities, the researcher lacks the information
    needed to compute the long-run false discovery rate, yet the missing quantities are structurally invisible
    in the standard reporting framework.

    '
  transformation: 'Construct a two-branch tree diagram (null branch with probability N₀/N and false-positive
    rate α; alternative branch with probability N₁/N and detection rate = power), compute the expected
    counts of false positives (N₀ × α) and true positives (N₁ × power) among all positive results, and
    report FDR = (N₀ × α) / (N₀ × α + N₁ × power). Validate by Monte Carlo simulation: sample from both
    branches at the stated mixture proportions, apply the threshold, and empirically measure the fraction
    of positives that are false.

    '
  invariant_exploited: 'The structural isomorphism between diagnostic screening (prevalence, sensitivity,
    specificity → FDR) and significance testing (effect prevalence, power, α → FDR) — both are instances
    of Bayes'' theorem applied to a binary latent state with known conditional probabilities, so the same
    tree-decomposition arithmetic applies identically in both domains.

    '
  cost_paid: 'Requires knowledge or estimation of the prevalence of true effects (N₁/N), which is typically
    unknown and field-dependent; the FDR is therefore only as reliable as this prior estimate. Additionally,
    the analytic formula assumes exact test calibration (e.g., correct Type I error rate, correct power),
    so model misspecification inflates the true FDR beyond the computed value.

    '
  preconditions:
  - The test's Type I error rate α is correctly calibrated under the null hypothesis
  - The test's power under the alternative is known or estimable
  - The prevalence of true effects among all tests is known or can be reasonably estimated
  - Test assumptions (distributional form, independence, sample size adequacy) are satisfied
  failure_modes:
  - When prevalence of true effects is very low (e.g., exploratory research), FDR approaches 1 even at
    strict α, making any single significant result nearly uninformative
  - When test assumptions are violated (non-normal data, correlated tests, p-hacking), the nominal α and
    power are miscalibrated and the computed FDR underestimates the true false discovery rate
  - When effect sizes are heterogeneous across the alternative branch, a single power value is insufficient
    and the FDR formula becomes an approximation whose accuracy depends on the variance of true effect
    sizes
sources:
- id: PMC-4448847
  title: An investigation of the false discovery rate and the misinterpretation of p -values
  url: https://doi.org/10.1098/rsos.140216
solves:
- P-an-investigation-of-the-false-discovery-rate-and-the-mis
uses:
- conditional-probability-tree-decomposition
- monte-carlo-simulation-verification
breaks_obstacle:
- p-value-misinterpretation-as-posterior
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3ebd5f3841e9
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 62.15
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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

- **What Was Getting In The Way:** The standard teaching approach—stressing the formal definition of a p-value while warning against its misinterpretation—had been "an abysmal failure," leaving researchers to conflate the 5% false-positive rate under the null with the probability that a significant result is actually real [s:003].
- **What Changed:** The author drew an explicit structural analogy between diagnostic screening tests and significance tests, then built tree diagrams and ran 100,000 simulated t-tests to compute the actual false discovery rate (FDR) conditional on a positive result [s:007] [s:026].
- **What Moved:** The demonstrated FDR at p=0.05 with 10% prevalence of real effects and 80% power is 36%, not 5%—and drops further with underpowered studies [s:024] [s:035].
- **One-Sentence Insight:** A p-value of 0.05 tells you nothing about the probability your discovery is real; you must also know the prevalence of true effects and the test's power to compute the false discovery rate [s:006] [s:019].
- **The Trick:** Apply the same conditional-probability tree-diagram logic used for diagnostic screening (prevalence, sensitivity, specificity) to significance testing (prevalence of real effects, power, α), yielding a concrete FDR number [s:007] [s:010].
- **Counterfactual:** Without this framing, researchers continue to interpret p=0.05 as a 5% chance of being wrong, when in reality they are wrong at least 30% of the time and most of the time in underpowered experiments [s:002].

## 1. What Was the Problem?

An alarming number of published results cannot be reproduced, and one major contributor is the almost universal failure of biomedical papers to appreciate what governs the false discovery rate [s:004]. Researchers routinely treat p=0.05 as meaning "5% chance I'm wrong," but this is incorrect: p=0.05 means there is a 5% chance of observing a difference at least as large as the one observed *if there is truly no effect* [s:012] [s:013]. It says nothing about the probability that a real effect exists given a significant result [s:016]. The function of significance tests is to prevent you from making a fool of yourself—not to make unpublishable results publishable [s:004]. Yet judging by the medical literature, most people accept a 29% or higher risk of false discovery without realizing it [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The standard pedagogical approach—teaching the formal definition of a p-value and warning against misinterpretation—had been "an abysmal failure" [s:003]. The bottleneck was conceptual: researchers knew p=0.05 meant a 5% false-positive rate *under the null*, but they lacked the framework to compute the probability that a significant result is actually a false positive [s:015] [s:016]. To get that probability you need two additional quantities: the power of the test (probability of detecting a real effect) and the prevalence of real effects among all tests performed [s:019] [s:020] [s:021]. Without these, the p-value alone cannot tell you your long-run chance of making a fool of yourself, because sometimes there really is an effect [s:019]. The analogy to diagnostic screening—where sensitivity, specificity, and prevalence jointly determine the false discovery rate—had not been systematically applied to significance testing [s:007].

## 3. What Solution Worked

The author constructed tree diagrams analogous to those used in diagnostic screening, then validated the reasoning with 100,000 simulated t-tests in R [s:026]. For the tree diagram: with 1000 tests, 10% prevalence of real effects, 80% power, and α=0.05, there are 45 false positives (5% of 900 null tests) and 80 true positives (80% of 100 real-effect tests), giving a total of 125 positive tests and an FDR of 45/125=36% [s:022] [s:023] [s:024]. The simulations confirmed this: combining 90% of null simulations (5000 false positives) with 10% of alternative simulations (78,000 true positives) yields 0.9×5000+0.1×78,000=12,300 positive tests, of which 5000 are false, giving FDR=36% [s:034] [s:035]. The author also showed that effect sizes are over-estimated in significant results: the average observed effect was 1.14 rather than the true 1.0 [s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the screening analogy.** In diagnostic testing, even a test with 95% specificity and 80% sensitivity yields an 86% false discovery rate when prevalence is 1%, because the large healthy population generates many false positives [s:009] [s:010].
2. **Map to significance testing.** Replace "prevalence" with the fraction of experiments where a real effect exists, "sensitivity" with test power, and "specificity" with 1−α [s:020] [s:021].
3. **Build the tree diagram.** With 1000 tests, 10% real effects, 80% power, α=0.05: 900 null tests produce 45 false positives; 100 real-effect tests produce 80 true positives; total positives=125; FDR=45/125=36% [s:022] [s:023] [s:024].
4. **Simulate to confirm.** 100,000 t-tests under the null (n=16 per group, σ=1) yield 5% p≤0.05 with a uniform p-value distribution [s:027] [s:028] [s:029]. Under the alternative (true difference=1σ), 78% yield p≤0.05, matching the calculated power [s:032].
5. **Combine simulations.** Weighting 90% null + 10% alternative simulations gives FDR=36%, confirming the tree-diagram calculation [s:034] [s:035].
6. **Show power dependence.** Reducing n from 16 to 4 drops power from 0.78 to 0.22, making p-values even less reproducible and FDR worse [s:039] [s:040] [s:041].
7. **Show effect-size inflation.** Among significant results, the average observed effect size is 1.14 rather than the true 1.0, because chance-larger effects are more likely to cross the significance threshold [s:033].

## 5. Concrete Walkthrough / Core Equation

[d:toy_check] — We verify the tree-diagram FDR formula: FDR = (N₀ × α) / (N₀ × α + N₁ × power), where N₀ = number of null tests, N₁ = number of real-effect tests, α = significance level, power = probability of detecting a real effect. Using the paper's exact numbers: 900 null tests, 100 real-effect tests, α=0.05, power=0.80, the FDR should be 45/125=0.36 [s:023] [s:024].

```python
# [d:toy_check]
from sympy import Rational, simplify

# Parameters from the paper's tree diagram (figure 2)
N0 = 900          # null tests (no real effect)
N1 = 100          # real-effect tests
alpha = Rational(5, 100)   # p = 0.05 threshold
power = Rational(80, 100)  # 80% power

# Compute expected counts
false_positives = N0 * alpha          # 900 * 0.05 = 45
true_positives  = N1 * power          # 100 * 0.80 = 80
total_positives = false_positives + true_positives  # 45 + 80 = 125

# FDR = false positives / total positives
FDR = false_positives / total_positives

# Verify against the paper's stated value of 36%
assert false_positives == 45, f"Expected 45 false positives, got {false_positives}"
assert true_positives == 80, f"Expected 80 true positives, got {true_positives}"
assert total_positives == 125, f"Expected 125 total positives, got {total_positives}"
assert FDR == Rational(36, 100), f"Expected FDR=0.36, got {FDR}"
print(f"FDR = {FDR} = {float(FDR)*100:.0f}% — matches paper's 36%")
```

## 6. Verification & Where It Breaks

The tree-diagram and simulation results agree exactly: both yield FDR=36% under the stated assumptions [s:034] [s:035]. The simulations used normally distributed data with exactly fulfilled t-test assumptions, so the results are exact within the model [s:026]. However, the FDR depends critically on the assumed prevalence of real effects: if 50% of experiments have genuine effects, the FDR drops to only 6% [s:036]. This means the calculation is sensitive to an unknown quantity—the fraction of experiments with real effects—which varies by field and by researcher quality [s:021]. The method also breaks down when test assumptions are violated (non-normal data, improper randomization), because the paper explicitly assumes perfect conditions [s:014] [s:018]. Real experiments are "less perfect than the simulations discussed here," so the true FDR in practice can only be worse [s:018]. The author's prescription: to keep FDR below 5%, use a three-sigma rule or insist on p≤0.001 [s:002].
