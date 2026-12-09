---
schema_version: '2.1'
id: ARXIV-1805.04762
kind: solved_problem
title: Motion of a Brownian molecule in the presence of reactive boundaries
year: 2018
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: c3f074c0f66247ec55916d8379cffd247aa9c6bdb7cf4e2714e1f87a8bfcde15
one_sentence_insight: Spectral decomposition of the Fokker-Planck equation with Robin
  boundary conditions at both walls yields exact closed-form expressions for propagator,
  survival probability, and reaction-time statistics.
the_trick: Map the diffusion equation with mixed (Robin) boundary conditions onto
  a Sturm-Liouville eigenvalue problem whose discrete spectrum is determined by a
  transcendental equation coupling both wall reactivities. Then apply the Feynman-Kac
  formalism by introducing a delta-function potential at the target location, converting
  the occupation-time statistics into a quantum-style Green's function solvable in
  Laplace space by matching exponentials across the discontinuity.
counterfactual: Without simultaneous spectral treatment of both reactive boundaries,
  one is confined to the perfectly absorbing or perfectly reflecting extremes and
  cannot interpolate into the partially absorbing regime that governs realistic enzyme-substrate
  binding and catalytic surface reactions. The reaction-time functional additionally
  requires the Feynman-Kac delta-potential construction; without it, only mean quantities
  are accessible, not full distributions.
enabling_conditions:
- One-dimensional domain with constant diffusivity D
- Robin (mixed) boundary conditions with spatially uniform, time-independent reactivity
  coefficients at each wall
- Non-interacting Brownian particles (single-particle diffusion)
- Linearity of the Fokker-Planck equation enabling separation of variables and spectral
  decomposition
problem_structure:
  objects: A Brownian particle diffusing in a one-dimensional interval [0, L] with
    constant diffusivity D, bounded by two walls characterized by reactivity coefficients
    alpha_0 and alpha_L that control partial absorption versus partial reflection.
  unknown: The propagator G_L(x, x_0, t), the survival probability S_L(x_0, t), the
    mean absorption time T_L(x_0), and the full probability density of the reaction-time
    functional L_t(y_0, x_0).
  constraints: 'Robin boundary conditions couple flux and density at each wall simultaneously:
    psi''(0) = alpha_0 * psi(0) and psi''(L) = alpha_L * psi(L). The eigenvalue equation
    is transcendental and couples both reactivities, preventing independent treatment
    of each boundary.'
  objective: Derive exact closed-form spectral expressions for all target quantities
    and verify them against Monte Carlo simulations and known limiting cases (perfectly
    absorbing, perfectly reflecting).
  regime: One-dimensional continuum diffusion with arbitrary finite reactivities;
    results hold for all times t > 0 and all initial positions x_0 in (0, L). The
    semi-infinite limit L -> infinity provides an analytically tractable sub-case.
  invariants: 'Total probability is conserved: the survival probability S_L(x_0, t)
    decreases monotonically from 1 toward 0 (or a positive floor if both walls are
    partially reflecting). The eigenfunction set {psi_k} forms a complete orthogonal
    basis on [0, L], guaranteeing convergence of the spectral sum.'
failed_attempts:
- approach: Treating only perfectly absorbing or perfectly reflecting boundary conditions
    at each wall independently
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work restricted to the two extreme boundary conditions (zero-flux
    reflecting or vanishing-density absorbing) cannot capture realistic reactive surfaces
    where a molecule is absorbed with some probability and reflected otherwise, which
    requires Robin mixed boundary conditions coupling flux and density at each wall
    simultaneously.
  span: s:004
- approach: Independent spectral treatment of each boundary without coupling the transcendental
    eigenvalue equation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: 'The transcendental eigenvalue equation for Robin boundaries at both
    ends of a finite interval is coupled and non-trivial: the eigenvalues k satisfy
    a relation involving both alpha_0 and alpha_L simultaneously, making any attempt
    to decompose the problem into independent single-boundary contributions fail.'
  span: s:018
- approach: Computing only mean absorption times without the full reaction-time distribution
    via Feynman-Kac
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Computing the full statistics of the occupation-time functional (reaction
    time) on top of mixed boundary conditions requires a separate Feynman-Kac construction
    with a delta-function potential, which had not been carried through for Robin
    boundary conditions at both ends of the domain.
  span: s:034
