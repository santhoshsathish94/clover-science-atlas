---
schema_version: '2.1'
id: W1968781546
kind: solved_problem
title: Ricci curvature for metric-measure spaces via optimal transport
year: 2009
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f776407c467c4bf6cd562d2a47cb90ab9bfc0ede846d9bf568629f6d34cc9af8
one_sentence_insight: Ricci curvature bounded below on a measured length space can be defined entirely
  through displacement convexity of entropy functionals along Wasserstein geodesics, bypassing any need
  for a smooth manifold structure.
the_trick: 'Replace the classical Ricci tensor with a convexity inequality on the Wasserstein space: require
  that for all admissible entropy functionals U in DC_N, the functional U_nu evaluated along a Wasserstein
  geodesic satisfies a displacement convexity bound. This recasts curvature as a purely metric-measure
  property—no tangent spaces, no Christoffel symbols—so it survives singular limits where the smooth Ricci
  tensor ceases to exist.'
counterfactual: Without this transport-based reformulation, Gromov-Hausdorff limits of manifolds with
  Ricci bounds would lack any intrinsic curvature characterization, since the classical Ricci tensor requires
  a smooth metric and cannot survive singular limits.
enabling_conditions:
- The underlying space is a compact measured length space (X, d, nu), guaranteeing existence of Wasserstein
  geodesics between any two probability measures.
- The entropy functional U_nu is defined via the Lebesgue decomposition of mu with respect to nu, handling
  both absolutely continuous and singular parts.
- The class DC_N is chosen so that the displacement convexity condition is equivalent to Ric_N >= 0 on
  smooth Riemannian manifolds, ensuring consistency with classical geometry.
- Lower semicontinuity of U_nu under pushforward and measured Gromov-Hausdorff convergence provides the
  stability mechanism to pass curvature bounds to limits.
problem_structure:
  objects: Compact measured length spaces (X, d, nu); the 2-Wasserstein space P_2(X) of probability measures
    with finite second moment; displacement interpolants (Wasserstein geodesics); entropy functionals
    U_nu parameterized by convex functions U with U(0)=0.
  unknown: A definition of "N-Ricci curvature bounded below" applicable to general metric-measure spaces
    that reduces to the classical condition on smooth manifolds and remains stable under Gromov-Hausdorff
    limits.
  constraints: The definition must (a) recover Ric_N >= 0 on Riemannian manifolds, (b) be expressible
    purely in metric-measure terms without differentiable structure, (c) be stable under measured Gromov-Hausdorff
    convergence, and (d) yield analytic consequences such as log-Sobolev and Poincaré inequalities.
  objective: Establish a curvature-dimension condition CD(N,K) via displacement convexity of entropy functionals
    along Wasserstein geodesics, prove its equivalence to classical Ricci bounds on smooth spaces, and
    derive functional inequalities as consequences.
  regime: Compact measured length spaces of dimension bounded above by N, including Gromov-Hausdorff limits
    of Riemannian manifolds with Ricci curvature bounded below; finite N in [1, infinity) and the N =
    infinity case.
  invariants: The total mass of probability measures is preserved along Wasserstein geodesics; the reference
    measure nu minimizes U_nu; displacement convexity of U_nu is invariant under measured Gromov-Hausdorff
    convergence; the equivalence class Ric_N >= 0 is preserved when passing from smooth to metric-measure
    setting.
failed_attempts:
- approach: Formal Hessian computations on P_2(M) using a formal infinite-dimensional Riemannian structure
    (Otto and Villani)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The formal computations indicated a relationship between the Hessian of an entropy function
    and the Ricci curvature of M, but they were carried out on an infinite-dimensional space without rigorous
    foundations, making them inapplicable to non-smooth or singular limit spaces.
  span: s:003
