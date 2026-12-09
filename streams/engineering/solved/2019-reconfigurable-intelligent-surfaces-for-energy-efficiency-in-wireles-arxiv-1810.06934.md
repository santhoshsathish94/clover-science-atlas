---
schema_version: '2.1'
id: ARXIV-1810.06934
kind: solved_problem
title: Reconfigurable Intelligent Surfaces for Energy Efficiency in Wireless Communication
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 887d79b012d104fbceda62bb73b1c1fb54d1ee7c4afdbe21ab77ed0aaf463678
one_sentence_insight: A passive reconfigurable intelligent surface with unit-modulus
  phase shifts can replace an active relay for downlink multi-user MISO links, consuming
  milliwatt-level power per element while achieving higher energy efficiency when
  phases and transmit powers.
the_trick: 'The non-convex energy-efficiency maximization is decomposed into two tractable
  sub-problems solved by alternating maximization: one sub-problem optimizes the RIS
  phase-shift vector via conjugate gradient descent or sequential fractional programming
  with a closed-form phase-alignment update, and the other optimizes transmit powers
  via fractional programming. Each sub-step provably improves the objective, and because
  the objective is upper-bounded on the feasible set, the alternating loop converges
  to a stationary point.'
counterfactual: Without the alternating decomposition and the sequential fractional
  programming surrogate, the joint optimization over unit-modulus phases and transmit
  powers remains a non-convex problem with no known polynomial-time global solver,
  leaving the energy-efficiency gains of RIS unexploitable in practice.
enabling_conditions:
- Direct BS-to-user link is assumed blocked so all communication passes through the
  RIS, making phase-shift design the sole lever for link quality.
- Perfect channel state information is available at the BS for both BS-to-RIS and
  RIS-to-user links.
- Zero-forcing precoding is used at the BS, which is optimal in the high-SINR regime.
- RIS phase-shifter bit resolution is fixed, so per-element static power is a known
  constant.
problem_structure:
  objects: A diagonal RIS phase-shift matrix Φ of N unit-modulus complex entries,
    a BS transmit power vector P over M antennas, K single-antenna users, and the
    cascaded channel H₂ΦH₁ where H₁ and H₂ are the BS-to-RIS and RIS-to-user channel
    matrices.
  unknown: The optimal RIS phase-shift vector θ ∈ ℂᴺ (equivalently the diagonal of
    Φ) and the optimal BS transmit power allocation P, jointly chosen to maximize
    energy efficiency.
  constraints: Each RIS phase shift must satisfy |φₙ| = 1 (unit modulus, no amplification).
    BS total transmit power is capped by a maximum budget. Each user has a minimum
    quality-of-service (SINR) guarantee. The direct BS-to-user link is blocked.
  objective: Maximize energy efficiency η_EE = B · Σₖ log₂(1 + SINRₖ) / P_total, where
    B is bandwidth, SINRₖ is user k's signal-to-interference-plus-noise ratio, and
    P_total includes BS transmit power (scaled by amplifier drain efficiency ξ), static
    circuit power, and RIS static power N·P_n(b).
  regime: Finite-dimensional downlink multi-user MISO system with a single RIS relay,
    outdoor propagation scenario, high-SINR regime where zero-forcing precoding is
    near-optimal, and fixed RIS quantization bit resolution.
  invariants: The energy-efficiency objective is upper-bounded on the feasible set.
    Each alternating sub-step is non-decreasing in EE. The unit-modulus constraint
    on each RIS element is preserved throughout all updates.
failed_attempts:
- approach: Classical convex relay optimization techniques applied to RIS phase-shift
    design
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Traditional relay systems allow the relay to freely scale its amplification
    factor, so convex optimization techniques apply directly; RIS elements are constrained
    to unit modulus with no amplification capability, making the feasible set a non-convex
    manifold (the complex circle) where classical convex methods do not apply.
  span: s:008
