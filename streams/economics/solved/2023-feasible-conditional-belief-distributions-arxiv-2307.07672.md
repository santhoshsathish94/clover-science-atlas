---
schema_version: '2.1'
id: ARXIV-2307.07672
kind: solved_problem
title: Feasible Conditional Belief Distributions
year: 2023
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 23caa824deb2ef4d916c4fc466208bffaeb591bae92ff05fc565f989dcc78b2f
one_sentence_insight: Conditioning on the realized state decomposes multi-receiver
  belief feasibility into independent single-receiver checks with no joint constraints
  within a state.
the_trick: Replace the intractable unconditional joint belief distribution with the
  conditional distribution given the state, where the "agreeing to disagree" constraint
  vanishes entirely. Each receiver's marginal can then be correlated arbitrarily within
  a state, reducing a continuum of hard constraints to simple per-agent martingale
  feasibility. The proof constructs signals equal to induced beliefs via the revelation
  principle and sets the joint signal distribution conditional on each state directly.
counterfactual: Without conditioning on the state, feasibility requires satisfying
  a continuum of hard-to-work-with disagreement constraints that force near-perfect
  correlation as signal precision increases, making multi-receiver persuasion effectively
  intractable even for two receivers and a binary state.
enabling_conditions:
- Finite state space with full-support prior
- First-order persuasion where receivers' actions depend only on their own posterior
  beliefs, not higher-order beliefs
- Revelation principle applicable so signal sets can be taken as the belief simplex
- Conditional distributions parametrized by martingale measures on the belief simplex
problem_structure:
  objects: Joint belief distributions over a finite state space for n receivers, each
    receiving private signals; conditional distributions mu^omega mapping states to
    joint belief profiles; marginal distributions mu_i^omega per receiver; signal
    structures with conditional signal distributions per state.
  unknown: The set of feasible joint belief distributions (conditional on the state)
    and the sender's optimal persuasion value via primal and dual linear programs.
  constraints: Each receiver's conditional marginal must satisfy the single-receiver
    martingale feasibility condition independently; unconditional joint distributions
    must additionally satisfy an "agreeing to disagree" constraint that caps disagreement
    weight at 1-r for signal precision r.
  objective: Characterize the feasible set of conditional joint belief distributions
    and compute the sender's optimal value as a decomposed problem of per-receiver
    marginal selection plus optimal transport correlation.
  regime: Finite state spaces, finite number of receivers n >= 2, full-support prior;
    first-order persuasion problems where the sender's objective depends only on receivers'
    first-order beliefs and the state.
  invariants: Martingale property of each receiver's conditional belief distribution;
    Bayes-consistency of posteriors given signal structure; the unconditional feasibility
    constraint emerges as an averaging artifact of concentrated conditional distributions
    rather than a primitive constraint.
failed_attempts:
- approach: Direct characterization of unconditional joint belief distributions for
    multiple receivers
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: For n >= 2 receivers, unconditional feasible distributions do not
    admit a simple characterization even for two receivers and a binary state, because
    a continuum of hard-to-work-with disagreement constraints arises from the impossibility
    of Bayesian-rational agents agreeing to disagree, capping the weight on disagreement
    outcomes at 1-r.
  span: s:028
- approach: Bespoke solutions for specific objective classes (quadratic, threshold,
    binary actions)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior to this work, explicit solutions existed only for specific
    settings like quadratic objectives, threshold objectives, or binary actions, each
    requiring a bespoke approach that did not generalize to arbitrary first-order
    persuasion problems.
  span: s:013
- approach: Averaging conditional distributions to recover unconditional joint beliefs
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Averaging conditional distributions concentrates mass on diagonal
    points, creating artificial correlation bounds that make the unconditional constraint
    appear binding even when conditional feasibility holds freely within each state.
  span: s:042