- approach: Rigorous displacement convexity results restricted to smooth Riemannian manifolds (Cordero-Erausquin,
    McCann, Schmuckenschläger; von Renesse and Sturm)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These results proved displacement convexity for manifolds with nonnegative Ricci curvature
    but lived exclusively in the smooth Riemannian setting, providing no definition of Ricci curvature
    bounded below that could be applied to a general compact measured length space arising as a Gromov-Hausdorff
    limit.
  span: s:003
operator_interface:
  requires:
  - A compact measured length space (X, d, nu) with a reference Borel probability measure
  - A dimension parameter N in [1, infinity) specifying the curvature-dimension regime
  - Existence of Wasserstein geodesics between pairs of measures in P_2(X)
  produces:
  - A curvature-dimension bound (Ricci >= K, dimension <= N) defined purely metric-measure-theoretically
    without differentiable structure
  - Stability of the curvature bound under measured Gromov-Hausdorff convergence
  - Functional inequalities (log-Sobolev, Poincaré) as analytic consequences of the curvature bound
  conflicts_with:
  - Dimension parameter N strictly less than the intrinsic dimension of the space (Ric_N = -infinity)
  - Non-compact spaces where Wasserstein geodesics may fail to exist or approximation machinery breaks
    down
  - N = 1 where the entropy functional degenerates to a constant and carries no information
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: structural_lift_via_infinite_dim_reformulation
  abstract_form: 'Reformulate a local differential-geometric constraint (a curvature bound requiring a
    smooth structure) as a global convexity inequality on a space of probability measures, making the
    constraint expressible and stable on non-smooth limit spaces.

    '
  before_state: 'A geometric constraint defined via a local differential operator (e.g., a curvature tensor)
    on a smooth space, which has no direct analogue on a general metric-measure space and does not survive
    singular limits.

    '
  obstacle: 'The constraint depends on a differentiable structure (tangent spaces, connections, tensors)
    that is absent on limit spaces arising as Gromov-Hausdorff limits, so the constraint cannot be evaluated
    or even stated on the limiting object.

    '
  transformation: 'Lift the problem to the Wasserstein space of probability measures over the base space.
    Replace the local differential constraint with a displacement convexity inequality on entropy functionals
    along Wasserstein geodesics. The convexity condition is stated purely in terms of the metric, the
    reference measure, and optimal transport—no differentiable structure on the base space is needed.

    '
  invariant_exploited: 'Displacement convexity of entropy functionals along Wasserstein geodesics is equivalent
    to the classical curvature-dimension bound on smooth manifolds (via formal Hessian computations on
    P_2 made rigorous). The equivalence acts as a faithful encoding: the infinite-dimensional convexity
    condition on P_2 captures exactly the same geometric information as the finite-dimensional tensor
    inequality on the base.

    '
  cost_paid: 'The condition must hold for an entire family of entropy functionals (all U in DC_N) along
    some (not all) Wasserstein geodesics, requiring existential quantification over geodesics. Compactness
    of the base space is required to guarantee geodesic existence. The equivalence with the classical
    condition is proved only on smooth manifolds; on singular spaces the convexity condition is the definition
    itself, so its analytic consequences must be re-derived from scratch.

    '
  preconditions:
  - The base space must be a compact measured length space (or at least proper, to ensure Wasserstein
    geodesics exist)
  - A reference Borel probability measure nu must be specified on the base space
  - The dimension parameter N must satisfy N >= 1 and N >= intrinsic dimension for a non-trivial condition
  failure_modes:
  - On non-compact spaces, Wasserstein geodesics may fail to exist or the approximation arguments break
    down
  - When N < intrinsic dimension, the curvature bound is vacuously -infinity and the condition is trivially
    unsatisfiable
  - At N = 1 the entropy functional degenerates to a constant, providing no discriminating information
  - The existential quantifier over geodesics (some geodesic, not all) makes the condition harder to verify
    in practice than a universal quantifier would be
sources:
- id: W1968781546
  title: Ricci curvature for metric-measure spaces via optimal transport
  url: https://doi.org/10.4007/annals.2009.169.903
