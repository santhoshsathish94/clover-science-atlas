---
schema_version: '2.1'
id: ARXIV-2212.06080
kind: solved_problem
title: Logs with Zeros? Some Problems and Solutions
year: 2023
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e6801c650cbbc4c870e61c8b4f0582df0a58beabd8e129cfa23ebf3e8d3e39ad
one_sentence_insight: Log-like transformations of outcomes containing zeros produce treatment effects
  that change arbitrarily with measurement units, making percentage-effect interpretations invalid.
the_trick: 'Prove a trilemma: no parameter can simultaneously average individual-level effects, remain
  invariant to rescaling, and be point-identified from marginal distributions when zeros exist. Decompose
  the rescaled ATE into intensive and extensive margin components, showing the extensive margin term grows
  as log(a) without bound while the intensive margin stays bounded, so any desired effect magnitude is
  achievable by choosing the rescaling factor.'
counterfactual: Without this impossibility result, researchers would continue misinterpreting scale-dependent
  ATEs as elasticities, as demonstrated by 10 of 17 AER papers using arcsinh(Y) that did so. The field
  would lack a principled menu of alternative parameters and would not know which property to sacrifice
  in each context.
enabling_conditions:
- Outcome variable Y can equal zero (extensive margin is active)
- Treatment affects the probability of Y being zero, i.e., P(Y(1)=0) ≠ P(Y(0)=0)
- Transformation m(y) is continuous, increasing, and asymptotically log-like (m(y)/log(y) → 1)
problem_structure:
  objects: Potential outcomes Y(1), Y(0) that can equal zero; continuous increasing transformations m(y)
    that behave like log(y) for large y; rescaling factor a > 0 applied to outcomes before transformation.
  unknown: Whether any treatment effect parameter can simultaneously satisfy individual-level averaging,
    scale-invariance, and point-identification from marginal distributions.
  constraints: The transformation must be defined at zero (unlike log(y) itself); outcomes may contain
    exact zeros; the law of iterated expectations decomposes the ATE into intensive and extensive margin
    components.
  objective: Prove an impossibility (trilemma) and characterize the arbitrary scale-dependence of log-like
    ATEs, then provide a menu of alternative parameters depending on researcher motivation.
  regime: Finite-sample setting with potentially large rescaling factor a; asymptotic analysis in a as
    a → ∞ and a → 0 to demonstrate divergence and convergence of the ATE.
  invariants: The intensive-margin component m(aY(1)) - m(aY(0)) ≈ log(Y(1)/Y(0)) remains approximately
    scale-invariant for large a; the extensive-margin component grows as log(a) × [P(Y(1)>0) - P(Y(0)>0)].
failed_attempts:
- approach: Simulation-based demonstrations that log(1+Y) or arcsinh(Y) results are sensitive to units
    in specific applications
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior work showed scale-sensitivity in simulations or selected applications but never
    proved this was a necessary feature of any identified ATE well-defined with zeros, leaving open the
    possibility that a better transformation exists.
  span: s:014
- approach: Structural equations approaches (Bellemare and Wichman 2020) finding semi-elasticity interpretations
    valid
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Structural equations approaches reached diverging conclusions across papers—Bellemare
    and Wichman found semi-elasticity interpretations valid while Cohn et al. found inconsistency and
    advocated Poisson regression—without establishing a general impossibility theorem.
  span: s:015
- approach: Thakral and Tô (2023) showing semi-elasticities from OLS with arcsinh(Y) are scale-sensitive
    and recommending power functions Y^k
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: This approach demonstrated scale-sensitivity for a specific estimator and transformation
    but did not prove the fundamental impossibility that any transformation defined at zero will inherit
    arbitrary scale-dependence when the extensive margin is active.
  span: s:015