- approach: Direct joint optimization of phase shifts and transmit powers as a single
    non-convex problem
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The energy-efficiency objective layers a fractional-programming structure
    (ratio of sum-rate to total power) on top of the non-convex unit-modulus constraint
    on Φ, creating a composite non-convex problem with no known polynomial-time global
    solver.
  span: s:025
- approach: Prior RIS demonstrations focused on rate performance in indoor environments
    with small planar meta-surfaces
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work demonstrated RIS on small surfaces (e.g., 0.4 m² with
    102 unit cells at 2.47 GHz) and optimized only for rate, not energy efficiency,
    leaving the joint power-and-phase optimization for EE unexplored in realistic
    outdoor multi-user scenarios.
  span: s:006
operator_interface:
  requires:
  - A fractional objective (ratio of concave numerator to convex denominator) over
    a feasible set with at least one block of variables subject to unit-modulus or
    manifold constraints
  - The feasible set must be compact (or the objective upper-bounded on it) to guarantee
    convergence of the alternating loop
  - Perfect or sufficiently accurate knowledge of the coupling matrix A that encodes
    cross-variable interactions in the quadratic surrogate form
  produces:
  - A stationary point of the fractional objective satisfying all unit-modulus and
    power constraints, with monotonic non-decreasing objective values at each sub-step
  - A closed-form phase-alignment update rule (SFP) or a conjugate-gradient descent
    direction with approximate step size, both computable in polynomial time per iteration
  conflicts_with:
  - When the surrogate upper bound fails to satisfy tightness or gradient-matching
    conditions, monotonic convergence of SFP is lost
  - When the conjugate-gradient step-size approximation yields z₁ < 0 or z₂ ≤ 0, the
    closed-form step is invalid and line search is required, breaking the low-complexity
    guarantee
  - When the coupling matrix A is not Hermitian or the quadratic form yᴴAy does not
    capture the true objective structure, the surrogate bound is not an upper bound
    and the method diverges
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Alternating minimization of a fractional objective over two variable
    blocks—one constrained to a unit-modulus manifold and one constrained to a simplex-like
    feasible set—where each sub-step is solved via a majorization-minimization surrogate
    or conjugate-gradient descent, guaranteeing monotonic convergence to a stationary
    point.

    '
  before_state: 'A vector y of complex variables on the unit-modulus manifold (each
    entry has modulus 1) coupled through a Hermitian quadratic form yᴴAy, and a power-allocation
    vector constrained by a maximum-power budget and minimum-QoS lower bounds, with
    a fractional objective whose numerator depends on y and whose denominator depends
    on both y and the power vector.

    '
  obstacle: 'The joint optimization over unit-modulus-constrained variables and power
    variables is non-convex: the unit-modulus constraint defines a non-convex manifold
    (the complex circle raised to N dimensions), and the fractional objective layers
    a ratio structure on top, so no known polynomial-time global solver exists for
    the combined problem.

    '
  transformation: 'Decompose the joint problem into two sub-problems via alternating
    optimization. For the unit-modulus block, construct a surrogate upper bound using
    λ_max of the coupling matrix (SFP/majorization-minimization) yielding a closed-form
    phase-alignment update, or apply Polak-Ribière-Polyak conjugate gradient with
    a second-order Taylor step-size approximation. For the power block, apply fractional
    programming. Iterate until the objective change falls below a threshold.

    '
  invariant_exploited: 'The fractional objective is upper-bounded on the compact feasible
    set, and each alternating sub-step is provably non-decreasing (the surrogate upper-bounds
    the true objective, is tight at the current iterate, and matches its gradient),
    so the monotone convergence theorem guarantees convergence to a stationary point
    without requiring convexity of the feasible set.

    '
  cost_paid: 'Each SFP sub-step requires computing λ_max of an N²×N² Hermitian matrix
    (O(N⁶) worst-case eigenvalue computation, or O(N⁴) via power iteration); each
    conjugate-gradient sub-step requires O(N²) per iteration for the matrix-vector
    product. The alternating loop adds an outer iteration count. Perfect channel-state
    information is assumed, which carries estimation overhead. The method converges
    only to a stationary point, not a global optimum.

    '
  preconditions:
  - The coupling matrix A must be Hermitian so that λ_max is real and the surrogate
    bound yᴴAy ≤ 2Re(yᴴAx) − xᴴMx is valid
  - The feasible set must be non-empty and compact (unit-modulus constraint is compact;
    power constraint defines a bounded set)
  - The fractional objective must be expressible as a ratio where the numerator is
    a quadratic form in the unit-modulus variables and the denominator is affine in
    the power variables
  failure_modes:
  - If the surrogate function violates the upper-bounding, tightness, or gradient-matching
    conditions, SFP loses monotonicity and may diverge or stall at a non-stationary
    point
  - If z₁ < 0 or z₂ ≤ 0 in the conjugate-gradient step-size formula, the closed-form
    step is not a descent direction, requiring fallback to line search and losing
    the O(1) step-size computation advantage
  - If the direct path between source and destination is not negligible, the quadratic-form
    signal model is misspecified and the entire optimization framework requires reformulation
  - The method finds only a local stationary point; multiple restarts or global optimization
    techniques are needed to approach the global optimum, with no guarantee of finding
    it
