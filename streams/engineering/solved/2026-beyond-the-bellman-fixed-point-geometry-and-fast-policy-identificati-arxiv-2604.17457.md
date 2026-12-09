---
schema_version: '2.1'
id: ARXIV-2604.17457
kind: solved_problem
title: 'Beyond the Bellman Fixed Point: Geometry and Fast Policy Identification in
  Value Iteration'
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 7a0642daa9b0aea716f720f5170bdce7389f0a813039ba5ed598bebcace647d8
one_sentence_insight: Q-VI identifies the optimal policy in finite time by projecting
  error dynamics away from the all-ones direction, which does not affect action orderings,
  yielding a faster transverse convergence rate than the classical contraction factor.
the_trick: Project the Q-VI error dynamics orthogonally away from the all-ones direction
  span(1), which leaves every statewise action ordering unchanged, producing restricted
  switching matrices whose joint spectral radius can be strictly smaller than the
  classical contraction rate gamma. This decomposition separates fast transverse approach
  to the invariant tube around X_1 (policy identification) from slower all-ones convergence
  to Q*, revealing a two-stage trajectory structure invisible to the single-rate analysis.
counterfactual: Without projecting out span(1), the analysis collapses to the single
  rate gamma for all directions, conflating policy identification with full Q-function
  convergence and missing the two-stage trajectory structure entirely.
enabling_conditions:
- Optimal-class separation S_sep is nonempty, ensuring a positive gap Delta_bar that
  defines the invariant tube radius
- The restricted joint spectral radius rho_bar of projected switching matrices is
  strictly less than gamma, which requires uniform scrambling products or Dobrushin-type
  conditions and no deterministic policy inducing a nontrivial unit-modulus mode
- The tie-broken greedy policy is well-defined, giving a deterministic mode-selection
  rule for the affine switching system representation
problem_structure:
  objects: Q-functions (vectors in R^n where n = |S| x |A|), the optimal Q-function
    Q*, the affine space X_1 = Q* + span(1), the practically optimal solution set
    X* (POSS), an invariant tube T_delta around X_1, and a family of affine switching
    matrices selected by tie-broken greedy policies.
  unknown: The finite entrance time to the invariant tube T_delta (equivalently, the
    first iteration at which the greedy policy becomes optimal) and the transverse
    convergence rate governing that entrance.
  constraints: Adding any constant alpha*1 to Q* preserves all statewise action orderings,
    so X_1 is contained in X*. The Bellman operator is a gamma-contraction in the
    infinity norm. The restricted JSR satisfies rho_bar <= gamma by construction.
    No deterministic policy may induce a nontrivial unit-modulus eigenvalue (e.g.,
    multiple closed communicating classes or periodicity).
  objective: Characterize the geometry of the Q-VI trajectory relative to X_1, prove
    finite-time POSS identification, and bound the transverse convergence rate via
    the restricted joint spectral radius.
  regime: Finite-state, finite-action discounted MDPs with discount factor gamma in
    (0,1); discrete-time affine switching system dynamics; non-asymptotic finite-time
    convergence regime.
  invariants: The transverse distance dist_2(Q_k, X_1) is invariant to any all-ones
    shift of Q_k. The projected error z_k = proj(e_k) captures exactly the component
    of Q-VI error that affects action orderings. The invariant tube T_delta is preserved
    under the Bellman operator once entered.
failed_attempts:
- approach: Classical contraction argument treating all-ones and transverse directions
    together at the single rate gamma
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The classical contraction argument treats the all-ones direction
    and transverse directions together, giving the single rate gamma for convergence
    to Q*, which obscures the fact that adding a constant alpha*1 to Q* preserves
    every statewise action ordering and that transverse convergence can be strictly
    faster.
  span: s:010
- approach: Existing geometric and polytope approaches focused on value-function geometry
    and policy improvement
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing geometric and polytope approaches focus on value-function
    geometry and policy improvement rather than Q-VI trajectory geometry relative
    to X_1, so they do not capture the invariant tube structure or the projected switching
    dynamics that govern finite-time POSS identification.
  span: s:014
- approach: Turnpike results studying finite identification through turnpike functions
    for VI
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Turnpike results study finite identification through turnpike functions
    for VI, not Q-VI trajectory geometry, invariant tubes, and projected switching
    dynamics, leaving the two-stage convergence structure of Q-VI uncharacterized.
  span: s:015
