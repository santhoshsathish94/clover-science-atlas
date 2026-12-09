---
schema_version: '2.1'
id: ARXIV-1910.06644
kind: solved_problem
title: Mechanical transmission of rotational motion between molecular-scale gears
year: 2019
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 67c9c33d1ea567a4d3ed0d6dea8fbaaa19297c85e1140915f2bccf3b54166622
one_sentence_insight: Molecular gears interlock and transmit rotation when their center-of-mass
  distance is small enough for twelve potential minima to align, and the applied torque
  stays within a narrow driving window.
the_trick: A nearly rigid-body approximation collapses each gear's full atomic coordinates
  onto a single rotational angle θ_α about a fixed axis, reducing thousands of degrees
  of freedom to one collective variable per gear. This enables direct extraction of
  the inter-gear potential V(θ₁, θ₂) from MD trajectories via Boltzmann inversion
  of the joint probability distribution, revealing twelve metastable interlocking
  minima along the anti-parallel diagonal θ₁ + θ₂ = 0.
counterfactual: Without the rigid-body reduction, the high-dimensional atomic dynamics
  would obscure the collective rotational variable, making it impossible to identify
  the three distinct driving regimes or to extract a clean inter-gear potential from
  simulation data. One would remain stuck between intractable full-atom simulations
  and a reduced model with no empirically grounded potential.
enabling_conditions:
- Center-of-mass distance d_CM ≤ 1.67 nm so that twelve potential minima align along
  the anti-parallel diagonal θ₁ + θ₂ = 0
- Applied torque within the driving window 1.6–2.0 nN·Å (between underdriving and
  overdriving thresholds)
- Nearly rigid molecular structure so internal degrees of freedom do not significantly
  alter the moment of inertia
- Langevin thermostatted MD with sufficient trajectories (50) for reliable kernel-density
  estimation of P(θ₁, θ₂)
problem_structure:
  objects: Two (or more) hexa(4-tert-butylphenyl)benzene molecules adsorbed on a Pb(111)
    surface, each modeled as a rigid rotor with rotational angle θ_α about a fixed
    axis n_α, coupled by an intermolecular interaction potential V(θ₁, θ₂) extracted
    from MD.
  unknown: The inter-gear interaction potential V(θ₁, θ₂) and the critical torque
    thresholds (underdriving and overdriving) that determine whether collective rotation
    is achieved.
  constraints: Gears must satisfy the anti-parallel interlocking condition θ₁ + θ₂
    = 0 at potential minima; center-of-mass distance controls interlocking quality;
    external torque acts on gear 1 only; system is thermostatted via Langevin dynamics
    at fixed temperature.
  objective: Identify the parameter regime (d_CM, τ_ext) where the locking coefficient
    L₁₂ = −1, indicating perfect anti-parallel mechanical transmission of rotation
    between molecular gears.
  regime: Molecular-scale (sub-nanometer to few-nanometer distances), low-temperature
    (10–150 K), classical overdamped Langevin dynamics on a solid surface; relevant
    to single-molecule manipulation experiments.
  invariants: The moment of inertia I = 2.13 × 10⁻⁴¹ kg·m² is preserved under the
    rigid-body approximation; the Brownian rotor relation ⟨θ²⟩ = (2k_BTτ/I)t holds
    for a single gear; the twelve-fold symmetry of the interlocking potential along
    θ₁ + θ₂ = 0 is robust at small d_CM.
failed_attempts:
- approach: Direct DFT calculations of molecule-gear systems
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: DFT calculations for molecule-gears are computationally demanding,
    limiting the system sizes and time-scales that can be realized compared to experimentally
    relevant scales, making it impossible to simulate the long trajectories needed
    to observe collective rotational behavior.
  span: s:007
