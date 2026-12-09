---
schema_version: '2.1'
id: ARXIV-1906.03165
kind: solved_problem
title: Beamforming Optimization for Wireless Network Aided by Intelligent Reflecting
  Surface With Discrete Phase Shifts
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 98c0fb5b8301c2f64de78e57dc32d580ae87ca05d49d0e81ed503c3573bd29e3
one_sentence_insight: Discrete phase shifts at an IRS cause only a constant power
  loss in dB regardless of element count, preserving the full asymptotic array gain
  even with 1-bit hardware.
the_trick: Reformulate the mixed-integer non-linear program for single-user power
  minimization into an integer linear program by encoding each element's discrete
  phase choice as an SOS1 binary vector, making globally optimal solutions reachable
  via branch-and-bound. Then apply a successive refinement algorithm that optimizes
  one element's phase at a time while holding others fixed, exploiting the fact that
  the objective becomes linear in each individual phase variable, yielding a closed-form
  nearest-discrete-value update rule.
counterfactual: Without the ILP reformulation and successive refinement, the only
  practical approach is to relax discrete phases to continuous, solve, then quantize
  to the nearest discrete value—a method shown to be ineffective for low-resolution
  IRS (especially 1-bit) in multiuser interference-limited scenarios. The gap between
  theoretical continuous-phase gains and realizable discrete-phase performance would
  remain unbridgeable for practical hardware.
enabling_conditions:
- Single-user case admits MRT precoding, reducing the problem to a quadratic form
  in the phase-shift vector that can be linearized via SOS1 encoding.
- For any single IRS element with all others fixed, the objective is linear in that
  element's complex phase factor, enabling a closed-form nearest-discrete-value update.
- Asymptotic regime (N to infinity) under Rayleigh fading makes quantization errors
  i.i.d. across elements, yielding a constant power-loss factor independent of N.
- Multiuser case requires zero-forcing precoding at the AP with at least as many antennas
  as users (M >= K) to decouple interference before optimizing IRS phases.
problem_structure:
  objects: A diagonal IRS phase-shift matrix Theta with N elements, each constrained
    to a finite discrete set of L phase levels; continuous transmit precoding vectors
    at a multi-antenna access point; composite channel matrices combining AP-to-IRS,
    IRS-to-user, and AP-to-user direct links.
  unknown: The optimal discrete phase-shift vector for the IRS (each element choosing
    from L discrete levels) jointly with continuous precoding vectors at the AP, minimizing
    total transmit power subject to per-user SINR constraints.
  constraints: Each IRS element's phase shift is restricted to a finite discrete set
    F of L values (e.g., L=2 for 1-bit, L=4 for 2-bit), determined by the number of
    PIN diodes available per element. The combined optimization couples continuous
    precoder variables with discrete phase-shift variables, creating a mixed-integer
    non-linear program.
  objective: Minimize the AP's total transmit power subject to minimum SINR requirements
    at each user, over both continuous precoding vectors and discrete IRS phase shifts.
  regime: Finite-N regime with practical discrete hardware (b=1 to 3 bits per element);
    asymptotic N-to-infinity regime under Rayleigh fading where quantization loss
    converges to a constant.
  invariants: The asymptotic power ratio eta(b) between discrete and continuous phase
    shifts converges to a constant determined solely by the bit resolution b, independent
    of the number of elements N. The objective function is non-decreasing over successive
    refinement iterations and upper-bounded, guaranteeing convergence.
failed_attempts:
- approach: Continuous-phase relaxation followed by nearest-value quantization
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Relaxing discrete phases to continuous and then quantizing to the
    nearest discrete value remains suboptimal because the underlying problem is still
    non-convex after relaxation, and direct quantization performs poorly with low-resolution
    phase shifters (e.g., 1-bit) in multiuser settings with severe co-channel interference.
  span: s:020
- approach: Assuming continuous phase shifts at every IRS element (ignoring hardware
    discreteness)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior IRS-aided communication works assumed continuous phase shifts,
    which is practically difficult to implement because each additional phase-shift
    level demands more PIN diodes per element and more control pins at the IRS controller,
    making element design harder due to limited physical size.
  span: s:007
