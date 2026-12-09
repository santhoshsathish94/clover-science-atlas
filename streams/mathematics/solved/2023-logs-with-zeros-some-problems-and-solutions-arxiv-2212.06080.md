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
one_sentence_insight: Average treatment effects for log-like transformations of outcomes
  containing zeros are arbitrarily sensitive to the units of measurement and cannot
  be interpreted as percentage effects.
the_trick: The authors prove a formal trilemma showing that no treatment effect parameter
  can simultaneously be an average of individual-level effects, invariant to rescaling
  of outcome units, and point-identified from marginal distributions alone when zeros
  are present. The key mechanism is decomposing the ATE into intensive and extensive
  margin contributions, where the extensive-margin term grows logarithmically with
  the scale factor while the intensive-margin term remains scale-invariant.
counterfactual: Without this trilemma, researchers would continue reporting arcsinh-based
  estimates as "percentage effects" even though multiplying the outcome by 100 can
  change the estimate by more than 100% of its original value. The field would lack
  a principled framework for choosing among alternative estimators.
enabling_conditions:
- Outcome variable is weakly positive and can equal zero (e.g., earnings data)
- Treatment affects the extensive margin, meaning P(Y(1)=0) differs from P(Y(0)=0)
- Transformation function m(y) behaves like log(y) for large y
problem_structure:
  objects: Weakly positive outcome variable Y ∈ [0,∞) with potential outcomes (Y(1),
    Y(0)) under treatment and control, log-like transformation functions m(y) satisfying
    m(y)/log(y) → 1 as y → ∞, and scale factor a > 0 for unit rescaling.
  unknown: Whether any treatment effect parameter θ = E[m(aY(1)) - m(aY(0))] can simultaneously
    satisfy individual-level averaging, scale invariance, and point identification
    from marginal distributions.
  constraints: Outcome must be weakly positive with possible zeros; transformation
    must approximate log behavior at large values; treatment may affect extensive
    margin (probability of being positive); no parametric assumptions on joint distribution
    of potential outcomes.
  objective: Establish an impossibility result (trilemma) proving that at least one
    of three desirable properties must be sacrificed, and provide a menu of alternative
    estimators with clear interpretations.
  regime: General nonparametric setting with discrete or continuous outcomes; asymptotic
    behavior as scale factor a → ∞ or a → 0; finite-sample empirical replication across
    published applications.
  invariants: The intensive-margin contribution (both outcomes positive) is scale-invariant
    for large a; the extensive-margin contribution (one outcome zero) grows as log(a)
    times the extensive margin effect P(Y(1)>0) - P(Y(0)>0).
failed_attempts:
- approach: Simulation-based demonstrations of unit sensitivity in specific applications
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Previous work showed in simulations or selected applications that
    results for log(1+Y) or arcsinh(Y) may be sensitive to units, but lacked a general
    theoretical proof that scale-dependence is unavoidable for any log-like transformation.
  span: s:014
- approach: Mullahy and Norton (2023) marginal effects from linear regressions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: While showing marginal effects are scale-sensitive, this concurrent
    work did not prove that scale-dependence is a necessary feature of any identified
    ATE well-defined with zero-valued outcomes, nor that the dependence is arbitrarily
    bad.
  span: s:014
- approach: Structural equations approaches with semi-elasticity interpretations
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Structural equations approaches reached diverging conclusions, with
    some finding semi-elasticity interpretations valid and others finding inconsistency,
    but none established a formal impossibility result showing the problem cannot
    be fixed by choosing a better transformation.
  span: s:015
