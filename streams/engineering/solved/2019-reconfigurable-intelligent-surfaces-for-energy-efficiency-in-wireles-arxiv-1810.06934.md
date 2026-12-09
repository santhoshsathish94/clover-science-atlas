---
schema_version: '2.1'
id: ARXIV-1810.06934
kind: solved_problem
title: Reconfigurable Intelligent Surfaces for Energy Efficiency in Wireless Communication
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 887d79b012d104fbceda62bb73b1c1fb54d1ee7c4afdbe21ab77ed0aaf463678
one_sentence_insight: A passive reconfigurable intelligent surface with unit-modulus phase shifts can
  beat a traditional amplify-and-forward relay in energy efficiency when phase shifts and transmit powers
  are jointly optimized under individual QoS constraints.
the_trick: 'Decompose the non-convex energy-efficiency maximization into two tractable sub-problems solved
  by alternating optimization: one sub-problem uses conjugate gradient descent on the unconstrained phase-shift
  manifold, and the other uses sequential fractional programming (majorization-minimization) with a closed-form
  unit-modulus update derived from a quadratic surrogate upper bound. Each alternating iteration monotonically
  improves EE and converges because the objective is upper-bounded on the feasible set.'
counterfactual: Without the alternating decomposition and the SFP surrogate, the joint optimization over
  unit-modulus phase shifts and power allocation remains a non-convex problem with no known tractable
  solution path, leaving the theoretical EE advantage of RIS unexploitable.
enabling_conditions:
- Perfect channel state information at the base station for all BS-RIS and RIS-user channels
- Zero-Forcing precoding assumed optimal in the high-SINR regime
- Direct BS-to-user link neglected due to unfavorable propagation (RIS-assisted link dominates)
- Passive RIS with no power amplifier, so phase shifts are constrained to unit modulus
- Fractional EE objective (sum rate over total power) admits sequential fractional programming reformulation
problem_structure:
  objects: A multi-antenna base station (M antennas), K single-antenna users, a passive RIS with N reflecting
    elements, diagonal unit-modulus phase-shift matrix Φ, BS transmit power allocation matrix P, BS-RIS
    channel H₁, RIS-user channel H₂, and Zero-Forcing precoding matrix G.
  unknown: The joint transmit power allocation P and RIS phase-shift matrix Φ that maximize energy efficiency
    (bits per Joule).
  constraints: Each RIS phase shift must satisfy |φₙ| = 1 (unit modulus, no amplifier present); total
    BS transmit power ≤ P_max; each user k must achieve a minimum QoS rate R_min,k; the direct BS-to-user
    link is neglected.
  objective: Maximize energy efficiency η_EE = BW · R / P_total, a fractional program coupling sum rate
    (numerator) to total power consumption (denominator including BS transmit power, static circuit powers,
    and RIS static power).
  regime: Outdoor multi-user downlink scenario with dense multi-antenna base station deployment; high-SINR
    regime where Zero-Forcing precoding is near-optimal; finite number of RIS elements N and users K.
  invariants: The EE objective is upper-bounded on the feasible set; each alternating optimization iteration
    monotonically improves EE; the SFP surrogate sequence is monotonically decreasing and converges to
    first-order optimality; total RIS element count N and per-element phase-shifter power P_n(b) are fixed
    hardware parameters.
failed_attempts:
- approach: Prior RIS-based communication system design focused on rate performance in indoor environments
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior work on RIS-based communication systems had mainly focused on rate performance
    in indoor environments, leaving outdoor energy-efficiency design entirely unaddressed, so the unique
    power-consumption trade-offs of passive RIS in realistic outdoor multi-user downlinks remained unknown.
  span: s:006
- approach: Standard convex optimization applied directly to the joint power and phase-shift problem
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The unit-modulus constraint on each RIS phase shift renders the feasible set non-convex
    and the objective non-differentiable in the phase variables, making standard convex optimization inapplicable
    to the joint design problem.
  span: s:027