- approach: Model-based approaches with assumed inter-gear potential forms
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Model-based approaches that reduce degrees of freedom to rotational
    angles exist, but the form of the effective inter-gear potential plays a crucial
    role for the ability to transmit rotation, yet this potential had not been extracted
    from realistic simulations, leaving the model parameters ungrounded and the predictive
    power indeterminate.
  span: s:007
- approach: Bridging atomistic simulation to reduced collective-variable description
    without a systematic extraction method
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: No method existed to systematically extract the inter-gear potential
    from MD trajectories and connect it to a predictive model of gear-train behavior,
    leaving a gap between the high-dimensional atomic simulation and the low-dimensional
    collective-variable description needed to predict torque thresholds.
  span: s:012
operator_interface:
  requires:
  - A many-body system whose dominant slow degree of freedom is a single collective
    coordinate (e.g., rotation angle) about a fixed axis
  - Sufficient equilibrium sampling (multiple independent trajectories) to construct
    a reliable joint probability distribution over the collective coordinates
  - A known or estimable temperature and damping coefficient for Boltzmann inversion
    and Langevin modeling
  produces:
  - A low-dimensional effective inter-body potential V(q1, q2, ...) extracted via
    Boltzmann inversion of the joint probability
  - Predictive thresholds (e.g., driving-window boundaries) for collective behavior
    derived from the reduced model
  - A simplified analytic potential parameterization that reproduces all observed
    dynamical regimes
  conflicts_with:
  - Systems where internal (non-collective) degrees of freedom couple strongly to
    the collective coordinate, invalidating the rigid-body projection
  - Coupling distances or interaction strengths so large that the inter-body potential
    has no metastable interlocking minima (interlocking vanishes)
  - Three-body or higher coupling where pairwise additive potentials fail to capture
    the collective dynamics due to geometric stiffness or frustration
operator_card:
  operator_class: renormalization_or_coarse_graining
  abstract_form: 'Project a high-dimensional many-body system onto a low-dimensional
    collective coordinate by minimizing structural deviation from a reference configuration,
    then extract an effective inter-body potential via Boltzmann inversion of the
    joint probability distribution of the collective coordinates sampled from equilibrium
    dynamics.

    '
  before_state: 'A many-body system with N degrees of freedom per body, coupled through
    a complex interaction potential, where the slow collective variable (e.g., a single
    rotational angle per body) is buried within fast internal modes and thermal fluctuations.

    '
  obstacle: 'The high-dimensional atomic configuration space obscures the collective
    rotational variable, making it impossible to directly identify inter-body coupling
    structure, metastable interlocking minima, or torque thresholds from raw trajectories.

    '
  transformation: '(1) For each body, find the single collective angle θ_α and axis
    n_α that minimize the deviation of all atomic coordinates from a rigid reference
    structure (rigid-body projection). (2) Verify the projection by confirming that
    the ensemble-averaged angle variance grows linearly in time consistent with a
    Brownian rotor. (3) Compute the joint probability P(θ_1, θ_2) from equilibrium
    MD trajectories via kernel-density estimation. (4) Boltzmann-invert to obtain
    V(θ_1, θ_2) = −k_BT ln P(θ_1, θ_2). (5) Fit a simplified analytic potential to
    V(θ_1, θ_2) and derive coupled Langevin equations for the reduced model.

    '
  invariant_exploited: 'The Boltzmann relation P ∝ exp(−V/k_BT) holds at thermal equilibrium,
    allowing exact inversion of the sampled joint distribution into an effective potential;
    additionally, the near-rigidity of each body ensures that internal degrees of
    freedom do not significantly alter the moment of inertia, so the single-angle
    description remains valid.

    '
  cost_paid: 'The rigid-body projection discards all internal vibrational and conformational
    degrees of freedom, introducing an approximation error proportional to the deviation
    from rigidity; the Boltzmann inversion assumes thermal equilibrium sampling and
    may fail for strongly nonequilibrium or driven dynamics; the simplified analytic
    fit introduces parameterization error relative to the full extracted potential.

    '
  preconditions:
  - Each body must be approximately rigid so that a single collective coordinate captures
    the dominant slow dynamics
  - The system must be sampled at thermal equilibrium (or near-equilibrium) to enable
    valid Boltzmann inversion
  - The inter-body coupling must be strong enough to produce metastable interlocking
    minima in the extracted potential (i.e., bodies must be within a critical interaction
    distance)
  - The damping and temperature must be known or estimable to validate the Brownian
    rotor description and to parameterize the reduced Langevin model
  failure_modes:
  - If internal degrees of freedom are soft or strongly coupled to the collective
    coordinate, the rigid-body projection breaks down and the single-angle description
    becomes inaccurate
  - If the inter-body distance exceeds a critical threshold, interlocking minima vanish
    from the potential and collective rotation cannot be sustained at any torque
  - If the external driving torque exceeds the overdriving threshold, the driven body
    rotates too fast for the coupling potential to entrain the follower body, and
    the locking coefficient collapses to zero
  - For three or more coupled bodies, pairwise additive potentials may fail to capture
    geometric frustration or stiffness effects, preventing full collective rotation
    even when pairwise interlocking is achieved