operator_interface:
  requires:
  - A contrast functional θ(a) = E[m(a·Y(1))] − E[m(a·Y(0))] where m is increasing
    and m(y)/log(y) → 1 as y → ∞
  - The outcome variable Y must be weakly positive (Y ∈ [0, ∞)) with a non-degenerate
    mass at zero
  - A known or hypothesized extensive-margin effect P(Y(1) > 0) ≠ P(Y(0) > 0) for
    scale-dependence to be non-trivial
  produces:
  - A formal trilemma proving that no estimator can simultaneously satisfy individual-level
    averaging, scale-invariance, and point-identification from marginals alone
  - A quantitative decomposition showing θ(a) ≈ θ_intensive + log(a) × extensive_margin,
    enabling sensitivity analysis via unit rescaling
  - A menu of alternative estimands each sacrificing exactly one of the three trilemma
    properties
  conflicts_with:
  - When Y can take negative values the log-like transformation m is not defined on
    the full support
  - When the extensive margin is exactly zero (P(Y(1)=0) = P(Y(0)=0)) the scale-dependence
    vanishes and the trilemma is non-binding
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: impossibility_trilemma_via_margin_decomposition
  abstract_form: 'A contrast functional decomposed into intensive and extensive margin
    contributions is shown to exhibit unbounded scale-dependence on the extensive-margin
    term, establishing a formal trilemma that no estimator can simultaneously be an
    average of individual-level effects, invariant to rescaling, and point-identified
    from marginal distributions alone.

    '
  before_state: 'A scalar contrast functional θ(a) = E[m(a·Y(1))] − E[m(a·Y(0))] applied
    to a weakly positive outcome with a point mass at zero, where m grows logarithmically
    at infinity.

    '
  obstacle: 'The extensive-margin contribution (where one potential outcome is zero
    and the other is positive) grows as log(a) under rescaling by a, making the overall
    estimate arbitrarily sensitive to the unit of measurement—no choice of log-like
    transformation m can eliminate this dependence.

    '
  transformation: 'Decompose θ(a) into an intensive-margin integral (both outcomes
    positive, scale-invariant for large a) and an extensive-margin sum (one outcome
    zero, contributing log(a)·ΔP where ΔP = P(Y(1)>0) − P(Y(0)>0)); prove that for
    every target value θ* there exists a rescaling a achieving it, establishing the
    impossibility trilemma.

    '
  invariant_exploited: 'The asymptotic identity m(a·y) − m(0) ≈ log(a) + log(y) for
    large a and y > 0, which isolates the scale factor log(a) as a multiplicative
    weight on the extensive-margin probability difference, decoupling it from the
    intensive-margin ratio log(y₁/y₀).

    '
  cost_paid: 'One of three desirable properties (individual-level averaging, scale-invariance,
    point-identification) must be sacrificed; no free lunch exists—each alternative
    estimand gives up exactly one property.

    '
  preconditions:
  - Outcome Y is weakly positive with Y ∈ [0, ∞) and P(Y = 0) > 0 under at least one
    treatment arm
  - Transformation m satisfies m(y)/log(y) → 1 as y → ∞ (log-like growth at infinity)
  - The extensive margin is non-degenerate, i.e., P(Y(1) > 0) ≠ P(Y(0) > 0)
  failure_modes:
  - If Y can take negative values the log-like transformation is undefined on the
    full support and the decomposition does not apply
  - If P(Y(1) = 0) = P(Y(0) = 0) exactly, the extensive-margin term vanishes and scale-dependence
    is bounded, so the trilemma is non-binding
  - For continuous treatments the decomposition extends but requires additional regularity
    on the conditional distribution of dose
sources:
- id: ARXIV-2212.06080
  title: Logs with Zeros? Some Problems and Solutions
  url: https://doi.org/10.1093/qje/qjad054
solves:
- P-logs-with-zeros-some-problems-and-solutions
uses:
- margin-decomposition-of-contrast-functional
- scale-parametric-divergence-proof
breaks_obstacle:
- unit-dependence-of-log-like-transformed-treatment-effects
- impossibility-of-simultaneous-individual-level-scale-invariant-identified-estimation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bab1aa934ec6
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 59.65
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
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

- **One-Sentence Insight:** Average treatment effects for log-like transformations such as $\log(1+Y)$ or $\operatorname{arcsinh}(Y)$ are arbitrarily sensitive to the units of the outcome whenever treatment affects the extensive margin, so they cannot be interpreted as percentage effects [s:005].
- **The Trick:** The authors prove a formal trilemma: no treatment effect parameter can simultaneously be (i) an average of individual-level effects, (ii) invariant to rescaling of outcome units, and (iii) point-identified from marginal distributions alone—when zeros are present, at least one property must be sacrificed [s:009].
- **Counterfactual:** Without this trilemma, researchers would continue reporting $\operatorname{arcsinh}$-based estimates as "percentage effects" even though multiplying the outcome by 100 can change the estimate by more than 100% of the original value [s:008].

## 1. What Was the Problem?

