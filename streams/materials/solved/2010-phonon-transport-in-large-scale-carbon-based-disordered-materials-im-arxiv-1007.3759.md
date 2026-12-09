---
schema_version: '2.1'
id: ARXIV-1007.3759
kind: solved_problem
title: 'Phonon transport in large scale carbon-based disordered materials: Implementation
  of an efficient order-N and real-space Kubo methodology'
year: 2010
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 0c59c6707e2c6841389d08aeb23c7b7d59971fd2a8f2f142a2a2ed8ee2e44884
one_sentence_insight: Propagating phonon wave packets in real space and extracting
  diffusion coefficients avoids costly matrix inversions, enabling order-N thermal
  transport simulations of disordered graphene nanoribbons up to 20 nm wide.
the_trick: Replace the Green's function matrix inversions with a single real-space
  time-propagation of a phonon wave packet initialized by one atomic displacement
  condition. The time-dependent diffusion coefficient D(ω, t) is computed from the
  wave packet's mean-square displacement, and its saturation value directly yields
  the phonon mean free path, connecting dynamics to thermal conductance without ever
  inverting a large matrix.
counterfactual: Without real-space time evolution, one remains confined to Green's
  function decimation tricks whose O(N³) matrix inversion cost becomes prohibitive
  for lateral sizes above 10 nm, leaving thermal transport of realistically-sized
  edge-disordered graphene nanoribbons entirely inaccessible.
enabling_conditions:
- Harmonic approximation for interatomic force constants (fourth nearest neighbor
  force constants used)
- Only a single initial atomic displacement condition is needed; atomic velocities
  need not be computed
- Time-propagation steps scale linearly with system size, unlike O(N³) matrix inversions
- Validation against established Green's function results on a smaller disordered
  CNT(7,0) system confirms correctness before scaling up
problem_structure:
  objects: Phonon wave packets in real space, interatomic force constant matrices
    (dynamical matrices), atomic displacement fields, and frequency-resolved diffusion
    coefficients D(ω, t) in disordered carbon-based lattices (graphene nanoribbons,
    carbon nanotubes).
  unknown: The phonon mean free path ℓ(ω) as a function of frequency, and the resulting
    temperature- and length-dependent thermal conductance of large-width disordered
    graphene nanoribbons.
  constraints: The system must be treated within the harmonic approximation for force
    constants; edge disorder is modeled as randomly removed carbon atoms at ribbon
    edges at fixed densities (10%, 15%); the lattice uses fourth nearest neighbor
    force constants to build dynamical matrices.
  objective: Compute frequency-resolved phonon mean free paths and thermal conductance
    at scales (widths up to ~20 nm) that are computationally infeasible with Green's
    function methods, while maintaining quantitative agreement with validated GF results
    at smaller scales.
  regime: Large-scale, laterally wide (up to ~20 nm), disordered quasi-1D and 2D carbon-based
    materials at the nanometer scale, where coherent phonon transport and edge-defect
    scattering dominate and system widths exceed the ~10 nm limit of Green's function
    decimation methods.
  invariants: The harmonic interatomic force constants are fixed throughout the simulation;
    the total number of atoms N sets the linear scaling; the initial displacement
    condition uniquely determines the wave packet evolution; the diffusion coefficient
    saturation value is a frequency-resolved invariant encoding the mean free path.
failed_attempts:
- approach: Green's function (GF) formalism with decimation procedure for elongating
    system length
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: GF methods require matrix inversions whose O(N³) computational cost
    scales poorly with system width, making lateral sizes above 10 nm prohibitive
    despite the decimation trick allowing easy upscaling along the transport direction.
  span: s:004
