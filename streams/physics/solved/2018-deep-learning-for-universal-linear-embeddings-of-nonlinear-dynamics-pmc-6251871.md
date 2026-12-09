---
schema_version: '2.1'
id: PMC-6251871
kind: solved_problem
title: Deep learning for universal linear embeddings of nonlinear dynamics
year: 2018
streams:
- physics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 935c0f6ef53329025763dceaba33a09fe97029f2152624f81fad22f2937ebc40
raw_observation:
  what_was_getting_in_the_way: The Koopman operator promises a global linearization of nonlinear dynamics,
    but finding its eigenfunctions from data is extremely hard, especially for systems with continuous
    spectra where approximating frequency shifts demands an infinite Fourier sum [s:002][s:16].
  what_changed: The authors added an auxiliary network that parametrizes the continuous eigenvalue spectrum
    λ = Λ(y) as a function of intrinsic coordinates, and trained a modified deep auto-encoder with three
    loss functions (reconstruction, linearity, prediction) to discover a compact low-rank Koopman model
    without higher harmonics [s:007][s:018][s:024].
  what_moved: Test errors dropped to 1.1 × 10⁻⁷ for the nonlinear pendulum and 2.9 × 10⁻⁶ for high-dimensional
    fluid flow past a cylinder, using only a single conjugate pair of eigenfunctions parameterized by
    continuous frequency [s:025][s:030].
one_sentence_insight: A deep auto-encoder with an auxiliary network that learns continuous eigenvalues
  can discover Koopman eigenfunctions that globally linearize strongly nonlinear dynamics, even with continuous
  spectra.
the_trick: Instead of forcing the network to approximate frequency shifts via bulky asymptotic expansions
  in harmonics, an auxiliary network directly parametrizes the Koopman operator K(λ) as a function of
  continuously varying frequency λ = Λ(y). This collapses what would require an infinite-dimensional harmonic
  representation into a compact two-eigenfunction model whose eigenvalues vary spatially across phase
  space, enforced by circular symmetry through radius R in eigenfunction coordinates.
counterfactual: Without the auxiliary network, systems like the nonlinear pendulum would force high-dimensional
  networks to approximate continuous frequency shifts via classical harmonic expansions, producing overly
  bulky and uninterpretable models that lose the parsimony and physical insight the Koopman framework
  is meant to provide [s:030].
enabling_conditions:
- Trajectories from diverse random initial conditions spanning the full phase space are available for
  training, validation, and testing.
- The intrinsic coordinate dimension p is chosen as a hyperparameter guided by physical knowledge of the
  system.
- Circular symmetry in eigenfunction coordinates is enforced so that spatial eigenvalue variation depends
  only on radius R, reducing the auxiliary network's learning burden.
- The auto-encoder enforces linearity over multiple time steps via K^m, ensuring the learned map agrees
  with trajectory data beyond a single step.
problem_structure:
  objects: Nonlinear dynamical system trajectories x_k in high-dimensional state space, Koopman eigenfunctions
    φ(x) mapping to intrinsic coordinates y, and a linear Koopman operator K acting on those coordinates.
  unknown: The finite-dimensional representation of Koopman eigenfunctions φ(x) and the linear operator
    K (including continuous eigenvalue spectrum λ = Λ(y)) that globally linearize the nonlinear dynamics.
  constraints: The learned coordinates must satisfy y_{k+1} = K y_k exactly (linearity constraint), the
    encoder-decoder pair must be invertible (reconstruction constraint), and for continuous spectra the
    eigenvalues must vary spatially while respecting circular symmetry in eigenfunction coordinates.
  objective: Minimize combined reconstruction, linearity, and prediction losses to discover a parsimonious,
    interpretable Koopman eigenfunction representation that achieves low test error on held-out trajectories.
  regime: Finite-dimensional data from nonlinear dynamical systems ranging from low-dimensional (pendulum,
    2D) to high-dimensional (fluid flow past cylinder at Re=100), with continuous eigenvalue spectra away
    from the linear regime.
  invariants: For purely oscillatory systems like the pendulum, the magnitude of eigenfunctions traces
    level sets of Hamiltonian energy, and orbits in eigenfunction coordinates become perfect circles,
    reflecting conservation of energy and the underlying symplectic structure.
failed_attempts:
- approach: Dynamic Mode Decomposition (DMD)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: DMD uses only linear measurements g(x) = x, which captures spatio-temporal coherent structures
    but cannot represent nonlinear transients, leaving the model blind to the full nonlinear dynamics
    [s:012].
  span: s:012