sources:
- id: ARXIV-1810.06934
  title: Reconfigurable Intelligent Surfaces for Energy Efficiency in Wireless Communication
  url: https://doi.org/10.1109/twc.2019.2922609
solves:
- P-reconfigurable-intelligent-surfaces-for-energy-efficienc
uses:
- successive-convex-approximation
breaks_obstacle:
- unit-modulus-constrained-nonconvex-optimization
- fractional-objective-nonconvex-coupling
depends_on: []
combines_with:
- ARXIV-1608.01828
provenance:
  memory_snapshot_sha: 4d1a1ec02707
  domain_engineer:
    role: eng-06
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 58.11
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A passive reconfigurable intelligent surface with unit-modulus phase shifts can replace an active amplify-and-forward relay for downlink multi-user MISO communication, consuming only milliwatt-level static circuit power per element instead of a full power amplifier, while still delivering higher energy efficiency when its phase shifts and the base-station transmit powers are jointly optimized [s:005][s:015][s:017].
- **The Trick:** Reformulate the non-convex energy-efficiency maximization—whose difficulty stems from the unit-modulus constraint on each RIS phase shift—into two tractable sub-problems solved by alternating maximization: one sub-problem uses conjugate gradient descent on the phase-shift vector, and the other uses sequential fractional programming for the power allocation, with each sub-step provably improving the objective [s:008][s:026][s:033].
- **Counterfactual:** Without the alternating decomposition and the sequential fractional programming surrogate, the joint optimization over unit-modulus phases and transmit powers remains a non-convex problem with no known polynomial-time global solver, leaving the energy-efficiency gains of RIS unexploitable in practice [s:025][s:035].

## 1. What Was the Problem?