sources:
- id: ARXIV-1910.06644
  title: Mechanical transmission of rotational motion between molecular-scale gears
  url: https://arxiv.org/abs/1910.06644
solves:
- P-mechanical-transmission-of-rotational-motion-between-mol
uses:
- boltzmann_inversion_of_joint_probability
- rigid_body_projection_to_collective_angle
- brownian_rotor_validation
- langevin_dynamics_with_external_torque
breaks_obstacle:
- high_dimensional_atomic_dynamics_obscures_collective_rotational_variable
- inter_gear_potential_not_extractable_from_atomistic_simulation
- torque_threshold_for_collective_motion_unknown
depends_on: []
combines_with:
- ARXIV-0906.4640
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 57.82
  clarity_editor:
    role: eng-08
    exec_on: eng-09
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
- **One-Sentence Insight:** Mechanical rotation can be transmitted between molecular-scale gears if the inter-gear interaction potential has 12 metastable interlocking minima along the anti-parallel diagonal $\theta_1 + \theta_2 = 0$, and the applied torque falls within a specific "driving phase" window between underdriving and overdriving thresholds [s:003][s:028].
- **The Trick:** A nearly rigid-body approximation reduces each gear's full atomic dynamics to a single rotational angle $\theta_\alpha$, allowing the inter-gear potential $V(\theta_1, \theta_2)$ to be extracted directly from MD trajectories via Boltzmann inversion of the joint probability distribution $P(\theta_1, \theta_2)$ [s:011][s:025].
- **Counterfactual:** Without the rigid-body reduction, the high-dimensional atomic dynamics would obscure the collective rotational variable, making it impossible to identify the three distinct driving regimes (underdriving, driving, overdriving) or to extract a clean inter-gear potential from simulation data [s:012][s:028].

## 1. What Was the Problem?
Transferring angular momentum mechanically from one molecular gear to the next in a train of molecule-gears is a very challenging problem from the experimental point of view [s:004]. While single-molecule rotors on surfaces can be driven by scanning tunneling microscopy, extending this to coupled gear trains requires understanding whether rotational motion can be transmitted through intermolecular interactions [s:004]. The specific system studied consists of hexa(4-tert-butylphenyl)benzene molecules physically mounted above copper atoms on a lead surface, a setup shown to be a successful platform for implementing a train of molecule-gears [s:006]. The central question is: under what conditions—specifically what center-of-mass distance and what magnitude of external torque—can collective rotation of coupled gears be achieved? [s:023]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
DFT calculations for molecule-gears are computationally demanding, limiting the system sizes and time-scales that can be realized compared to experimentally relevant scales [s:007]. Model-based approaches that reduce degrees of freedom to rotational angles exist, but the form of the effective inter-gear potential plays a crucial role for the ability to transmit rotation—yet this potential had not been extracted from realistic simulations [s:007]. Without knowing the actual interaction potential between gears, one cannot determine whether interlocking is possible or predict the torque thresholds needed for collective motion. The bottleneck was the gap between atomistic simulation and a reduced collective-variable description: no method existed to systematically extract the inter-gear potential from MD trajectories and connect it to a predictive model of gear-train behavior [s:012][s:025].