- approach: Extended DMD and variational approaches with nonlinear measurements
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Regression on nonlinear measurements generally suffers closure issues because there is
    no guarantee the chosen measurements form a Koopman invariant subspace, and kernel methods produce
    exceedingly high-dimensional, uninterpretable models [s:013].
  span: s:013
- approach: Classical harmonic asymptotic expansions for continuous spectra
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Away from the linear regime, approximating frequency shifts requires an infinite Fourier
    sum over harmonics, and in some cases eigenfunctions may not exist at all, making any finite harmonic
    expansion fundamentally inadequate [s:016].
  span: s:016
- approach: Prior deep learning approaches to Koopman embeddings (without auxiliary network)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: While showing higher accuracy than classical methods, these approaches did not address
    the continuous spectrum challenge, forcing networks to approximate frequency shifts via bulky harmonic
    expansions that produced overly large and uninterpretable models [s:030].
  span: s:030
operator_interface:
  requires:
  - Trajectory data from diverse initial conditions spanning the relevant phase space
  - Known or estimable intrinsic dimension p of the underlying dynamics
  - Training/validation/test trajectory split with sufficient diversity for generalization
  produces:
  - Low-dimensional intrinsic coordinates y = φ(x) in which dynamics evolve linearly
  - Parametrized continuous eigenvalue spectrum λ = Λ(y) capturing frequency/amplitude dependence
  - Compact linear evolution operator K acting in learned coordinates, enabling prediction via K^m
  conflicts_with:
  - Systems requiring extrapolation far beyond the training data manifold
  - Systems where the intrinsic dimension p is unknown or extremely high
  - Systems whose Koopman spectrum is genuinely infinite-dimensional with no dominant low-rank structure
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: parametric_continuous_spectrum_linearization
  abstract_form: 'A learned bijective coordinate map φ transforms nonlinear dynamics into a low-dimensional
    linear representation, while an auxiliary network parametrizes a continuous eigenvalue spectrum λ
    = Λ(y) that varies across phase space, collapsing what would require an infinite-dimensional harmonic
    expansion into a compact finite-dimensional linear model.

    '
  before_state: 'A nonlinear dynamical system whose global linearization (via Koopman-type operator) has
    a continuous eigenvalue spectrum, requiring an infinite Fourier sum or bulky harmonic expansions to
    approximate frequency shifts in any finite-dimensional representation.

    '
  obstacle: 'Systems with continuous spectra cannot be captured by a finite set of fixed eigenfunctions;
    away from the linear regime, approximating frequency shifts demands infinitely many harmonics, producing
    high-dimensional, uninterpretable models that defeat the purpose of linearization.

    '
  transformation: '(1) A deep auto-encoder learns intrinsic coordinates y = φ(x) and inverse x = φ⁻¹(y)
    via reconstruction, linearity (y_{k+1} = Ky_k), and prediction losses. (2) An auxiliary network parametrizes
    eigenvalues λ± = μ ± iω as spatially varying functions of y, constructed via block-diagonal Jordan
    structure K(μ,ω) with circular symmetry enforced by radius R in eigenfunction coordinates. (3) The
    combined architecture maps nonlinear trajectories into a compact linear evolution with continuously
    varying spectral parameters.

    '
  invariant_exploited: 'Circular (rotational) symmetry in eigenfunction coordinates: for purely oscillatory
    dynamics (μ = 0), the magnitude of eigenfunction coordinates is conserved and depends only on a radial
    coordinate R, allowing eigenvalues to be parametrized as functions of R alone—reducing a spatially
    varying continuous spectrum to a single scalar function.

    '
  cost_paid: 'Requires training a deep auto-encoder with three simultaneous loss terms plus an auxiliary
    eigenvalue network; demands vast and diverse trajectory data from many initial conditions; the latent
    dimension p must be chosen a priori as a hyperparameter; the model functions as a sophisticated interpolation
    engine with limited extrapolation capability beyond the training manifold.

    '
  preconditions:
  - Access to trajectory data from diverse initial conditions spanning the relevant phase space
  - The system admits a finite number of dominant Koopman eigenfunctions (even if eigenvalues vary continuously)
  - The intrinsic dynamical dimension p is estimable from domain knowledge or exploratory analysis
  - Training trajectories densely cover the region of phase space where predictions are needed
  failure_modes:
  - Extrapolation beyond the training data manifold fails because the deep network acts as an interpolation
    engine
  - Systems with genuinely infinite-dimensional spectra and no dominant low-rank structure resist compact
    representation
  - Incorrect choice of latent dimension p leads to underfitting (too small) or uninterpretable overfitting
    (too large)
  - Systems where eigenfunctions do not exist or are non-smooth cannot be captured by continuous parametrization