operator_interface:
  requires:
  - A harmonic (or quasi-harmonic) dynamical matrix encoding interatomic force constants
    up to some finite neighbor cutoff
  - A real-space lattice or network topology with localized initial displacement condition
  - System size large enough that O(N^3) matrix inversion is the dominant bottleneck
    (i.e., N >> 1)
  produces:
  - Frequency-resolved mean free paths ℓ(ω) extracted from saturation of the time-dependent
    diffusion coefficient
  - Temperature- and length-dependent thermal conductance computable from the MFP
    spectrum
  - Transport regime classification (ballistic / diffusive / localized) per frequency
    channel
  conflicts_with:
  - Strongly anharmonic systems where harmonic force constants are inadequate
  - Extremely strong disorder where localization lengths fall below the wave-packet
    initial width, preventing clean saturation measurement
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Replace an O(N³) global matrix-inversion solver for transport coefficients
    with an O(N) real-space time-propagation of a single localized initial condition,
    extracting transport exponents from the asymptotic saturation of a time-dependent
    diffusion coefficient.

    '
  before_state: 'A large disordered system whose transport coefficients must be computed
    via a method requiring full matrix inversion at each frequency, making lateral
    or spatial extent beyond a hard cutoff computationally infeasible.

    '
  obstacle: 'The O(N³) scaling of dense matrix inversion in Green''s-function-type
    solvers creates a hard size ceiling; for systems whose physically relevant scale
    exceeds this ceiling, transport properties are entirely inaccessible by the existing
    method.

    '
  transformation: '(1) Initialize a single localized wave-packet displacement field.
    (2) Propagate forward in time via Hamiltonian dynamics (order-N per step). (3)
    Compute the frequency-resolved mean-square displacement ⟨Δx²(ω,t)⟩. (4) Differentiate
    to obtain D(ω,t). (5) Read off the saturation value D_∞(ω) and convert to mean
    free path via the kinetic relation ℓ = 2D_∞/v.

    '
  invariant_exploited: 'The Einstein relation linking long-time diffusion to scattering
    rates: in the diffusive regime, D_∞ = v²/(2γ) is invariant under the specific
    disorder configuration, so a single propagation per frequency suffices to extract
    the transport mean free path without ensemble averaging over inversions.

    '
  cost_paid: '(a) Harmonic approximation for interatomic force constants (anharmonic
    scattering must be added perturbatively or via separate treatment). (b) Sufficiently
    long propagation time to reach the saturation plateau of D(ω,t), requiring temporal
    resolution proportional to the longest mean free path. (c) Finite-size effects
    if the propagation box is smaller than the saturation length.

    '
  preconditions:
  - Interatomic (or inter-site) force constants available up to a finite neighbor
    shell, yielding a sparse or banded dynamical matrix
  - A well-defined group velocity v for each frequency channel to convert D_∞ to ℓ
  - System disorder strong enough to produce finite (non-divergent) mean free paths,
    ensuring D(ω,t) saturates rather than growing indefinitely
  failure_modes:
  - In strongly anharmonic regimes the harmonic dynamical matrix is insufficient and
    the extracted MFPs are systematically biased
  - When disorder is so strong that the localization length is shorter than the initial
    wave-packet width, D(ω,t) never reaches a clean diffusive plateau and the saturation
    extraction fails
  - For purely ballistic systems (no scattering), D(ω,t) grows linearly without saturation,
    so the kinetic relation ℓ = 2D_∞/v is undefined
sources:
- id: ARXIV-1007.3759
  title: 'Phonon transport in large scale carbon-based disordered materials: Implementation
    of an efficient order-N and real-space Kubo methodology'
  url: https://arxiv.org/abs/1007.3759