## 3. What Solution Worked
The authors introduced a nearly rigid-body approximation that maps each gear's full atomic coordinates onto a single rotational angle $\theta_\alpha$ about a fixed axis $\boldsymbol{n}_\alpha$ [s:011]. This reduction allows the single gear to be described as a Brownian rotor, verified by the linear growth of angle variance $\langle\theta^2\rangle = (2k_BT/\gamma)\,t$ [s:015][s:019]. For two coupled gears, the inter-gear interaction potential $V(\theta_1, \theta_2)$ is extracted from MD by computing the joint probability distribution $P(\theta_1, \theta_2)$ over 50 trajectories and inverting the Boltzmann relation $V_{12} = -k_BT\ln P(\theta_1, \theta_2)$ [s:025]. The extracted potential reveals 12 local minima along the diagonal $\theta_1 + \theta_2 = 0$ with inner barrier heights $V_{A\text{-}B} \approx 10$ meV [s:024]. A simplified analytic potential with parameters $V_0$, $V_1$, and $k$ then reproduces the three driving regimes observed in MD [s:030][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Each gear is modeled as hexa(4-tert-butylphenyl)benzene on a Pb(111) surface with a 9-3 Lennard-Jones substrate potential ($\epsilon = 0.1$ eV, $\sigma = 5$ Å) and AIREBO interatomic potential, thermostatted via Langevin dynamics with relaxation time $\tau = 1$ ps [s:010].
2. The nearly rigid-body approximation finds the optimal rotation angle $\theta_\alpha$ and axis $\boldsymbol{n}_\alpha$ that minimize the deviation of all atomic coordinates from a reference structure, reducing each gear to one collective variable [s:011].
3. For a single gear at $T = 100$ K, the ensemble-averaged angle variance from 50 MD trajectories matches the Brownian rotor prediction $\langle\theta^2\rangle = (2k_BT\tau/I)\,t$ with $I = 2.13 \times 10^{-41}$ kg·m², confirming the rigid-body description [s:019][s:020].
4. For two gears at $d_{CM} = 1.67$ nm, the joint probability $P(\theta_1, \theta_2)$ is computed via Gaussian kernel-density estimation from 50 trajectory pairs, then Boltzmann-inverted to yield $V(\theta_1, \theta_2)$ with 12 minima along $\theta_1 + \theta_2 = 0$ [s:025][s:024].
5. The center-of-mass distance controls interlocking quality: at $d_{CM} = 1.57$ nm minima align tightly along the diagonal; at $d_{CM} = 1.72$ nm phase differences increase and islands appear; at $d_{CM} = 1.74$ nm interlocking vanishes entirely [s:026][s:029].
6. Under external torque on gear 1, the locking coefficient $L_{12}$ reveals three regimes: underdriving ($\tau_{ext} < 1.6$ nN·Å), driving ($1.6 < \tau_{ext} < 2$ nN·Å with $L_{12} = -1$), and overdriving ($\tau_{ext} > 2$ nN·Å where $L_{12} \to 0$) [s:028].
7. The simplified analytic potential $V_{12}(\theta_1, \theta_2) = V_0 + (1 - \tanh[k(1 - \cos((\theta_1+\theta_2)/3))])(-V_0 + V_1\sin^2[3(\theta_1-\theta_2)])$ with $V_0 = 450$ meV, $k = 50$, $V_1 = 140$ meV reproduces all three regimes from coupled Langevin equations [s:030][s:031].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We verify the core relation: the locking coefficient $L_{12}$ for two gears coupled by a periodic inter-gear potential. The locking coefficient is defined as the correlation between the angular velocities of two gears—$L_{12} = -1$ means perfect anti-parallel interlocking. We solve the coupled Langevin equations deterministically (no noise) for the simplified potential and confirm that within the driving window, $L_{12} \approx -1$.

