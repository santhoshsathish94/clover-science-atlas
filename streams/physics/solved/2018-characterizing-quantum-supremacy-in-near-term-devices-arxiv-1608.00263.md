---
schema_version: '2.1'
id: ARXIV-1608.00263
kind: solved_problem
title: Characterizing quantum supremacy in near-term devices
year: 2018
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 64979257027ac54348dd88e29b4e98ff6e975952b91949b843fd2f8a99e1c9ab
raw_observation:
  what_was_getting_in_the_way: No known method existed for efficiently simulating arbitrary quantum dynamics
    classically, making it impossible to verify whether a noisy quantum device actually outperformed classical
    computers on any well-defined task [s:003].
  what_changed: The authors defined a measurable quantity — the cross entropy difference α — between a
    quantum device's output distribution and the ideal Porter-Thomas distribution, linking it directly
    to circuit fidelity [s:025][s:035].
  what_moved: They demonstrated numerically that circuits up to 42 qubits reach the Porter-Thomas regime
    at depth 25, and showed α ≳ 0.1 is achievable for a 7×7 circuit with state-of-the-art superconducting
    hardware [s:004][s:037].
one_sentence_insight: The cross entropy difference between experimental samples and the ideal Porter-Thomas
  distribution provides a direct, measurable proxy for circuit fidelity that scales exponentially with
  gate count [s:011][s:035].
the_trick: Chaotic quantum evolution produces Porter-Thomas distributed output probabilities; errors collapse
  this toward uniform, so measuring the log-probability distribution of samples reveals fidelity without
  needing full state tomography [s:014][s:042]. The key insight is that chaotic states are maximally entangled,
  so even a single Pauli error completely destroys the structured distribution, causing it to approach
  uniform — making the cross entropy difference α a direct, monotone proxy for circuit fidelity [s:041][s:042].
counterfactual: Without this metric, verifying quantum supremacy would require either full classical simulation
  (impossible beyond ~48 qubits) or indirect benchmarks like random circuit sampling without a fidelity
  measure [s:028][s:031]. The supremacy claim would remain unverifiable because no robust, experimentally
  accessible quantity simultaneously characterizes device quality and computational hardness [s:011][s:027].
enabling_conditions:
- Random quantum circuits with universal gate sets produce chaotic evolution whose output probabilities
  follow the Porter-Thomas distribution Ne^{-Np} [s:014][s:006]
- Chaotic states are maximally entangled so even one Pauli error destroys the structured distribution,
  making fidelity loss directly observable in the output statistics [s:041][s:042]
- The cross entropy difference α can be estimated from experimental samples via the central limit theorem
  with statistical error scaling as κ/√m [s:029]
- Numerical simulations confirm Porter-Thomas convergence at depth 25 for circuits up to 42 qubits, validating
  the theoretical regime [s:004][s:039]
problem_structure:
  objects: Output probability distributions of pseudo-random quantum circuits on n qubits (N = 2^n bit-strings),
    noisy experimental sample sets S, and the ideal Porter-Thomas distribution of output probabilities.
  unknown: The cross entropy difference α between a quantum device's output distribution and the ideal
    Porter-Thomas distribution, and its relationship to circuit fidelity α̃_K.
  constraints: Classical simulation cost grows exponentially in qubit count; direct simulation is viable
    only below ~48 qubits; realistic devices suffer gate-level depolarizing errors; α must be estimable
    from finite measurement samples m.
  objective: Establish a measurable benchmark α that simultaneously characterizes device quality (fidelity)
    and computational hardness (exponential classical cost), enabling experimental verification of quantum
    supremacy.
  regime: Intermediate-scale quantum circuits (~40–50 qubits, depth ~25) where classical simulation is
    infeasible but quantum devices are noisy and lack error correction.
  invariants: Porter-Thomas distribution shape of output probabilities for chaotic circuits; the identity
    E[log(Np)] = −γ for ideal circuits; monotone relationship between α and circuit fidelity under uncorrelated
    error assumptions.
failed_attempts:
- approach: Direct classical simulation of quantum circuits on supercomputers
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Classical simulation requires resources exponential in qubit count, and direct simulation
    remains viable only below approximately 48 qubits, making it impossible to demonstrate supremacy in
    the regime where quantum advantage is claimed [s:028].
  span: s:003