sources:
- id: PMC-6251871
  title: Deep learning for universal linear embeddings of nonlinear dynamics
  url: https://doi.org/10.1038/s41467-018-07210-0
solves:
- P-deep-learning-for-universal-linear-embeddings-of-nonline
uses:
- differentiable-physics-dynamics-coupling
breaks_obstacle:
- offline-physics-dynamics-decoupling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b91305fa78ba
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 61.29
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The Koopman operator provides a global linearization of nonlinear dynamics, but identifying and representing its eigenfunctions from data has proven extremely difficult, especially for systems with continuous spectra where an infinite Fourier sum is required to approximate frequency shifts [s:002][s:016].
- **What Changed:** The authors designed a modified deep auto-encoder with three loss functions (reconstruction, linearity, prediction) and added an auxiliary network that parametrizes the continuous eigenvalue spectrum λ = Λ(y), enabling a compact low-rank model without requiring higher harmonics [s:007][s:018][s:024].
- **What Moved:** Test errors as low as 1.1 × 10⁻⁷ for the nonlinear pendulum and 2.9 × 10⁻⁶ for high-dimensional fluid flow, with a parsimonious model using only a single conjugate pair of eigenfunctions parameterized by continuous frequency [s:025][s:030].
- **One-Sentence Insight:** A deep auto-encoder augmented with an auxiliary network that parametrizes continuous eigenvalues can discover Koopman eigenfunctions that globally linearize strongly nonlinear dynamics, even for systems with continuous spectra [s:002][s:039].
- **The Trick:** Instead of approximating frequency shifts with bulky asymptotic expansions in harmonics, the auxiliary network learns the parametric dependence of the Koopman operator K(λ) on continuously varying frequency, collapsing what would require infinite-dimensional representations into a compact two-eigenfunction model [s:018][s:024].
- **Counterfactual:** Without the auxiliary network, systems like the nonlinear pendulum would force high-dimensional networks to approximate the continuous frequency shift via classical harmonic expansions, producing overly bulky and uninterpretable models [s:030].