- approach: Direct solution of the fractional EE maximization without decomposition
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The EE objective is a ratio of sum rate to total power consumption, which is a fractional
    program that couples the numerator and denominator in a way that resists direct solution, and the
    simultaneous optimization over unit-modulus phase shifts and power allocation has no known tractable
    solution path.
  span: s:026
operator_interface:
  requires:
  - A fractional objective (ratio of a concave numerator to a convex denominator) over a product feasible
    set decomposable into two or more block-coordinate subsets
  - At least one block subject to a unit-modulus (or otherwise non-convex constant-magnitude) constraint
    on each element
  - Perfect or sufficiently accurate knowledge of the coupling matrix between blocks (here, channel state
    information)
  - The overall objective is upper-bounded on the feasible set (guaranteeing monotone convergence of alternating
    ascent)
  produces:
  - Monotonically non-decreasing objective value across alternating iterations, converging to a first-order
    stationary point
  - A closed-form unit-modulus update rule (phase alignment with surrogate gradient) at each inner iteration,
    requiring only eigenvalue computation of a fixed Hermitian matrix
  - Provably convergent inner loop (SFP) satisfying the three majorization-minimization conditions
  conflicts_with:
  - When the coupling between blocks is so weak that alternating optimization stalls at a poor local optimum
    (no global optimality guarantee)
  - When the high-SINR assumption underlying the linear precoder breaks down (low-SNR regime invalidates
    the Zero-Forcing assumption)
  - When the number of constrained elements is so large that the N^2-dimensional Hermitian surrogate matrix
    becomes computationally prohibitive
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Alternating block-coordinate ascent on a fractional (ratio) objective over a product
    feasible set, where one block is optimized via a majorization-minimization surrogate yielding a closed-form
    unit-modulus update and the other via fractional programming, guaranteeing monotone improvement toward
    a stationary point.

    '
  before_state: 'A joint optimization problem over two coupled variable blocks: one block constrained
    to a non-convex constant-magnitude manifold (each element has unit modulus), the other a power/allocation
    vector; the objective is a ratio of a concave function of both blocks to a convex function of one
    block, making the problem non-convex and non-separable.

    '
  obstacle: 'The unit-modulus constraint renders the feasible set non-convex, and the fractional structure
    couples numerator and denominator so that neither block can be optimized in closed form while the
    other is free; no single convex relaxation or direct solver applies to the joint problem.

    '
  transformation: '(1) Decompose the joint problem into two alternating sub-problems by fixing one block
    at a time. (2) For the unit-modulus block, construct a quadratic surrogate upper bound using a shifted
    identity matrix M = λ_max I − A (majorization-minimization), then derive a closed-form update by aligning
    the phases of the variable vector with the phases of the surrogate gradient (λ_max I − A) y^(t). (3)
    For the power block, apply fractional programming to obtain an optimal allocation given fixed phases.
    (4) Iterate until the objective change falls below a convergence threshold.

    '
  invariant_exploited: 'The unit-modulus constraint |y_n| = 1 means the optimal phase alignment for maximizing
    Re(y^H c) over the unit circle is simply y_n = e^{j∠c_n}, reducing a non-convex optimization to a
    per-element phase extraction; additionally, the fractional objective is quasi-concave in each block
    separately, enabling Dinkelbach-type or subtractive fractional programming transforms.

    '
  cost_paid: 'Each outer alternating iteration requires computing the largest eigenvalue of an N² × N²
    Hermitian matrix (for the SFP surrogate) or running a conjugate gradient search with approximate step
    sizes (for the CG variant); convergence is only to a first-order stationary point, not a global optimum;
    perfect channel state information is required, adding estimation overhead; the high-SINR precoding
    assumption limits applicability at cell edges.

    '
  preconditions:
  - The feasible set is a Cartesian product of two (or more) blocks, each of which can be optimized in
    closed form or near-closed form when the other is fixed
  - At least one block has a constant-magnitude (unit-modulus) constraint per element, enabling the phase-alignment
    closed-form solution
  - The objective is a ratio of a concave numerator to a positive convex denominator (fractional program),
    or can be transformed into one via Dinkelbach's method
  - The overall objective is upper-bounded on the feasible set, ensuring monotone convergence of the alternating
    scheme
  - The coupling matrix between blocks is known (or accurately estimated) at the optimizer
  failure_modes:
  - Alternating optimization converges to a local (not global) optimum; poor initialization can yield
    suboptimal solutions with no escape guarantee
  - The conjugate gradient variant with approximate step size may fail to produce a descent direction,
    requiring a modified Polak-Ribière-Polyak restart rule
  - When the number of constrained elements N is large, the N²-dimensional Hermitian matrix in the SFP
    surrogate becomes computationally expensive (O(N⁶) eigenvalue computation)
  - In low-SNR regimes, the assumed linear precoder (e.g., Zero-Forcing) is suboptimal, invalidating the
    rate model used in the objective
  - If the coupling between blocks is very weak (near-separable), alternating optimization may require
    many iterations with negligible per-iteration improvement (zigzagging)