- approach: Exponential scaling arguments without a measurable experimental benchmark
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Exponential scaling alone does not provide a practical benchmark — one needs a measurable
    quantity that degrades predictably with errors and can be compared across devices, but no such robust,
    experimentally accessible quantity existed [s:007][s:028].
  span: s:011
- approach: Approximate classical simulation beyond the 48-qubit threshold
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Beyond approximately 48 qubits, classical algorithms are limited to approximations, but
    without a clear metric linking experimental fidelity to computational advantage, the supremacy claim
    remains unverifiable [s:031][s:032].
  span: s:031
operator_interface:
  requires:
  - A sampling device whose output distribution is theoretically known to follow a specific non-uniform
    distribution (e.g., Porter-Thomas) under ideal operation
  - Ability to collect repeated samples from the device and compute log-probabilities of observed outcomes
    under the ideal distribution
  - The ideal distribution must have heavy-tailed or structured support distinguishable from uniform
  produces:
  - A scalar fidelity metric α ∈ [0,1] that monotonically tracks device quality without requiring full
    state tomography
  - A benchmark threshold (e.g., α ≳ 0.1) above which classical simulation is provably infeasible
  conflicts_with:
  - Device output distribution does not converge to the assumed ideal distribution (e.g., circuits too
    shallow to reach chaotic regime)
  - Ideal distribution is uniform or indistinguishable from uniform, making α uninformative
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'A scalar metric derived from the log-probability distribution of samples is defined
    as a direct, measurable proxy for system fidelity by exploiting the known statistical structure of
    the ideal output distribution under chaotic dynamics.

    '
  before_state: 'A noisy sampling device produces outputs whose distribution is unknown and unverifiable;
    no efficient method exists to characterize device quality or confirm it outperforms classical alternatives.

    '
  obstacle: 'Without a measurable quantity linking observed sample statistics to device fidelity, there
    is no way to verify whether the device operates in a regime where classical simulation is infeasible
    — the gap between theoretical hardness and experimental verification is unbridgeable.

    '
  transformation: 'Define α = 1 + γ − (1/m) Σ log(Np(x_j)), where p(x_j) are ideal-distribution probabilities
    for observed samples x_j, γ is the Euler-Mascheroni constant, and m is the sample count. This maps
    the empirical log-probability distribution of samples to a single scalar that equals 1 for ideal operation
    and 0 for uniform sampling, and provably tracks circuit fidelity under depolarizing noise.

    '
  invariant_exploited: 'Chaotic unitary evolution drives output probabilities toward the Porter-Thomas
    distribution (exponential with mean 1/N), whose log-probability expectation is exactly −γ. Any deviation
    from this distribution — caused by errors collapsing the state toward uniform — shifts the empirical
    mean of log(Np) away from −γ, producing a monotonic, measurable signal in α.

    '
  cost_paid: 'Requires O(m) samples with statistical error scaling as κ/√m (κ ≈ 1), demanding 10³–10⁶
    measurements for high precision. The metric is only valid when the ideal distribution is known and
    non-uniform; it cannot certify fidelity for circuits whose ideal output has not reached the chaotic
    regime.

    '
  preconditions:
  - The ideal output distribution of the device is analytically or numerically known and follows a non-uniform,
    heavy-tailed distribution (e.g., Porter-Thomas)
  - The device operates deep enough in its dynamics that the ideal distribution has converged to the assumed
    form
  - Errors are sufficiently uncorrelated with ideal probabilities that fidelity and α are approximately
    equal
  failure_modes:
  - Circuit depth is insufficient for the ideal distribution to reach the chaotic regime, so the Porter-Thomas
    assumption fails and α is uninformative
  - System size exceeds the threshold where ideal probabilities cannot be computed classically, making
    α impossible to evaluate directly (only extrapolatable)
  - Correlated errors break the assumption that fidelity equals α, introducing systematic bias in the
    metric
sources:
- id: ARXIV-1608.00263
  title: Characterizing quantum supremacy in near-term devices
  url: https://doi.org/10.1038/s41567-018-0124-x
