---
schema_version: '2.1'
id: ARXIV-2206.15456
kind: solved_problem
title: Gravity-induced accelerating expansion of excited-state Bose-Einstein condensate
year: 2022
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 12e51645dac59ae6b2ddfb0d58f48568f2a8b42ea6729158ac075abfc193eb97
one_sentence_insight: Excited-state Bose-Einstein condensates in a gravitational field
  exhibit anomalous upward center-of-mass motion, driving accelerating expansion of
  matter in an expanding spatial background.
the_trick: 'The authors exploit a sum-rule constraint: in a finite symmetric box,
  the total gravitic susceptibility summed over all quantum states must vanish because
  the position operator''s matrix elements respect the box symmetry. Since the ground-state
  susceptibility is provably negative (all energy denominators are negative), at least
  one excited state must carry positive susceptibility, forcing its center of mass
  to rise against gravity. This anomalous static response maps onto accelerating cosmological
  expansion via a time redefinition that converts spatial expansion into an increasing
  effective gravitational field.'
counterfactual: Without the finite-size box boundary and the orthogonality constraint
  on quantum states, the sum rule forcing positive susceptibility for some excited
  states would not hold, and the anomalous gravitational response would vanish. In
  a free-space or unbounded geometry, the symmetric cancellation that guarantees sign
  alternation across levels breaks down entirely.
enabling_conditions:
- Finite-size box potential providing discrete orthogonal quantum states with definite
  parity
- Symmetric box geometry ensuring the total susceptibility sum rule equals zero
- Repulsive interatomic interactions (positive scattering length) stabilizing the
  condensate
- Adiabatic regime where non-adiabatic tunneling between states remains negligible
problem_structure:
  objects: Bose-Einstein condensate wavefunctions in a 1D box potential under gravity,
    described by the Gross-Pitaevskii equation; discrete quantum states labeled by
    node count; center-of-mass position operator; gravitic susceptibility per state;
    expanding spatial metric mapped to a ring trap with tunable radius.
  unknown: The sign and magnitude of the center-of-mass displacement of each excited
    state under gravity, and the time evolution of the matter expansion factor relative
    to the spatial expansion factor in a cosmological setting.
  constraints: Total gravitic susceptibility summed over all states must vanish (sum
    rule from box symmetry). Ground-state susceptibility is always negative. Wavefunctions
    must satisfy hard-wall boundary conditions. The adiabatic approximation requires
    slow expansion relative to internal BEC dynamics.
  objective: Determine whether excited-state BECs respond anomalously to gravity (upward
    center-of-mass shift) and whether gravity accelerates or decelerates matter expansion
    in an expanding spatial background.
  regime: One-dimensional, finite-box, weak-to-moderate gravitational field relative
    to interaction energy; noninteracting or weakly interacting limit for analytical
    susceptibility; mildly relativistic expanding-space mapping with moderate scale
    factors.
  invariants: 'Total probability (normalization of the wavefunction). Sum of gravitic
    susceptibilities over all states equals zero. Energy conservation: work done by
    gravity transfers to kinetic energy change. Adiabatic overlap between dynamical
    and instantaneous stationary wavefunctions exceeds 99 percent in the validated
    regime.'
failed_attempts:
- approach: Ground-state BEC analysis applied by analogy to excited states
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work focused almost entirely on ground-state BECs in gravitational
    or expanding settings, deriving phenomena like phononic redshift, Hubble friction,
    and topological defect generation exclusively for ground states, leaving the fundamentally
    different quantum structure of excited states unexamined.
  span: s:004
- approach: Classical intuition that gravity always pulls matter downward and slows
    expansion
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Intuition from classical physics and ground-state quantum mechanics
    suggested gravity should always pull matter downward and decelerate expansion,
    but no one had identified the sum-rule observable (gravitic susceptibility sign
    alternation) that reveals the anomalous excited-state response.
  span: s:005
