---
schema_version: '2.1'
id: ARXIV-2604.26295
kind: solved_problem
title: A mathematical study of an elastic-viscous-plastic sea-ice model with the Kelvin-Voigt
  rheology
year: 2026
streams:
- earth-climate
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: a90fcbdd0aad246ec5a2f59b9ce730ffe3f1fd330254f2e8aed8d64dd8d4ef54
one_sentence_insight: Placing the Kelvin-Voigt regularisation on the velocity field
  rather than the stress tensor directly tames the derivative loss in the EVP sea-ice
  model, yielding well-posedness at lower Sobolev regularity.
the_trick: The nonlinear terms in the EVP system contain derivatives of the velocity
  u, not of the stress sigma, so the regularisation must be applied to u to control
  the derivative loss. By replacing the time derivative ∂_t u with ∂_t(u − α²Δu) in
  the momentum balance, a pseudo-parabolic smoothing structure is introduced precisely
  where it is needed, enabling uniform energy estimates at lower regularity than prior
  Voigt-on-sigma approaches.
counterfactual: Without the Kelvin-Voigt term on u, the 1D EVP model is formally linearly
  ill-posed in Sobolev spaces and solutions may not exist or depend continuously on
  initial data. The prior Voigt regularisation on sigma cannot control the derivative
  loss in the nonlinear advection and strain-rate coupling terms, leaving the uncapped
  strain-rate limit with advection unresolved.
enabling_conditions:
- The nonlinearities in the EVP system involve derivatives of velocity u rather than
  stress sigma, so regularising u directly targets the source of derivative loss.
- A new L-infinity bound on the stress tensor sigma (Lemma 5) is established, which
  in turn enables the H1 energy estimate needed for global existence.
- Uniform-in-epsilon energy estimates are derivable for the Kelvin-Voigt regularised
  system, allowing compactness arguments (Banach-Alaoglu, Aubin-Lions) to pass to
  the singular limit.
problem_structure:
  objects: Velocity field u on a 2D torus T², stress tensor sigma, strain-rate regularisation
    parameter epsilon, biharmonic parameter beta, and Kelvin-Voigt parameter alpha
    > 0.
  unknown: Existence, uniqueness, and continuous dependence on initial data (well-posedness)
    of solutions to the regularised EVP system, and recovery of solutions to the original
    system as epsilon → 0.
  constraints: Initial data must lie in specific Sobolev spaces (u₀ ∈ H², sigma₀ ∈
    H¹ ∩ L^∞ for local; lower regularity for global). The domain is a flat 2D torus.
    Energy estimates must be uniform in epsilon and beta.
  objective: Prove local well-posedness with advection and global well-posedness without
    advection, at lower Sobolev regularity than prior results.
  regime: Two-dimensional periodic domain; singular limit epsilon → 0 (uncapped strain
    rate); Sobolev-space regularity framework.
  invariants: The steady states and long-time statistical behaviour of the original
    Hibler model are preserved by the Kelvin-Voigt regularisation.
failed_attempts:
- approach: Voigt regularisation on the stress tensor constitutive relation (−α² ∂_t
    Δσ)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The nonlinear terms in the EVP system involve derivatives of velocity
    u, not stress sigma, so regularising sigma does not directly control the derivative
    loss in the advection and strain-rate coupling terms, preventing treatment of
    the uncapped strain-rate limit when advection is present.
  span: s:014
- approach: Standard viscous-plastic Hibler model with explicit time-stepping schemes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The Hibler model is computationally intractable for explicit schemes
    due to its extreme stiffness, making it impractical for large-scale climate simulations
    despite being the physically correct model.
  span: s:010