When an outcome $Y$ is weakly positive but can equal zero (e.g., earnings), researchers commonly estimate average treatment effects for "log-like" transformations such as $\log(1+Y)$ or $\operatorname{arcsinh}(Y)$, which behave like $\log(Y)$ for large $Y$ but are defined at zero [s:003]. These estimates are typically interpreted as approximate average percentage effects, mirroring the interpretation of the standard ATE in logs $E_P[\log(Y(1))-\log(Y(0))]$ [s:003]. The core problem is that a percentage effect is inherently unit-invariant—converting dollars to cents should not change a percentage—yet the ATE for log-like transformations depends on the units of $Y$ [s:004]. Specifically, if treatment affects the extensive margin (i.e., $P(Y(1)=0)\neq P(Y(0)=0)$), one can obtain a treatment effect of any magnitude simply by rescaling the outcome by a positive factor $a$ before applying the transformation [s:005]. This arbitrary unit-dependence arises because an individual-level percentage effect is not well-defined for individuals whose outcome changes from zero to non-zero [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous work had shown in simulations or selected applications that results for $\log(1+Y)$ or $\operatorname{arcsinh}(Y)$ may be sensitive to units, but lacked a general theoretical proof that scale-dependence is unavoidable [s:014]. Concurrent work by Mullahy and Norton (2023) showed marginal effects from linear regressions are scale-sensitive, but the present paper goes further by proving that scale-dependence is a *necessary* feature of any identified ATE well-defined with zero-valued outcomes, and that the dependence is *arbitrarily bad* for transformations approximating $\log(Y)$ at large values [s:014]. Structural equations approaches reached diverging conclusions: some found semi-elasticity interpretations valid, others found inconsistency [s:015]. The bottleneck was that no one had established a formal impossibility result—showing that the problem cannot be fixed by choosing a "better" transformation like $\log(c+Y)$, $\operatorname{arcsinh}(Y)$, or $\operatorname{arcsinh}(\sqrt{Y})$ [s:014]. The deep reason is that any ATE well-defined with zeros must implicitly assign a value for extensive-margin changes, and for log-like transformations, the weight on the extensive margin is determined by the units of $Y$ [s:022].

## 3. What Solution Worked

The authors establish a trilemma: when the outcome can equal zero, no treatment effect parameter satisfies all three of (i) being an average of individual-level effects $E_P[g(Y(1),Y(0))]$, (ii) being invariant to rescaling of outcome units, and (iii) being point-identified from marginal distributions [s:009]. This means researchers must choose which property to sacrifice based on their economic question [s:010]. The paper offers a menu of alternatives: for a "percentage" interpretation, use $\theta_{\text{ATE}\%} = E[Y(1)-Y(0)]/E[Y(0)]$ (estimable via Poisson regression); for concave preferences, consider transformations with fixed scale; for extensive-margin focus, estimate $P(Y(1)>0)-P(Y(0)>0)$ directly [s:011]. The paper also shows that sensitivity analyses exploring how estimates change with finite changes in units are essentially measuring the extensive margin effect, since the change in ATE from rescaling by factor $a$ is approximately $\log(a)$ times the extensive margin effect [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the setup:** Let $Y \in [0,\infty)$ be a weakly positive outcome with potential outcomes $(Y(1), Y(0)) \sim P$, and consider ATEs of the form $\theta = E_P[m(Y(1)) - m(Y(0))]$ for continuous, increasing $m$ with $m(y)/\log(y) \to 1$ as $y \to \infty$ [s:017][s:020].
2. **Decompose into margins:** Write the ATE as a sum of an intensive-margin term (both $Y(1)>0$ and $Y(0)>0$) and an extensive-margin term (one is zero, the other positive) [s:024].
3. **Show intensive margin is scale-invariant:** For $Y(1)>0, Y(0)>0$, $m(aY(1))-m(aY(0)) \approx \log(Y(1)/Y(0))$ for large $a$, which does not depend on $a$ [s:025].
4. **Show extensive margin grows with scale:** For $Y(1)>0, Y(0)=0$, $m(aY(1)) \approx \log(a) + \log(Y(1))$ grows with $a$ while $m(0)$ is fixed, so the extensive-margin contribution diverges [s:025].
5. **Prove Proposition 1:** Under the stated conditions, for every $\theta^* \in (0,\infty)$ there exists $a>0$ such that $|\theta(a)|=\theta^*$, with $\theta(a)\to 0$ as $a\to 0$ and $|\theta(a)|\to\infty$ as $a\to\infty$ [s:020].
6. **Establish the trilemma:** Show that no parameter can simultaneously be an individual-level average, scale-invariant, and point-identified from marginals when zeros exist [s:009].
7. **Validate empirically:** Replicate 10 AER papers using $\operatorname{arcsinh}(Y)$; in half, multiplying by 100 changes the estimate by more than 100% of the original, and sensitivity tracks the extensive margin effect [s:008][s:042].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with a discrete outcome distribution where we verify the key identity from Proposition 1: the ATE for $m(aY) = \log(1+aY)$ decomposes into intensive and extensive margin contributions, and the extensive margin term grows as $\log(a)$ [d:toy_check].

Suppose $P(Y(1)=5)=0.3$, $P(Y(1)=0)=0.7$, $P(Y(0)=3)=0.4$, $P(Y(0)=0)=0.6$, with independence between $Y(1)$ and $Y(0)$ for simplicity. The ATE for $\log(1+aY)$ is $\theta(a) = E[\log(1+aY(1))] - E[\log(1+aY(0))]$. As $a\to\infty$, the extensive-margin individuals (those moving from 0 to positive) contribute $\log(a)$ terms that dominate [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy distributions: Y(1) and Y(0) are independent
# P(Y(1)=5)=0.3, P(Y(1)=0)=0.7; P(Y(0)=3)=0.4, P(Y(0)=0)=0.6
y1_vals, y1_probs = np.array([5.0, 0.0]), np.array([0.3, 0.7])
y0_vals, y0_probs = np.array([3.0, 0.0]), np.array([0.4, 0.6])

def ate_log1p(a):
    """ATE for log(1 + a*Y) under independence."""
    e1 = np.sum(y1_probs * np.log1p(a * y1_vals))
    e0 = np.sum(y0_probs * np.log1p(a * y0_vals))
    return e1 - e0

# Extensive margin: P(Y(1)>0) - P(Y(0)>0) = 0.3 - 0.4 = -0.1 (negative)
ext_margin = 0.3 - 0.4  # = -0.1
assert ext_margin < 0, "Extensive margin is negative in this toy"

# Verify: as a grows, ATE decreases (more negative) since ext_margin < 0
a_small, a_large = 1.0, 1000.0
assert ate_log1p(a_large) < ate_log1p(a_small), \
    "Negative ext margin => ATE decreases with scale"

# Verify approximation: theta(a_large) - theta(a_small) ≈ log(a_large/a_small) * ext_margin
ratio = (ate_log1p(10000.0) - ate_log1p(1000.0)) / np.log(10.0)
assert abs(ratio - ext_margin) < 0.05, \
    f"ATE change ≈ log(a) * ext_margin, got ratio={ratio:.4f}, ext_margin={ext_margin}"

# Verify: as a → 0, ATE → 0 (Proposition 1 boundary condition)
assert abs(ate_log1p(1e-10)) < 1e-8, \
    "ATE should converge to 0 as a → 0"
```

The final assertion confirms that for large $a$, the change in ATE from scaling by a factor of 10 is approximately $\log(10)$ times the extensive margin effect $P(Y(1)>0)-P(Y(0)>0)$, exactly as predicted by the paper's approximation in equation (2) [s:025][s:030].

## 6. Verification & Where It Breaks

The theoretical results are verified through both formal proofs (Proposition 1's continuity and divergence conditions) and empirical replication of 10 AER papers [s:038]. In half the replicated papers, multiplying the outcome by 100 changed the estimated treatment effect by more than 100% of the original estimate, and the sensitivity closely tracked $\log(100)$ times the extensive margin effect [s:008][s:042]. The results break down or require modification in several settings: (1) when there is no extensive margin effect ($P(Y(1)=0)=P(Y(0)=0)$), scale-dependence still exists but is not arbitrarily large [s:036]; (2) when $Y$ can take negative values, the $\operatorname{arcsinh}$ transformation is sometimes used but the paper's framework assumes $Y\in[0,\infty)$ [s:017]; (3) for continuous treatments, the results extend to any contrast of the form $\int\omega(d)E[m(aY(d))]$ [s:032]. The trilemma also implies that no single "best" transformation exists—researchers must choose which property to sacrifice based on their specific economic question [s:010].