operator_interface:
  requires:
  - A composite objective that is linear in each discrete variable when all other
    discrete variables are held fixed (separable coordinate-wise linearity)
  - A finite discrete alphabet F of size L per variable, with a well-defined nearest-element
    projection onto F
  - A continuous relaxation of the discrete problem that is tractable (provides a
    benchmark and initialization)
  produces:
  - Globally optimal discrete assignment for single-variable-coupled problems (via
    exact ILP/SOS1 reformulation)
  - A locally optimal discrete assignment with monotone non-decreasing objective for
    multi-variable-coupled problems (via successive refinement)
  - An asymptotic constant power-loss bound η(b) independent of problem dimension
    N
  conflicts_with:
  - Problems where fixing all-but-one discrete variable does NOT yield a tractable
    sub-problem (non-separable coupling)
  - Regimes requiring globally optimal solutions for multi-variable-coupled problems
    (successive refinement gives only local optima)
  - Low-resolution (b=1) multi-user interference-limited scenarios where the relax-then-quantize
    baseline is already ineffective and no exact ILP reformulation exists
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: discrete_reformulation_and_coordinate_refinement
  abstract_form: 'Reformulate a mixed-integer non-linear program over discrete variables
    coupled to continuous variables into an integer linear program via SOS1 binary
    encoding, then apply coordinate-wise successive refinement exploiting per-variable
    linearity to obtain locally optimal discrete assignments with a dimension-independent
    asymptotic performance bound.

    '
  before_state: 'A continuous optimization problem over N variables, each constrained
    to a finite discrete alphabet of L levels, coupled to continuous auxiliary variables
    through a non-linear objective; the joint feasible set is non-convex and the discrete-continuous
    coupling makes the problem NP-hard.

    '
  obstacle: 'The discrete constraint set is non-convex and couples with continuous
    variables, so (a) continuous relaxation followed by nearest-discrete quantization
    is suboptimal—especially at low resolution—and (b) exhaustive search over L^N
    combinations is exponential; no prior method addressed the MINLP structure arising
    from discrete variables jointly optimized with continuous ones.

    '
  transformation: '(1) Encode each discrete variable as an SOS1 binary vector of length
    L, linearizing the non-linear objective into an ILP solvable by branch-and-bound
    for the single-variable-coupled case. (2) For the multi-variable-coupled case,
    exploit the fact that fixing all variables except one renders the objective linear
    in the remaining variable''s complex exponential, yielding a closed-form nearest-discrete-value
    update; sweep all N variables iteratively for monotone convergence to a local
    optimum.

    '
  invariant_exploited: 'Coordinate-wise linearity: the objective is linear in e^{jθ_n}
    for any single variable n when all others are fixed, enabling a closed-form nearest-discrete-value
    update. Asymptotic law of large numbers: under i.i.d. uniform quantization error
    over [-π/2^b, π/2^b], the expected power ratio E(e^{jθ̄}) = (2^b/π)sin(π/2^b)
    converges to a constant independent of N, so the discrete-vs-continuous performance
    gap is a fixed dB loss regardless of problem scale.

    '
  cost_paid: 'Exact ILP via SOS1 is tractable only for single-variable-coupled problems;
    for multi-variable-coupled problems, successive refinement yields only a local
    optimum (not global). The global optimum for multi-variable problems requires
    exhaustive search over L^N combinations, which is exponential in N. The ZF-based
    multi-user extension requires at least as many continuous-side resources as discrete-side
    users.

    '
  preconditions:
  - The objective must be linear in each discrete variable's complex exponential when
    all other discrete variables are held fixed (coordinate-wise separability)
  - The discrete alphabet must be finite and enumerable (L levels per variable)
  - For the asymptotic constant-loss bound, quantization errors must be i.i.d. uniform
    across variables (e.g., Rayleigh fading with M=1)
  failure_modes:
  - When variables are strongly coupled such that fixing all-but-one does not simplify
    the sub-problem, the successive refinement update loses its closed-form structure
  - In multi-variable-coupled settings, successive refinement converges to a local
    optimum that can be far from the global optimum, especially at low resolution
    (b=1)
  - The asymptotic constant-loss guarantee requires i.i.d. channel statistics; correlated
    or deterministic channels can break the uniform quantization error assumption
  - The relax-then-quantize baseline (the natural fallback) is ineffective at low
    resolution in interference-limited multi-variable scenarios, leaving no good approximate
    starting point
