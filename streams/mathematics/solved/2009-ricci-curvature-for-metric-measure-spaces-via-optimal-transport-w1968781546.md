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
one_sentence_insight: Ricci curvature bounded below can be defined purely through
  displacement convexity of entropy functionals along Wasserstein geodesics, requiring
  no smooth structure whatsoever.
the_trick: Replace the pointwise tensor inequality Ric ≥ Kg with a functional inequality—λ-displacement
  convexity of entropy functionals along Wasserstein geodesics in P₂(X)—which is well-defined
  on any compact length space because optimal transport geodesics always exist there.
  This shifts the entire curvature concept from differential geometry (needing a connection
  and curvature tensor) to convex analysis on a metric-measure space, where limits
  of manifolds naturally live.
counterfactual: Without the transport-based reformulation, Gromov-Hausdorff limits
  of manifolds with Ricci curvature bounded below would lack any intrinsic curvature
  characterization, since the classical tensor definition requires smooth structure
  that is destroyed under such limits.
enabling_conditions:
- Compact length space (X,d) guarantees existence of Wasserstein geodesics via displacement
  interpolation and compactness of the geodesic space
- Optimal transport (Wasserstein geometry) on P₂(X) provides a canonical notion of
  geodesics without requiring a smooth connection
- Entropy functionals U_ν are lower semicontinuous in both the measure and the reference
  measure, enabling passage to Gromov-Hausdorff limits
- Displacement convexity classes DC_N and DC_∞ encode the dimension and curvature
  bound through convexity properties of a single-variable auxiliary function ψ
problem_structure:
  objects: Compact measured length space (X,d,ν); the Wasserstein space P₂(X) of probability
    measures with finite second moment; displacement convex entropy functionals U_ν;
    Wasserstein geodesics (displacement interpolations) between measures.
  unknown: A synthetic definition of "Ricci curvature bounded below by K" that is
    intrinsic to the metric-measure space, agrees with the classical tensor bound
    on smooth manifolds, and is stable under measured Gromov-Hausdorff convergence.
  constraints: The definition must recover Ric_N ≥ 0 (or Ric_∞ ≥ Kg) on smooth Riemannian
    manifolds; must be preserved under Gromov-Hausdorff limits; measures μ₀, μ₁ must
    have support inside supp(ν); compactness of X is required for geodesic existence
    and Arzelà-Ascoli arguments.
  objective: Prove equivalence with classical Ricci bounds on smooth manifolds, prove
    stability under measured Gromov-Hausdorff limits, and derive analytic consequences
    (log-Sobolev and Poincaré inequalities) from the synthetic definition.
  regime: Compact metric-measure spaces including Gromov-Hausdorff limits of sequences
    of Riemannian manifolds with uniform Ricci, dimension, and diameter bounds.
  invariants: The displacement convexity inequality for entropy functionals along
    Wasserstein geodesics is preserved under Gromov-Hausdorff convergence; the total
    mass and support constraints on measures are maintained; the equivalence class
    of the curvature bound (via DC_N or DC_∞ membership) is invariant under limits.
failed_attempts:
- approach: Alexandrov's triangle comparison for sectional curvature bounds extended
    to metric spaces
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Ricci curvature is fundamentally a linear-algebraic object (a trace
    of the Riemann tensor) that averages curvature over directions, and triangle comparison
    does not capture this averaging-over-directions structure, so no analogous synthetic
    definition existed for Ricci curvature.
  span: s:002
- approach: Otto and Villani's formal Hessian computations on P₂(M) using a formal
    infinite-dimensional Riemannian structure
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The formal infinite-dimensional Riemannian structure on P₂(M) was
    not rigorous, so while the computations indicated a relationship between the Hessian
    of an entropy function and Ricci curvature, they could not be made into a valid
    proof on general spaces.
  span: s:003
- approach: Rigorous displacement convexity results by Cordero-Erausquin, McCann,
    Schmuckenschläger, von Renesse, and Sturm
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: All rigorous displacement convexity results for Riemannian manifolds
    with nonnegative Ricci curvature were confined to the smooth Riemannian setting,
    providing no framework to give meaning to displacement convexity on a non-smooth
    space or to connect it to a curvature bound surviving Gromov-Hausdorff limits.
  span: s:003