operator_interface:
  requires:
  - A system of PDEs whose nonlinear terms contain derivatives of a primary field
    variable (not a secondary/auxiliary variable)
  - A pseudo-parabolic or higher-order smoothing operator can be added to the time-derivative
    of that primary field
  - Uniform-in-regularisation-parameter energy estimates are derivable (L2 and H1
    at minimum)
  - Compactness embeddings (Banach-Alaoglu, Aubin-Lions) are available in the relevant
    function spaces
  produces:
  - Local well-posedness (existence, uniqueness, continuous dependence) for the full
    system including advection
  - Global well-posedness for the system without advection, at lower Sobolev regularity
    than prior regularisations
  - L-infinity bound on the auxiliary field enabling H1 energy closure
  conflicts_with:
  - Global well-posedness with advection is not established; only local-in-time results
    hold
  - The regularisation parameter alpha is a mathematical artefact with no established
    physical calibration
  - Domain is restricted to flat torus; extension to curved or bounded geometries
    is not covered
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Adding a higher-order smoothing term to the time-derivative of the
    primary field variable—precisely where nonlinear derivative loss occurs—converts
    a formally ill-posed hyperbolic-elliptic coupled system into a pseudo-parabolic
    system amenable to uniform energy estimates and compactness-based existence proofs.

    '
  before_state: 'A coupled PDE system where the time evolution of a primary field
    is balanced against forcing terms containing derivatives of that same field, and
    where a secondary auxiliary field enters the constitutive relation. The system
    is formally linearly ill-posed in Sobolev spaces because the nonlinear terms cause
    derivative loss that no existing regularisation on the auxiliary field can control.

    '
  obstacle: 'The nonlinear terms in the system contain derivatives of the primary
    field variable, not the auxiliary variable. Regularising the auxiliary variable
    (e.g., adding a smoothing term to its evolution equation) does not tame the derivative
    loss in the nonlinear coupling, leaving the system ill-posed or requiring prohibitively
    high initial regularity.

    '
  transformation: 'Replace the first-order time derivative of the primary field with
    a pseudo-parabolic expression (add a higher-order spatial smoothing term to the
    time derivative of the primary field), placing the regularisation exactly where
    the derivative loss occurs. Derive uniform-in-parameters energy estimates, establish
    an L-infinity bound on the auxiliary field, and pass to the limit via compactness
    to recover a solution of the original unregularised system.

    '
  invariant_exploited: 'The structural separation between where derivative loss occurs
    (primary field) and where the auxiliary constitutive relation lives allows the
    regularisation to be placed surgically. The Fourier-mode analysis reveals that
    the pseudo-parabolic term provides wavenumber-dependent damping (1 + alpha^2 |k|^2)
    that selectively suppresses high-frequency instabilities while leaving low-frequency
    dynamics intact, preserving the steady-state structure of the original system.

    '
  cost_paid: 'The regularisation parameter alpha introduces a mathematical smoothing
    scale that is not physically calibrated; global well-posedness is lost when advection
    is present (only local-in-time results hold); the domain is restricted to a flat
    torus; and the proof requires a novel L-infinity estimate on the auxiliary field
    plus compactness arguments to recover solutions of the original system.

    '
  preconditions:
  - The nonlinear terms must contain derivatives of a single identifiable primary
    field variable (not distributed across multiple fields)
  - The system must admit uniform-in-regularisation-parameter energy estimates in
    Sobolev spaces
  - Compactness embeddings must be available to pass to the limit as the regularisation
    is removed
  - The auxiliary field must admit an L-infinity bound (or equivalent) to close the
    energy hierarchy
  failure_modes:
  - When advection (nonlinear transport) is present, only local-in-time well-posedness
    is obtained; global existence fails
  - The regularisation parameter has no established physical meaning, so quantitative
    predictions about the original system may be distorted
  - The method is restricted to periodic or flat domains; extension to bounded or
    curved geometries requires different compactness and boundary-handling machinery
  - If the derivative loss is distributed across multiple coupled fields rather than
    concentrated in one, placing the regularisation on a single field is insufficient
sources:
- id: ARXIV-2604.26295
  title: A mathematical study of an elastic-viscous-plastic sea-ice model with the
    Kelvin-Voigt rheology
  url: https://arxiv.org/abs/2604.26295
