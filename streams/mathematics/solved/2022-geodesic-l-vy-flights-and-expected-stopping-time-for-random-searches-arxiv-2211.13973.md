---
schema_version: '2.1'
id: ARXIV-2211.13973
kind: solved_problem
title: Geodesic Lévy flights and expected stopping time for random searches
year: 2022
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: bf5eefb76cd2d9f6429da0f914cba221533a8a10f1e1f84f4339d57541139e33
one_sentence_insight: The generator of an isotropic pure-jump Lévy process on a closed
  Riemannian manifold decomposes into classical pseudodifferential operators whose
  structure is governed by geodesic dynamics.
the_trick: Instead of attacking the principal-value integral defining the generator
  directly—which requires controlling the exponential map beyond the injectivity radius—the
  authors exploit the dynamical systems structure of geodesic flow to split the generator
  into a leading fractional-Laplacian pseudodifferential operator plus a lower-order
  smoothing remainder. This decomposition immediately yields Fredholm mapping properties,
  a discrete spectrum, and an explicit Green's function, which together give the narrow-capture
  asymptotics.
counterfactual: Without the dynamical-systems decomposition, one cannot establish
  the Fredholm property of the generator or compute its Green's function, leaving
  the expected stopping time problem completely open even for flat geometries. Prior
  mapping-property results required a leading Laplacian term, so the pure-jump case
  remained untouched.
enabling_conditions:
- The manifold is closed (compact without boundary), ensuring discrete spectrum and
  finite volume.
- The Lévy measure is isotropic and pure-jump (no diffusion component), matching the
  fractional Laplacian on flat space.
- Geodesic flow structure (absence or presence of conjugate points) controls the pseudodifferential
  decomposition—Anosov manifolds admit a clean split, while the sphere requires an
  antipodal correction term.
- The stability index alpha lies in (0,1), placing the process in the regime where
  the Lévy measure is genuinely singular.
problem_structure:
  objects: A closed Riemannian manifold M of dimension n, an isotropic pure-jump Lévy
    process X_t on M with stability index alpha in (0,1), a small geodesic ball B_epsilon(p_0)
    of radius epsilon centered at a target point p_0, and the infinitesimal generator
    A defined via a principal-value integral involving the exponential map.
  unknown: The asymptotic behavior of u_epsilon(p) = E[tau_epsilon | X_0 = p] as epsilon
    approaches zero, where tau_epsilon is the first hitting time of B_epsilon(p_0),
    including the leading-order scaling exponent and the explicit constant.
  constraints: The generator A is a non-local pseudodifferential operator whose kernel
    involves the exponential map, making direct analysis difficult beyond the injectivity
    radius. The process is pure-jump (no diffusion), so A is dominated by the singular
    Lévy measure. The manifold may have conjugate points (sphere) or none (Anosov),
    fundamentally altering the operator structure.
  objective: Prove Fredholm mapping properties of A on Sobolev spaces, establish a
    spectral gap with one-dimensional null-space (constants), construct the Green's
    function, and derive explicit narrow-capture asymptotics for the expected stopping
    time.
  regime: Small-target asymptotic regime epsilon to 0 on a closed Riemannian manifold
    of dimension n with stability index alpha in (0,1). The scaling exponent of the
    average stopping time is (n - 2*alpha), which is positive when alpha < n/2.
  invariants: The generator A is non-positive with kernel equal to constants (conservation
    of probability). The Dirichlet form identity ensures uniqueness of equilibrium.
    The principal symbol of the leading term is -|eta|_g^{2alpha}, matching the fractional
    Laplacian in local coordinates.
failed_attempts:
- approach: Direct analysis of the principal-value integral defining the generator
    via the exponential map
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Controlling the exponential map beyond the injectivity radius on
    a general Riemannian manifold is extremely difficult, and the geometric complexity
    introduced by curvature prevents a direct pseudodifferential analysis of the generator.
  span: s:014
- approach: Prior mapping-property results for pseudodifferential operators requiring
    a leading Laplacian term
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Existing mapping-property theory required a leading Laplacian term
    (a > 0 in the symbol decomposition), leaving the pure-jump case (a = 0) completely
    untouched and without any analytic control of the generator.
  span: s:014