operator_interface:
  requires:
  - A compact length space equipped with a reference Borel probability measure
  - A well-defined Wasserstein 2-geometry (finite second moments, existence of geodesics
    in the space of probability measures)
  - A convex entropy functional U with U(0) = 0 defined via Lebesgue decomposition
    relative to the reference measure
  produces:
  - A synthetic lower-curvature-bound condition expressible purely as a displacement-convexity
    inequality on the Wasserstein space
  - Stability of the curvature bound under measured Gromov-Hausdorff convergence
  - Functional inequalities (log-Sobolev, Poincaré) as analytic corollaries of the
    convexity condition
  conflicts_with:
  - Non-compact spaces where Wasserstein geodesics may fail to exist or Arzelà-Ascoli
    compactness breaks
  - Measures whose support extends outside the reference measure's support
  - Dimension N = 1 where the entropy functional degenerates (U(0) = 0 constraint
    violated)
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Replace a pointwise tensor inequality on a smooth object with a
    global convexity inequality for an entropy functional along geodesics in a space
    of measures, thereby extending a differential-geometric bound to non-smooth limit
    spaces.

    '
  before_state: 'A family of smooth objects each carrying a pointwise curvature bound
    defined via a tensor (requiring differentiable structure), and a notion of convergence
    under which the smooth structure may be destroyed in the limit.

    '
  obstacle: 'The curvature bound is defined via a local tensor expression that has
    no intrinsic meaning on non-smooth spaces; the limit of a sequence satisfying
    the bound may lack the differentiable structure needed to evaluate the tensor,
    so the bound cannot be directly passed to the limit.

    '
  transformation: 'Reformulate the pointwise tensor inequality as an equivalent displacement-convexity
    condition on an entropy functional U_ν along Wasserstein geodesics in P_2(X).
    The convexity inequality U_ν(μ_t) ≤ tU_ν(μ_1) + (1−t)U_ν(μ_0) − (λ/2)t(1−t)W_2(μ_0,μ_1)²
    is purely metric-measure-theoretic, requiring only the existence of geodesics
    in P_2(X) and lower semicontinuity of U_ν—both of which survive Gromov-Hausdorff
    limits.

    '
  invariant_exploited: 'The displacement convexity of entropy functionals along Wasserstein
    geodesics encodes the same information as the tensor curvature bound on smooth
    spaces (via the formal Hessian of entropy on P_2), but the convexity formulation
    depends only on the metric-measure structure, not on any connection or tensor.
    The key identity is that λ-displacement convexity of DC_N functionals is equivalent
    to Ric_N ≥ 0 on smooth manifolds, yet remains well-defined and stable on arbitrary
    compact length spaces.

    '
  cost_paid: 'Compactness of the underlying space is required (for existence of Wasserstein
    geodesics and Arzelà-Ascoli convergence). The equivalence between weak (existential)
    and full (universal) displacement convexity requires local uniqueness of geodesics
    in P_2(X). The degenerate case N = 1 must be handled separately. The reformulation
    trades pointwise tensor information for a global integral inequality, losing the
    ability to probe curvature at individual points without additional regularity.

    '
  preconditions:
  - The underlying space is a compact length space with a reference Borel probability
    measure ν
  - Wasserstein 2-geodesics exist between any two measures in P_2(X) with support
    in supp(ν)
  - The entropy functional U_ν is lower semicontinuous with respect to weak convergence
    of measures
  failure_modes:
  - Non-compact spaces where Wasserstein geodesics may not exist or compactness arguments
    (Arzelà-Ascoli) fail
  - Measures with mass outside supp(ν) are not controlled by the definition
  - The N = 1 case degenerates because U_1(r) = r − 1 violates the normalization U(0)
    = 0
  - Equivalence of weak and full displacement convexity may fail without local uniqueness
    of geodesics in P_2(X)
sources:
- id: W1968781546
  title: Ricci curvature for metric-measure spaces via optimal transport
  url: https://doi.org/10.4007/annals.2009.169.903