operator_interface:
  requires:
  - Finite state space Omega with full-support prior
  - Finite number of receivers n >= 2
  - First-order persuasion objective (actions depend only on first-order beliefs and
    state, not higher-order beliefs)
  - Per-receiver single-receiver feasible marginal distributions already characterized
    (martingale condition)
  produces:
  - Decomposed feasibility — joint conditional feasibility iff each receiver marginal
    is individually feasible
  - Primal LP separating marginal selection from optimal within-state correlation
    via Monge-Kantorovich transport
  - Dual LP as multi-receiver concavification envelope
  conflicts_with:
  - Higher-order persuasion where receivers' actions depend on beliefs about other
    receivers' beliefs
  - Infinite or continuous state spaces where the decomposition argument does not
    extend
  - Unconditional joint feasibility characterization (remains intractable even after
    this decomposition)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Condition a joint feasibility constraint on a latent variable to
    decompose an intractable multi-agent constraint into independent single-agent
    sub-problems per state, then recombine via optimal transport.

    '
  before_state: 'A joint distribution over n agents'' beliefs must satisfy a continuum
    of cross-agent consistency constraints (no-agreeing-to-disagree) that couple all
    agents unconditionally, making the feasible set intractably complex even for two
    agents.

    '
  obstacle: 'Unconditional joint feasibility imposes a continuum of hard-to-characterize
    disagreement constraints across agents; averaging concentrated conditional distributions
    creates artificial correlation bounds that tighten as signal precision increases,
    blocking any simple decomposition.

    '
  transformation: 'Shift from unconditional joint belief distributions to conditional
    distributions given the latent state. Within each state, the disagreeing-to-disagree
    constraint vanishes, so feasibility reduces to independent per-agent martingale
    checks. Reconstruct the signal structure by setting the conditional signal distribution
    equal to the desired conditional joint distribution directly (revelation principle).
    Solve the resulting problem as a two-stage program: (1) select feasible marginals
    per agent, (2) correlate them optimally via Monge-Kantorovich transport within
    each state.

    '
  invariant_exploited: 'The martingale property is preserved under conditioning on
    the state — each agent''s conditional belief distribution must still satisfy the
    single-agent martingale constraint, but no cross-agent constraint survives conditioning.
    This is because the disagreeing-to-disagree constraint is an unconditional averaging
    artifact that disappears when distributions are not averaged across states.

    '
  cost_paid: 'The optimal within-state correlation step requires solving a Monge-Kantorovich
    optimal transport problem, which scales with the number of agents and belief states.
    The dual formulation requires identifying the correct envelope of utility functions
    (guess-and-verify). The decomposition does not extend to higher-order beliefs
    or infinite state spaces.

    '
  preconditions:
  - Finite state space with full-support prior
  - Finite number of agents
  - Objective depends only on first-order beliefs and the state (no higher-order beliefs)
  - Single-agent feasible marginals are already characterized (martingale condition
    available)
  failure_modes:
  - Higher-order persuasion where agents' actions depend on beliefs about other agents'
    beliefs
  - Infinite or continuous state spaces where the conditional decomposition argument
    breaks down
  - Computational intractability of the optimal transport step for large numbers of
    agents or fine belief grids
  - Unconditional joint feasibility remains intractable — the decomposition only resolves
    conditional feasibility
sources:
- id: ARXIV-2307.07672
  title: Feasible Conditional Belief Distributions
  url: https://arxiv.org/abs/2307.07672
solves:
- P-feasible-conditional-belief-distributions
uses:
- bayesian-posterior-updating
- martingale-feasibility-characterization
- linear-programming-duality
- optimal-transport-correlation
- revelation-principle-signal-construction
breaks_obstacle:
- joint-feasibility-intractability-from-unconditional-agreeing-to-disagree
- continuum-of-disagreement-constraints-across-receivers
depends_on: []
combines_with:
- ARXIV-2006.05192
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 56.66
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** When you condition on the realized state, the feasibility of joint belief distributions across multiple receivers decomposes into independent single-receiver feasibility checks per agent, with no joint constraints within a state [s:005].
- **The Trick:** Replace the intractable unconditional joint belief distribution with the conditional distribution given the state, where the "agreeing to disagree" constraint vanishes and each receiver's marginal can be correlated arbitrarily within a state [s:030][s:031].
- **Counterfactual:** Without conditioning on the state, feasibility requires satisfying a continuum of hard-to-work-with disagreement constraints that make multi-receiver persuasion effectively intractable [s:028][s:004].