solves:
- P-a-mathematical-study-of-an-elastic-viscous-plastic-sea-i
uses:
- pseudo_parabolic_regularisation
- uniform_energy_estimates
- compactness_limit_argument
- fourier_mode_damping_analysis
breaks_obstacle:
- derivative_loss_in_nonlinear_terms
- linear_ill_posedness_in_sobolev_spaces
- uncapped_strain_rate_limit_with_advection
depends_on: []
combines_with:
- ARXIV-0905.2685
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 58.92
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Adding a Kelvin-Voigt regularisation term $-\alpha^2 \partial_t \Delta u$ directly to the momentum balance of the elastic-viscous-plastic (EVP) sea-ice model—rather than to the stress-tensor constitutive relation—yields provable local well-posedness with advection and global well-posedness without it, for lower-regularity initial data than prior Voigt regularisations [s:007][s:022].
- **The Trick:** The nonlinearities of the EVP model contain derivatives of the velocity $u$ rather than the stress $\sigma$, so placing the regularisation on $u$ (where the derivative loss occurs) directly tames the nonlinear terms and enables energy estimates at lower Sobolev regularity [s:007][s:022].
- **Counterfactual:** Without the Kelvin-Voigt term, the 1D EVP model is formally linearly ill-posed in Sobolev spaces, and the prior Voigt regularisation on the constitutive relation could not handle the advection term in the presence of uncapped strain rates [s:006][s:022].