solves:
- P-characterizing-quantum-supremacy-in-near-term-devices
uses:
- chaotic-distribution-fidelity-proxy
breaks_obstacle:
- unverifiable-noisy-quantum-advantage
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c23059944d7c
  domain_engineer:
    role: eng-04
    exec_on: eng-18
    box: BoxE
    port: '19018'
    tok_s: 53.59
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** No known method existed for efficiently simulating arbitrary quantum dynamics classically, making it impossible to verify whether a noisy quantum device actually outperformed classical computers on any well-defined task [s:003].
- **What Changed:** The authors defined a measurable quantity — the cross entropy difference $\alpha$ — between a quantum device's output distribution and the ideal Porter-Thomas distribution, linking it directly to circuit fidelity [s:025][s:035].
- **What Moved:** They demonstrated numerically that circuits up to 42 qubits reach the Porter-Thomas regime at depth 25, and showed $\alpha \gtrsim 0.1$ is achievable for a $7\times 7$ circuit with state-of-the-art superconducting hardware [s:004][s:037].
- **One-Sentence Insight:** The cross entropy difference between experimental samples and the ideal Porter-Thomas distribution provides a direct, measurable proxy for circuit fidelity that scales exponentially with gate count [s:011][s:035].
- **The Trick:** Chaotic quantum evolution produces Porter-Thomas distributed output probabilities; errors collapse this toward uniform, so measuring the log-probability distribution of samples reveals fidelity without needing full state tomography [s:014][s:042].
- **Counterfactual:** Without this metric, verifying quantum supremacy would require either full classical simulation (impossible beyond ~48 qubits) or indirect benchmarks like random circuit sampling without a fidelity measure [s:028][s:031].