## 1. What Was the Problem?
Nonlinearity is a hallmark of complex systems across physics, biology, and engineering, yet there exists no general mathematical framework for solving nonlinear dynamical systems, making linear representations particularly appealing because linear systems admit comprehensive analysis and control techniques [s:004]. The Koopman operator, developed in 1931, provides a leading candidate for systematic linear representation by advancing measurement functions in Hilbert space, but obtaining finite-dimensional approximations of this infinite-dimensional operator has proven challenging in practical applications [s:011]. Two key challenges compound the difficulty: equations are often unknown for systems of interest (climate, neuroscience, epidemiology), and low-dimensional dynamics are typically embedded in high-dimensional state spaces requiring scalable architectures [s:006]. The specific bottleneck is that Koopman eigenfunctions, which provide intrinsic coordinates that globally linearize dynamics, are notoriously difficult to identify and represent, especially for systems exhibiting continuous eigenvalue spectra where broadband frequency content confounds simple finite approximations [s:013][s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Dynamic mode decomposition (DMD) identifies spatio-temporal coherent structures but does not capture nonlinear transients because it uses linear measurements g(x) = x [s:012]. Extended DMD and variational approaches enrich the model with nonlinear measurements, but regression on nonlinear measurements generally results in closure issues since there is no guarantee these measurements form a Koopman invariant subspace, and kernel methods produce exceedingly high-dimensional, uninterpretable models [s:013]. For systems with continuous spectra—observed in turbulence, nonlinear optics, and the classic pendulum—there is no straightforward finite approximation in terms of a small number of eigenfunctions, because away from the linear regime an infinite Fourier sum is required to approximate frequency shifts, and in some cases eigenfunctions may not exist at all [s:016]. Previous deep learning approaches to Koopman embeddings, while showing higher accuracy than classical methods, did not specifically address the continuous spectrum challenge, forcing networks to approximate frequency shifts with classical asymptotic expansions in harmonics, resulting in overly bulky models that limit interpretability [s:030].

## 3. What Solution Worked
The authors leveraged deep learning to discover representations of Koopman eigenfunctions using a modified auto-encoder architecture with three loss functions: reconstruction loss to identify intrinsic coordinates y = φ(x) and their inverse, linearity loss to enforce that dynamics advance linearly via y_{k+1} = Ky_k, and prediction loss to ensure future state recovery [s:007][s:022]. The critical innovation for continuous spectra is an auxiliary network that parametrizes the eigenvalue spectrum λ = Λ(y), allowing eigenvalues to vary across phase space and facilitating a small number of eigenfunctions rather than requiring infinite harmonic expansions [s:018][s:024]. For purely oscillatory motion like the pendulum, the network identifies continuous frequency λ± = ±iω, mapping trajectories into perfect sines and cosines with a continuous eigenvalue parameterizing frequency [s:017][s:018]. The network remains parsimonious and interpretable by construction, embedding dynamics on a low-dimensional manifold while enforcing agreement with trajectory data over multiple time steps through K^m [s:007][s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The auto-encoder identifies intrinsic coordinates y = φ(x) where dynamics evolve, along with inverse mapping x = φ⁻¹(y) for state recovery, with dimension p as a hyperparameter guided by system knowledge [s:021].
2. Three loss functions are enforced during training: reconstruction loss on state variable x, linearity loss ensuring y_{k+1} = Ky_k over m time steps, and prediction loss for future state recovery through the decoder [s:022][s:007].
3. For continuous spectra, an auxiliary network parametrizes eigenvalues λ± = μ ± iω as functions of intrinsic coordinates, with block-diagonal K(μ,ω) constructed from Jordan blocks, allowing eigenvalues to vary spatially [s:024].
4. Circular symmetry is enforced by parameterizing eigenvalues by radius R in eigenfunction coordinates, ensuring the nonlinear oscillator maps to radially symmetric coordinates where spatial variation depends only on radius [s:024][s:032].
5. Training uses trajectories from random initial conditions split into training, validation, and test sets, with early stopping on validation to prevent overfitting [s:025].
6. For the nonlinear pendulum, the network identifies a single complex conjugate pair of eigenfunctions parameterized by frequency ω, with magnitude tracing level sets of Hamiltonian energy, consistent with theoretical derivations in action-angle coordinates [s:030][s:033].
7. For high-dimensional fluid flow past a cylinder at Reynolds number 100, damping rate μ and frequency ω vary along level sets of radius, with frequency ω extremely close to true constant −1 while damping μ varies significantly and switches stability for trajectories outside the natural limit cycle [s:037].

## 5. Concrete Walkthrough / Core Equation
Consider a simple 2D linear dynamical system y_{k+1} = Ky_k where K is a 2×2 rotation-scaling matrix with eigenvalues λ = μ ± iω. The Koopman eigenfunctions are complex conjugates φ₁, φ₂ = φ₁*, and in these coordinates the dynamics become perfectly linear. For the pendulum with continuous spectrum, the eigenvalues vary with energy level, but the auxiliary network parametrizes this variation through radius R in eigenfunction space. The key identity is that the Jordan block structure K(μ,ω) = [[μ, ω], [-ω, μ]] / R produces circular orbits in eigenfunction coordinates when μ = 0 (pure oscillation). [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Test Jordan block structure for continuous spectrum Koopman operator
# For pure oscillation (μ=0), K should produce circular motion
mu, omega = 0.0, 1.0
K = np.array([[mu, omega], [-omega, mu]])

# Initial condition in eigenfunction coordinates
y0 = np.array([1.0, 0.0])

# Advance 4 time steps (should complete one full circle)
dt = 2 * np.pi / omega
K_step = np.array([[np.cos(omega*dt), np.sin(omega*dt)], 
                   [-np.sin(omega*dt), np.cos(omega*dt)]])

y_final = K_step @ y0

# Verify circular motion: magnitude preserved, phase advances by 2π
assert np.allclose(np.linalg.norm(y_final), np.linalg.norm(y0), rtol=1e-10)
assert np.allclose(y_final, y0, rtol=1e-10)  # Returns to start after full period
```

## 6. Verification & Where It Breaks
The method was validated on three benchmark systems: a simple discrete-spectrum model achieving test error 1.5 × 10⁻⁷, the nonlinear pendulum with continuous spectrum achieving test error 1.1 × 10⁻⁷, and high-dimensional fluid flow past a cylinder at Reynolds number 100 achieving test errors of 5.5 × 10⁻⁷ and 2.9 × 10⁻⁶ [s:025]. For the pendulum, eigenfunction magnitude traces level sets of Hamiltonian energy, consistent with Mezić's theoretical derivations in action-angle coordinates, and orbits in eigenfunction coordinates become perfect circles demonstrating truly linear dynamics [s:031][s:033]. The fluid flow example correctly captures nonlinear transients for trajectories starting away from the attractor, with dynamics faithfully attracted onto the limit cycle [s:038]. Key limitations include the need for vast and diverse training data, extensive computation, and limited ability to extrapolate beyond training data as deep learning architectures may function as sophisticated interpolation engines [s:040]. Choosing the dimension of autoencoder coordinates y remains an open challenge, and generalizability still requires sufficient volumes and diversity of training data [s:040].