- approach: Identification of the generator with the fractional Laplacian as in Euclidean
    space
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: On curved manifolds the exponential map introduces geometric complexity
    that breaks the direct identification with the fractional Laplacian, preventing
    the Euclidean pseudodifferential machinery from applying.
  span: s:023
operator_interface:
  requires:
  - A closed Riemannian manifold with a well-defined geodesic flow and injectivity
    radius
  - An isotropic pure-jump Lévy measure with stability index alpha in (0,1) and known
    normalization C(n,alpha)
  - The target set is a geodesic ball of radius epsilon approaching zero (narrow-capture
    regime)
  produces:
  - A classical pseudodifferential decomposition of the generator into a leading fractional-Laplacian
    term plus a smoothing remainder (or antipodal correction)
  - Fredholm mapping properties and a discrete spectrum with one-dimensional null-space
    (constants)
  - An explicit Green's function yielding narrow-capture asymptotics for expected
    stopping time
  conflicts_with:
  - Manifolds with conjugate points (non-Anosov, non-sphere) where geodesic focusing
    prevents a clean pseudodifferential split
  - Non-isotropic or non-radial Lévy measures that break the rotational symmetry of
    the tangent-space measure
  - Target sets that are not small geodesic balls (extended or fractal targets require
    different asymptotic analysis)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A non-local integral operator defined via a principal-value integral
    over a nonlinear exponential map is decomposed, by exploiting the underlying dynamical-systems
    structure of the space, into a leading-order pseudodifferential operator with
    known symbol plus a lower-order remainder whose mapping properties are tractable.

    '
  before_state: 'A pure-jump isotropic stochastic process on a curved space, whose
    infinitesimal generator is defined as a principal-value integral involving the
    exponential map—a non-local operator with no closed-form symbol and no direct
    spectral theory.

    '
  obstacle: 'The principal-value integral couples all scales through the exponential
    map; beyond the injectivity radius, geodesic focusing and conjugate points introduce
    singularities that prevent direct pseudodifferential analysis, and prior mapping-property
    results required a leading local (diffusive) term that is absent in the pure-jump
    regime.

    '
  transformation: 'Exploit the dynamical structure of geodesic flow to split the generator
    into (i) a leading pseudodifferential operator of order 2*alpha whose principal
    symbol is determined by the metric, and (ii) a lower-order smoothing remainder
    (or, on spaces with conjugate points, an additional non-local correction term
    involving a symmetry of the space). This split is then analyzed scale-by-scale:
    the leading term is handled by fractional Sobolev theory, the remainder by compact
    perturbation arguments.

    '
  invariant_exploited: 'The absence (or controlled presence) of conjugate points along
    geodesics—equivalently, the hyperbolicity or symmetry of the geodesic flow—ensures
    that the exponential map is sufficiently regular to admit a pseudodifferential
    decomposition with a clean symbol calculus.

    '
  cost_paid: 'The decomposition is geometry-dependent: each manifold class (flat,
    sphere, Anosov) requires a separate analysis of the remainder term, and on spaces
    with conjugate points the remainder is not smoothing but a genuinely non-local
    Fourier-integral-operator correction that can cause singular blowup in the solution
    at specific points.

    '
  preconditions:
  - The space is a closed Riemannian manifold (compact, no boundary) so that the spectrum
    is discrete
  - The Lévy measure is isotropic and radially symmetric in each tangent space with
    power-law tail of index alpha in (0,1)
  - The geodesic flow has enough structure (flat, constant curvature, or Anosov) to
    permit a pseudodifferential split
  failure_modes:
  - On manifolds with uncontrolled conjugate points (neither constant curvature nor
    Anosov), the geodesic flow lacks the hyperbolicity needed for a clean symbol split,
    and the remainder may not be a smoothing operator
  - For non-isotropic or non-power-law Lévy measures, the principal symbol is not
    a pure power of the cotangent norm, breaking the fractional-Sobolev framework
  - The narrow-capture asymptotics require the target radius to vanish; for finite-radius
    targets the Green's function evaluation does not simplify and the asymptotic expansion
    breaks down