operator_interface:
  requires:
  - A linear diffusion (or Schrödinger) operator on a finite 1D interval with spatially
    uniform diffusivity
  - Robin (mixed) boundary conditions parameterized by two scalar reactivity coefficients
    at the two endpoints
  - Non-interacting particles (single-particle propagator is sufficient)
  produces:
  - Exact closed-form propagator G(x, x0, t) as a discrete spectral sum over transcendental
    eigenvalues
  - Exact survival probability S(x0, t) and mean absorption time T(x0) as spectral
    sums
  - Full generating function of the occupation-time (reaction-time) functional in
    Laplace space
  conflicts_with:
  - Multi-dimensional domains where the eigenvalue problem becomes a surface-boundary
    problem rather than a scalar transcendental equation
  - Time-dependent or spatially heterogeneous boundary reactivities that destroy separability
  - Interacting particle systems where the single-particle propagator does not factorize
operator_card:
  operator_class: spectral_or_eigen_relaxation
  abstract_form: 'Decompose a linear diffusion operator on a finite interval with
    mixed (Robin) boundary conditions at both endpoints into a discrete eigenbasis
    determined by a coupled transcendental eigenvalue equation, then use the resulting
    spectral sum to compute propagators, survival probabilities, mean absorption times,
    and occupation-time generating functions in closed form.

    '
  before_state: 'A diffusion equation on a finite 1D domain with Robin boundary conditions
    at both endpoints, where each boundary partially absorbs and partially reflects,
    yielding a coupled system that cannot be solved by either the purely absorbing
    or purely reflecting eigenbasis alone.

    '
  obstacle: 'The transcendental eigenvalue equation couples both boundary reactivities
    simultaneously, making the eigenvalues non-trivial functions of both boundary
    parameters and the domain length; additionally, computing statistics of an occupation-time
    functional on top of these mixed boundaries requires a separate Feynman-Kac construction
    that had not been carried through for Robin BCs.

    '
  transformation: '(1) Write the propagator as a spectral sum over eigenfunctions
    of the diffusion operator satisfying Robin BCs at both ends. (2) Derive the coupled
    transcendental eigenvalue equation from the two BCs. (3) Fix normalization via
    eigenfunction completeness. (4) Integrate the spectral propagator for survival
    probability and differentiate for mean absorption time. (5) Map the occupation-time
    functional to an imaginary-time Schrödinger problem with a delta-function potential
    via Feynman-Kac, solve in Laplace space by region-splitting and matching continuity,
    derivative-jump, and Robin BC conditions, then invert.

    '
  invariant_exploited: 'Orthogonality and completeness of the Sturm-Liouville eigenfunction
    basis under Robin BCs; the Feynman-Kac isomorphism between diffusion with a functional
    and imaginary-time quantum mechanics with a potential; the exponential-form ansatz
    for the Laplace-space Green''s function that reduces the delta-potential problem
    to algebraic matching conditions.

    '
  cost_paid: 'The transcendental eigenvalue equation must be solved numerically (no
    closed-form roots in general); the spectral sum converges but requires truncation
    for practical evaluation; the Feynman-Kac construction adds one auxiliary parameter
    p and a Laplace-space computation, though the final inverse Laplace transform
    is available in closed form only for special geometries (e.g., y0 at a boundary).

    '
  preconditions:
  - The domain is one-dimensional and finite (or semi-infinite with one reactive boundary)
  - Boundary reactivities are constant in time and space (spatially homogeneous Robin
    coefficients)
  - The diffusivity is uniform across the domain
  - Particles are non-interacting (single-particle dynamics suffice)
  failure_modes:
  - Extension to multi-dimensional domains where the eigenvalue problem becomes a
    boundary-integral equation rather than a scalar transcendental equation
  - Time-dependent or spatially varying boundary reactivities destroy the separability
    exploited in the spectral decomposition
  - Interacting particle systems where the single-particle propagator does not capture
    collective effects
  - Occupation-time statistics at interior points y0 in finite domains require numerical
    inverse Laplace transforms (no simple closed form)
sources:
- id: ARXIV-1805.04762
  title: Motion of a Brownian molecule in the presence of reactive boundaries
  url: https://arxiv.org/abs/1805.04762