sources:
- id: ARXIV-1906.03165
  title: Beamforming Optimization for Wireless Network Aided by Intelligent Reflecting
    Surface With Discrete Phase Shifts
  url: https://doi.org/10.1109/tcomm.2019.2958916
solves:
- P-beamforming-optimization-for-wireless-network-aided-by-i
uses:
- successive-convex-approximation
breaks_obstacle:
- discrete-integer-coupling-in-nonconvex-program
- relax-then-quantize-suboptimality-at-low-resolution
depends_on:
- id: ARXIV-1810.03961
  span: s:002
  reason: '[s:002] explicitly cites the IRS-enhanced wireless network architecture
    (joint active and passive beamforming via a large passive reflecting surface with
    individually tunable phase shifts) as the foundational system model upon which
    discrete-phase-shift optimization is built.'
combines_with:
- ARXIV-2103.15154
provenance:
  memory_snapshot_sha: f665b61ce90e
  domain_engineer:
    role: eng-06
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 55.43
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-09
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

- **One-Sentence Insight:** Discrete phase shifts at an IRS cause only a constant power loss in dB regardless of how many reflecting elements $N$ grow, so the asymptotic $\mathcal{O}(N^2)$ squared power gain is preserved even with low-resolution hardware [s:036].
- **The Trick:** Reformulate the mixed-integer non-linear program (MINLP) for the single-user case into an integer linear program (ILP) via special ordered sets of type 1 (SOS1), enabling globally optimal discrete phase shifts via branch-and-bound, and then apply a low-complexity successive refinement algorithm that optimizes each element's phase shift one-by-one while fixing the others [s:009][s:024][s:029].
- **Counterfactual:** Without this reformulation, the only practical approach is to relax discrete phases to continuous, solve, then quantize to the nearest discrete value—a method shown to be ineffective for low-resolution IRS (e.g., $b=1$) especially in multiuser interference-limited scenarios [s:020].

## 1. What Was the Problem?

An IRS is a surface of $N$ passive reflecting elements, each capable of shifting the phase of an incident signal, deployed to assist a multi-antenna access point (AP) in serving multiple single-antenna users [s:002][s:013]. The goal is to minimize the AP's transmit power subject to minimum SINR constraints at each user, by jointly optimizing the continuous transmit precoding vectors at the AP and the discrete phase shifts at the IRS [s:019]. The critical practical constraint is that each IRS element can only realize a finite set of discrete phase shifts (e.g., 1-bit for two levels: $0$ or $\pi$), because manufacturing elements with many phase-shift levels requires more PIN diodes, increasing cost and hardware complexity [s:007][s:006]. This discreteness couples the continuous precoder optimization with the discrete phase-shift selection, rendering the overall problem a mixed-integer non-linear program (MINLP) that is NP-hard [s:008][s:020].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior IRS-aided communication works assumed continuous phase shifts at every reflecting element, which is practically difficult to implement because each additional phase-shift level demands more PIN diodes per element and more control pins at the IRS controller [s:007][s:002]. For example, enabling 16 levels requires $\log_2 16 = 4$ PIN diodes per element, making element design harder due to limited size [s:007]. The standard workaround—relaxing discrete phases to continuous, solving the non-convex problem, then quantizing to the nearest discrete value—remains suboptimal even after relaxation because the underlying problem is still non-convex, and direct quantization performs poorly with low-resolution phase shifters (e.g., $b=1$) in multiuser settings with severe co-channel interference [s:020]. No prior work had addressed the MINLP structure arising from discrete phase shifts jointly with continuous precoding, leaving a gap between theoretical IRS gains and practical hardware constraints [s:008].