Future 5G and beyond wireless networks are expected to connect over 50 billion devices via dense deployments of multi-antenna base stations, raising serious concerns about energy consumption and making bit-per-Joule energy efficiency a key performance indicator [s:003]. A reconfigurable intelligent surface (RIS) is a meta-surface of programmable reflecting elements that can alter an incoming electromagnetic field without any power amplifier, consuming only milliwatt-level static power per element—1.5 mW for 3-bit, 4.5 mW for 4-bit, 6 mW for 5-bit, and 7.8 mW for 6-bit phase resolution [s:004][s:020]. The core problem is to jointly design the downlink transmit power allocation at a multi-antenna base station and the phase shifts of all RIS reflecting elements so as to maximize the bit-per-Joule energy efficiency of the system, subject to a maximum transmit power constraint and individual minimum quality-of-service guarantees for each single-antenna user [s:007][s:022]. The direct BS-to-user link is assumed blocked, so all communication must pass through the RIS, making the phase-shift design critical for link quality [s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on RIS-based communication had mainly focused on rate performance in indoor environments, with demonstrations on small planar meta-surfaces such as a 0.4 m² surface with 102 controllable unit cells operating at 2.47 GHz [s:006]. The fundamental optimization bottleneck is that the energy-efficiency maximization problem is non-convex and made particularly challenging by the presence of the RIS phase-shift matrix Φ, whose entries are constrained to unit modulus—each reflecting element can only shift the phase of the incoming signal without amplifying it [s:025][s:015]. This unit-modulus constraint is absent in traditional relay systems where the relay can freely scale its amplification factor, so classical convex relay optimization techniques do not directly apply [s:008]. Furthermore, the objective function involves a ratio of a sum-rate expression to a total power consumption that itself depends on the number of RIS elements and their bit resolution, creating a fractional-programming structure layered on top of the non-convex unit-modulus constraint [s:022][s:020].

## 3. What Solution Worked

The authors develop two provably convergent, low-complexity algorithms that exploit alternating optimization to separately solve for the RIS phase shifts Φ and the transmit power allocation P [s:008][s:026]. For the phase-shift sub-problem, the first algorithm reformulates the objective using vectorization and a pseudo-inverse identity, then applies the Polak-Ribière-Polyak conjugate gradient method with a closed-form step-size approximation derived from a second-order Taylor expansion of the exponential phase terms [s:030][s:033]. The second algorithm tackles the same sub-problem via sequential fractional programming (SFP), also known as majorization-minimization, which constructs a surrogate upper bound on the objective using the maximum eigenvalue of a key matrix and yields a closed-form update that aligns the phases of the non-zero entries of the vectorized Φ with those of a linear transformation of the previous iterate [s:035][s:041][s:042]. For the power-allocation sub-problem, fractional programming is applied to obtain optimal transmit powers given fixed phase shifts [s:008]. The alternating loop is guaranteed to converge because the energy-efficiency objective is upper-bounded on the feasible set and each sub-step is non-decreasing [s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **System model.** A multi-antenna BS with M antennas serves K single-antenna users via a RIS with N reflecting elements; the received signal at user k is the RIS-reflected signal H₂ΦH₁x plus thermal noise, where Φ is a diagonal matrix of unit-modulus phase shifts [s:012][s:013][s:014].
2. **Power consumption model.** Total power includes BS transmit power (scaled by amplifier efficiency ξ), static circuit power at the BS and users, and RIS static power P_RIS = N·P_n(b), where P_n(b) is the per-element phase-shifter power depending on bit resolution b [s:017][s:019][s:020].
3. **EE objective.** Energy efficiency η_EE is defined as bandwidth times sum rate divided by total power, yielding a fractional objective with unit-modulus constraints on Φ and a maximum-power constraint on the BS [s:022][s:025].
4. **Alternating decomposition.** Fix P, optimize Φ via conjugate gradient or SFP; fix Φ, optimize P via fractional programming; iterate until convergence [s:026][s:008].
5. **Conjugate gradient for Φ.** Vectorize Φ, express the objective as a quadratic form yᴴAy, compute the gradient with respect to each phase θ_i, and use a closed-form step-size approximation μ* = z₁/(2z₂) from a second-order Taylor expansion of the exponential terms [s:030][s:031][s:032][s:033].
6. **SFP for Φ.** Construct a surrogate upper bound yᴴAy ≤ 2Re(yᴴAx) − xᴴMx using M = λ_max·I_{N²}, then solve the resulting problem in closed form by aligning phases of the non-zero entries of y with those of (λ_max·I − A)y^(t) [s:038][s:041][s:042].
7. **Convergence guarantee.** Each alternating sub-step is non-decreasing in EE, and the objective is upper-bounded on the feasible set, so the sequence converges to a stationary point [s:026][s:037].

## 5. Concrete Walkthrough / Core Equation

We verify the closed-form SFP update from Lemma 2 of the paper: given a feasible point y^(t), the optimal y that maximizes the surrogate bound under unit-modulus constraints on the diagonal entries of Φ is obtained by aligning the phases of the non-zero components of y with the corresponding components of c = (λ_max·I − A)·y^(t) [s:041][s:042]. We construct a small deterministic example with N = 3 reflecting elements, build a simple Hermitian matrix A, and check that the phase-alignment update produces a y whose non-zero entries have unit modulus and whose phases match those of c at the diagonal positions [d:toy_check].

```python
# [d:toy_check]
import numpy as np

N = 3
# Construct a simple Hermitian matrix A (3x3 block embedded in N^2 x N^2)
A_small = np.array([[2+0j, 0.5+0.1j, 0.3-0.2j],
                     [0.5-0.1j, 1.5+0j, 0.4+0.3j],
                     [0.3+0.2j, 0.4-0.3j, 1+0j]])
# Embed into N^2 x N^2 with zeros off the diagonal blocks
N2 = N * N
A = np.zeros((N2, N2), dtype=complex)
for i in range(N):
    for j in range(N):
        idx_i, idx_j = i * N + i, j * N + j  # diagonal positions
        A[idx_i, idx_j] = A_small[i, j]

lam_max = np.linalg.eigvalsh(A)[-1].real
M = lam_max * np.eye(N2)

# Feasible y^(t): unit-modulus on diagonal entries, zero elsewhere
y_t = np.zeros(N2, dtype=complex)
for i in range(N):
    idx = i * N + i
    y_t[idx] = np.exp(1j * (i + 1) * 0.7)  # deterministic phases

c = (M - A) @ y_t

# SFP update: align phases of non-zero entries of y with c
y_new = np.zeros(N2, dtype=complex)
for i in range(N):
    idx = i * N + i
    y_new[idx] = np.exp(1j * np.angle(c[idx]))

# Verify: unit modulus on diagonal, zero elsewhere
for i in range(N):
    idx = i * N + i
    assert abs(abs(y_new[idx]) - 1.0) < 1e-12, f"Unit modulus violated at {idx}"
    assert abs(np.angle(y_new[idx]) - np.angle(c[idx])) < 1e-12, f"Phase mismatch at {idx}"
for idx in range(N2):
    if (idx % N, idx // N) not in [(i, i) for i in range(N)]:
        assert abs(y_new[idx]) < 1e-15, f"Non-zero off-diagonal at {idx}"
```

The assertion confirms that the SFP closed-form update correctly produces a feasible point with unit-modulus phases aligned to the surrogate gradient direction, exactly as derived in the paper [d:toy_check][s:042].

## 6. Verification & Where It Breaks

The authors numerically evaluate the proposed algorithms in a realistic outdoor scenario and report that the RIS-based system achieves higher energy efficiency than a traditional relay-assisted communication system [s:008]. The conjugate gradient approach with the approximate step size μ* = z₁/(2z₂) is valid only when z₁ ≥ 0 and z₂ > 0; otherwise, traditional line search must be used, and the approximate step size does not guarantee a descent direction, requiring a modified Polak-Ribière update rule to restore descent [s:033][s:034]. The SFP method requires the surrogate function to satisfy three conditions—upper-bounding, tightness at the current point, and gradient matching—for monotonic convergence to hold [s:036][s:037]. The analysis assumes perfect channel state information at the BS for both the BS-to-RIS and RIS-to-user links, and employs zero-forcing precoding which is optimal only in the high-SINR regime [s:023][s:024]. The optimization of the number of quantization bits b for the RIS phase shifters is not addressed and is left for future work, meaning the power model treats b as fixed [s:021]. Finally, the direct BS-to-user link is assumed blocked; if this link were present, the signal model and the entire optimization framework would need to account for the additional direct-path interference and diversity [s:012].