operator_interface:
  requires:
  - A switching dynamical system whose active mode is selected by a greedy policy
    extraction from the current iterate
  - A distinguished nuisance direction (all-ones vector) along which the target quantity
    is invariant
  - A positive separation gap ensuring a nondegenerate invariant tube exists around
    the target affine space
  produces:
  - Finite-time entrance guarantee into an invariant tube contained in the practically
    optimal solution set
  - A strictly faster transverse convergence rate governed by the restricted joint
    spectral radius
  - A two-stage trajectory decomposition separating fast policy identification from
    slower full convergence
  conflicts_with:
  - Systems where a deterministic policy induces a unit-modulus eigenvalue (e.g.,
    multiple closed communicating classes or periodicity), preventing the restricted
    JSR from being strictly smaller than the classical contraction rate
  - Degenerate cases where no action separation exists (every action is optimal at
    every state), collapsing the invariant tube to zero width
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Project the error dynamics of a switching system orthogonally onto
    the complement of a nuisance subspace along which the target quantity is invariant,
    yielding a restricted operator family whose joint spectral radius can be strictly
    smaller than the original contraction rate, thereby separating fast transverse
    convergence from slower nuisance-direction convergence.

    '
  before_state: 'A switching dynamical system on R^n whose convergence is governed
    by a single contraction rate gamma applied uniformly to all directions, conflating
    the component of the error that affects the decision-relevant output with a component
    along a nuisance direction that does not.

    '
  obstacle: 'The nuisance direction (a one-dimensional subspace along which the target
    quantity is invariant) is entangled with all other directions under the single
    contraction bound, preventing identification of a faster rate for the decision-relevant
    transverse component and obscuring finite-time policy identification.

    '
  transformation: 'Apply the orthogonal projection proj = I - (1/n) * 1 * 1^T to decompose
    the error into a nuisance component (along span(1)) and a transverse component;
    restrict each switching matrix A_i to proj * A_i * proj, obtaining a restricted
    matrix family whose joint spectral radius rho_bar <= gamma, with strict inequality
    when the restricted family contracts faster transversally.

    '
  invariant_exploited: 'The target quantity is invariant under translation along the
    nuisance subspace span(1): adding any scalar multiple of 1 to the state does not
    change the decision-relevant output (action ordering). This makes the orthogonal
    complement of span(1) the natural domain for measuring progress toward the target
    set.

    '
  cost_paid: 'Computation of the restricted joint spectral radius of the projected
    matrix family, which is NP-hard in general but can be bounded via Dobrushin coefficients,
    scrambling products, or span-seminorm contractions; additionally requires a positive
    separation gap to guarantee a nondegenerate invariant tube.

    '
  preconditions:
  - The switching system has a distinguished one-dimensional nuisance subspace along
    which the decision-relevant output is invariant
  - A positive separation gap exists between the best and second-best action values
    at at least one state, ensuring a nondegenerate invariant tube
  - The restricted joint spectral radius of the projected switching family is well-defined
    (finite matrix family, finite dimension)
  failure_modes:
  - A deterministic policy induces a unit-modulus eigenvalue in the restricted family
    (e.g., multiple closed communicating classes or periodicity), preventing rho_bar
    < gamma
  - No action separation exists at any state (degenerate case), collapsing the invariant
    tube to zero width and making finite-time identification impossible
  - The nuisance subspace is not exactly one-dimensional or not aligned with a direction
    of invariance, requiring a more complex quotient decomposition
sources:
- id: ARXIV-2604.17457
  title: 'Beyond the Bellman Fixed Point: Geometry and Fast Policy Identification
    in Value Iteration'
  url: https://arxiv.org/abs/2604.17457
solves:
- P-beyond-the-bellman-fixed-point-geometry-and-fast-policy-
uses:
- orthogonal-projection-onto-complement-subspace
- joint-spectral-radius-of-switching-family
- invariant-tube-construction
breaks_obstacle:
- single-rate-contraction-conflates-policy-identification-with-full-convergence
- all-ones-direction-masks-faster-transverse-convergence
depends_on: []
combines_with:
- ARXIV-2001.06231
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 54.35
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
- **One-Sentence Insight:** Q-VI identifies the optimal action class in finite time by entering an invariant tube around $\mathcal{X}_1 = Q^* + \operatorname{span}(\mathbf{1})$, which is contained in the practically optimal solution set (POSS), at a rate governed by the joint spectral radius (JSR) of the projected switching family restricted to directions transverse to $\mathcal{X}_1$ [s:001][s:009].
- **The Trick:** Project the Q-VI error dynamics orthogonally away from the all-ones direction $\mathbf{1}$, which does not affect action orderings, yielding a restricted switching family whose JSR $\bar{\rho}$ can be strictly smaller than the classical contraction rate $\gamma$, giving faster transverse convergence [s:010][s:037].
- **Counterfactual:** Without projecting out $\operatorname{span}(\mathbf{1})$, the analysis collapses to the single rate $\gamma$ for all directions, conflating policy identification with full Q-function convergence and missing the two-stage trajectory structure [s:010][s:033].