sources:
- id: ARXIV-1810.06934
  title: Reconfigurable Intelligent Surfaces for Energy Efficiency in Wireless Communication
  url: https://doi.org/10.1109/twc.2019.2922609
solves:
- P-reconfigurable-intelligent-surfaces-for-energy-efficienc
uses:
- alternating-block-coordinate-ascent
- sequential-fractional-programming-majorization-minimization
- conjugate-gradient-manifold-search
- closed-form-unit-modulus-phase-alignment
breaks_obstacle:
- nonconvex-unit-modulus-constraint-on-feasible-set
- fractional-objective-numerator-denominator-coupling
- passive-element-lower-gain-vs-active-relay
depends_on: []
combines_with:
- ARXIV-1608.01828
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 56.02
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
    exec_on: eng-15
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A passive reconfigurable intelligent surface with unit-modulus phase shifts can achieve higher energy efficiency than a traditional amplify-and-forward relay in an outdoor multi-user downlink, provided the phase shifts and transmit powers are jointly optimized under individual QoS constraints [s:005][s:008].
- **The Trick:** Reformulate the non-convex EE maximization into two tractable sub-problems solved by alternating optimization: one sub-problem uses conjugate gradient descent on the unconstrained phase-shift manifold, and the other uses sequential fractional programming (majorization-minimization) with a closed-form unit-modulus update derived from a quadratic surrogate upper bound [s:008][s:035][s:038].
- **Counterfactual:** Without the alternating decomposition and the SFP surrogate, the joint optimization over unit-modulus phase shifts and power allocation remains a non-convex problem with no known tractable solution path, leaving the theoretical EE advantage of RIS unexploitable [s:025][s:026].

## 1. What Was the Problem?
Future 5G wireless networks must connect over 50 billion devices via dense multi-antenna base station deployments, raising serious concerns about energy consumption and making bit-per-Joule energy efficiency (EE) a key performance indicator [s:003]. A reconfigurable intelligent surface (RIS) is a meta-surface with programmable reflecting elements that can alter incoming electromagnetic fields without any power amplifier, consuming far less energy than a traditional amplify-and-forward (AF) relay [s:004][s:005]. However, because the RIS lacks an amplifier, its gain is lower than an AF relay with the same number of elements, so it is not immediately clear whether a RIS-based system is more energy-efficient [s:005]. The core problem is to jointly design the downlink transmit power allocation and the RIS phase shifts to maximize EE, subject to a maximum transmit power constraint and individual minimum QoS (rate) guarantees for each mobile user [s:007][s:022]. This leads to a non-convex optimization problem made particularly challenging by the unit-modulus constraint on each RIS phase shift and the fractional structure of the EE objective [s:008][s:025].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work on RIS-based communication systems had mainly focused on rate performance in indoor environments, leaving outdoor energy-efficiency design unaddressed [s:006]. The optimization problem (8) is non-convex and made particularly challenging by the presence of the diagonal phase-shift matrix **Φ** with unit-modulus constraints on each element [s:025]. Unlike traditional relay systems, the RIS coefficients are constrained to unit modulus because no power amplifier is present, and the RIS does not perform any decoding or digitalization, operating directly on the RF incoming signal [s:015]. This unit-modulus constraint renders the feasible set non-convex and the objective non-differentiable in the phase variables, making standard convex optimization inapplicable [s:027]. Furthermore, the EE objective is a ratio of sum rate to total power consumption, which is a fractional program that couples the numerator and denominator in a way that resists direct solution [s:022][s:026].