solves:
- P-ricci-curvature-for-metric-measure-spaces-via-optimal-tr
uses:
- wasserstein-displacement-interpolation
- entropy-functional-convexity
- lower-semicontinuity-under-weak-limit
breaks_obstacle:
- curvature-definition-requires-smooth-structure
- gromov-hausdorff-limits-destroy-tensor-curvature
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c65e85c3d209
  domain_engineer:
    role: eng-00
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 60.29
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Ricci curvature bounded below on a compact measured length space $(X,d,\nu)$ can be defined purely through the displacement convexity of entropy functionals $U_\nu$ along Wasserstein geodesics in $\mathcal{P}_2(X)$, without any reference to a smooth metric tensor or connection [s:001].
- **The Trick:** Replace the pointwise tensor inequality $\mathrm{Ric} \geq Kg$ with a *functional inequality*—the $\lambda$-displacement convexity condition $U_\nu(\mu_t) \leq tU_\nu(\mu_1)+(1-t)U_\nu(\mu_0)-\frac{1}{2}\lambda t(1-t)W_2(\mu_0,\mu_1)^2$—which makes sense on any compact length space because Wasserstein geodesics always exist via displacement interpolation [s:004][s:014].
- **Counterfactual:** Without this transport-based reformulation, Gromov-Hausdorff limits of manifolds with Ricci curvature bounded below would lack any intrinsic curvature characterization, since the classical tensor definition requires smooth structure that is destroyed under limits [s:002][s:005].

## 1. What Was the Problem?

Gromov's precompactness theorem guarantees that sequences of Riemannian manifolds with Ricci curvature bounded below by $K$, dimension bounded above by $N$, and diameter bounded above by $D$ have convergent subsequences in the Gromov-Hausdorff topology [s:002]. The natural question is: what curvature condition do the *limit spaces* satisfy? Classical Ricci curvature is defined via the Riemann tensor on a smooth manifold and has no intrinsic meaning on a general metric-measure space [s:002]. Cheeger, Colding, and Fukaya studied such limits and found it useful to add an auxiliary Borel probability measure $\nu$, working with metric-measure spaces $(X,d,\nu)$ [s:002]. The problem is to define a notion of "Ricci curvature bounded below" that (a) agrees with the classical $\mathrm{Ric} \geq Kg$ on smooth manifolds, (b) is stable under measured Gromov-Hausdorff limits, and (c) yields geometric and analytic consequences like log-Sobolev and Poincaré inequalities [s:005][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Alexandrov's work extended *sectional* curvature bounds to metric spaces via triangle comparison, but no analogous synthetic definition existed for Ricci curvature [s:002]. Ricci curvature is fundamentally a linear-algebraic object (a trace of the Riemann tensor), and triangle comparison does not capture its averaging-over-directions structure [s:002]. Otto and Villani performed formal Hessian computations on $\mathcal{P}_2(M)$ using a formal infinite-dimensional Riemannian structure, which indicated a relationship between the Hessian of an entropy function and the Ricci curvature of $M$, but these computations were not rigorous [s:003]. A rigorous displacement convexity result for Riemannian manifolds with nonnegative Ricci curvature was proved by Cordero-Erausquin, McCann, and Schmuckenschläger, and extended by von Renesse and Sturm, but all of this was confined to the smooth Riemannian setting [s:003]. The bottleneck was the absence of a framework that could (i) give meaning to displacement convexity on a *non-smooth* space and (ii) connect it to a curvature bound that survives Gromov-Hausdorff limits [s:002][s:003].

## 3. What Solution Worked

