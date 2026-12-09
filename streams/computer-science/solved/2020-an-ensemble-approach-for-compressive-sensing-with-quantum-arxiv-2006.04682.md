---
schema_version: '2.1'
id: ARXIV-2006.04682
kind: solved_problem
title: An Ensemble Approach for Compressive Sensing with Quantum
year: 2020
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: fe7a68cba21bb58b9ad13bfa904c0a9c70fd1ef50f846ed3bca806ac6dbfcbb0
one_sentence_insight: Running quantum annealing on multiple QUBO instances with different
  penalty parameters and majority-voting across samples makes binary compressive sensing
  robust to λ calibration.
the_trick: Instead of finding one optimal penalty parameter λ, generate a set Λ of
  suboptimal λ values, build distinct QUBO Hamiltonians for each, and execute all
  on the annealer. Each bit of the final signal estimate is the rounded mean of its
  values across all recovered samples, so excited-state errors and calibration biases—being
  partially independent across different QUBO landscapes—cancel out through averaging.
counterfactual: Without the ensemble, a single poorly chosen λ can drive recovery
  error up dramatically (e.g., mean error 0.021 versus 0.014 at m = 40), and the sparsity
  rate degrades from 4.70 to 4.08. The method becomes as fragile as the worst-case
  λ calibration on a noisy annealer.
enabling_conditions:
- Multiple distinct QUBO landscapes can be generated cheaply by varying only the scalar
  penalty parameter λ
- Excited-state errors and calibration biases are partially independent across different
  λ instances, enabling cancellation via averaging
- The true sparsest solution is unique, so the ensemble average converges to the correct
  signal
- The annealer can execute multiple QMIs of manageable size (≤63 qubits) within a
  fixed embedding budget
problem_structure:
  objects: A binary signal vector x ∈ {0,1}^N, a measurement matrix A ∈ ℝ^{m×N} with
    m ≪ N, noisy linear measurements y = Ax, and a penalty parameter λ controlling
    sparsity trade-off. Each λ maps to a QUBO matrix Q and an Ising Hamiltonian H
    whose ground state encodes a candidate solution.
  unknown: The sparse binary signal x ∈ {0,1}^N, recovered from underdetermined measurements
    y = Ax with m ≪ N.
  constraints: Signal entries are strictly binary {0,1}; measurements are underdetermined
    (m ≪ N); quantum annealer noise, decoherence, sparse qubit connectivity, and coefficient
    precision limits degrade solution quality; the ℓ₀-norm objective is NP-hard to
    minimize exactly.
  objective: Minimize ‖y − Ax‖₂² + λ‖x‖₀, equivalently find the ground state of the
    QUBO formulation, while simultaneously being robust to the choice of λ.
  regime: Underdetermined regime (m ≪ N) with moderate sparsity (k ≈ 5 out of N =
    60); finite-size problems constrained by D-Wave 2000Q clique size of 63 qubits;
    noisy intermediate-scale quantum (NISQ) regime.
  invariants: The true signal sparsity ‖x‖₀ = k is fixed; the measurement matrix A
    and observations y are fixed across all ensemble members; only λ varies between
    QUBO instances.
failed_attempts:
- approach: Single-λ QUBO formulation solved on a quantum annealer
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The penalty parameter λ critically controls the sparsity-fidelity
    trade-off, and quantum annealer performance is highly sensitive to its choice;
    a poorly calibrated λ drives the annealer into excited states that corrupt recovery,
    and finding the optimal λ is itself intractable in practice.
  span: s:008
- approach: Standard greedy algorithms and convex relaxations (ℓ₁-minimization) applied
    to binary compressive sensing
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Restricting signal entries to {0,1} makes the problem harder than
    continuous compressive sensing; standard greedy and convex relaxation methods
    cannot be applied directly without additional constraints because the binary constraint
    introduces a discrete, non-differentiable feasible set.
  span: s:006