solves:
- P-motion-of-a-brownian-molecule-in-the-presence-of-reactiv
uses:
- spectral-decomposition-with-robins-eigenvalue-equation
- feynman-kac-delta-potential-mapping
- laplace-space-region-matching
breaks_obstacle:
- coupled-transcendental-eigenvalue-equation-for-two-robins-boundaries
- occupation-time-functional-under-mixed-boundary-conditions
depends_on: []
combines_with:
- ARXIV-2210.10943
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 52.04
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
- **One-Sentence Insight:** The exact propagator for a Brownian particle between two partially reactive (Robin) boundaries is obtained by spectral decomposition with eigenvalues determined by a transcendental equation coupling both boundary reactivities, yielding closed-form survival probability, mean absorption time, and reaction-time statistics [s:018][s:019][s:025].
- **The Trick:** Map the Fokker-Planck equation with Robin boundary conditions onto an imaginary-time quantum problem via the Feynman-Kac formalism, introducing a delta-function potential $p\,\delta(x-y_0)$ whose Laplace-space Green's function encodes the full statistics of the occupation (reaction) time functional [s:035][s:036].
- **Counterfactual:** Without the spectral decomposition respecting both reactive boundaries simultaneously, one would be stuck with purely absorbing or purely reflecting limits, unable to interpolate between them or capture the biologically relevant partially absorbing regime [s:004][s:006].