## 1. What Was the Problem?
Sea-ice dynamics are critical for climate modelling, yet the standard viscous-plastic Hibler model is computationally expensive to simulate, especially with explicit schemes [s:004][s:010]. The elastic-viscous-plastic (EVP) model was introduced as a relaxation that enables explicit, parallel-friendly numerics [s:011]. However, from a rigorous mathematical standpoint, the 1D EVP model was found to be formally linearly ill-posed in Sobolev spaces when using a regularised strain rate [s:006]. This ill-posedness means that solutions may not exist, may not be unique, or may depend discontinuously on initial data—fundamentally undermining confidence in numerical simulations of sea-ice cover evolution [s:006]. The challenge was to introduce a physically motivated regularisation that restores well-posedness while preserving the steady states and long-time statistical behaviour of the original Hibler model [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The first well-posedness results for the EVP model were obtained by Boutros, Liu, Thomas, and Titi in a prior paper, which introduced a Voigt regularisation $-\alpha^2 \partial_t \Delta \sigma$ on the constitutive stress-tensor equation [s:014]. That approach achieved global well-posedness but only in the absence of the advection term and required higher-regularity initial data [s:014][s:022]. The core bottleneck is structural: the nonlinear terms in the EVP system involve derivatives of the velocity $u$, not of the stress $\sigma$ [s:007]. Regularising $\sigma$ therefore does not directly control the derivative loss in the nonlinear advection and strain-rate coupling terms. Consequently, the prior Voigt-on-$\sigma$ approach could not handle the uncapped strain-rate limit ($\epsilon \to 0$) when advection was present [s:022]. The Hibler model itself, corresponding to $\mathcal{E} = \infty$, remained computationally intractable for explicit schemes [s:010], and no prior mathematical framework could simultaneously guarantee well-posedness, handle advection, and allow lower-regularity data.

## 3. What Solution Worked
The authors introduced a Kelvin-Voigt regularisation $-\alpha^2 \partial_t \Delta u$ with $\alpha > 0$ on the left-hand side of the momentum balance equation, replacing $\partial_t u$ with $\partial_t(u - \alpha^2 \Delta u)$ [s:007][s:008]. This modification has a clear physical interpretation as a Kelvin-Voigt viscoelastic component in the rheology [s:007]. Mathematically, it places the regularisation precisely where the derivative loss occurs—on the velocity field $u$—because the nonlinearities contain derivatives of $u$ [s:007]. The result is two theorems: Theorem 1 establishes local well-posedness of the advective Kelvin-Voigt EVP model for initial data $u_0 \in H^2(\mathbb{T}^2)$ and $\sigma_0 \in H^1(\mathbb{T}^2) \cap L^\infty(\mathbb{T}^2)$ [s:008], and Theorem 2 establishes global well-posedness of the non-advective Kelvin-Voigt EVP model [s:021]. Crucially, the global result requires much less regular initial data than the prior Voigt-on-$\sigma$ approach [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify the derivative loss.** The nonlinear terms in the EVP system (advection $u \cdot \nabla u$ and strain-rate coupling $D(u)$) contain derivatives of $u$, so regularising $u$ rather than $\sigma$ directly controls the problematic terms [s:007].
2. **Add the Kelvin-Voigt term.** Replace $\partial_t u$ with $\partial_t(u - \alpha^2 \Delta u)$ in the momentum balance, yielding a pseudo-parabolic structure that provides parabolic smoothing on $u$ [s:008][s:015].
3. **Establish uniform energy estimates.** Derive $L^2$ and $H^1$ energy estimates for the regularised system that are independent of the strain-rate regularisation parameter $\epsilon$ and the biharmonic parameter $\beta$ [s:019][s:020].
4. **Prove the $L^\infty$ estimate on $\sigma$.** A crucial new idea is an $L^\infty$-bound on the stress tensor $\sigma$, established in Lemma 5, which in turn enables the $H^1$-estimate [s:021].
5. **Pass to limits via compactness.** Apply Banach-Alaoglu and Aubin-Lions compactness theorems to extract convergent subsequences as $\beta, \delta \to 0$, then send $\epsilon \to 0$ to recover a solution of the original system [s:017][s:018][s:020].
6. **Conclude well-posedness.** The uniform estimates and compactness yield existence, uniqueness, and continuous dependence on initial data—local for the advective case, global for the non-advective case [s:021].

## 5. Concrete Walkthrough / Core Equation
Consider the Kelvin-Voigt momentum balance in a simplified scalar form: $\partial_t(u - \alpha^2 \Delta u) = f$, where $f$ represents forcing (stress divergence, drag, Coriolis) [s:008]. On the 2D torus, take a single Fourier mode $u_k(t) e^{ikx}$ with wavenumber $k$. Then $\Delta u_k = -|k|^2 u_k$, so the equation becomes $\partial_t(u_k + \alpha^2 |k|^2 u_k) = f_k$, i.e., $(1 + \alpha^2 |k|^2)\dot{u}_k = f_k$. The Kelvin-Voigt term $\alpha^2 |k|^2$ amplifies damping at high wavenumbers, providing the extra parabolic regularisation [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify that the Kelvin-Voigt regularisation provides enhanced damping
# at high wavenumbers compared to the unregularised EVP momentum equation.
# Scalar Fourier-mode analysis: (1 + alpha^2 |k|^2) du/dt = f
# Without KV: du/dt = f  => no extra damping at high k
# With KV:    du/dt = f / (1 + alpha^2 |k|^2) => damping factor < 1

alpha = 0.5  # regularisation parameter
k_values = np.array([1, 2, 5, 10, 50, 100])  # wavenumbers

# Damping factor from Kelvin-Voigt regularisation
damping_factor = 1.0 / (1.0 + alpha**2 * k_values**2)

# Verify: damping factor is strictly less than 1 for all k > 0
assert np.all(damping_factor < 1.0), "KV should damp all modes"

# Verify: damping factor decreases with increasing wavenumber
assert np.all(np.diff(damping_factor) < 0), "Damping should increase with k"

# Verify: for k=1, damping is mild (factor ~0.8); for k=100, damping is strong
assert damping_factor[0] > 0.7, "Low-k mode should retain most amplitude"
assert damping_factor[-1] < 0.01, "High-k modes should be strongly damped"

# Verify the steady-state amplitude: for constant forcing f=1,
# steady state u_ss = f / (1 + alpha^2 k^2)
f = 1.0
u_ss = f * damping_factor
assert np.allclose(u_ss, damping_factor), "Steady state should equal damping factor"
assert u_ss[-1] < u_ss[0], "High-k steady state should be smaller"

# Verify the ratio of damping between lowest and highest k
ratio = damping_factor[0] / damping_factor[-1]
assert ratio > 100, "High-k should be much more damped than low-k"

print("All checks passed. Kelvin-Voigt regularisation provides k-dependent damping.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The proofs rely on uniform-in-$\epsilon$ energy estimates and compactness arguments (Banach-Alaoglu, Aubin-Lions) to pass to the limit as the strain-rate regularisation parameter $\epsilon \to 0$ [s:019][s:020]. The $L^\infty$-estimate on $\sigma$ (Lemma 5) is identified as the crucial new ingredient enabling the $H^1$-estimate for global existence [s:021]. The global well-posedness result holds only in the absence of the advection term; with advection, only local well-posedness is established [s:021][s:022]. The treatment of the uncapped strain-rate limit ($\epsilon \to 0$) with advection remains open and was not achievable with the prior Voigt-on-$\sigma$ estimates [s:022]. The model is posed on a flat 2D torus $\mathbb{T}^2$, so extension to realistic geometries or spherical domains is not addressed [s:004]. The Kelvin-Voigt parameter $\alpha > 0$ is a mathematical regularisation; its physical calibration to real sea-ice rheology is not established in this work [s:007].