## 3. What Solution Worked
The authors develop two novel low-complexity, provably convergent optimization algorithms that exploit alternating maximization, sequential fractional programming (SFP), and conjugate gradient search [s:008]. The alternating optimization technique separately and iteratively solves for the power allocation matrix **P** and the RIS phase-shift matrix **Φ**, improving the EE value at each iteration and converging because the objective is upper-bounded on the feasible set [s:026]. For the phase-shift sub-problem, one approach reformulates the problem as an unconstrained minimization and applies the Polak-Ribière-Polyak conjugate gradient algorithm with a closed-form step-size approximation [s:030][s:033]. The second approach for the phase-shift sub-problem uses SFP (also known as majorization-minimization or inner approximation), constructing a quadratic surrogate upper bound on the objective and deriving a closed-form unit-modulus update by aligning phases with the surrogate gradient [s:035][s:038][s:042]. For the power-allocation sub-problem, fractional programming yields an optimal transmit power allocation given fixed phase shifts [s:002][s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **System model:** A multi-antenna BS with $M$ antennas serves $K$ single-antenna users via a RIS with $N$ reflecting elements on a building facade; the direct BS-to-user link is neglected due to unfavorable propagation [s:012]. The received signal at user $k$ depends on the BS-RIS channel $\mathbf{H}_1$, the RIS-user channel $\mathbf{H}_2$, and the diagonal phase-shift matrix $\mathbf{\Phi} = \mathrm{diag}[e^{j\theta_1}, \ldots, e^{j\theta_N}]$ [s:013].
2. **Power model:** Total power includes BS transmit power (scaled by amplifier efficiency $\xi$), static circuit powers at BS and users, and RIS static power $P_{\rm RIS} = N P_n(b)$, where $P_n(b)$ is the per-element phase-shifter power at $b$-bit resolution [s:017][s:020]. The RIS consumes no transmit power because its reflectors are passive [s:017].
3. **EE formulation:** The EE is defined as $\eta_{\rm EE} = \mathrm{BW} \cdot \mathcal{R} / \mathcal{P}_{\rm total}$, maximized jointly over $\mathbf{P}$ and $\mathbf{\Phi}$ subject to $P_{\rm total} \leq P_{\max}$, individual QoS constraints $R_{\min,k}$, and $|\phi_n| = 1$ [s:022][s:025]. Zero-Forcing precoding $\mathbf{G} = (\mathbf{H}_2 \mathbf{\Phi} \mathbf{H}_1)^+$ is assumed, optimal in the high-SINR regime [s:023][s:024].
4. **Alternating optimization:** Fix $\mathbf{P}$, optimize $\mathbf{\Phi}$; fix $\mathbf{\Phi}$, optimize $\mathbf{P}$; iterate until convergence [s:026].
5. **Phase-shift via conjugate gradient:** Express $\mathbf{\Phi}(\mathbf{\Theta})$ via phase angles $\theta_n$, reformulate the objective as $\mathcal{F} = \mathbf{y}^H \mathbf{A} \mathbf{y}$ with $\mathbf{y} = \mathrm{vec}(\mathbf{\Phi}^{-1})$, compute the gradient, and apply Polak-Ribière-Polyak conjugate gradient with a quadratic step-size approximation $\mu^* = z_1 / (2 z_2)$ [s:028][s:030][s:033].
6. **Phase-shift via SFP:** Construct a surrogate upper bound $\mathbf{y}^H \mathbf{A} \mathbf{y} \leq 2\,\mathrm{Re}(\mathbf{y}^H \mathbf{A} \mathbf{x}) - \mathbf{x}^H (\lambda_{\max}\mathbf{I} - \mathbf{A})\mathbf{x}$ using $\mathbf{M} = \lambda_{\max}\mathbf{I}_{N^2}$, then solve the resulting problem in closed form by aligning the phases of the non-zero entries of $\mathbf{y}$ with those of $(\lambda_{\max}\mathbf{I} - \mathbf{A})\mathbf{y}^{(t)}$ [s:038][s:041][s:042].
7. **Convergence guarantee:** Each alternating iteration improves EE monotonically; the SFP sub-problem sequence is monotonically decreasing and converges to first-order optimality [s:026][s:037].

## 5. Concrete Walkthrough / Core Equation
We verify the closed-form SFP update from Lemma 2 (Eq. 30): given a current iterate $\mathbf{y}^{(t)}$ and matrix $\mathbf{A}$, the optimal update aligns the phases of the $N$ diagonal entries of $\mathbf{y}$ with the corresponding entries of $\mathbf{c} = (\lambda_{\max}\mathbf{I} - \mathbf{A})\mathbf{y}^{(t)}$, setting all off-diagonal entries to zero [s:041][s:042]. We construct a small $N=3$ example with a known Hermitian $\mathbf{A}$, compute $\mathbf{c}$, extract phases, and confirm the update matches the closed-form rule. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

N = 3
# Construct a simple Hermitian matrix A (3x3 block, so N^2=9 for vec form,
# but we work directly with the N diagonal phase entries for clarity)
# Let A be a 3x3 Hermitian matrix acting on the phase vector
A = np.array([[2, 0.5+0.3j, 0.1-0.2j],
              [0.5-0.3j, 1.5, 0.4+0.1j],
              [0.1+0.2j, 0.4-0.1j, 1.8]])
lambda_max = np.linalg.eigvalsh(A)[-1]  # max eigenvalue

# Current iterate: y^(t) is a vector of N unit-modulus entries
y_t = np.array([1.0+0j, 1.0j, -1+0j])  # phases: 0, pi/2, pi

# Compute c = (lambda_max * I - A) @ y_t
c = (lambda_max * np.eye(N) - A) @ y_t

# Closed-form SFP update: align phases of y with phases of c
y_new = np.exp(1j * np.angle(c))

# Verify: each entry of y_new has unit modulus
assert np.allclose(np.abs(y_new), 1.0), "Unit modulus violated"

# Verify: the update maximizes Re(y^H c) over unit-modulus y
# i.e., y_new^H c should equal sum of |c_i| (the maximum possible)
assert np.isclose(np.real(y_new.conj() @ c), np.sum(np.abs(c))), \
    "Phase alignment does not maximize Re(y^H c)"

print("SFP closed-form update verified for N=3.")
```

[d:toy_check]

## 6. Verification & Where It Breaks
The authors numerically evaluate performance in a realistic outdoor scenario, showing that the proposed algorithms achieve higher EE than a traditional relay-assisted communication system [s:008]. Convergence of the alternating optimization is guaranteed because the EE objective is upper-bounded on the feasible set, and each sub-problem iteration monotonically improves the objective [s:026]. The SFP method's convergence to first-order optimality is guaranteed by the three majorization-minimization conditions: the surrogate upper-bounds the objective, touches it at the current point, and matches its gradient [s:036][s:037]. However, the design assumes perfect channel state information at the BS for all channels $\mathbf{h}_{2,k}$ and $\mathbf{H}_1$, which must be acquired by separate estimation methods [s:023]. The analysis also assumes infinite phase-shift resolution ($2^b \gg 1$) and Zero-Forcing precoding, which is optimal only in the high-SINR regime [s:023]. The optimization of the number of quantization bits $b$ for the phase shifters is explicitly left for future work [s:021]. The conjugate gradient approach does not guarantee a descent direction when using the approximate step size, requiring a modified Polak-Ribière-Polyak update rule to restore this property [s:034].