sources:
- id: ARXIV-2211.13973
  title: Geodesic Lévy flights and expected stopping time for random searches
  url: https://arxiv.org/abs/2211.13973
solves:
- P-geodesic-l-vy-flights-and-expected-stopping-time-for-ran
uses:
- pseudodifferential_symbol_calculus
- geodesic_flow_dynamical_decomposition
- fredholm_spectral_theory
- green_function_inversion
breaks_obstacle:
- nonlocal_principal_value_integral_beyond_injectivity_radius
- pure_jump_generator_lacks_elliptic_regularity
- curved_manifold_blocks_fourier_diagonalization
depends_on: []
combines_with:
- ARXIV-2006.14923
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 52.97
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
- **One-Sentence Insight:** The infinitesimal generator $\mathscr{A}$ of an isotropic pure-jump Lévy process on a closed Riemannian manifold is a classical pseudodifferential operator whose structure is dictated by geodesic dynamics—specifically, it equals the fractional Laplacian on the flat torus, gains a non-local antipodal correction on the sphere, and decomposes cleanly into a leading fractional-Laplacian term plus a smoothing remainder on Anosov manifolds [s:021][s:024][s:028].
- **The Trick:** Rather than attacking the principal-value integral defining $\mathscr{A}$ directly (which involves integrating the exponential map and is hard to control beyond the injectivity radius), the authors exploit the dynamical systems structure of geodesics on the manifold to decompose $\mathscr{A}$ into pseudodifferential operators whose mapping properties and spectral theory are well-understood [s:014][s:017].
- **Counterfactual:** Without this dynamical-systems decomposition, one cannot establish the Fredholm property of $\mathscr{A}$ or compute the Green's function needed for the narrow-capture asymptotics, leaving the expected stopping time problem completely open even for flat geometries [s:008][s:014].