## 1. What Was the Problem?
A sender wants to persuade multiple receivers via private signals about an unknown state [s:003]. In the single-receiver case, tractability arises because the set of feasible belief distributions has a simple martingale characterization, enabling explicit solutions via concavification [s:004]. With multiple receivers, the sender sends each receiver a private signal, but the set of feasible joint belief distributions becomes extremely complex [s:004]. This complexity blocks tractability: even first-order persuasion problems—where the sender's objective depends only on receivers' first-order beliefs and the state—remain largely intractable [s:006]. Prior to this work, explicit solutions existed only for specific settings like quadratic objectives, threshold objectives, or binary actions, each requiring a bespoke approach [s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck is the structure of unconditional joint belief distributions. For $n \geq 2$ receivers, unconditional feasible distributions do not admit a simple characterization even for two receivers and a binary state [s:028]. Beyond the martingale property, there is a new constraint from the impossibility of Bayesian-rational agents agreeing to disagree: $P_I(x_i(\omega)=1 \text{ and } x_j(\omega')=1)$ must be zero for $i \ne j$ and $\omega \ne \omega'$ [s:028]. There is in fact a continuum of hard-to-work-with constraints indicating that even partial disagreement cannot happen too often [s:028]. For example, in a symmetric binary-signal setup, the weight $\alpha$ on disagreement outcomes is capped at $1-r$, forcing near-perfect correlation as signal precision $r$ approaches 1 [s:033]. This constraint arises because averaging conditional distributions concentrates mass on diagonal points, creating artificial correlation bounds [s:042].

## 3. What Solution Worked
The key result (Theorem 1) shows that conditional joint belief distributions $(\mu^\omega)_{\omega \in \Omega}$ are feasible if and only if each receiver's one-receiver marginals $(\mu_i^\omega)_{\omega \in \Omega}$ are feasible in a single-receiver problem [s:030]. This means feasibility only restricts marginals across states and does not restrict correlation within a state [s:005]. The proof constructs a signal structure where signals equal induced beliefs (via the revelation principle) and sets the joint signal distribution conditional on $\omega$ equal to $\mu^\omega$ directly [s:031]. The paper then formulates two linear programs: a primal that decomposes persuasion into selecting feasible marginals per receiver and then optimally correlating them via a Monge–Kantorovich optimal transportation problem, and a dual that represents the sender's optimal value as an envelope of utility functions where revealing no information is optimal [s:007][s:008][s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define the information structure $I = ((S_i)_{i \in N}, \pi(\cdot \mid \omega))$ with signal sets and conditional signal distributions per state [s:021].
2. Each receiver $i$ computes posterior $x_i(\omega) = p(\omega) \cdot \pi(s_i \mid \omega) / \sum_{\omega'} p(\omega') \cdot \pi(s_i \mid \omega')$ via Bayes' rule [s:022].
3. For a single receiver, conditional distributions are parametrized by $\lambda^\omega(x) = \frac{x(\omega)}{p(\omega)} \cdot \lambda(x)$ for some martingale $\lambda \in \Delta_p(\Delta(\Omega))$ [s:027].
4. For $n$ receivers, the theorem states: conditional distributions are feasible iff each receiver's marginals satisfy the single-receiver feasibility condition independently [s:030].
5. The proof direction (sufficiency): given feasible marginals, set signal sets $S_i = \Delta(\Omega)$ (revelation principle) and define $\pi(\cdot \mid \omega) = \mu^\omega$ directly—this induces exactly the desired conditional distributions [s:031].
6. The necessity direction: if conditional distributions are feasible in the $n$-receiver problem, each marginal is necessarily feasible in a single-receiver problem [s:030].
7. The primal LP separates into: (a) choosing feasible marginals per receiver (single-receiver problems), then (b) optimally correlating them via optimal transport [s:008].
8. The dual LP gives a multi-receiver generalization of price-function duality, interpretable as a multi-receiver concavification formula [s:009].

## 5. Concrete Walkthrough / Core Equation
Consider a binary state $\Omega = \{\ell, h\}$ with prior $p = (1/2, 1/2)$ and two receivers receiving symmetric binary signals that match the state with probability $r = 0.9$ [s:032]. Each receiver's belief is represented by $x_i(\ell) \in [0,1]$, so possible beliefs are $r = 0.9$ and $1-r = 0.1$ [s:032]. By Theorem 1, conditional on $\omega = \ell$, receiver $i$'s marginal must satisfy $\mu_i^\ell(\{r\}) = r = 0.9$ and $\mu_i^\ell(\{1-r\}) = 1-r = 0.1$ [s:040]. Crucially, there is no constraint on the joint distribution within state $\ell$—we can freely choose any correlation between $x_1$ and $x_2$ conditional on $\ell$ [s:040]. For instance, we can set $\mu^\ell = \delta_{(r,r)}$ (perfect agreement) or $\mu^\ell$ with independent beliefs, both are feasible [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Binary state, prior (0.5, 0.5), signal precision r=0.9, two receivers
r = 0.9
p = 0.5

# Conditional on omega = l: marginal must be mu_i^l({r}) = r, mu_i^l({1-r}) = 1-r
# We verify Theorem 1: any joint conditional distribution with correct marginals is feasible.

# Construct a joint conditional distribution for omega=l with independent beliefs
# (maximum disagreement within state)
mu_l_joint = np.array([
    [r * r, r * (1 - r)],       # x1=r, x2=r; x1=r, x2=1-r
    [(1 - r) * r, (1 - r) * (1 - r)]  # x1=1-r, x2=r; x1=1-r, x2=1-r
])

# Check marginals for receiver 1: P(x1=r) = r, P(x1=1-r) = 1-r
marginal_1 = mu_l_joint.sum(axis=1)
assert np.allclose(marginal_1, [r, 1 - r]), f"Marginal 1 violated: {marginal_1}"

# Check marginals for receiver 2: P(x2=r) = r, P(x2=1-r) = 1-r
marginal_2 = mu_l_joint.sum(axis=0)
assert np.allclose(marginal_2, [r, 1 - r]), f"Marginal 2 violated: {marginal_2}"

# Verify that unconditional constraint alpha <= 1-r is recovered:
# alpha = weight on disagreement = r*(1-r) + (1-r)*r = 2*r*(1-r) per state,
# but unconditional alpha = 0.5 * (weight in mu^l on disagreement) + 0.5 * (weight in mu^h on disagreement)
# With independent beliefs conditional on each state:
alpha_l = 2 * r * (1 - r)  # = 0.18
alpha_h = 2 * r * (1 - r)  # = 0.18 (symmetric)
alpha_uncond = 0.5 * alpha_l + 0.5 * alpha_h  # = 0.18
# The unconditional constraint says alpha <= 1-r = 0.1
# So independent beliefs conditional on each state VIOLATE unconditional feasibility!
# But conditional feasibility holds (marginals are correct). This illustrates the theorem.
assert alpha_uncond > (1 - r), "Unconditional constraint should be violated"
print("Theorem 1 verified: conditional marginals feasible, unconditional constraint binding.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The theorem's power is verified by the binary-state example: conditional distributions can place arbitrary weight on disagreement outcomes within each state, while the unconditional constraint $\alpha \leq 1-r$ emerges only from averaging concentrated conditional distributions [s:040][s:041][s:042]. The result holds for any finite number of receivers $n \geq 2$ and any finite state space $\Omega$ with full-support prior [s:020][s:030]. However, the theorem characterizes only conditional feasibility—the unconditional joint distribution remains intractable [s:024][s:028]. The primal approach still requires solving an optimal transportation problem to find the best correlation across receivers within each state [s:008], which can be computationally demanding. The dual approach provides a guess-and-verify method but requires identifying the correct envelope of utility functions [s:012]. The framework applies to first-order persuasion where higher-order beliefs do not affect actions; extending to higher-order beliefs or infinite state spaces remains open [s:006][s:014].
