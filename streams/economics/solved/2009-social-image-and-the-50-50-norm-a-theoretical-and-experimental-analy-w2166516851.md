---
schema_version: '2.1'
id: W2166516851
kind: solved_problem
title: 'Social Image and the 50-50 Norm: A Theoretical and Experimental Analysis of
  Audience Effects'
year: 2009
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9c5475715d38a2d9a776af6ee4fe08713c66876316910489824cb2e42fc2ce06
one_sentence_insight: The 50-50 split in the dictator game is driven by people's desire
  to be perceived as fair, not by intrinsic fairness alone.
the_trick: Andreoni and Bernheim model the dictator as a sender in a signaling game
  whose utility includes a social-image term m, so the audience's inference about
  the dictator's fairness type t feeds back into his payoff. When anonymity is removed,
  a pool at equal division emerges as the unique D1-refined equilibrium whenever the
  population contains sufficiently fair-minded types.
counterfactual: Without the social-image channel—i.e., in a purely anonymous dictator
  game—the standard fairness hypothesis with a differentiable utility function cannot
  explain why anyone would choose equal division, and no pool at x = 1/2 would arise.
enabling_conditions:
- The audience observes the dictator's transfer choice x and forms posterior beliefs
  about his fairness type t
- The population distribution H of fairness types contains sufficiently fair-minded
  types (t > t*_00)
- The D1 equilibrium refinement is applied to select a unique separating equilibrium
  from the restricted set Q1
- Nature's intervention probability p and forced transfer x0 are exogenously specified,
  enabling the extended double-pool structure
problem_structure:
  objects: A continuum of dictator types t drawn from distribution H on [0, t_bar],
    each choosing a transfer x in [0,1] from a unit endowment. An audience A maps
    observed x to posterior beliefs Phi, producing social image m = B(Phi). Nature
    may intervene with probability p to impose a forced transfer x0.
  unknown: The equilibrium action function Q(t) mapping each dictator type to a transfer,
    and the resulting distribution of observed transfers—specifically whether a pool
    (mass point) at x = 1/2 exists.
  constraints: 'Single-crossing fails at x = 1/2: indifference curves decline below
    1/2 but rise above it, making x = 1/2 a natural boundary. The audience only observes
    outcomes, not strategies. The D1 refinement restricts off-equilibrium beliefs
    to the set Q1 or Q2.'
  objective: Prove existence and uniqueness of a D1-refined perfect Bayesian equilibrium
    with a pool at equal division, and derive comparative statics of pool masses with
    respect to nature's intervention probability p.
  regime: Finite type space with continuous distribution H; no asymptotic regime—results
    hold for any population distribution satisfying the sufficient-fairness condition
    t > t*_00.
  invariants: The separating equilibrium path S(t) is strictly increasing in t and
    hits x = 1/2 at a unique type t*_r_z. The cross-partial d2U/dxdt = -2(x - 1/2)
    flips sign at x = 1/2, anchoring the pool location regardless of functional form
    details.
failed_attempts:
- approach: Pure altruism or fairness-preference models (Fehr-Schmidt 1999, Bolton-Ockenfels
    2000) with differentiable utility
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: These models can only reconcile with the observed 50-50 split by
    assuming the utility function is fortuitously kinked at equal division, or that
    the distribution of preferences contains gaps and atoms, or that dictators are
    boundedly rational—none of which are theoretically satisfying or predictive.
  span: s:003
- approach: Pure fairness models applied to anonymous dictator games without audience
    effects
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Neither altruism nor a preference for fairness explains why observability
    and audiences play such an important role in determining the norm's strength,
    leaving a key experimental pattern entirely unaccounted for.
  span: s:003