## 1. What Was the Problem?
A Brownian molecule diffuses inside a one-dimensional domain $x \in [0, L]$ bounded by two reactive boundaries that can partially absorb or partially reflect the particle [s:011]. The boundary conditions are Robin-type: $\partial_x G_L(0,x_0,t) = \alpha_0\, G_L(0,x_0,t)$ and $\partial_x G_L(L,x_0,t) = \alpha_L\, G_L(L,x_0,t)$, where $\alpha_0$ and $\alpha_L$ are the reactivity coefficients at each wall [s:011]. The goal is to compute three key quantities exactly: (1) the propagator $G_L(x,x_0,t)$, (2) the survival probability $S_L(x_0,t)$ and mean absorption time $T_L(x_0)$, and (3) the distribution of the reaction time $L_t(y_0,x_0)$ — the time spent near a specific location $y_0$ before absorption or before a fixed observation time $t$ [s:008][s:012][s:013][s:017]. This problem arises in cellular biology (enzyme-substrate binding near reactive membranes), catalysis, and porous-media transport [s:003][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work treated only the two extreme boundary conditions: perfectly reflecting (zero-flux) or perfectly absorbing (vanishing density) [s:004]. Realistic reactive surfaces — where a molecule is absorbed with some probability and reflected otherwise — require Robin (mixed) boundary conditions, which couple the flux and the density at each wall simultaneously [s:004][s:006]. The selectivity bottleneck is that the transcendental eigenvalue equation for Robin boundaries at *both* ends of a finite interval is coupled and non-trivial: the eigenvalues $k$ satisfy a relation involving both $\alpha_0$ and $\alpha_L$, making the spectral sum non-obvious [s:018][s:019]. Furthermore, computing the full statistics of the occupation-time functional (reaction time) on top of these boundaries requires a separate Feynman-Kac construction with a delta-potential, which had not been carried through for mixed boundary conditions [s:034][s:035].

## 3. What Solution Worked
The authors solve the diffusion equation with Robin BCs at both boundaries by separation of variables, obtaining eigenfunctions $\psi_k(x) = k\cos(kx) + \alpha_0\sin(kx)$ and a transcendental eigenvalue equation coupling $\alpha_0$, $\alpha_L$, and $L$ [s:018][s:019]. The normalization constant $C_k = (\alpha_0^2 + k^2)^{-1}\bigl[L + \frac{\alpha_0}{\alpha_0^2+k^2} - \frac{\alpha_L}{\alpha_L^2+k^2}\bigr]^{-1}$ is fixed by completeness of the eigenfunction basis [s:019]. Integrating the propagator over $x$ gives the exact survival probability $S_L(x_0,t)$ as a spectral sum [s:025], and differentiating yields the mean absorption time $T_L(x_0)$ [s:026]. For the reaction-time functional, the Feynman-Kac mapping to a quantum Hamiltonian $\hat{H}_p = -D\,\partial_x^2 + p\,\delta(x-y_0)$ with the same Robin BCs is solved in Laplace space by matching exponentials across the delta-function discontinuity, yielding the full generating function $\mathcal{Q}_p$ [s:035][s:036][s:037][s:038][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Set up the eigenvalue problem.** Write $G_L(x,x_0,t) = \sum_k c_k\,\psi_k(x)\,\psi_k(x_0)\,e^{-Dk^2 t}$ where $\psi_k'' = -k^2\psi_k$ with Robin BCs $\psi_k'(0) = \alpha_0\,\psi_k(0)$ and $\psi_k'(L) = \alpha_L\,\psi_k(L)$ [s:018].
2. **Solve the transcendental eigenvalue equation.** The BCs force a coupled transcendental equation whose roots $k \in \mathcal{R}_k(L)$ are discrete [s:018][s:019].
3. **Fix normalization via completeness.** Using $\int_0^L \psi_k(x)\psi_{k'}(x)\,dx \propto \delta_{kk'}$, compute $C_k = (\alpha_0^2+k^2)^{-1}[L + \frac{\alpha_0}{\alpha_0^2+k^2} - \frac{\alpha_L}{\alpha_L^2+k^2}]^{-1}$ [s:019].
4. **Integrate for survival probability.** $S_L(x_0,t) = \int_0^L G_L\,dx$ gives a spectral sum with explicit trigonometric factors involving $\alpha_0$, $\alpha_L$, $k$, and $L$ [s:025].
5. **Differentiate for MAT.** $T_L(x_0) = \int_0^\infty t\,f_L\,dt$ where $f_L = -\partial_t S_L$, yielding a $1/k^3$-weighted spectral sum [s:026].
6. **Feynman-Kac for reaction time.** Introduce $\hat{H}_p = -D\partial_x^2 + p\,\delta(x-y_0)$, solve the backward Fokker-Planck equation in Laplace space by splitting into regions $x_0 < y_0$ and $x_0 > y_0$, and match via continuity, derivative-jump, and Robin BCs [s:035][s:036][s:037][s:038][s:039].
7. **Inverse Laplace for explicit PDFs.** For $y_0 = 0$, the generating function simplifies and inverts to give $q_0(L_t, t|x_0)$ in closed form involving error functions with shifted reactivity $\alpha_p = \alpha_0 + p/D$ [s:041].

## 5. Concrete Walkthrough / Core Equation

**Toy setup [d:toy_check]:** Consider a semi-infinite domain ($L \to \infty$) with a single reactive boundary at $x=0$ with reactivity $\alpha_0$. The survival probability from position $x_0$ is given by Eq. (survival-si):

$$S(x_0, t) = e^{D\alpha_0^2 t + \alpha_0 x_0}\,\text{erfc}\!\left(\frac{x_0 + 2D\alpha_0 t}{\sqrt{4Dt}}\right) + \text{erf}\!\left(\frac{x_0}{\sqrt{4Dt}}\right)$$

We verify two limits: (1) as $\alpha_0 \to \infty$ (perfectly absorbing), $S \to \text{erf}(x_0/\sqrt{4Dt})$, the classic result; (2) as $\alpha_0 \to 0$ (perfectly reflecting), $S \to 1$ since the particle cannot escape. We also check that $S$ is monotonically decreasing in $t$ and bounded in $[0,1]$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np
import math

def erfc_safe(x):
    """Compute erfc(x) using math.erfc (stdlib)."""
    return math.erfc(x)

def erf_safe(x):
    """Compute erf(x) using math.erf (stdlib)."""
    return math.erf(x)

def erfcx(x):
    """Compute exp(x^2)*erfc(x) for large x to avoid overflow.
    Uses the identity: exp(x^2)*erfc(x) = erfcx(x).
    For large x, erfcx(x) ~ 1/(x*sqrt(pi)) * (1 - 1/(2x^2) + ...).
    We use a continued-fraction / asymptotic expansion for large x,
    and direct computation for moderate x."""
    if x < 0:
        # erfcx(x) for x < 0: exp(x^2)*erfc(x) = exp(x^2)*(2 - erfc(-x))
        # For x < 0 and |x| large, exp(x^2) overflows, so erfcx is huge.
        # We only need moderate values here.
        return math.exp(x*x) * erfc_safe(x)
    if x < 8:
        return math.exp(x*x) * erfc_safe(x)
    # Asymptotic expansion for large x: erfcx(x) ~ 1/(x*sqrt(pi)) * sum
    # Use enough terms for accuracy
    result = 0.0
    x2 = x * x
    term = 1.0
    for n in range(30):
        result += term
        term *= -(2*n + 1) / (2 * x2)
        if abs(term) < 1e-15 * abs(result):
            break
    return result / (x * math.sqrt(math.pi))

def survival_semi_infinite(x0, t, D, alpha0):
    """Survival probability for semi-infinite domain with reactive boundary at x=0.
    S(x0,t) = exp(D*a^2*t + a*x0)*erfc((x0+2*a*D*t)/sqrt(4Dt)) + erf(x0/sqrt(4Dt))
    Uses erfcx to avoid overflow: exp(z^2)*erfc(z) = erfcx(z)."""
    arg1 = (x0 + 2*D*alpha0*t) / math.sqrt(4*D*t)
    arg2 = x0 / math.sqrt(4*D*t)
    # exp(D*a^2*t + a*x0) = exp(arg1^2 - arg2^2)
    # So exp(D*a^2*t + a*x0)*erfc(arg1) = erfcx(arg1)*exp(-arg2^2)
    term1 = erfcx(arg1) * math.exp(-arg2**2)
    term2 = erf_safe(arg2)
    return term1 + term2

# Parameters
D = 1.0
x0 = 2.0
t_vals = [0.1, 1.0, 5.0, 20.0, 100.0]

# Test 1: Perfectly absorbing limit (alpha0 -> large)
alpha_abs = 1e6
S_abs = [survival_semi_infinite(x0, t, D, alpha_abs) for t in t_vals]
S_erf = [erf_safe(x0 / math.sqrt(4*D*t)) for t in t_vals]
for i in range(len(t_vals)):
    assert abs(S_abs[i] - S_erf[i]) < 1e-4, f"Absorbing limit failed at t={t_vals[i]}: {S_abs[i]} vs {S_erf[i]}"

# Test 2: Perfectly reflecting limit (alpha0 -> 0)
alpha_refl = 1e-8
S_refl = [survival_semi_infinite(x0, t, D, alpha_refl) for t in t_vals]
for i in range(len(t_vals)):
    assert abs(S_refl[i] - 1.0) < 1e-6, f"Reflecting limit failed at t={t_vals[i]}: {S_refl[i]}"

# Test 3: Monotonicity - survival decreases with time
alpha0 = 5.0
S_mid = [survival_semi_infinite(x0, t, D, alpha0) for t in t_vals]
for i in range(len(t_vals)-1):
    assert S_mid[i] > S_mid[i+1], f"Survival not decreasing: S({t_vals[i]})={S_mid[i]} <= S({t_vals[i+1]})={S_mid[i+1]}"

# Test 4: Bounded in [0,1]
for i in range(len(t_vals)):
    assert 0 <= S_mid[i] <= 1, f"Survival out of [0,1]: {S_mid[i]}"

print("All checks passed.")
```

## 6. Verification & Where It Breaks
All analytical results — propagator, survival probability, MAT, maximum-displacement distribution, and reaction-time PDF — are verified against Monte Carlo simulations with perfect agreement across multiple parameter sets [s:021][s:022][s:023][s:027][s:042]. The semi-infinite survival probability correctly reduces to $\text{erf}(x_0/\sqrt{4Dt})$ in the perfectly absorbing limit and to unity in the perfectly reflecting limit [s:025]. The MAT recovers the known result $T_L^{\text{abs}}(x_0) = L^2 z(1-z)/(2D)$ when $\alpha_0, \alpha_L \to \infty$ [s:026]. The method breaks down when: (1) the domain is multi-dimensional (the transcendental eigenvalue equation becomes a surface problem), (2) particle interactions are included (the paper assumes non-interacting molecules) [s:007], or (3) the boundary reactivity is time-dependent or spatially heterogeneous, which would destroy the separability exploited in the spectral decomposition [s:018].