## 3. What Solution Worked

For the single-user case ($K=1$), the authors exploit the problem structure to transform the MINLP into an integer linear program (ILP) using SOS1 binary vectors to encode each element's discrete phase choice, making the globally optimal solution obtainable via branch-and-bound [s:024][s:028]. For computational tractability, a successive refinement algorithm is proposed: each element's phase shift is optimized one at a time (with others fixed), exploiting the fact that the objective is linear in $e^{j\theta_n}$ for any single element, yielding a closed-form update rule [s:029][s:030]. For the multiuser case ($K>1$), the globally optimal solution requires exhaustive search over all $L^N$ phase-shift combinations combined with MMSE precoding, which is exponential; instead, a suboptimal approach uses zero-forcing (ZF) precoding at the AP and extends the successive refinement algorithm to optimize IRS phase shifts [s:039][s:040]. Crucially, Proposition 1 proves that the asymptotic power loss from discrete phase shifts converges to a constant $\eta(b)$ in linear scale, independent of $N$ as $N \to \infty$, with specific values $\eta(1)=-3.9$ dB, $\eta(2)=-0.9$ dB, and $\eta(3)=-0.2$ dB [s:035][s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **System model:** The IRS applies a diagonal phase-shift matrix $\mathbf{\Theta} = \text{diag}(\beta_1 e^{j\theta_1}, \ldots, \beta_N e^{j\theta_N})$ with $\beta_n = 1$ (full reflection), so the combined AP-to-user-$k$ channel becomes $\bm{h}^H_k = \bm{h}^H_{r,k}\mathbf{\Theta}\bm{G} + \bm{h}^H_{d,k}$ [s:015][s:016][s:037].
2. **Single-user reduction:** With $K=1$, the optimal precoder is maximum-ratio transmission (MRT), reducing the power minimization to maximizing $\|\bm{h}^H_r\mathbf{\Theta}\bm{G} + \bm{h}^H_d\|^2$, which after change of variables $\bm{v} = [e^{j\theta_1}, \ldots, e^{j\theta_N}]^H$ becomes maximizing $\bm{v}^H\bm{A}\bm{v} + 2\text{Re}\{\bm{v}^H\hat{\bm{h}}_d\}$ where $\bm{A} = \bm{\Phi}\bm{\Phi}^H$ and $\hat{\bm{h}}_d = \bm{\Phi}\bm{h}_d$ [s:022][s:023].
3. **ILP reformulation via SOS1:** Each element's phase $\theta_n \in \mathcal{F} = \{0, \Delta\theta, \ldots, (L-1)\Delta\theta\}$ is encoded by an SOS1 binary vector $\bm{x}_n$ of length $L$, linearizing $\cos(\theta_n)$ and $\sin(\theta_n)$; pairwise phase differences $\phi_{i,n}$ are similarly encoded by SOS1 vectors $\bm{y}_{i,n}$ with an auxiliary binary $\varepsilon_{i,n}$ to handle $2\pi$ ambiguity, yielding a fully linear ILP [s:024][s:026][s:027][s:028].
4. **Successive refinement:** For any single element $n$, fixing all other $\theta_\ell$ ($\ell \neq n$) makes the objective linear in $e^{j\theta_n}$, so the optimal $\theta_n$ is the nearest discrete value to $-\arg(\zeta_n)$ where $\zeta_n$ collects contributions from all other elements; sweeping $n=1$ to $N$ iteratively guarantees monotone non-decreasing objective and convergence to a locally optimal solution [s:030][s:031].
5. **Multiuser extension:** With $K > 1$ users, ZF precoding eliminates interference, reducing the SINR constraints to simple power allocation $p_k = \sigma_k^2 \gamma_k$, and the total power becomes $\text{tr}((\bm{H}^H)^H\bm{H}^H\bm{P})$ where $\bm{H}^H = \bm{H}_r^H\mathbf{\Theta}\bm{G} + \bm{H}_d^H$; successive refinement then optimizes discrete $\theta_n$ against this power objective [s:040][s:041][s:042].
6. **Asymptotic scaling law:** Under Rayleigh fading with $M=1$, the quantization error $\bar{\theta}_n$ is uniformly distributed, giving $\mathbb{E}(e^{j\bar{\theta}_n}) = \frac{2^b}{\pi}\sin(\pi/2^b)$; the power ratio $\eta(b)$ between discrete and continuous cases converges to a constant as $N \to \infty$, independent of $N$ [s:034][s:035][s:036].

## 5. Concrete Walkthrough / Core Equation

We verify the key asymptotic power-loss formula from Proposition 1: the power loss $\eta(b)$ for $b$-bit discrete phase shifters, as $N \to \infty$, depends only on $b$ and is independent of $N$ [s:035][s:036]. The paper reports $\eta(1)=-3.9$ dB, $\eta(2)=-0.9$ dB, and $\eta(3)=-0.2$ dB [s:036]. We also verify the closed-form optimal phase-shift update rule from the successive refinement algorithm: for a single element $n$, the optimal discrete phase is the nearest discrete value to $-\arg(\zeta_n)$ [s:030].

```python
# [d:toy_check]
import numpy as np

# Verify Proposition 1 power loss values from Table I [s:036]:
# eta(b) = (2^b / pi * sin(pi / 2^b))^2 in linear scale
# Paper reports: eta(1)=-3.9 dB, eta(2)=-0.9 dB, eta(3)=-0.2 dB
for b, expected_dB in [(1, -3.9), (2, -0.9), (3, -0.2)]:
    eta_linear = (2**b / np.pi * np.sin(np.pi / 2**b))**2
    eta_dB = 10 * np.log10(eta_linear)
    assert abs(eta_dB - expected_dB) < 0.15, f"b={b}: got {eta_dB:.2f} dB, expected ~{expected_dB} dB"

# Verify successive refinement update: nearest discrete phase to -arg(zeta)
# With L=4 levels (2-bit): F = {0, pi/2, pi, 3pi/2}
F = np.array([0, np.pi/2, np.pi, 3*np.pi/2])
zeta = complex(-1, 1)  # example zeta_n
target = -np.angle(zeta)  # target continuous phase
target_wrapped = target % (2 * np.pi)  # wrap to [0, 2pi)
best_idx = np.argmin(np.abs(F - target_wrapped))
assert F[best_idx] == np.pi, f"Expected pi, got {F[best_idx]}"
print("All checks passed.")
```

## 6. Verification & Where It Breaks

The ILP reformulation via SOS1 yields the globally optimal discrete phase shifts for the single-user case, verified by branch-and-bound [s:028]. The successive refinement algorithm is guaranteed to converge to a locally optimal solution because the objective is non-decreasing over iterations and upper-bounded by a finite value involving $\lambda_{\max}(\bm{A})$ and $\sum_{n=1}^N |\hat{\bm{h}}_d(n)|$ [s:031]. The asymptotic scaling result (Proposition 1) holds under Rayleigh fading with $M=1$ and i.i.d. channels, where the quantization error becomes independent across elements as $N \to \infty$ [s:034][s:035]. However, for the multiuser case, the globally optimal solution requires exhaustive search over $L^N$ phase-shift combinations combined with MMSE precoding, with complexity $\mathcal{O}(L^N(I_{itr}(KM^2 + M^3) + K^3 + K^2M + KMN))$, which is exponential in $N$ and infeasible for large IRS [s:039]. The suboptimal ZF-based successive refinement requires $M \geq K$ (more AP antennas than users) to eliminate interference [s:040]. The direct quantization approach (relax-then-quantize) is shown to be ineffective for $b=1$ in multiuser scenarios with severe co-channel interference, making the proposed algorithms essential for practical low-resolution IRS deployment [s:020].