operator_interface:
  requires:
  - A continuous increasing transformation m(y) applied to a non-negative quantity Y
  - A binary treatment variable inducing potentially different distributions of Y across arms
  - Non-degenerate probability mass at or near the boundary (zero) of Y's support
  produces:
  - A proof that any candidate ATE parameter defined via m(Y) is either scale-sensitive, not an average
    of individual effects, or not point-identified
  - A decomposition isolating the extensive-margin contribution as the sole driver of scale-sensitivity
  - A trilemma-based menu of alternative parameters with explicit trade-off characterization
  conflicts_with:
  - When treatment has exactly zero effect on the extensive margin (P(Y(1)=0) = P(Y(0)=0)), the arbitrary-scale-sensitivity
    result weakens but does not vanish
  - When m(y) is not asymptotically equivalent to log(y), the divergence argument does not apply
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: impossibility_trilemma_via_margin_decomposition
  abstract_form: 'Prove that no estimator of a transformed-mean treatment effect can simultaneously satisfy
    individual-level averaging, scale-invariance, and point-identification by decomposing the effect into
    intensive and extensive margin contributions via the law of total expectation and showing the extensive-margin
    term diverges under rescaling while the intensive-margin term remains bounded.

    '
  before_state: 'A scalar quantity Y ≥ 0 observed under two treatment arms, with a continuous increasing
    transformation m(y) ~ log(y) applied to handle boundary zeros; the researcher seeks a single-number
    average treatment effect interpretable as a relative or percentage change.

    '
  obstacle: 'When treatment shifts probability mass across the boundary (zero), the extensive-margin contribution
    to the transformed ATE grows as log(a) under rescaling by a, while the intensive-margin contribution
    remains bounded; by continuity, the ATE can be made to equal any positive value, so no unique scale-invariant
    interpretation exists.

    '
  transformation: '(1) Decompose the rescaled ATE θ(a) = E[m(aY(1)) − m(aY(0))] via the law of total expectation
    into intensive-margin (both arms positive) and extensive-margin (one arm at boundary) components.
    (2) Show the intensive-margin component is asymptotically scale-invariant (≈ log(Y(1)/Y(0))). (3)
    Show the extensive-margin component diverges as log(a)·[P(Y(1)>0) − P(Y(0)>0)]. (4) Invoke continuity
    to conclude θ(a) spans all of (0,∞), establishing the trilemma: no parameter can simultaneously be
    an average of individual effects, scale-invariant, and point-identified.

    '
  invariant_exploited: 'The asymptotic equivalence m(y)/log(y) → 1 as y → ∞ ensures the intensive-margin
    term reduces to log(Y(1)/Y(0)), which is scale-invariant; the boundary-crossing term m(aY(1)) − m(0)
    ≈ log(a) + log(Y(1)) − m(0) isolates log(a) as the sole scale-dependent driver, making the decomposition
    exact in the limit.

    '
  cost_paid: 'The researcher must sacrifice at least one of three desirable properties (individual-level
    averaging, scale-invariance, point-identification); no free lunch exists. Each alternative parameter
    (percentage-of-baseline-mean, normalized outcomes, separate margin modeling) pays a different interpretive
    or identification cost.

    '
  preconditions:
  - Treatment must affect the extensive margin, i.e., P(Y(1)=0) ≠ P(Y(0)=0), for arbitrary scale-sensitivity
  - The transformation m(y) must be continuous, increasing, and asymptotically equivalent to log(y)
  - The outcome Y must be non-negative with non-trivial probability mass at zero
  failure_modes:
  - When P(Y(1)=0) = P(Y(0)=0) exactly, the extensive-margin divergence vanishes and scale-sensitivity
    is bounded (though still present per Proposition 3)
  - When m(y) is not asymptotically log-like (e.g., polynomial Y^k), the divergence argument does not
    apply and different scale-sensitivity behavior emerges
  - When the researcher conditions on Y(0) > 0 (dropping zeros), the extensive-margin problem is sidestepped
    but selection bias may be introduced