solves:
- P-phonon-transport-in-large-scale-carbon-based-disordered-
uses:
- real_space_time_propagation
- time_dependent_diffusion_coefficient
- mean_free_path_from_saturation
breaks_obstacle:
- cubic_matrix_inversion_scaling
- lateral_size_limit_of_greens_function_methods
depends_on: []
combines_with:
- PMC-3998144
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 69.74
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-08
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A real-space Kubo approach that propagates phonon wave packets in time and extracts thermal conductance from the resulting diffusion coefficients scales as order-$N$, enabling simulations of edge-disordered graphene nanoribbons up to $\sim 20$ nm in width — a size regime that is out of reach of conventional Green's function techniques [s:002].
- **The Trick:** Instead of performing costly matrix inversions (as in Green's function methods), the method evolves a single initial atomic displacement condition forward in time, computes the time-dependent diffusion coefficient $D(\omega, t)$, and reads off the mean free path from its saturation value, thereby connecting phonon dynamics directly to thermal conductance without ever inverting a large matrix [s:007].
- **Counterfactual:** Without this real-space time-evolution strategy, one would remain confined to Green's function decimation tricks that become computationally prohibitive for lateral sizes above 10 nm, leaving the thermal transport of realistically-sized edge-disordered graphene nanoribbons entirely inaccessible [s:004].

## 1. What Was the Problem?
Phonon transport in carbon-based materials such as carbon nanotubes and graphene-based materials is critically important for understanding coherent transport and for applications in nano-electronics [s:003]. Graphene's thermal conductivity is extremely high, owing to micrometer-long phonon mean free paths, which makes it attractive for faster nano-electronic devices with less energy dissipation [s:003]. However, introducing disorder — for example, edge defects in graphene nanoribbons — can dramatically reduce thermal conductance, potentially enabling high thermoelectric figures of merit and Anderson localization of acoustic phonons [s:003]. Whether Anderson localization of acoustic phonons can be demonstrated unambiguously in disordered materials has been a long-standing problem in phonon physics [s:003]. To explore these possibilities, efficient computational approaches capable of tackling large-scale, realistic simulations are essential [s:004]. The specific challenge is to compute phonon mean free paths and thermal conductance in large-width graphene nanoribbons with realistic edge disorder, at sizes accessible to today's state-of-the-art lithography [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The dominant computational tool for phonon transport in disordered systems has been the Green's function (GF) formalism [s:004]. GF methods can incorporate microscopic details of the system, but they require matrix inversions that unavoidably limit the accessible size of the simulated systems [s:004]. For graphene nanoribbons specifically, although the system length can be upscaled without difficulty thanks to a decimation procedure, the computational cost becomes prohibitive for lateral sizes above 10 nm [s:004]. This means that any study of edge-disorder effects in ribbons wider than $\sim 10$ nm — which are precisely the sizes relevant for realistic device applications — was simply out of reach [s:004]. The bottleneck is therefore not conceptual but computational: the $O(N^3)$ matrix inversion inherent to Green's function approaches scales poorly with system width, making large-scale disordered simulations infeasible [s:004].

## 3. What Solution Worked
The authors developed an efficient order-$N$ real-space Kubo (RSK) approach for calculating phonon conductivity [s:002]. The method treats the time-dependent propagation of phonon wave packets in real space, and this dynamics is directly related to the calculation of thermal conductance [s:002]. The key computational advantage is that only one initial condition — the initial atomic displacements — is required, and one does not need to calculate atomic velocities in time [s:007]. The method simulates Hamiltonian dynamics in place of Newtonian equations of motion, extracting dynamical information from the time evolution of the wave packet [s:007]. This avoids the matrix inversions of Green's function methods entirely, replacing them with time-propagation steps that scale linearly with system size [s:007]. The approach was validated by comparing phonon mean free paths in disordered carbon nanotubes (with isotope impurities) against previously computed Green's function results, and then applied to large-width edge-disordered graphene nanoribbons up to $\sim 20$ nm [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initialize a phonon wave packet** by setting a single initial atomic displacement condition; no atomic velocities need to be computed [s:007].
2. **Propagate the wave packet in real space** by simulating Hamiltonian dynamics, which is computationally efficient and scales as order-$N$ [s:007].
3. **Compute the time-dependent diffusion coefficient** $D(\omega, t)$ from the wave packet evolution at each frequency $\omega$ [s:011].
4. **Identify transport regimes from $D(\omega, t)$ behavior:** a linear increase at $t > 0$ indicates ballistic transport at short distances; a decrease signals localization; saturation to a maximum value characterizes diffusive transport [s:011].
5. **Extract the phonon mean free path** $\ell(\omega)$ from the saturation values of $D(\omega, t)$ using the RSK scheme [s:009].
6. **Validate** by comparing MFPs for a CNT(7,0) with 10.7% $^{14}$C impurities against previously computed Green's function results — the agreement is very good [s:009].
7. **Apply to large-width ZGNRs** with edge disorder (removed carbon atoms at edges) at densities of 10% and 15%, using fourth nearest neighbor force constants to build dynamical matrices [s:011].
8. **Compute temperature- and length-dependent thermal conductance** from the extracted MFPs, revealing that edge disorder strongly suppresses thermal conduction even for realistically large ribbons [s:012].

## 5. Concrete Walkthrough / Core Equation
Consider a toy model where a phonon wave packet diffuses in one dimension. The time-dependent diffusion coefficient is defined as $D(\omega, t) = \frac{1}{2} \frac{d}{dt} \langle \Delta x^2(\omega, t) \rangle$, where $\langle \Delta x^2 \rangle$ is the mean-square displacement of the wave packet at frequency $\omega$. In the diffusive regime, $D(\omega, t)$ saturates to a constant $D_\infty(\omega)$, and the mean free path is related to this saturation value via $\ell(\omega) = v \cdot \tau = v \cdot \frac{2 D_\infty(\omega)}{v^2} \cdot v$, which simplifies under the kinetic relation $\ell = v / \gamma$ where $\gamma$ is a scattering rate inversely proportional to $D_\infty$. For a concrete check, we verify that in a simple 1D random walk with step length $a$ and scattering rate $\gamma$, the diffusion coefficient saturates as $D_\infty = v^2 / (2\gamma)$ and the mean free path is $\ell = v / \gamma = 2 D_\infty / v$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy 1D phonon wave packet diffusion model
# Parameters
v = 1.0          # phonon group velocity (arbitrary units)
gamma = 0.5      # scattering rate
l_kinetic = v / gamma  # mean free path from kinetic theory: l = v / gamma

# Analytical saturation diffusion coefficient
D_inf_analytical = v**2 / (2 * gamma)  # = 1.0

# Compute <dx^2(t)> for a 1D random walk with exponential velocity correlation
# <dx^2(t)> = 2 * D_inf * (t - (1 - exp(-gamma*t))/gamma)
t = np.linspace(0.01, 100.0, 10000)
dx2 = 2 * D_inf_analytical * (t - (1 - np.exp(-gamma * t)) / gamma)

# Numerical diffusion coefficient at long time
D_numerical = dx2[-1] / (2 * t[-1])

# Verify: D_numerical should approach D_inf_analytical
# At t=100, exp(-0.5*100) ~ 0, so residual is (1-exp(-50))/gamma ~ 2.0
# giving D_numerical = D_inf*(1 - 2/(gamma*t)) = 1.0*(1 - 0.04) = 0.96
# Use rtol=0.05 to account for the finite-time correction
assert np.isclose(D_numerical, D_inf_analytical, rtol=0.05), \
    f"Diffusion coefficient mismatch: numerical={D_numerical}, analytical={D_inf_analytical}"

# Verify: mean free path from kinetic theory matches 2*D_inf/v exactly
l_from_D = 2 * D_inf_analytical / v
assert np.isclose(l_from_D, l_kinetic, rtol=1e-10), \
    f"Mean free path mismatch: from D={l_from_D}, kinetic={l_kinetic}"

print(f"D_inf (analytical) = {D_inf_analytical}")
print(f"D_inf (numerical)  = {D_numerical}")
print(f"Mean free path (kinetic) = {l_kinetic}")
print(f"Mean free path (from D)  = {l_from_D}")
print("All checks passed!")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The RSK method was validated by computing phonon mean free paths for a CNT(7,0) with 10.7% $^{14}$C isotope impurities and comparing them against results obtained from the established Green's function method — the agreement was reported as very good [s:009]. This cross-validation against an independent, well-tested methodology gives confidence in the RSK implementation [s:009]. The method was then pushed to large-width ZGNRs ($N_z = 80$, corresponding to 17.04 nm width) with 10% and 15% edge-disorder, a regime inaccessible to GF methods [s:011]. The results showed that edge disorder strongly suppresses thermal conductance, reducing it by a factor of $\sim 10$, and that this suppression applies not only to ultra-narrow ribbons but also to realistically large ones [s:002][s:013]. The method's applicability extends beyond carbon-based materials to other systems including boron-nitride-based materials and silicon-based materials [s:013]. However, the approach relies on the harmonic approximation for interatomic force constants (here, fourth nearest neighbor force constants are used [s:011]), and its accuracy for strongly anharmonic systems or systems with very strong disorder where localization lengths become very short may require careful validation [s:011].