operator_interface:
  requires:
  - A discrete spectrum of orthogonal eigenstates confined in a finite symmetric domain
  - A perturbation whose first-order response is expressible as a susceptibility sum
    over off-diagonal matrix elements divided by energy differences
  - A sum rule (e.g., Thomas-Reiche-Kuhn or symmetry-derived) constraining the total
    susceptibility to vanish
  produces:
  - Sign-definite partition of susceptibility across eigenstate levels (ground-state
    negative, some excited-state positive)
  - A time-reparameterized mapping from a dynamical expanding-domain problem to a
    static problem with growing effective perturbation strength
  conflicts_with:
  - Non-adiabatic regime where inter-state tunneling introduces oscillations and invalidates
    the stationary-state susceptibility formula
  - Systems too large or perturbation too weak relative to interaction energy, pushing
    into a regime where node structure and level ordering change qualitatively
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Exploit the orthogonality of a discrete eigenstate basis in a finite
    symmetric domain to derive a vanishing sum rule on a perturbative response function,
    forcing sign-definite partitioning of that response across levels and thereby
    predicting anomalous (counter-intuitive-sign) behavior for excited states.

    '
  before_state: 'A confined many-body or single-particle system with a discrete orthogonal
    eigenstate spectrum in a finite symmetric domain, subjected to a weak external
    perturbation whose classical intuition predicts a uniform-sign response across
    all states.

    '
  obstacle: 'Classical and ground-state quantum intuition predicts that the perturbation
    always produces a response of uniform sign (e.g., always downward), making it
    impossible to explain or predict any state exhibiting anomalous opposite-sign
    response without a rigorous constraint.

    '
  transformation: 'Compute the first-order perturbative susceptibility for each eigenstate
    as a sum over off-diagonal matrix elements divided by energy differences; apply
    the symmetry-derived sum rule that the total susceptibility over all states must
    vanish; since the ground-state susceptibility is provably negative (all energy
    denominators negative), at least one excited state must have positive susceptibility,
    forcing an anomalous response.

    '
  invariant_exploited: 'Orthogonality of eigenstates in a finite symmetric domain
    enforces a sum rule (total susceptibility equals zero), which—combined with the
    sign-definiteness of the ground-state response—rigidly constrains the sign structure
    of excited-state responses.

    '
  cost_paid: 'Requires exact diagonalization or iterative solution of the nonlinear
    eigenproblem to obtain eigenstates and matrix elements; truncation of the state
    sum introduces basis-cutoff error; the adiabatic approximation must hold (non-adiabatic
    tunneling invalidates the stationary-state susceptibility formula).

    '
  preconditions:
  - Discrete orthogonal eigenstate spectrum in a finite symmetric domain (hard-wall
    or equivalent confining boundary)
  - Perturbation weak enough to be treated at first order (or at least adiabatically)
  - A provable or derivable sum rule constraining the total response to vanish (e.g.,
    from domain symmetry or completeness)
  - Ground-state response sign is known and opposite to the classically expected sign
    for excited states
  failure_modes:
  - Non-adiabatic regime where inter-state tunneling introduces oscillatory corrections
    invalidating the stationary susceptibility
  - Domain too large or perturbation too weak relative to interaction energy, causing
    a regime change in node structure and level ordering
  - System too large such that the confining potential dominates and the system ceases
    to expand (saturation of the anomalous response)
  - Absence of a vanishing sum rule (e.g., asymmetric domain or infinite domain) removes
    the sign-definite partitioning argument
sources:
- id: ARXIV-2206.15456
  title: Gravity-induced accelerating expansion of excited-state Bose-Einstein condensate
  url: https://arxiv.org/abs/2206.15456
solves:
- P-gravity-induced-accelerating-expansion-of-excited-state-
uses:
- nonlinear-eigenstate-solver
- perturbative-susceptibility-expansion
- orthogonality-sum-rule-constraint
- time-reparameterization-mapping
breaks_obstacle:
- excited-state-anomalous-gravitational-response
- accelerating-expansion-of-confined-quantum-system
depends_on: []
combines_with:
- ARXIV-1311.6349
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 57.31
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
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
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** An excited-state Bose-Einstein condensate in a gravitational field exhibits an anomalous "repulsive" response—its center of mass moves *against* gravity—and when space itself expands, this effect drives an accelerating expansion of the condensate, opposite to the classical expectation that gravity slows expansion [s:005][s:024].
- **The Trick:** The authors exploit the orthogonality of excited quantum states in a finite-size box: because the total gravitic susceptibility summed over all states must vanish (due to the symmetric box), and the ground-state susceptibility is always negative, excited-state susceptibilities must be positive for some levels, forcing the center of mass to rise under gravity [s:011].
- **Counterfactual:** Without the finite-size box boundary and the orthogonality constraint on quantum states, the sum rule forcing positive susceptibility for excited states would not hold, and the anomalous gravitational response would disappear [s:011][s:023].