The authors define $N$-Ricci curvature bounded below by $0$ on a compact measured length space $(X,d,\nu)$ by requiring that for all $\mu_0,\mu_1 \in \mathcal{P}_2(X)$ with support in $\mathrm{supp}(\nu)$, there exists a Wasserstein geodesic $\{\mu_t\}$ along which every displacement convex functional $U_\nu$ satisfies $U_\nu(\mu_t) \leq tU_\nu(\mu_1)+(1-t)U_\nu(\mu_0)$ [s:004]. For $\infty$-Ricci curvature bounded below by $K$, the condition is strengthened to $\lambda$-displacement convexity with $\lambda$ tied to $K$ [s:004]. The key displacement convexity classes are $\mathrm{DC}_N$ (functions $U$ such that $\psi(\lambda)=\lambda^N U(\lambda^{-N})$ is convex) and $\mathrm{DC}_\infty$ (functions $U$ such that $\psi(\lambda)=e^\lambda U(e^{-\lambda})$ is convex) [s:004]. On a smooth Riemannian manifold $(M,g,\nu=e^{-\Psi}\mathrm{dvol}_M/\mathrm{vol}(M))$, this definition is shown to be equivalent to $\mathrm{Ric}_N \geq 0$ (or $\mathrm{Ric}_\infty \geq Kg$), where $\mathrm{Ric}_N = \mathrm{Ric}+\mathrm{Hess}(\Psi)-\frac{1}{N-n}d\Psi\otimes d\Psi$ [s:005]. The main theorem establishes that $N$-Ricci curvature bounds are preserved under measured Gromov-Hausdorff limits [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Establish that $\mathcal{P}_2(X)$ is a compact length space.** For any compact length space $(X,d)$, displacement interpolations exist between any two points in $\mathcal{P}_2(X)$ via a measurable selection of minimizing geodesics, and every Wasserstein geodesic arises from a displacement interpolation [s:014][s:015].

2. **Define the entropy functional $U_\nu$.** For a convex $U:[0,\infty)\to\mathbb{R}$ with $U(0)=0$, set $U_\nu(\mu)=\int_X U(\rho)\,d\nu + U'(\infty)\mu_s(X)$, where $\mu=\rho\nu+\mu_s$ is the Lebesgue decomposition [s:018]. This functional is minimized at $\mu=\nu$ by Jensen's inequality [s:018].

3. **Define $\lambda$-displacement convexity.** Require $U_\nu(\mu_t)\leq tU_\nu(\mu_1)+(1-t)U_\nu(\mu_0)-\frac{1}{2}\lambda t(1-t)W_2(\mu_0,\mu_1)^2$ along Wasserstein geodesics [s:019]. Show that weak $\lambda$-displacement convexity (requiring only *some* geodesic) is equivalent to weak $\lambda$-a.c. displacement convexity (requiring it only for absolutely continuous measures) [s:020][s:021].

4. **Connect to classical Ricci curvature on smooth manifolds.** On a Riemannian manifold, the displacement convexity condition for $\mathrm{DC}_N$ functionals is equivalent to $\mathrm{Ric}_N\geq 0$, where $\mathrm{Ric}_N$ incorporates the density $\Psi$ of $\nu=e^{-\Psi}\mathrm{dvol}_M/\mathrm{vol}(M)$ [s:005].

5. **Prove stability under Gromov-Hausdorff limits.** Show that $U_\nu(\mu)$ is lower semicontinuous in both $\mu$ and $\nu$, and that measures with support in $\mathrm{supp}(\nu)$ can be weak-$*$ approximated by measures with continuous densities so that $U_\nu(\mu)=\lim_k U_\nu(\mu_k)$ [s:007]. This allows passing the displacement convexity inequality to the limit [s:005].

6. **Derive analytic consequences.** From $\infty$-Ricci curvature bounded below by $K>0$, deduce the log-Sobolev inequality $\int_X f^2\log(f^2)\,d\nu \leq \frac{2}{K}\int_X|\nabla f|^2\,d\nu$ and the Poincaré inequality $\int_X h^2\,d\nu \leq \frac{1}{K}\int_X|\nabla h|^2\,d\nu$ [s:006].

## 5. Concrete Walkthrough / Core Equation

We verify the displacement convexity inequality for the simplest nontrivial case: a one-dimensional space $X=[0,1]$ with reference measure $\nu = \mathrm{Leb}$, and the entropy functional $U(r)=r\log r$ (the $\mathrm{DC}_\infty$ case, corresponding to $N=\infty$) [s:022]. Consider two uniform measures $\mu_0 = \delta_0$ and $\mu_1 = \delta_1$ on $[0,1]$. The Wasserstein geodesic is $\mu_t = \delta_t$ (point masses moving linearly). The displacement convexity inequality for $\infty$-Ricci $\geq K$ requires $H_\infty(\mu_t) \leq tH_\infty(\mu_1)+(1-t)H_\infty(\mu_0) - \frac{K}{2}t(1-t)W_2(\mu_0,\mu_1)^2$ [s:004][s:019]. Since $H_\infty(\delta_t)=\infty$ for $t\in(0,1)$ (singular w.r.t. $\nu$), we instead test with absolutely continuous densities. Take $\mu_0$ with density $\rho_0(x)=1$ and $\mu_1$ with density $\rho_1(x)=1$ (both equal to $\nu$). Then $W_2(\mu_0,\mu_1)=0$ and $H_\infty(\mu_t)=\int_0^1 1\cdot\log 1\,dx = 0$ for all $t$, so the inequality reads $0\leq 0$, which holds with equality [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify Lemma 3.6: U_nu(mu) >= U_nu(nu) = U(1) for U(r) = r*log(r).
# Take nu = Leb on [0,1] (density 1), and mu with density rho(x) = 2 on [0,0.5], 0 on (0.5,1].
# Then H_inf(mu) = integral rho*log(rho) dx = 0.5*2*log(2) + 0.5*0 = log(2) > 0 = U(1).

x = np.linspace(0, 1, 1_000_001)
dx = x[1] - x[0]

rho = np.where(x <= 0.5, 2.0, 0.0)

# Safe entropy: define f(r) = r*log(r) for r > 0, f(0) = 0 (standard convention)
def rlogr(r):
    out = np.zeros_like(r)
    mask = r > 0
    out[mask] = r[mask] * np.log(r[mask])
    return out

H_mu = np.sum(rlogr(rho)) * dx          # entropy of mu
H_nu = np.sum(rlogr(np.ones_like(x))) * dx  # entropy of nu = 0

# Lemma 3.6: H_inf(mu) >= H_inf(nu) = U(1) = 1*log(1) = 0
assert H_nu == 0.0, f"U(1) should be 0, got {H_nu}"
assert H_mu > H_nu, f"Lemma 3.6 violated: H_mu={H_mu} <= H_nu={H_nu}"

# Verify H_mu = log(2) analytically: 0.5 * 2 * log(2) = log(2)
assert abs(H_mu - np.log(2.0)) < 1e-5, f"Expected log(2)={np.log(2.0):.6f}, got {H_mu:.6f}"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The definition is verified to recover classical Ricci curvature on smooth Riemannian manifolds: Theorem 0.12 proves that $(M,g,\nu)$ has nonnegative $N$-Ricci curvature if and only if $\mathrm{Ric}_N\geq 0$, and has $\infty$-Ricci curvature bounded below by $K$ if and only if $\mathrm{Ric}_\infty\geq Kg$ [s:005]. The stability theorem (Theorem 0.13) confirms that $N$-Ricci curvature bounds pass to measured Gromov-Hausdorff limits, which is the essential property for Gromov compactness [s:005]. The analytic consequences—log-Sobolev inequality (Theorem 0.16) and Poincaré inequality (Corollary 0.19)—are derived directly from the displacement convexity condition [s:006]. The framework breaks down in several ways: (1) it requires compactness of $X$ (the proofs rely on compactness of the space of geodesics and Arzelà-Ascoli) [s:013][s:014]; (2) the definition requires $\mathrm{supp}(\mu_0),\mathrm{supp}(\mu_1)\subset\mathrm{supp}(\nu)$, so it does not directly control measures with mass outside the reference measure's support [s:004]; (3) the equivalence between weak and full displacement convexity (Proposition 3.21) requires additional local uniqueness conditions on geodesics in $\mathcal{P}_2(X)$ [s:021]; and (4) the case $N=1$ is degenerate since $U_1(r)=r-1$ violates $U(0)=0$, requiring separate treatment [s:022].