solves:
- P-ricci-curvature-for-metric-measure-spaces-via-optimal-tr
uses:
- optimal-transport-displacement-interpolation
- entropy-functional-displacement-convexity
- wasserstein-geodesic-lifting
breaks_obstacle:
- curvature-definition-requires-smooth-manifold
- curvature-not-stable-under-gromov-hausdorff-limits
depends_on: []
combines_with:
- ARXIV-1805.10611
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 55.4
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-07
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
- **One-Sentence Insight:** Ricci curvature bounded below on a measured length space can be defined entirely through displacement convexity of entropy functionals along Wasserstein geodesics, bypassing any need for a smooth manifold structure [s:001][s:004].
- **The Trick:** Replace the classical Ricci tensor with a convexity inequality on the Wasserstein space $\mathcal{P}_2(X)$: require that for all $U \in \mathbf{DC}_N$, the functional $U_\nu(\mu_t)$ satisfies $U_\nu(\mu_t) \leq tU_\nu(\mu_1) + (1-t)U_\nu(\mu_0)$ along some Wasserstein geodesic [s:004].
- **Counterfactual:** Without this transport-based reformulation, Gromov-Hausdorff limits of manifolds with Ricci bounds would lack any intrinsic curvature characterization, since the classical Ricci tensor requires a smooth metric and cannot survive singular limits [s:002][s:005].

## 1. What Was the Problem?
Gromov's precompactness theorem guarantees that sequences of Riemannian manifolds with Ricci curvature bounded below by $K$, dimension bounded above by $N$, and diameter bounded above by $D$ have convergent subsequences in the Gromov-Hausdorff topology [s:002]. The natural question is: what notion of "Ricci curvature bounded below" should the limiting space inherit? Classical Ricci curvature is defined via the Riemann tensor on a smooth manifold and has no direct analogue on a general metric-measure space $(X, d, \nu)$ [s:002]. Cheeger, Colding, and Fukaya studied such limits but needed an auxiliary Borel probability measure $\nu$ to capture the geometry, suggesting that a metric-measure framework is essential [s:002]. The core problem is to define a curvature-dimension condition that (a) reduces to the classical $\mathrm{Ric}_N \geq 0$ on smooth manifolds, (b) is stable under measured Gromov-Hausdorff limits, and (c) yields analytic consequences like log-Sobolev and Poincaré inequalities [s:005][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Otto and Villani carried out formal Hessian computations on $\mathcal{P}_2(M)$ using a formal infinite-dimensional Riemannian structure, which indicated a relationship between the Hessian of an entropy function and the Ricci curvature of $M$ [s:003]. However, these were formal computations on an infinite-dimensional space without rigorous foundations. A rigorous displacement convexity result for Riemannian manifolds with nonnegative Ricci curvature was proved by Cordero-Erausquin, McCann, and Schmuckenschläger, and extended by von Renesse and Sturm [s:003]. But all of these results lived exclusively in the smooth Riemannian setting. No one had a definition of Ricci curvature bounded below that could be applied to a general compact measured length space—precisely the class of spaces that arise as Gromov-Hausdorff limits [s:002][s:003]. The bottleneck was the absence of a characterization of Ricci curvature that (i) is phrased purely in metric-measure terms, (ii) does not require differentiable structure, and (iii) remains stable under limits.