operator_interface:
  requires:
  - A population of heterogeneous agent types drawn from a known or estimable distribution
    on a bounded interval
  - A signal space with a natural interior reference point where type-dependent marginal
    costs cross zero
  - An audience or observer that forms posterior beliefs about agent type from observed
    signals
  - A single-crossing condition that holds on one side of the reference point but
    reverses on the other
  produces:
  - A unique D1-refined equilibrium exhibiting a probability mass pool at the reference
    point
  - Comparative statics mapping exogenous intervention probability to pool masses
    at competing signal values
  - A separating ODE whose solution curve is strictly monotone in type and hits the
    reference point at a unique threshold type
  conflicts_with:
  - Populations lacking sufficiently fair-minded (high-type) agents below the threshold
    t*, in which case no pool at the reference point exists
  - Settings where the audience observes the full strategy set rather than only realized
    outcomes, breaking the signaling structure
  - Domains where the single-crossing reversal at the reference point does not hold
    (e.g., monotone marginal costs throughout)
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A signaling game with a type-dependent utility whose cross-partial
    with the signal reverses sign at an interior reference point is refined via D1
    to yield a unique equilibrium with a probability mass pool at that reference point,
    provided the type distribution contains sufficiently high types.

    '
  before_state: 'A population of heterogeneous agents with private types on [0, t̄],
    a continuum of possible signals, and a fairness or cost-of-deviation term that
    penalizes departure from an interior reference point x* = 1/2. Without audience
    effects, no smooth utility model generates a mass point at x*; the equilibrium
    is fully separating or requires ad-hoc kinks.

    '
  obstacle: 'Pure preference-based models (altruism, fairness) cannot generate a pool
    at the reference point with a smooth utility function; they require fortuitous
    kinks, atoms in the preference distribution, or bounded rationality, and they
    cannot explain why observability changes behavior.

    '
  transformation: 'Augment the agent''s utility with a social-image term m = B(Φ)
    where Φ is the audience''s posterior CDF over types inferred from the observed
    signal. This creates a signaling game in which the cross-partial ∂²U/∂x∂t changes
    sign at x* = 1/2 (positive below, negative above), making x* a natural boundary.
    Solve the separating ODE S''(t) derived from the first-order condition, apply
    the D1 criterion to select a unique equilibrium action function Q_E within the
    restricted set Q₁, and prove that a pool at x* exists if and only if the population
    contains types above a threshold t*_{0,0}.

    '
  invariant_exploited: 'The sign-reversal of the cross-partial ∂²U/∂x∂t at the reference
    point x* = 1/2 creates a single-crossing boundary: higher types have lower marginal
    cost of increasing the signal below x* but higher marginal cost above x*. This
    structural asymmetry is what forces the separating equilibrium to converge to
    x* from both sides, enabling a pool.

    '
  cost_paid: 'The D1 refinement restricts the set of admissible audience beliefs to
    Q₁ (or Q₂), which is a strong selection criterion; alternative refinements may
    yield different or multiple equilibria. The model also requires the audience to
    observe only outcomes, not strategies, and assumes a specific functional form
    for the social-image mapping B(Φ). Monotonicity violations in real behavior (≈12%
    of subjects) indicate the equilibrium selection is not universally binding.

    '
  preconditions:
  - Type distribution H on [0, t̄] must place positive mass above the threshold t*_{0,0}
    for a pool at x* to exist
  - The utility function must exhibit a sign-reversing cross-partial ∂²U/∂x∂t at the
    reference point
  - The audience must form beliefs about type solely from the observed signal (no
    direct type observation)
  - The social-image function B(Φ) must be well-defined and monotone in the posterior
    belief
  failure_modes:
  - If the population lacks sufficiently high types (t < t*_{0,0}), no pool at x*
    emerges and the equilibrium is fully separating
  - If the audience can observe the full strategy set rather than just the realized
    signal, the signaling structure collapses and the social-image channel is neutralized
  - If the cross-partial does not reverse sign at any interior point, the mechanism
    for forcing convergence to a pool is absent
  - D1 refinement may not select a unique equilibrium in all parameterizations, leaving
    prediction indeterminate
sources:
- id: W2166516851
  title: 'Social Image and the 50-50 Norm: A Theoretical and Experimental Analysis
    of Audience Effects'
  url: https://doi.org/10.3982/ecta7384