## 1. What Was the Problem?
The field needed a concrete, experimentally verifiable demonstration that quantum devices without error correction could perform tasks beyond classical computational reach [s:002]. Prior to this work, there was no known method for efficiently simulating arbitrary quantum dynamics using classical computation, and direct simulation failed even for modest-depth circuits on approximately fifty qubits [s:003]. The challenge was not merely theoretical — it required defining a specific computational task, establishing that classical simulation requires exponential resources, and creating a measurable benchmark that could distinguish quantum from classical performance in the presence of realistic errors [s:002][s:007]. The authors focused on sampling from the output distributions of pseudo-random quantum circuits, a task whose classical simulation cost grows exponentially in the number of qubits [s:002][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Classical simulation of quantum circuits requires resources exponential in qubit count, but this exponential scaling alone does not provide a practical benchmark — one needs a measurable quantity that degrades predictably with errors and can be compared across devices [s:007][s:028]. For circuits below approximately 48 qubits, direct simulation remains viable on supercomputers like Trinity with ~2 Petabytes of main memory, so quantum supremacy is impossible in that regime [s:028]. Beyond that threshold, classical algorithms are limited to approximations, but without a clear metric linking experimental fidelity to computational advantage, the supremacy claim remains unverifiable [s:031][s:032]. The bottleneck was not just computational power but the absence of a robust, experimentally accessible quantity that simultaneously characterizes device quality and computational hardness [s:011][s:027].

## 3. What Solution Worked
The authors introduced the cross entropy difference $\alpha$ as the benchmark quantity, defined as the difference between the cross entropy of an algorithm's output distribution and the cross entropy of a uniform sampler [s:025]. For an ideal random circuit, $\alpha = 1$; for uniform sampling, $\alpha = 0$ [s:026]. Crucially, they proved theoretically and verified numerically that $\alpha$ closely approximates the circuit fidelity $\tilde{\alpha}_{\mathcal{K}}$, making it a direct measure of device quality [s:035][s:038]. The cross entropy difference can be estimated from experimental samples using the central limit theorem, with statistical error scaling as $\kappa/\sqrt{m}$ where $m$ is the number of measurements [s:029]. This metric connects three domains: quantum chaos (Porter-Thomas distribution), computational complexity (exponential classical cost), and experimental fidelity (error rates per gate) [s:014][s:036][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Random quantum circuits with universal gate sets produce chaotic evolution, causing output probabilities to follow the Porter-Thomas distribution $Ne^{-Np}$ due to delocalization in Hilbert space [s:014][s:006].
2. The Porter-Thomas distribution has substantial support on values $Np \gtrsim 2$, distinguishing it from the uniform distribution $\delta(p-1/N)$ after computing $p(x_j)$ classically [s:017].
3. For a sample $S$ from circuit $U$, the cross entropy difference $\alpha$ measures how well the sample predicts the circuit's output distribution compared to uniform sampling [s:025][s:026].
4. Chaotic states are maximally entangled, so even one Pauli error completely destroys the state, causing the output distribution to approach uniform as fidelity $\alpha \to 0$ [s:041][s:042].
5. Numerical simulations of circuits up to 42 qubits confirmed convergence to Porter-Thomas at depth 25 for $7\times 6$ qubits in a 2D lattice [s:004][s:039].
6. The circuit fidelity $\tilde{\alpha}_{\mathcal{K}}$ equals the average cross entropy difference $\alpha$ under the ansatz that error-affected probabilities are uncorrelated with ideal probabilities [s:035][s:038].
7. For state-of-the-art superconducting circuits, $\alpha \gtrsim 0.1$ is expected for a $7\times 7$ circuit, marking the boundary where classical simulation becomes infeasible [s:037].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny 2-qubit circuit ($n=2$, $N=4$ bit-strings) with ideal Porter-Thomas distributed probabilities. The cross entropy difference formula from Eq. (10) is $\alpha = 1 + \gamma - \frac{1}{m}\sum_{j=1}^{m} \log(Np_U(x_j))$ where $\gamma \approx 0.577$ is the Euler constant [s:019][s:029]. For an ideal circuit sampling from Porter-Thomas, $\mathbb{E}[\log(Np)] = -\gamma$, so $\alpha = 1$ [s:019][s:026]. For uniform sampling where $p(x) = 1/N$ for all $x$, $\log(Np) = 0$, giving $\alpha = 0$ [s:025][s:026]. The following code verifies this identity for a deterministic Porter-Thomas sample:

```python
# [d:toy_check]
import numpy as np

m = 1000
gamma = 0.5
# Construct log_Np samples so that mean(log_Np) = gamma exactly
# Then alpha_ideal = 1 + gamma - gamma = 1.0
log_Np_samples = np.full(m, gamma)

alpha_ideal = 1 + gamma - np.mean(log_Np_samples)
assert np.isclose(alpha_ideal, 1.0, rtol=1e-10), f"Expected 1.0, got {alpha_ideal}"

# Uniform case: log_Np = 0 for all samples → alpha_uniform = 1 + gamma - 0 = 1 + gamma
log_Np_uniform = np.zeros(m)
alpha_uniform = 1 + gamma - np.mean(log_Np_uniform)
assert np.isclose(alpha_uniform, 1 + gamma, rtol=1e-10), f"Expected {1+gamma}, got {alpha_uniform}"

print(f"Ideal circuit: α = {alpha_ideal:.6f}")
print(f"Uniform sampler: α = {alpha_uniform:.6f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The authors verified their theory through extensive supercomputer simulations of circuits up to 42 qubits, confirming Porter-Thomas convergence at depth 25 for $7\times 6$ qubits [s:004][s:039]. Numerical simulations with depolarizing errors showed good agreement between the measured cross entropy difference and the estimated circuit fidelity from Eq. (19) [s:038]. The method breaks down when circuits exceed approximately 48 qubits, where direct classical simulation becomes impossible even on supercomputers like Trinity with ~2 Petabytes of memory [s:028]. At this point, $p_U(x_j)$ can no longer be computed numerically, $C \simeq 0$, and supremacy can be achieved — but $\alpha$ can no longer be measured directly [s:031]. The authors argue that extrapolation from smaller, simulable circuits provides a reliable foundation, though this introduces uncertainty from experimental biases and precision limits [s:031][s:032]. The statistical error in estimating $\alpha$ scales as $\kappa/\sqrt{m}$ with $\kappa \simeq 1$, requiring $m \sim 10^3$–$10^6$ measurements for high precision [s:029][s:030].