## 1. What Was the Problem?
Standard Q-VI analysis proves convergence to $Q^*$ at rate $\gamma$ via the Bellman operator's $\gamma$-contraction in the infinity norm [s:002][s:024]. However, this coarse account does not resolve when the induced greedy policy becomes optimal—the practically optimal solution set (POSS) $\mathcal{X}^*$, defined as the set of Q-functions whose tie-broken greedy policies are optimal [s:008][s:029]. The Q-function itself may not have converged to $Q^*$, yet the greedy policy extracted from it may already be optimal [s:008]. The problem is to characterize the geometry of the Q-VI trajectory relative to $\mathcal{X}_1 = Q^* + \operatorname{span}(\mathbf{1})$ and determine finite-time conditions for POSS identification [s:018][s:033].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The classical contraction argument treats the all-ones direction and transverse directions together, giving the single rate $\gamma$ for convergence to $Q^*$ [s:010]. This obscures the fact that adding a constant $\alpha\mathbf{1}$ to $Q^*$ preserves every statewise action ordering, so $\mathcal{X}_1 \subset \mathcal{X}^*$ [s:009][s:029]. Existing geometric and polytope approaches focus on value-function geometry and policy improvement rather than Q-VI trajectory geometry relative to $\mathcal{X}_1$ [s:014]. Turnpike results study finite identification through turnpike functions for VI, not Q-VI trajectory geometry, invariant tubes, and projected switching dynamics [s:015]. The bottleneck is the lack of a dynamical-systems decomposition that separates fast transverse approach from slower all-ones convergence [s:010][s:018].