solves:
- P-social-image-and-the-50-50-norm-a-theoretical-and-experi
uses:
- signaling-game-equilibrium-refinement
breaks_obstacle:
- non-smooth-utility-indifference-pool
- audience-blind-fairness-explanation-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 0cbc7181ce90
  domain_engineer:
    role: eng-03
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 62.22
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The 50-50 norm in the dictator game is driven not by intrinsic fairness preferences alone, but by people's desire to be *perceived* as fair, which creates a signaling equilibrium with a pool at equal division [s:001].
- **The Trick:** Andreoni and Bernheim model the dictator as a sender in a signaling game whose utility includes a social-image term $m$ (how the audience infers his fairness type $t$), so that when anonymity is removed, a pool at $x = 1/2$ emerges as the unique D1-refined equilibrium whenever the population contains sufficiently fair-minded types [s:010].
- **Counterfactual:** Without the social-image channel—i.e., in a purely anonymous dictator game with $p=0$—the standard fairness hypothesis with a differentiable utility function cannot explain why anyone would choose equal division, and no pool at $x=1/2$ would arise [s:003].

## 1. What Was the Problem?
Equal division of monetary rewards is a widely observed behavioral norm across joint ventures, share tenancy, bequests, and negotiations [s:002]. In the laboratory dictator game, where one party has all bargaining power, typically 20 to 30 percent of subjects voluntarily cede half of a fixed payoff to another individual [s:002]. The core puzzle is that the leading theories—altruism or concerns for fairness—cannot account for key experimental patterns, particularly why observability and audiences play such an important role in determining the norm's strength [s:003]. With a differentiable utility function, the fairness hypothesis alone cannot explain why anyone would choose equal division [s:003]. The problem is to develop a theory that accounts for the 50-50 norm in the dictator game and explains why audiences matter [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The leading theories invoke altruism or concerns for fairness (e.g., Fehr and Schmidt [1999], Bolton and Ockefels [2000]) [s:003]. One can reconcile those hypotheses with the observed distribution of choices, but only by making awkward assumptions—for example, that the utility function is fortuitously kinked, that the underlying distribution of preferences contains gaps and atoms, or that dictators are boundedly rational [s:003]. Moreover, neither altruism nor a preference for fairness explains why observability, and hence audiences, play such an important role in determining the norm's strength [s:003]. The bottleneck is that pure fairness models lack a mechanism to generate a *pool* at exactly $x = 1/2$; they require discontinuous or kinked utility functions to rationalize equal division, which is theoretically unsatisfying and cannot explain audience effects [s:003].

## 3. What Solution Worked
Andreoni and Bernheim supplement the fairness hypothesis with the assumption that people like to be perceived as fair, incorporating that desire directly into the utility function as a social-image term $m$ [s:003]. The dictator's total payoff becomes $U(x, m, t) = F(1-x, m) + tG(x - x_F)$, where $F$ captures consumption and image concerns, $t$ indexes fairness preference, and $G$ measures departure from the fairest outcome [s:006]. The audience $A$ forms beliefs about the dictator's type $t$ from his observed transfer $x$, yielding a social image $B(\Phi)$ that depends on the audience's posterior CDF $\Phi$ [s:007]. The resulting signaling game produces a unique D1-refined equilibrium with a pool at equal division when the population contains sufficiently fair-minded types ($t > t^*_{0,0}$) [s:010]. The model extends to an "extended dictator game" where nature intervenes with probability $p$ and imposes transfer $x_0$, generating two pools—one at $x_0$ and one at $1/2$—with comparative statics predicting that increasing $p$ shrinks the equal-division pool and grows the lower pool [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the signaling structure.** Nature draws a dictator type $t$ from distribution $H$ on $[0, \bar{t}]$; the dictator chooses transfer $x \in [0,1]$; the audience infers $t$ from $x$ via mapping $P$, producing social image $m = B(\Phi)$ [s:006].
2. **Establish single-crossing failure at $x = 1/2$.** The indifference curve through any point $(x, m)$ declines if $x < 1/2$ but rises if $x > 1/2$, because a more fair-minded dictator incurs a smaller utility penalty when increasing the transfer below $1/2$ but a larger penalty above $1/2$ [s:007]. This makes $x = 1/2$ a natural boundary on chosen signals [s:011].
3. **Derive the separating ODE.** In a separating region, the first-order condition yields $S'(t) = -\frac{F_2 \cdot tG'(S(t)-1/2) - F_1}{\cdot}$, a nonlinear ODE whose solution $S_{r,z}(t)$ is strictly increasing in $t$ and hits $x = 1/2$ at a unique type $t^*_{r,z}$ [s:009].
4. **Apply D1 refinement.** The D1 criterion insists the audience attribute any off-equilibrium action to the type that would choose it for the widest range of conceivable inferences, which selects a unique equilibrium action function $Q_E$ within the restricted set $\mathcal{Q}_1$ [s:008].
5. **Prove existence of the 50-50 pool.** Theorem 1 shows that a pool at equal division exists if and only if $t > t^*_{0,0}$, i.e., the population contains sufficiently fair-minded types [s:010].
6. **Extend to nature's intervention.** With $p > 0$ and forced transfer $x_0$, Theorem 3 shows the equilibrium features a double-pool or blended double-pool structure, with a pool at $x_0$ (where selfish types "hide" by mimicking nature's choice) and a pool at $1/2$ [s:015].
7. **Derive comparative statics.** Theorem 4 shows that as $p$ increases, the mass at $x_0$ grows and the mass at $x = 1/2$ shrinks, because both $t_0$ and $t_1$ are monotonically increasing in $p$ [s:015].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified linear specification where $F(c, m) = c + m$ and $G(x - 1/2) = -(x - 1/2)^2$, so the dictator's payoff is $U(x, m, t) = (1-x) + m - t(x - 1/2)^2$ [d:toy_check]. The social image is $m = t$ (the audience reads the type directly in a separating equilibrium). The first-order condition for the separating path gives $S'(t) = \frac{2t(S(t) - 1/2) - 1}{1}$, which simplifies to $S'(t) = 2tS(t) - t - 1$. We verify that at $x = 1/2$, the indifference curve slope condition flips sign: for $x < 1/2$, a higher-$t$ type has a lower marginal cost of increasing $x$, while for $x > 1/2$, a higher-$t$ type has a higher marginal cost [d:toy_check].