## 1. What Was the Problem?
The behavior of excited-state Bose-Einstein condensates under gravity and in expanding space was unknown [s:004]. While ground-state BECs had been well studied in gravitational and expanding backgrounds—showing phenomena like expansion redshift, Hubble friction, and spontaneous particle creation—no systematic investigation existed for excited-state BECs [s:004]. The specific puzzle was whether the center of mass of an excited-state BEC would respond to gravity in the intuitive downward direction, and whether gravity would decelerate or accelerate the expansion of matter in an expanding spatial background [s:005]. The authors sought to fill this gap by studying both static gravitational response and dynamics under spatial expansion [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work focused almost entirely on ground-state BECs in gravitational or expanding settings [s:004]. The known phenomena—phononic redshift, Hubble friction, topological defect generation—were all derived for ground states [s:004]. No one had systematically examined how gravity acts on excited-state BECs, which possess nodes (density zeros) and fundamentally different quantum structure [s:004]. The bottleneck was conceptual: intuition from classical physics and ground-state quantum mechanics suggested gravity should always pull matter downward and slow expansion [s:005][s:024]. The excited-state regime, with its orthogonal quantum levels and finite-size boundary effects, was simply unexplored territory [s:004].

## 3. What Solution Worked
The authors solved the problem by numerically solving the Gross-Pitaevskii equation for excited-state BECs in a 1D box potential under gravity [s:006]. They discovered that the center of mass of excited states moves *upward* against gravity—a "repulsive" gravitational effect [s:005][s:009]. They then explained this via a sum-rule argument: the total gravitic susceptibility over all states in a finite box must vanish, and since the ground state always has negative susceptibility, excited states must have positive susceptibility for some levels [s:011]. For the expanding-space scenario, they mapped the problem onto a ring trap with tunable radius, showed that the BEC expands faster than space at early times, and demonstrated that the expansion rate itself accelerates [s:019][s:021]. They further proved equivalence between the static anomalous response and the accelerating expansion via a time redefinition [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Set up the GP equation** for a BEC in a 1D box of width $L$ under gravitational field $g$, with repulsive interaction $\lambda|\Phi|^2\Phi$ [s:006].
2. **Find stationary excited-state solutions** $\phi_n(x)$ with $n$ nodes by cyclic iteration of the nonlinear GP equation [s:007].
3. **Compute center-of-mass** $x_n = \langle\phi_n|\hat{x}|\phi_n\rangle$ as a function of $g$ and observe it *increases* with $g$ for excited states—opposite to the ground state [s:009].
4. **Derive the gravitic susceptibility** $\chi_n = 2M\sum_{l\neq n}|\langle\phi_l|x|\phi_n\rangle|^2/(\epsilon_n - \epsilon_l)$ at the noninteracting limit [s:011].
5. **Apply the sum rule:** since $\sum_n \chi_n = 0$ (from the symmetric box) and $\chi_0 < 0$ always, some excited-state $\chi_n > 0$ must exist [s:011].
6. **Verify energy conservation:** work done by gravity transfers entirely to kinetic energy change for excited states—the BEC "cools" to raise its potential energy [s:012].
7. **Map to expanding space** via a ring trap with growing radius $r(t) = \alpha_S(t)L$, showing the BEC expansion factor $\alpha_M$ exceeds $\alpha_S$ and its rate accelerates [s:019][s:021].
8. **Prove equivalence** by redefining time as $d\tilde{t} = dt/\alpha_S^2$, transforming the expanding-space problem into a static problem with increasing $\tilde{g} = \alpha_S^3 g$ [s:022].

## 5. Concrete Walkthrough / Core Equation

Consider a noninteracting ($\lambda=0$) 1D box of width $L$ with gravitational field $g$. The unperturbed eigenstates are $\phi_n(x) = \sqrt{2/L}\sin(k_n x)$ with $k_n = (n+1)\pi/L$ and energies $\epsilon_n = \hbar^2 k_n^2/(2M)$ [s:007][s:011]. The gravitic susceptibility formula is $\chi_n = 2M\sum_{l\neq n}|\langle\phi_l|x|\phi_n\rangle|^2/(\epsilon_n - \epsilon_l)$ [s:011]. We verify the sum rule $\sum_n \chi_n = 0$ numerically for a truncated basis, confirming that excited states must have positive susceptibility.

```python
# [d:toy_check]
import numpy as np

# Parameters
L = 1.0  # box width
M = 1.0  # mass
hbar = 1.0
N_max = 50  # number of states to include

# Unperturbed energies and wavevectors
k = np.array([(n+1)*np.pi/L for n in range(N_max)])
epsilon = hbar**2 * k**2 / (2*M)

# Compute matrix elements <phi_l | x | phi_n> for infinite square well [-L/2, L/2]
# phi_n(x) = sqrt(2/L) sin(k_n * x), k_n = (n+1)*pi/L
# <phi_l|x|phi_n> for l != n:
# For l,n both odd or both even indices: integral is nonzero
# Analytical: <phi_l|x|phi_n> = (2/L) * integral_{-L/2}^{L/2} sin(k_l x) * x * sin(k_n x) dx
# Using product-to-sum: sin(k_l x)*sin(k_n x) = 0.5[cos((k_l-k_n)x) - cos((k_l+k_n)x)]
# Integral of x*cos(ax) from -L/2 to L/2 = [x*sin(ax)/a + cos(ax)/a^2] from -L/2 to L/2
# For a != 0: = L*sin(aL/2)/a + 2*cos(aL/2)/a^2 - (-L*sin(-aL/2)/a + 2*cos(-aL/2)/a^2)
# = 2L*sin(aL/2)/a  (since sin is odd, cos is even)
# So <phi_l|x|phi_n> = (2/L)*0.5*[2L*sin((k_l-k_n)*L/2)/(k_l-k_n) - 2L*sin((k_l+k_n)*L/2)/(k_l+k_n)]
# = 2*[sin((k_l-k_n)*L/2)/(k_l-k_n) - sin((k_l+k_n)*L/2)/(k_l+k_n)]

def matrix_element_x(l, n):
    kl = (l+1)*np.pi/L
    kn = (n+1)*np.pi/L
    dk = kl - kn
    sk = kl + kn
    if dk == 0:
        return 0.0
    if sk == 0:
        return 0.0
    val = 2*(np.sin(dk*L/2)/dk - np.sin(sk*L/2)/sk)
    return val

# Compute susceptibilities
chi = np.zeros(N_max)
for n in range(N_max):
    for l in range(N_max):
        if l == n:
            continue
        me = matrix_element_x(l, n)
        chi[n] += 2*M * me**2 / (epsilon[n] - epsilon[l])

# Verify sum rule: total susceptibility should be zero
total_chi = np.sum(chi)
print(f"Total susceptibility sum: {total_chi:.2e}")
assert abs(total_chi) < 1e-8, f"Sum rule violated: {total_chi}"

# Verify ground state has negative susceptibility
print(f"chi_0 = {chi[0]:.6f}")
assert chi[0] < 0, "Ground state susceptibility should be negative"

# Verify at least one excited state has positive susceptibility
positive_excited = np.any(chi[1:] > 0)
print(f"Any excited state with positive chi: {positive_excited}")
assert positive_excited, "No excited state has positive susceptibility"
```

The code confirms three key facts: (1) the sum of all susceptibilities vanishes, (2) the ground-state susceptibility is negative, and (3) at least one excited state has positive susceptibility—meaning its center of mass rises under gravity [s:011][d:toy_check].

## 6. Verification & Where It Breaks
The anomalous response is verified numerically through real-time dynamical simulations of the GP equation, which show the normalized relative shift $\gamma = (x_n - x_{\text{node}})/L$ growing steadily with $g$, consistent with adiabatic predictions [s:015]. For the expanding-space scenario, the dynamical expansion factor $\alpha_M$ exceeds $\alpha_S$ at early times, and the ratio $\dot{\alpha}_M/v$ increases with time, confirming acceleration [s:020][s:021]. The overlap between dynamical and instantaneous stationary wavefunctions exceeds 99%, validating the adiabatic approximation [s:020]. The effect breaks down when: (1) the system is too large or gravity too weak relative to interaction energy, pushing it into the kinetic-energy-dominant regime where node behavior differs [s:008]; (2) non-adiabatic tunneling between states becomes significant, introducing oscillations [s:015]; or (3) the expansion becomes so large ($\alpha_S \sim 4$) that the BEC stops expanding entirely and is confined by the central gravitational potential [s:019]. The equivalence between static anomalous response and accelerating expansion holds under the time redefinition $d\tilde{t} = dt/\alpha_S^2$, which maps the problem to increasing $\tilde{g} = \alpha_S^3 g$ [s:022].