## 3. What Solution Worked
The solution represents Q-VI as an affine switching system where the active mode is selected by the tie-broken greedy policy of the current iterate [s:009][s:028]. The key construction is an invariant tube $\mathcal{T}_\delta$ around $\mathcal{X}_1$ that is both contained in $\mathcal{X}^*$ and invariant under the Bellman operator [s:009][s:030]. Once iterates enter this tube, the tie-broken greedy policy is optimal, and entrance time is finite [s:009][s:031]. The rate of entrance is governed by projecting the Q-VI error dynamics orthogonally to $\operatorname{span}(\mathbf{1})$, yielding restricted matrices $\bar{A}_i = \operatorname{proj} A_i \operatorname{proj}$ whose JSR $\bar{\rho}$ satisfies $\bar{\rho} \leq \gamma$ [s:037][s:039]. When $\bar{\rho} < \gamma$, transverse convergence is strictly faster than the classical rate [s:001][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define POSS and affine space:** $\mathcal{X}^* := \{Q : \pi_Q(s) \in \Phi^*(s), \forall s\}$ and $\mathcal{X}_1 := Q^* + \operatorname{span}(\mathbf{1})$, where $\pi_Q$ is the tie-broken greedy policy [s:029]. Adding $\alpha\mathbf{1}$ preserves action orderings, so $\mathcal{X}_1 \subset \mathcal{X}^*$ [s:009][s:029].
2. **Construct invariant tube:** A sufficiently small tube $\mathcal{T}_\delta$ around $\mathcal{X}_1$ is both invariant under the Bellman operator and contained in $\mathcal{X}^*$ [s:030][s:031]. Tube entrance implies POSS entrance in finite time [s:031][s:032].
3. **Represent Q-VI as switching system:** Write $Q_{k+1} = R + \gamma P \Pi_{Q_k} Q_k$ where $\Pi_{Q_k}$ is selected by the tie-broken greedy policy, giving affine switching dynamics [s:028].
4. **Project out all-ones direction:** Define $\operatorname{proj} := I - \frac{1}{n}\mathbf{1}\mathbf{1}^\top$ and restricted matrices $\bar{A}_i = \operatorname{proj} A_i \operatorname{proj}$ [s:037]. The projected error $z_k = \operatorname{proj} e_k$ has norm equal to $\operatorname{dist}_2(Q_k, \mathcal{X}_1)$ [s:037].
5. **Bound restricted JSR:** The JSR $\bar{\rho} = \rho(\bar{A}_1, \ldots, \bar{A}_M)$ satisfies $\bar{\rho} \leq \gamma$ [s:039]. When $\bar{\rho} < \gamma$, the distance $\operatorname{dist}_2(Q_k, \mathcal{X}_1) \leq c_\varepsilon (\bar{\rho} + \varepsilon)^k \operatorname{dist}_2(Q_0, \mathcal{X}_1)$ decays faster than $\gamma^k$ [s:041][s:042].
6. **Two-stage trajectory:** Rapid transverse approach to $\mathcal{X}_1$ and policy identification, followed by slower convergence to $Q^*$ dominated by the remaining all-ones component [s:010][s:033].

## 5. Concrete Walkthrough / Core Equation
Consider a 2-state, 2-action MDP with $|\mathcal{S}| = 2$, $|\mathcal{A}| = 2$, so $n = 4$. Let $Q^* = [0, 1, 2, 3]^\top$ and $\mathbf{1} = [1, 1, 1, 1]^\top$. The affine space is $\mathcal{X}_1 = \{Q^* + \alpha\mathbf{1} : \alpha \in \mathbb{R}\}$ [s:029]. The projection is $\operatorname{proj} = I - \frac{1}{4}\mathbf{1}\mathbf{1}^\top$ [s:037]. For a test vector $Q = [0.5, 1.8, 2.2, 3.1]^\top$, compute $e = Q - Q^* = [0.5, 0.8, 0.2, 0.1]^\top$ and $z = \operatorname{proj} e$. The norm $\|z\|_2$ equals $\operatorname{dist}_2(Q, \mathcal{X}_1)$ [s:037]. Adding $\alpha = 0.3$ gives $Q' = Q + 0.3\mathbf{1}$, and $\operatorname{dist}_2(Q', \mathcal{X}_1) = \operatorname{dist}_2(Q, \mathcal{X}_1)$, confirming that the all-ones direction does not affect transverse distance [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Define Q* and test vector
Q_star = np.array([0.0, 1.0, 2.0, 3.0])
Q_test = np.array([0.5, 1.8, 2.2, 3.1])
ones = np.ones(4)

# Compute projection matrix
n = 4
proj = np.eye(n) - (1/n) * np.outer(ones, ones)

# Compute error and projected error
e = Q_test - Q_star
z = proj @ e

# Compute distance to X_1
dist_to_X1 = np.linalg.norm(z)

# Test invariance: adding alpha*1 should not change distance
alpha = 0.3
Q_shifted = Q_test + alpha * ones
e_shifted = Q_shifted - Q_star
z_shifted = proj @ e_shifted
dist_shifted = np.linalg.norm(z_shifted)

# Verify invariance
assert np.isclose(dist_to_X1, dist_shifted, rtol=1e-10), "Distance to X_1 should be invariant to all-ones shift"
print(f"Distance to X_1: {dist_to_X1:.6f}")
print(f"Invariance verified: {np.isclose(dist_to_X1, dist_shifted)}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The restricted JSR satisfies $\bar{\rho} \leq \gamma$ by construction [s:039]. When $\bar{\rho} < \gamma$, the transverse convergence rate $(\bar{\rho} + \varepsilon)^k$ is strictly faster than $\gamma^k$ for sufficiently small $\varepsilon > 0$ [s:042]. The conditions for $\bar{\rho} < \gamma$ involve uniform scrambling products, Dobrushin coefficients, and span-seminorm contractions [s:011]. The analysis breaks when a deterministic policy induces a nontrivial unit-modulus mode, for example through multiple closed communicating classes or periodicity of a closed class, because then the full restricted family cannot have JSR smaller than $\gamma$ [s:011]. The optimal-class separation assumption $\mathcal{S}_{\mathrm{sep}} \neq \varnothing$ is necessary to exclude the degenerate case where every action is optimal at every state [s:030]. The invariant tube $\mathcal{T}_\delta$ exists only for sufficiently small $\delta$ determined by the gap $\bar{\Delta} = \min_{s \in \mathcal{S}_{\mathrm{sep}}} \bar{\Delta}_s > 0$ [s:030].