## 1. What Was the Problem?
The problem is to compute the expected time for a Lévy flight random search to find a small target (a geodesic ball of radius $\varepsilon \to 0$) on a closed Riemannian manifold, known as the **narrow capture problem** [s:003][s:004]. Specifically, one fixes a point $p_0 \in M$, defines $\tau_\varepsilon$ as the first hitting time of the ball $B_\varepsilon(p_0)$, and seeks the asymptotic behavior of $u_\varepsilon(p) = \mathbb{E}[\tau_\varepsilon \mid X_0 = p]$ as $\varepsilon \to 0$ [s:005][s:035]. This connects to the **Lévy flight foraging hypothesis** in biology: does a search strategy based on Lévy flights significantly outperform Brownian motion for finding small targets? [s:002][s:003]. Prior work covered Brownian motion on Euclidean domains and on manifolds, but nothing had been done for stopping times of Lévy flight-based searches, even in flat geometry [s:004][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The infinitesimal generator $\mathscr{A}$ is defined via a principal-value integral involving the exponential map: $\mathscr{A}u(p) = \text{p.v.}\int_{T_pM \setminus 0} (u(\exp_p(v)) - u(p))\,\nu_p(dv)$ [s:012]. When the process is pure jump ($a=0$), this integral is the dominant driver, and controlling the exponential map beyond the injectivity radius on a general Riemannian manifold is extremely difficult [s:014]. On Euclidean space, $\mathscr{A}$ is simply the fractional Laplacian, but on curved manifolds this identification breaks down—the exponential map introduces geometric complexity that prevents a direct pseudodifferential analysis [s:012][s:023]. Prior mapping-property results required a leading Laplacian term ($a > 0$), leaving the pure-jump case untouched [s:014]. Without analytic control of $\mathscr{A}$, one cannot establish its Fredholm property, compute its Green's function, or derive the expected stopping time asymptotics.

## 3. What Solution Worked
The authors take a **dynamical systems approach**: they exploit the structure of geodesic flow on the manifold to decompose $\mathscr{A}$ into classical pseudodifferential operators [s:017]. For the flat torus $\mathbb{T}^n$, $\mathscr{A}$ is exactly the fractional Laplacian $(-\Delta)^\alpha$ [s:021]. For the round sphere $\mathbb{S}^n$, $\mathscr{A}$ decomposes as $\mathscr{A}_{2\alpha} + \mathscr{A}_0 + \mathscr{A}_{-1}\mathscr{J}$, where $\mathscr{J}$ is the antipodal pullback and $\mathscr{A}_{-1}$ is a pseudodifferential operator of order $-1$—a genuinely new non-local term absent in Euclidean settings [s:024][s:025]. For Anosov manifolds (including all negatively-curved manifolds), $\mathscr{A} = \mathscr{A}_{2\alpha} + \mathscr{A}_0$, with $\mathscr{A}_{2\alpha}$ having principal symbol $-|\eta|_g^{2\alpha}$ and $\mathscr{A}_0$ a lower-order smoothing operator [s:028][s:029]. This decomposition yields Fredholm mapping properties, a discrete spectrum with one-dimensional null-space (constants), and an explicit Green's function [s:016][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the Lévy measure and generator.** The isotropic Lévy measure on each tangent space is $\nu_p(A) = C(n,\alpha)\int_A |v|_g^{-(n+2\alpha)}\,dT_p(v)$ with $C(n,\alpha) = \frac{4^\alpha\Gamma(n/2+\alpha)}{\pi^{n/2}|\Gamma(-\alpha)|}$, matching the fractional Laplacian on $\mathbb{R}^n$ [s:005][s:015]. The generator is the principal-value integral $\mathscr{A}u(p) = \text{p.v.}\int(u(\exp_p(v))-u(p))\,\nu_p(dv)$ [s:012].
2. **Establish the Dirichlet form.** A formal Dirichlet form identity shows $\mathscr{A}$ is non-positive with kernel equal to constants, giving uniqueness of equilibrium [s:018][s:019].
3. **Decompose $\mathscr{A}$ by geometry.** On $\mathbb{T}^n$: direct computation gives $\mathscr{A} = -(-\Delta)^\alpha$ [s:021]. On $\mathbb{S}^n$: the antipodal map introduces a Fourier integral operator correction $\mathscr{A}_{-1}\mathscr{J}$ [s:024][s:025]. On Anosov manifolds: the absence of conjugate points allows a clean split $\mathscr{A} = \mathscr{A}_{2\alpha} + \mathscr{A}_0$ with smooth kernel away from the diagonal [s:028][s:029].
4. **Prove Fredholm property and spectral gap.** In all three cases, $-\mathscr{A}$ extends to a Fredholm operator $W^{s,m} \to W^{s-2\alpha,m}$ with discrete non-negative spectrum, null-space $= \mathbb{C}\cdot\mathbf{1}$, and a Poincaré inequality [s:016][s:031][s:032].
5. **Derive narrow-capture asymptotics.** Using the Green's function $\mathrm{G}_{\mathscr{A}}$ and the domain characterization $D_{L^m}(\mathscr{A}) = W^{2\alpha,m}(M)$, one obtains $u_\varepsilon(p) - \frac{1}{|M|}\int u_\varepsilon \sim |M|\,\mathrm{G}_{\mathscr{A}}(p,p_0)$ with explicit error terms depending on $\alpha$ and geometry [s:033][s:036][s:038].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider the flat torus $\mathbb{T}^n$ with dimension $n$ and stability index $\alpha \in (0,1)$. The generator is $\mathscr{A} = -(-\Delta)^\alpha$, the negative fractional power of the Laplacian [s:021]. The main theorem gives the average expected stopping time scaling as $\varepsilon^{2\alpha - n}$, i.e. the exponent of $\varepsilon$ in the denominator is $(n - 2\alpha)$ [s:007][s:036]. For $n=2, \alpha=1/2$, the exponent is $2 - 1 = 1$, so the average scales as $1/\varepsilon$—a polynomially divergent search time [s:011]. The constant $c(n,\alpha)$ for $n=2$ is $c(2,\alpha) = \frac{2^{-2\alpha}(1-\alpha)\Gamma(1-\alpha)^2}{\pi^2}$, and for $n \geq 3$ it is $c(n,\alpha) = \frac{2^{1-2\alpha}\Gamma(n/2-\alpha)\Gamma(n/2-\alpha+1)}{\pi^{n/2}(n-2)\Gamma(n/2-1)}$ [s:035].

```python
# [d:toy_check]
import numpy as np
import math

# Verify the scaling exponent for average expected stopping time on T^n
# Theorem: (1/|M|) * integral of u_eps ~ |M| * c(n,alpha) / eps^{n - 2*alpha}
# So the exponent of eps in the denominator is (n - 2*alpha).

# Test case: n=2, alpha=0.3 => exponent = 2 - 0.6 = 1.4
n, alpha = 2, 0.3
exponent = n - 2 * alpha
assert abs(exponent - 1.4) < 1e-12, f"Expected exponent 1.4, got {exponent}"

# Test case: n=3, alpha=0.7 => exponent = 3 - 1.4 = 1.6
n, alpha = 3, 0.7
exponent = n - 2 * alpha
assert abs(exponent - 1.6) < 1e-12, f"Expected exponent 1.6, got {exponent}"

# Verify that for n=2, alpha=1/2, exponent = 1 (so average ~ 1/eps)
n, alpha = 2, 0.5
exponent = n - 2 * alpha
assert abs(exponent - 1.0) < 1e-12, f"Expected exponent 1.0, got {exponent}"

# Verify the constant c(n,alpha) for n=2 from equation (equation:cna)
# c(2, alpha) = 2^{-2alpha} * (1-alpha) * Gamma(1-alpha)^2 / pi^2
alpha_val = 0.3
c_n2 = (2.0**(-2.0*alpha_val)) * (1.0 - alpha_val) * (math.gamma(1.0 - alpha_val)**2) / (math.pi**2)
assert c_n2 > 0, "Constant c(2,alpha) must be positive"

# For n=3: c(3, alpha) = 2^{1-2alpha} * Gamma(3/2-alpha)*Gamma(3/2-alpha+1) / (pi^{3/2}*(3-2)*Gamma(3/2-1))
alpha_val = 0.7
c_n3 = (2.0**(1.0-2.0*alpha_val)) * math.gamma(1.5 - alpha_val) * math.gamma(1.5 - alpha_val + 1.0) / (math.pi**1.5 * (3-2) * math.gamma(0.5))
assert c_n3 > 0, "Constant c(3,alpha) must be positive"

# Verify the C(n,alpha) constant from the Levy measure definition
# C(n,alpha) = 4^alpha * Gamma(n/2+alpha) / (pi^{n/2} * |Gamma(-alpha)|)
n, alpha = 2, 0.3
C_n2 = (4.0**alpha) * math.gamma(n/2.0 + alpha) / (math.pi**(n/2.0) * abs(math.gamma(-alpha)))
assert C_n2 > 0, "Constant C(n,alpha) must be positive"
```

## 6. Verification & Where It Breaks
The main theorem's asymptotics are verified by the explicit error terms: for Anosov manifolds, the error is $\varepsilon^{2\alpha}$ when $\alpha < 1/2$, $\varepsilon|\log\varepsilon|$ when $\alpha = 1/2$, and $\max(\varepsilon, \varepsilon^{n-2\alpha})$ when $\alpha > 1/2$ [s:036][s:037]. On the torus, the error simplifies to $\max(\varepsilon, \varepsilon^{n-2\alpha})$ for $\alpha \neq 1/2$ [s:039]. The result **breaks down** at antipodal points on the sphere: the expected stopping time $u_\varepsilon(-p_0)$ exhibits a singular blowup of order $\varepsilon^{-(n-1-4\alpha)}$ (when $n > 1+4\alpha$ and $1 > (n-4)\alpha$), because conjugate points cause geodesics to focus and the Green's function develops a singularity at $p = -p_0$ [s:007][s:009][s:040]. This antipodal singularity is the direct consequence of the $\mathscr{A}_{-1}\mathscr{J}$ term in the sphere's generator decomposition—a term that vanishes on Anosov manifolds where no conjugate points exist [s:025][s:027][s:028]. The comparison with Brownian motion is stark: in dimension $n=2$, Brownian motion gives $\mathcal{O}(|\log\varepsilon|)$ while Lévy flights give $\mathcal{O}(\varepsilon^{-(2-2\alpha)})$, a polynomially larger expected time [s:011].