```python
# [d:toy_check]
import sympy as sp

x, t, m = sp.symbols('x t m', real=True)
# U(x, m, t) = (1 - x) + m - t*(x - 1/2)**2
U = (1 - x) + m - t * (x - sp.Rational(1, 2))**2

# In a separating equilibrium, m = t (audience reads type from x)
U_sep = U.subs(m, t)

# First-order condition: dU/dx = 0
dU_dx = sp.diff(U_sep, x)
# dU/dx = -1 - 2*t*(x - 1/2)

# Cross-partial d²U/dx dt determines single-crossing direction
d2U_dxdx_dt = sp.diff(dU_dx, t)
# d²U/dx dt = -2*(x - 1/2)

# At x < 1/2: cross-partial > 0 → higher t has higher marginal utility of x
cross_at_below = d2U_dxdx_dt.subs(x, sp.Rational(1, 4))  # x=1/4 < 1/2
# At x > 1/2: cross-partial < 0 → higher t has lower marginal utility of x
cross_at_above = d2U_dxdx_dt.subs(x, sp.Rational(3, 4))  # x=3/4 > 1/2

assert cross_at_below > 0, "Single-crossing holds below 1/2"
assert cross_at_above < 0, "Single-crossing fails above 1/2"
```

## 6. Verification & Where It Breaks
The experimental predictions were confirmed with striking precision. In Condition 0 ($x_0 = 0$), 57 percent of dictators divided the prize equally when $p = 0$, and as $p$ increased, the spike at $x = 10$ shrank while the spike at $x = 0$ grew [s:019]. In Condition 1 ($x_0 = 1$), 69 percent divided equally at $p = 0$; as $p$ rose to 0.75, the fraction choosing $x = 1$ rose from 3 percent to 48 percent while the fraction choosing $x = 10$ fell from 69 percent to 34 percent [s:020]. Random-effects probit models confirm statistical significance: the marginal effect of $p \geq 0.25$ on choosing $x = x_0$ is $0.467^{***}$, and on choosing $x = 10$ is $-0.532^{***}$ [s:021]. The theory breaks down or faces limitations in several ways: monotonicity violations occur for about 11.9 percent of subjects [s:022]; the model assumes the audience lacks information about the dictator's strategy (only observes outcomes), which may not hold in all settings [s:017]; and the D1 refinement, while selecting a unique equilibrium, relies on a specific restriction to the set $\mathcal{Q}_1$ or $\mathcal{Q}_2$, leaving open whether other equilibrium refinements would yield different predictions [s:008].