```python
# [d:toy_check]
import numpy as np

# Parameters from the paper
I = 2.13e-41        # kg·m², moment of inertia [s:019]
gamma = I / 1e-12   # damping from tau = 1 ps [s:022]
V0 = 450e-3 * 1.602e-19  # 450 meV in Joules [s:031]
V1 = 140e-3 * 1.602e-19  # 140 meV in Joules [s:031]
k = 50              # well-width parameter [s:031]

def V12(t1, t2):
    """Simplified two-gear interaction potential [s:030]"""
    return V0 + (1 - np.tanh(k * (1 - np.cos((t1 + t2) / 3)))) * \
           (-V0 + V1 * np.sin(3 * (t1 - t2))**2)

def dV_dt1(t1, t2):
    """Numerical derivative of V12 w.r.t. theta1"""
    eps = 1e-6
    return (V12(t1 + eps, t2) - V12(t1 - eps, t2)) / (2 * eps)

def dV_dt2(t1, t2):
    """Numerical derivative of V12 w.r.t. theta2"""
    eps = 1e-6
    return (V12(t1, t2 + eps) - V12(t1, t2 - eps)) / (2 * eps)

# Start gears at an interlocking minimum: theta1 = pi/3, theta2 = -pi/3
# (satisfies theta1 + theta2 = 0, a minimum of the potential)
t1, t2 = np.pi / 3, -np.pi / 3
v1, v2 = 0.0, 0.0  # initial angular velocities

# Apply a torque in the driving window: 1.8 nN·Å = 1.8e-9 * 1e-10 N·m
tau_ext = 1.8e-19  # N·m (within 1.6–2.0 nN·Å driving phase [s:028])

dt = 1e-15  # 1 fs timestep
n_steps = 50000

for _ in range(n_steps):
    a1 = (-gamma * v1 - dV_dt1(t1, t2) + tau_ext) / I
    a2 = (-gamma * v2 - dV_dt2(t1, t2)) / I
    v1 += a1 * dt
    v2 += a2 * dt
    t1 += v1 * dt
    t2 += v2 * dt

# After sufficient time, both gears should rotate with L12 ≈ -1
# (anti-parallel: omega1 and omega2 have opposite signs)
L12 = np.sign(v1) * np.sign(v2)
assert L12 == -1, f"Expected anti-parallel locking, got L12={L12}, v1={v1}, v2={v2}"
print(f"Locking coefficient L12 = {L12}, v1={v1:.4e}, v2={v2:.4e} — interlocked!")
```

## 6. Verification & Where It Breaks
The Brownian rotor model is verified for a single gear: the MD angle variance grows linearly with time and matches $\langle\theta^2\rangle = (2k_BT\tau/I)\,t$ at both $T = 100$ K and $T = 150$ K [s:019][s:020]. Under external torque at $T = 10$ K, the rigid-body equation of motion reproduces the MD angular velocity almost identically, confirming that internal degrees of freedom do not considerably affect the moment of inertia [s:022]. The interlocking breaks down at $d_{CM} = 1.74$ nm where gears are too far apart to interlock, and at $\tau_{ext} > 2$ nN·Å where the first gear spins too fast for the second to follow [s:028][s:029]. For three gears, the system does not display concerted motion due to the stiffness of the molecules—$L_{13}$ remains positive but the three-gear train fails to achieve full collective rotation [s:032][s:033]. The analytic potential with $V_1 = 0$ (perfect interlocking) eliminates the underdriving phase but still shows overdriving, confirming that $V_0$ sets the overdriving threshold and $V_1$ sets the underdriving threshold [s:031].