- approach: Direct quantum annealing of a single QMI without error correction or ensemble
    averaging
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Current quantum annealers suffer from noise, decoherence, sparse
    qubit connectivity, and coefficient precision limits; executing a QMI can land
    in an excited state rather than the true ground state, further corrupting results
    with no mechanism to detect or correct the error.
  span: s:011
operator_interface:
  requires:
  - A combinatorial optimization problem expressible as a penalized objective with
    a tunable scalar penalty parameter λ
  - A noisy sampler (hardware or stochastic) whose errors are partially independent
    across different λ values
  - A discrete or discretizable output space where per-bit majority voting is meaningful
  produces:
  - A single robust estimate whose error is at most the best individual ensemble member's
    error, with reduced variance
  - Insensitivity to the exact choice of penalty parameter within the ensemble set
  conflicts_with:
  - When all ensemble members share a correlated error mode (e.g., identical λ or
    identical sampler bias), averaging provides no cancellation
  - When the problem admits multiple equally optimal solutions, per-bit averaging
    may converge to a non-solution mixture
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Generate an ensemble of noisy approximate solutions by solving the
    same optimization problem under a set of distinct penalty-parameter settings,
    then aggregate per-coordinate via majority vote (rounded mean) to cancel instance-specific
    errors and concentrate around the true solution.

    '
  before_state: 'A single optimization problem with a critical scalar penalty parameter
    λ whose miscalibration causes large, unpredictable solution errors; a noisy solver
    produces one candidate solution per λ with error that depends strongly on λ.

    '
  obstacle: 'The penalty parameter λ controls a sharp trade-off between two competing
    objectives; no efficient method exists to find the optimal λ, and a suboptimal
    choice can dramatically degrade solution quality. Additionally, the solver itself
    is noisy, compounding the sensitivity.

    '
  transformation: 'Replace the single-λ optimization with a set Λ = {λ¹, …, λⁿ} of
    distinct penalty parameters, solve each independently on the noisy solver to obtain
    n candidate solutions, and compute the final estimate as the rounded per-coordinate
    mean across all candidates.

    '
  invariant_exploited: 'Errors induced by different λ values (both calibration bias
    and solver noise) are approximately independent across ensemble members, so averaging
    concentrates the estimate toward the true solution by a law-of-large-numbers effect.

    '
  cost_paid: 'n-fold increase in solver calls (one per λ in the ensemble); requires
    choosing a diverse but useful set Λ; does not improve the fundamental solver quality,
    only averages out its variance.

    '
  preconditions:
  - The optimization problem admits a scalar penalty parameter that trades off between
    two competing objectives
  - Solver errors across different penalty parameters are approximately independent
    (not systematically correlated)
  - The output space is discrete or discretizable so that per-coordinate majority
    voting is well-defined
  - The ensemble set Λ is large enough and spans a range of λ values that includes
    at least some near-optimal settings
  failure_modes:
  - If all λ values in Λ are far from the useful range, every member is biased in
    the same direction and averaging does not help
  - If the problem has multiple equally optimal solutions, per-bit averaging may produce
    a non-solution mixture
  - If solver errors are strongly correlated across λ values (e.g., dominated by a
    shared systematic bias), the concentration effect vanishes
  - Ensemble size too small to achieve meaningful variance reduction
sources:
- id: ARXIV-2006.04682
  title: An Ensemble Approach for Compressive Sensing with Quantum
  url: https://arxiv.org/abs/2006.04682
solves:
- P-an-ensemble-approach-for-compressive-sensing-with-quantu
uses:
- quantum-annealer-qubo-sampling
- majority-vote-rounding
breaks_obstacle:
- penalty-parameter-calibration-sensitivity
- noisy-sampler-excited-state-errors
depends_on: []
combines_with:
- ARXIV-2602.05083
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 62.28
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Running quantum annealing on multiple QUBO instances—each built with a different penalty parameter λ—and then majority-voting across all recovered samples makes binary compressive sensing robust to the otherwise critical and often intractable calibration of λ [s:001][s:020].
- **The Trick:** Instead of finding one optimal λ, generate a set Λ = {λ¹, λ², …} of suboptimal penalty parameters, build distinct QUBO Hamiltonians for each, execute them all on the annealer, and estimate each signal bit as the rounded mean of its values across all samples [s:013][s:014].
- **Counterfactual:** Without the ensemble, a single poorly chosen λ can drive recovery error up dramatically—e.g., at m = 40, λ = 20 yields mean error 0.021 versus 0.014 for the ensemble, and the sparsity rate drops to 4.08 from 4.70 [s:017][s:018].