sources:
- id: ARXIV-2212.06080
  title: Logs with Zeros? Some Problems and Solutions
  url: https://doi.org/10.1093/qje/qjad054
solves:
- P-logs-with-zeros-some-problems-and-solutions
uses:
- law-of-total-expectation-margin-decomposition
- asymptotic-ratio-equivalence
- continuity-intermediate-value-arbitrariness
breaks_obstacle:
- scale-dependent-quantity-misread-as-invariant
depends_on: []
combines_with:
- ARXIV-2008.08991
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 53.35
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
    exec_on: eng-17
    box: BoxE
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** ATEs for log-like transformations like $\log(1+Y)$ or $\operatorname{arcsinh}(Y)$ are arbitrarily sensitive to the units of $Y$ whenever treatment affects the extensive margin, so they cannot be interpreted as percentage effects [s:005].
- **The Trick:** Prove a trilemma: no treatment effect parameter can simultaneously be an average of individual-level effects, invariant to rescaling, and point-identified from marginal distributions when zeros exist [s:009].
- **Counterfactual:** Without this result, researchers would continue misinterpreting scale-dependent ATEs as elasticities, as 10 of 17 AER papers using $\operatorname{arcsinh}(Y)$ did [s:038].

## 1. What Was the Problem?
Researchers frequently estimate ATEs for "log-like" transformations—functions $m(Y)$ that behave like $\log(Y)$ for large $Y$ but are defined at zero, such as $\log(1+Y)$ or $\operatorname{arcsinh}(Y)$—and interpret them as approximate percentage effects [s:003]. This practice is widespread: among 11 papers published in the *American Economic Review* since 2018, many interpret $\operatorname{arcsinh}$-transformed treatment effects as percentage changes [s:003]. The problem arises when the outcome $Y$ can equal zero (e.g., earnings, hours worked), making the standard ATE in logs $E[\log(Y(1)) - \log(Y(0))]$ undefined [s:003]. Researchers substitute log-like transformations to handle zeros, but the paper argues these substitutes carry a hidden, arbitrary dependence on measurement units [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work showed in simulations or selected applications that $\log(1+Y)$ or $\operatorname{arcsinh}(Y)$ results could be sensitive to units, but never proved this was a *necessary* feature of any identified ATE well-defined with zeros [s:014]. Structural equations approaches reached diverging conclusions: Bellemare and Wichman (2020) found semi-elasticity interpretations valid, while Cohn et al. (2022) found inconsistency and advocated Poisson regression [s:015]. Thakral and Tô (2023) showed semi-elasticities from OLS with $\operatorname{arcsinh}(Y)$ are scale-sensitive and recommended power functions $Y^k$ instead [s:015]. None of these approaches established the fundamental impossibility: that *any* transformation defined at zero will inherit arbitrary scale-dependence when the extensive margin is active [s:014]. The bottleneck was the lack of a general theorem showing no "better" log-like transformation exists.

## 3. What Solution Worked
The paper establishes two main results. First, **Proposition 1** proves that for any continuous, increasing $m(y)$ with $m(y)/\log(y) \to 1$ as $y \to \infty$, if treatment affects the extensive margin ($P(Y(1)=0) \neq P(Y(0)=0)$), then $|\theta(a)|$ can be made to equal any desired positive value by choosing the rescaling factor $a > 0$ [s:020]. Second, a **trilemma** shows that when zeros exist, no parameter can simultaneously satisfy: (1) being an average of individual-level effects $E[g(Y(1), Y(0))]$, (2) invariance to rescaling, and (3) point-identification from marginal distributions [s:009]. The paper then offers a menu of alternative parameters depending on the researcher's motivation—percentage-of-baseline-mean, normalized outcomes, or explicitly modeling extensive and intensive margins separately [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define the rescaled ATE $\theta(a) = E[m(aY(1)) - m(aY(0))]$ and decompose it via the law of iterated expectations into intensive-margin and extensive-margin components [s:024].
2. For individuals with $Y(1) > 0$ and $Y(0) > 0$, the intensive margin effect $m(aY(1)) - m(aY(0)) \approx \log(Y(1)/Y(0))$ is approximately scale-invariant for large $a$ [s:025].
3. For individuals with $Y(1) > 0$ and $Y(0) = 0$, the effect $m(aY(1)) - m(0) \approx \log(a) + \log(Y(1)) - m(0)$ grows with $a$ without bound [s:025].
4. Since the extensive margin term grows as $\log(a)$ while the intensive margin term stays bounded, $|\theta(a)| \to \infty$ as $a \to \infty$ and $\theta(a) \to 0$ as $a \to 0$, so by continuity any value in $(0, \infty)$ is achievable [s:020].
5. The change from finite rescaling is approximately $\log(a) \times [P(Y(1)>0) - P(Y(0)>0)]$, linking sensitivity directly to the extensive margin effect size [s:030].
6. Empirically, multiplying outcomes by 100 in half of replicated AER papers changed estimates by more than 100% of the original, confirming the theory [s:008].

## 5. Concrete Walkthrough / Core Equation
Consider a toy population with three individuals: person A has $Y(1)=100, Y(0)=50$; person B has $Y(1)=200, Y(0)=0$; person C has $Y(1)=0, Y(0)=0$. Use $m(y) = \log(1+y)$. The ATE is $\theta(a) = \frac{1}{3}\sum_i [\log(1+aY_i(1)) - \log(1+aY_i(0))]$. As $a$ grows, person B's contribution $\frac{1}{3}\log(1+200a)$ diverges while person A's contribution $\frac{1}{3}[\log(1+100a) - \log(1+50a)] \approx \frac{1}{3}\log(2)$ stays bounded. Person C contributes zero. So $\theta(a) \to \infty$ as $a \to \infty$, driven entirely by the extensive margin (person B). [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def ate_log1Y(a, Y1, Y0):
    """ATE for log(1 + a*Y) given arrays Y1, Y0."""
    return np.mean(np.log(1 + a * Y1) - np.log(1 + a * Y0))

Y1 = np.array([100.0, 200.0, 0.0])
Y0 = np.array([50.0, 0.0, 0.0])

# At a=1 (dollars)
theta_1 = ate_log1Y(1.0, Y1, Y0)
# At a=100 (cents)
theta_100 = ate_log1Y(100.0, Y1, Y0)

# Verify: theta grows with a (scale-dependence)
assert theta_100 > theta_1, "ATE should increase with rescaling"

# Verify: intensive-margin part stays bounded
intensive = np.mean(np.log((1 + 100*Y1) / (1 + 100*Y0)) * (Y0 > 0))
assert abs(intensive - np.log(2)/3) < 0.01, "Intensive margin ~ log(2)/3"

# Verify: extensive margin drives divergence
# Person B contributes log(1+200*a)/3 which grows with a
assert np.log(1 + 200*100)/3 > np.log(1 + 200*1)/3, "Extensive margin grows"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The theory is verified empirically: in 10 replicated AER papers, multiplying outcomes by 100 changed estimates by more than 100% of the original in half the cases, and the magnitude of change closely tracks $\log(100) \times$ the extensive margin effect [s:042][s:008]. The result breaks down only when treatment has *no* effect on the extensive margin ($P(Y(1)=0) = P(Y(0)=0)$), in which case scale-dependence still exists but is not arbitrary [s:036]. However, even without an extensive margin, Proposition 3 implies sensitivity persists for some distributions, and if one is confident the extensive margin is exactly zero, simply dropping zeros and using $\log(Y)$ on the remaining sample is cleaner [s:036]. The trilemma also means researchers must choose which property to sacrifice—individual-level averaging, scale-invariance, or point-identification—making the choice context-dependent rather than universal [s:010].