## 3. What Solution Worked
Lott and Villani define $N$-Ricci curvature via displacement convexity of entropy functionals on $\mathcal{P}_2(X)$ [s:004]. For $N \in [1,\infty)$, a compact measured length space $(X,d,\nu)$ has nonnegative $N$-Ricci curvature if for all $\mu_0, \mu_1 \in \mathcal{P}_2(X)$ with supports in $\mathrm{supp}(\nu)$, there exists a Wasserstein geodesic $\{\mu_t\}$ along which $U_\nu(\mu_t) \leq tU_\nu(\mu_1) + (1-t)U_\nu(\mu_0)$ for all $U \in \mathbf{DC}_N$ [s:004]. For $\infty$-Ricci curvature bounded below by $K$, a stronger condition with a $\lambda$-convexity correction term is used [s:004]. The class $\mathbf{DC}_N$ consists of convex functions $U:[0,\infty)\to\mathbb{R}$ with $U(0)=0$ such that $\psi(\lambda) = \lambda^N U(\lambda^{-N})$ is convex [s:004]. On a smooth Riemannian manifold $(M,g,\nu)$ with $\nu = e^{-\Psi}\mathrm{dvol}_M/\mathrm{vol}(M)$, this definition is equivalent to $\mathrm{Ric}_N \geq 0$, recovering the classical condition [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Set up the Wasserstein space.** For a compact length space $(X,d)$, equip $\mathcal{P}(X)$ with the 2-Wasserstein metric $W_2$ defined via optimal transport with quadratic cost [s:012]. Show that $\mathcal{P}_2(X)$ is itself a compact length space, so geodesics exist between any two measures [s:014].
2. **Characterize Wasserstein geodesics.** Prove that every Wasserstein geodesic arises from a displacement interpolation: given an optimal transference plan $\pi$, lift it to a measure $\Pi$ on minimizing geodesics $\Gamma$ in $X$, then push forward via evaluation maps $e_t(\gamma) = \gamma(t)$ [s:013][s:014][s:015].
3. **Define the entropy functional.** For $U$ convex with $U(0)=0$, define $U_\nu(\mu) = \int_X U(\rho)\,d\nu + U'(\infty)\mu_s(X)$, where $\mu = \rho\nu + \mu_s$ is the Lebesgue decomposition [s:018]. Show $U_\nu(\mu) \geq U_\nu(\nu) = U(1)$, so $\nu$ minimizes the functional [s:018].
4. **Define displacement convexity classes.** Introduce $\mathbf{DC}_N$ via the convexity of $\psi(\lambda) = \lambda^N U(\lambda^{-N})$ for finite $N$, and $\psi(\lambda) = e^\lambda U(e^{-\lambda})$ for $N=\infty$ [s:004]. The key example is $U_N(r) = r(1-r^{-1/N})$ for $1<N<\infty$ and $U_\infty(r) = r\log r$ [s:004].
5. **Define the curvature condition.** Require that for all pairs $\mu_0,\mu_1$, there exists a Wasserstein geodesic along which $U_\nu$ is displacement convex for every $U \in \mathbf{DC}_N$ [s:004]. For $\infty$-Ricci bounded below by $K$, add a $\frac{1}{2}Kt(1-t)W_2(\mu_0,\mu_1)^2$ correction [s:004][s:019].
6. **Prove stability under limits.** Show that $U_\nu$ is lower semicontinuous and nonincreasing under pushforward, then use measured Gromov-Hausdorff convergence to pass curvature bounds to the limit [s:005][s:007].
7. **Recover classical results.** On a Riemannian manifold, verify equivalence with $\mathrm{Ric}_N \geq 0$ via formal Hessian computations made rigorous [s:005][s:007]. Derive log-Sobolev and Poincaré inequalities as analytic consequences [s:006].

## 5. Concrete Walkthrough / Core Equation

Let us verify the displacement convexity inequality for the simplest nontrivial case: a one-dimensional interval $X = [0,1]$ with $\nu = \text{Lebesgue}$, and $U(r) = r\log r$ (the $N=\infty$ entropy). Consider two Dirac measures $\mu_0 = \delta_0$ and $\mu_1 = \delta_1$. The Wasserstein geodesic is $\mu_t = \delta_t$. Since both $\mu_0$ and $\mu_1$ are singular with respect to $\nu$, we have $U_\nu(\mu_0) = U'(\infty)\cdot\mu_s(\mu_0) = \infty$ [s:018][s:022]. Instead, take $\mu_0 = \frac{1}{2}(\delta_{0.25} + \delta_{0.75})$ and $\mu_1 = \frac{1}{2}(\delta_{0.4} + \delta_{0.6})$, both singular, so $U_\nu = \infty$ for both—still degenerate. Let us instead use absolutely continuous measures: $\mu_0 = \text{Uniform}([0.2, 0.3])$ and $\mu_1 = \text{Uniform}([0.4, 0.5])$, with densities $\rho_0 = 10$ on $[0.2,0.3]$ and $\rho_1 = 10$ on $[0.4,0.5]$. Then $U_\nu(\mu_0) = \int_{0.2}^{0.3} 10\log 10\,dx = 1\cdot\log 10$ [s:018][s:022]. The displacement interpolation at $t=1/2$ gives $\mu_{1/2} = \text{Uniform}([0.3, 0.4])$ with density $\rho_{1/2} = 10$, so $U_\nu(\mu_{1/2}) = \log 10$. The convexity inequality reads $U_\nu(\mu_{1/2}) \leq \frac{1}{2}U_\nu(\mu_0) + \frac{1}{2}U_\nu(\mu_1) = \log 10$, which holds with equality [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify U_nu(mu_t) <= t*U_nu(mu_1) + (1-t)*U_nu(mu_0) for U(r)=r*log(r)
# on X=[0,1] with Lebesgue nu, for uniform densities.
# mu_0: density 10 on [0.2, 0.3], mu_1: density 10 on [0.4, 0.5]
# Displacement interpolation at t=0.5: density 10 on [0.3, 0.4]

def U_nu_uniform(density, support_length):
    """U_nu(mu) = integral of rho*log(rho) dx for uniform density."""
    return density * np.log(density) * support_length

rho = 10.0
support = 0.1  # length of each interval

U0 = U_nu_uniform(rho, support)   # = 10 * log(10) * 0.1 = log(10)
U1 = U_nu_uniform(rho, support)   # same
t = 0.5
U_half = U_nu_uniform(rho, support)  # midpoint also uniform with same density

# Convexity: U_half <= t*U1 + (1-t)*U0
assert U_half <= t * U1 + (1 - t) * U0 + 1e-12, "Displacement convexity violated"
print(f"U_0={U0:.6f}, U_1={U1:.6f}, U_half={U_half:.6f}, bound={t*U1+(1-t)*U0:.6f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The definition is verified against the classical case: on a Riemannian manifold $(M,g,\nu)$ with $\nu = e^{-\Psi}\mathrm{dvol}_M/\mathrm{vol}(M)$, Theorem 0.12 proves equivalence between the displacement convexity condition and $\mathrm{Ric}_N \geq 0$, where $\mathrm{Ric}_N = \mathrm{Ric} + \mathrm{Hess}(\Psi) - \frac{1}{N-n}d\Psi\otimes d\Psi$ for $n < N < \infty$ [s:005]. When $\Psi$ is constant and $N \geq n$, this recovers the standard Ricci curvature bound [s:005]. The stability theorem (Theorem 0.13) confirms that $N$-Ricci curvature bounds are preserved under measured Gromov-Hausdorff limits, which is the key property that makes the definition useful for studying limits of manifolds [s:005]. Analytic consequences include a log-Sobolev inequality $\int_X f^2\log(f^2)\,d\nu \leq \frac{2}{K}\int_X|\nabla f|^2\,d\nu$ when $\infty$-Ricci curvature is bounded below by $K>0$, and a Poincaré inequality $\int_X h^2\,d\nu \leq \frac{1}{K}\int_X|\nabla h|^2\,d\nu$ for mean-zero $h$ [s:006]. The definition breaks down or requires care when: (a) $N < n$ (the dimension), in which case $\mathrm{Ric}_N = -\infty$ [s:005]; (b) $N=1$, where the formal extension $U_1(r) = r-1$ violates $U(0)=0$ and the corresponding entropy functional is identically one, hence useless [s:022]; (c) the space is not compact, since the existence of Wasserstein geodesics and the approximation machinery rely on compactness [s:014][s:020].