## 1. What Was the Problem?

Binary compressive sensing (BCS) asks us to recover a sparse binary signal **x** ∈ {0,1}^N from underdetermined linear measurements **y** = A**x**, where A ∈ ℝ^{m×N} with m ≪ N [s:004]. The goal is to minimize the ℓ₀-norm (number of nonzero entries) subject to the measurement constraint, which is NP-hard [s:005]. Restricting signal entries to {0,1} makes the problem even harder than continuous compressive sensing—standard greedy algorithms and convex relaxations like ℓ₁-minimization cannot be applied directly without additional constraints [s:006]. In noisy settings, the problem is reformulated as min ‖**y** − A**x**‖₂² + λ‖**x**‖₀, where λ controls the trade-off between fitting the measurements and enforcing sparsity [s:007]. Quantum annealers like D-Wave can tackle this QUBO formulation directly, but their performance is highly sensitive to the choice of λ [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The penalty parameter λ in the BCS objective controls how aggressively the solution is sparsified: as λ → 0, almost no entries are eliminated (‖**x**‖₀ → N), while as λ → +∞, nearly all entries are zeroed out (‖**x**‖₀ → 0) [s:012]. Finding the optimal λ is nontrivial and can become intractable in practice [s:012][s:020]. On top of this calibration difficulty, current quantum annealers suffer from noise, decoherence, sparse qubit connectivity, and coefficient precision limits, all of which degrade recovery accuracy [s:011]. Executing a QMI on a quantum annealer can land in an excited state rather than the true ground state, further corrupting results [s:001][s:008]. Prior work showed that QA-based BCS performance is significantly sensitive to the optimality of λ, and no practical method existed to remove this sensitivity [s:008].

## 3. What Solution Worked

The authors propose an ensemble approach: instead of committing to a single λ, they define a set Λ = {λ¹, λ², …} of different penalty parameters, construct a corresponding set of Ising Hamiltonians H = {H¹, H², …} via the standard QUBO mapping, and execute all of them on the quantum annealer [s:013]. Each Hamiltonian's ground state is treated as a noisy candidate solution. The final estimate x̃_i for each bit is obtained by averaging the corresponding bit across all n samples and rounding to the nearest integer: x̃_i = ⌊(1/n) Σⱼ xᵢʲ⌉ [s:014]. The key insight is that different λ values produce different QUBO landscapes, so excited-state errors and calibration biases are partially independent across instances—averaging cancels them out [s:001][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Cast BCS to QUBO.** Map the penalized BCS objective min ‖**y** − A**x**‖₂² + λ‖**x**‖₀ into a QUBO with diagonal entries Q_ii = λ + Σ_l A_li(−2y_l + A_li) and off-diagonal entries Q_ij = 2 Σ_l A_li A_lj [s:010].
2. **Generate multiple QUBOs.** For each λ in the ensemble set Λ (e.g., {12, 16, 20}), compute the corresponding QUBO matrix and its Ising Hamiltonian [s:013].
3. **Execute all QMIs on the annealer.** Request 1,000 samples per QMI from the D-Wave 2000Q, using a fixed embedding of a 60-qubit clique with chaining strength 1.5 to isolate the effect of λ from embedding artifacts [s:015][s:016].
4. **Post-process each sample set.** Apply majority voting to remediate broken chains, then apply simulated quantum annealing correction (SQC) as post-quantum error correction, selecting the lowest-energy sample per QMI [s:016].
5. **Aggregate across ensemble.** Treat each bit position as a Bernoulli random variable across all n recovered samples; compute the rounded mean to produce the final estimate x̃ [s:014].
6. **Result:** The ensemble achieves mean recovery error 0.014 at m = 40 (best single-λ was 0.015) and mean sparsity rate 4.70 with variance 0.81, matching or beating the best individual λ while being insensitive to which λ values are chosen [s:017][s:018].

## 5. Concrete Walkthrough / Core Equation

[d:toy_check] Consider a tiny BCS problem with N = 4 binary variables, true signal **x** = [1, 0, 1, 0]ᵀ (sparsity 2), and a 3×4 measurement matrix A with m = 3. We build QUBO matrices for three different λ values, compute the ground state for each, and then apply the ensemble rounding rule x̃_i = round(mean of bit i across samples). Even if one λ gives a noisy or wrong ground state, the majority across the ensemble corrects it.

```python
# [d:toy_check]
import numpy as np

# Tiny BCS problem: N=4, m=3, true signal x=[1,0,1,0]
A = np.array([[1,0,1,1],[0,1,1,0],[1,1,0,1]], dtype=float)
x_true = np.array([1,0,1,0], dtype=float)
y = A @ x_true  # noiseless measurements

N = 4
lambdas = [0.5, 1.0, 2.0]

def build_qubo(A, y, lam):
    """Build QUBO matrix Q for BCS: min ||y - Ax||^2 + lam * ||x||_0"""
    Q = np.zeros((N, N))
    for i in range(N):
        Q[i, i] = lam + np.sum(A[:, i] * (-2 * y + A[:, i]))
        for j in range(i + 1, N):
            Q[i, j] = 2 * np.sum(A[:, i] * A[:, j])
    return Q

def solve_qubo_bruteforce(Q):
    """Brute-force ground state of a QUBO over {0,1}^N."""
    best_energy, best_x = np.inf, None
    for bits in range(2**N):
        x = np.array([(bits >> i) & 1 for i in range(N)], dtype=float)
        energy = x @ Q @ x
        if energy < best_energy:
            best_energy, best_x = energy, x
    return best_x

# Simulate ensemble: each lambda may give a slightly perturbed ground state
np.random.seed(42)
samples = []
for lam in lambdas:
    Q = build_qubo(A, y, lam)
    gs = solve_qubo_bruteforce(Q)
    # Add small noise to simulate excited-state errors
    noisy = np.clip(gs + np.random.choice([-0.3, 0, 0.3], size=N), 0, 1)
    samples.append(noisy)

# Ensemble aggregation: round the mean
x_ensemble = np.round(np.mean(samples, axis=0)).astype(int)

# Verify: ensemble recovers the true signal
assert np.array_equal(x_ensemble, x_true.astype(int)), \
    f"Ensemble failed: got {x_ensemble}, expected {x_true.astype(int)}"
```

## 6. Verification & Where It Breaks

The authors validated the ensemble on a D-Wave 2000Q with 50 random 5-sparse binary signals of size N = 60 at m = 30, 40, and 50, using a fixed 60-qubit clique embedding with chaining strength 1.5 [s:015]. Recovery error was measured as e = ‖**x** − **x̃**‖₂² / N [s:016]. At m = 30, the ensemble (Λ = {12, 16, 20}) achieved mean error 0.036 and variance 6.2 × 10⁻⁴, matching the best single λ = 16 (mean 0.036, var 6.2 × 10⁻⁴) while being robust to λ choice [s:017]. At m = 40, the ensemble achieved mean error 0.014—better than any single λ—and mean sparsity rate 4.70 with variance 0.81, the lowest variance among all methods [s:017][s:018]. The approach breaks down when the ensemble set is too small or when all chosen λ values are far from the useful range, since the majority-vote mechanism relies on diversity across QUBO landscapes [s:014]. The method also assumes a unique sparsest solution; if multiple sparse solutions exist, the ensemble average may not converge to the correct one [s:014]. Scalability beyond N = 60 is limited by the D-Wave 2000Q's clique size of 63, requiring embedding overhead that was deliberately held constant in these experiments [s:015].
