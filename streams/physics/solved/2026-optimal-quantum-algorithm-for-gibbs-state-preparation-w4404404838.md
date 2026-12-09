---
schema_version: '2.1'
id: W4404404838
kind: solved_problem
title: Optimal Quantum Algorithm for Gibbs State Preparation
year: 2026
streams:
- physics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 4a158e23477a69a0f83c59b96a9f5cd715f2381ef26ed2bc880bb894debad82e
raw_observation:
  what_was_getting_in_the_way: Prior quantum Gibbs-state algorithms for general non-commuting Hamiltonians
    only guaranteed convergence in exponential time, and polynomial-time algorithms were restricted to
    1D systems or commuting Hamiltonians [s:005].
  what_changed: The authors proved that a specific dissipative Lindbladian evolution reaches the Gibbs
    state in time scaling logarithmically with system size at high enough temperatures, for Hamiltonians
    satisfying the Lieb-Robinson bound including long-range systems [s:002].
  what_moved: The mixing time bound shifted from exponential in system size to logarithmic scaling, with
    the key condition being the existence of a constant 0 < κ < λ independent of n guaranteeing decay
    of the oscillator norm [s:004].
one_sentence_insight: Rapid mixing of a quantum dissipative Lindbladian at high temperature follows from
  proving a local condition on oscillator norm decay using Lieb-Robinson bounds, even for non-commuting
  Hamiltonians [s:004].
the_trick: Generalize the classical Dobrushin-style local conditions for oscillator norm decay to the
  non-commuting regime by bounding commutators between local Lindbladian terms via Lieb-Robinson bounds,
  yielding a constant κ < λ independent of system size [s:004]. The key mechanism is spatial truncation
  of the Lindbladian to radius-r balls, showing the approximation error ζ(r) decays exponentially in r,
  which controls the triple-sum overheads that define κ [s:012].
counterfactual: Without the Lieb-Robinson bound to control long-range operator spreading, the triple-sum
  overheads in defining κ would not converge, and the mixing time bound would remain exponential in system
  size [s:005].
enabling_conditions:
- Hamiltonian satisfies Lieb-Robinson bounds (including long-range with interaction decay ν > 4D + 2)
  [s:005]
- High enough temperature (small β) so that constants η(β) and Δ(r) remain controlled [s:014]
- Existence of constants κ < λ independent of system size n for oscillator norm decay [s:004]
- Jump operators built from Pauli matrices filtered by rapidly decaying functions ensuring quasi-locality
  [s:003]
problem_structure:
  objects: Gibbs state σ = e^{-βH}/Z of a quantum many-body spin system on a D-dimensional lattice of
    size n = |Λ| = (L+1)^D, evolved under a Lindbladian generator L^(β) with quasi-local jump operators
    [s:003].
  unknown: The mixing time of the Lindbladian evolution to reach the Gibbs state, specifically whether
    the oscillator norm |||X_t||| decays exponentially with a rate independent of system size n [s:004].
  constraints: Hamiltonian terms are non-commuting on a lattice; interaction decay must satisfy ν > 4D
    + 2 for long-range systems; temperature must be high enough (small β) for constants to remain controlled
    [s:005][s:014].
  objective: Prove that the trace distance |||ρ_t − σ|||_1 ≤ 4n e^{-(λ−κ)t} decays rapidly, giving logarithmic
    mixing time in system size n [s:004].
  regime: High-temperature regime (small β) on D-dimensional lattices with short- or long-range interactions
    satisfying Lieb-Robinson bounds; system size n → ∞ [s:005][s:014].
  invariants: The Gibbs state σ is the unique fixed point of the Lindbladian; the oscillator norm decay
    rate (λ − κ) must remain positive and independent of n throughout evolution [s:004].
failed_attempts:
- approach: Quantum Gibbs sampling algorithms for general Hamiltonians with exponential convergence guarantees
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These algorithms only guaranteed convergence in exponential time for general Hamiltonians,
    making them infeasible for large systems [s:005].
  span: s:005
- approach: Polynomial-time algorithms restricted to 1D systems or commuting Hamiltonians
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Polynomial-time algorithms existed but were constrained to 1D systems or commuting Hamiltonians
    where simpler mathematical structure allowed analysis, leaving general non-commuting lattice Hamiltonians
    unsolved [s:005].
  span: s:005
- approach: Classical Dobrushin-style oscillator norm decay conditions applied naively to non-commuting
    regime
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The classical analogue of the oscillator norm decay condition had been studied for Markov
    chains and extended to commuting Hamiltonians, but generalizing to the non-commuting regime required
    new techniques because inter-site commutators could not be controlled without Lieb-Robinson bounds
    [s:004].
  span: s:004
- approach: Variational approaches and quantum Markov state methods for thermalization
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Some approaches focused on modelling aspects of thermalization or resorted to variational
    approaches and quantum Markov states, but none achieved polynomial runtime for general non-commuting
    Hamiltonians on lattices [s:005].
  span: s:005
operator_interface:
  requires:
  - A many-body system whose local interaction terms satisfy a Lieb-Robinson bound with decay exponent
    nu > 4D + 2
  - A spectral gap lambda > 0 for the local (single-site) dissipative generator
  - Inverse temperature beta small enough (high temperature) so that inter-site coupling constants kappa
    remain below lambda
  produces:
  - Exponential convergence of the oscillator norm at rate (lambda - kappa) independent of system size
    n
  - Logarithmic mixing time in system size for preparing the target thermal state
  conflicts_with:
  - Low-temperature regime where beta is large enough that kappa >= lambda, destroying the contraction
    condition
  - Systems whose interaction decay exponent nu <= 4D + 2, where triple-sum overheads in kappa diverge
operator_card:
  operator_class: fixed_point_or_contraction
  abstract_form: 'A global relaxation process is proven to converge exponentially to a fixed point by
    decomposing the generator into local pieces, bounding inter-site commutator contributions via a locality
    bound, and showing the total perturbation kappa remains strictly below the local spectral gap lambda,
    yielding a contraction in an appropriate norm.

    '
  before_state: 'A many-body dissipative dynamical system whose global mixing time is unknown and potentially
    exponential in system size, with local decay rate lambda but uncontrolled inter-site coupling.

    '
  obstacle: 'Inter-site coupling terms accumulate over the lattice such that the total perturbation to
    the local decay rate could exceed lambda, destroying any uniform contraction and leaving only exponential-in-system-size
    mixing bounds.

    '
  transformation: 'Truncate the generator to radius-r spatial balls, bound the truncation error zeta(r)
    with exponentially decaying tails via a locality (Lieb-Robinson-type) bound, then sum the resulting
    commutator contributions over all site pairs to show the total inter-site coupling kappa satisfies
    kappa < lambda uniformly in system size, establishing a contraction in the oscillator norm at rate
    (lambda - kappa).

    '
  invariant_exploited: 'The locality bound on operator spreading: commutators between spatially separated
    local generator terms decay exponentially with separation distance, ensuring that the triple-sum defining
    kappa converges to a finite constant independent of system size.

    '
  cost_paid: 'The interaction decay exponent must satisfy nu > 4D + 2 (stricter than the nu > 2D required
    by the locality bound alone) due to triple-sum overheads in bounding kappa; additionally, the result
    is restricted to the high-temperature regime where beta-dependent constants remain small enough to
    maintain kappa < lambda.

    '
  preconditions:
  - Local generator has a spectral gap lambda > 0 for each single-site subsystem
  - Inter-site interactions satisfy a locality bound with sufficiently fast decay (nu > 4D + 2)
  - Inverse temperature beta is small enough that inter-site coupling constants kappa remain strictly
    below lambda
  failure_modes:
  - At low temperature (large beta), inter-site coupling constants grow until kappa >= lambda, destroying
    the contraction and reverting to exponential mixing
  - For interaction decay exponents nu in (2D, 4D+2], the locality bound holds but the triple-sum defining
    kappa diverges, preventing uniform control
  - If the local spectral gap lambda vanishes or becomes system-size dependent, the contraction rate (lambda
    - kappa) is no longer uniform in n
sources:
- id: W4404404838
  title: Optimal Quantum Algorithm for Gibbs State Preparation
  url: https://doi.org/10.1103/lhht-svmn
solves:
- P-optimal-quantum-algorithm-for-gibbs-state-preparation
uses:
- local-operator-norm-decay-via-lieb-robinson
- dissipative-lindbladian-relaxation
breaks_obstacle:
- exponential-mixing-time-noncommuting-hamiltonian
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6443d52c2035
  domain_engineer:
    role: eng-04
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 56.09
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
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
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Prior quantum Gibbs-state algorithms for general (non-commuting) Hamiltonians only guaranteed convergence in exponential time, and polynomial-time algorithms were constrained to 1D systems or commuting Hamiltonians [s:005].
- **What Changed:** The authors proved that a specific dissipative Lindbladian evolution—previously shown to be efficiently implementable on a quantum computer—reaches the Gibbs state in time scaling logarithmically with system size at high enough temperatures, for Hamiltonians satisfying the Lieb-Robinson bound including long-range systems [s:002].
- **What Moved:** The mixing time bound shifted from exponential in system size to logarithmic scaling, with the key condition being the existence of a constant $0 < \kappa < \lambda$ independent of $n$ guaranteeing decay of the oscillator norm [s:004].
- **One-Sentence Insight:** Rapid mixing of a quantum dissipative Lindbladian at high temperature follows from proving a local condition on oscillator norm decay using Lieb-Robinson bounds, even for non-commuting Hamiltonians [s:004].
- **The Trick:** Generalize the classical Dobrushin-style local conditions for oscillator norm decay to the non-commuting regime by bounding commutators between local Lindbladian terms via Lieb-Robinson bounds, yielding a constant $\kappa < \lambda$ independent of system size [s:004].
- **Counterfactual:** Without the Lieb-Robinson bound to control long-range operator spreading, the triple-sum overheads in defining $\kappa$ would not converge, and the mixing time bound would remain exponential in system size [s:005].

## 1. What Was the Problem?
The problem is preparing Gibbs states $\sigma = e^{-\beta H}/Z$ of quantum many-body systems on a quantum computer efficiently. Given a Hamiltonian $H$ over a $D$-dimensional lattice of spin systems with system size $n = |\Lambda| = (L+1)^D$, one wants to prepare the thermal state at inverse temperature $\beta$ in time polynomial (ideally logarithmic) in $n$ [s:003]. This is fundamentally important for understanding thermalization of open quantum many-body systems and for quantum simulation of thermal properties [s:002]. Prior to this work, quantum algorithms for general Hamiltonians only guaranteed exponential convergence time, while polynomial-time algorithms were restricted to 1D systems or commuting Hamiltonians [s:005]. The challenge is that most physical Hamiltonians involve non-commuting terms on a lattice, making the Gibbs state preparation problem both theoretically and practically hard [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous quantum Gibbs sampling algorithms for general Hamiltonians only guaranteed convergence in exponential time [s:005]. Polynomial-time algorithms were constrained to 1D systems or commuting Hamiltonians, where the mathematical structure allows simpler analysis [s:005]. Some approaches focused on modelling aspects of thermalization, others resorted to variational approaches or quantum Markov states, but none achieved polynomial runtime for general non-commuting Hamiltonians on lattices [s:005]. The classical analogue of the oscillator norm decay condition had been studied for Markov chains and extended to commuting Hamiltonians, but generalizing to the non-commuting regime required new techniques [s:004]. The key bottleneck was proving that the oscillator norm decays exponentially with a rate independent of system size $n$, which requires controlling how local Lindbladian terms interact across the lattice [s:004].

## 3. What Solution Worked
The authors proved that the quantum Gibbs sampling Lindbladian $\mathcal{L}^{(\beta)}$ reaches the Gibbs state in time scaling logarithmically with system size at high enough temperatures [s:002]. The Lindbladian is defined with jump operators $A_{a,\alpha}(\omega)$ built from Pauli matrices on each site, filtered by rapidly decaying functions $f(t)$, $b_1(t)$, $b_2(t)$ [s:003]. The key result is that rapid mixing follows from showing the oscillator norm $\|||X_t||| \leq e^{-(\lambda-\kappa)t}|||X|||$ where $\kappa < \lambda$ are constants independent of $n$ [s:004]. This is achieved by proving local conditions: bounding commutators $||[\delta_a, \mathcal{L}_b^\dagger](X)||_\infty$ using Lieb-Robinson bounds, which control how operators spread through the lattice [s:010]. The result holds for Hamiltonians satisfying Lieb-Robinson bounds, including long-range systems with interaction decay $\nu > 4D + 2$ [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the Lindbladian generator** with jump operators built from Pauli matrices filtered by rapidly decaying functions, ensuring quasi-locality [s:003].
2. **Express trace distance convergence** via the oscillator norm: $|||\rho_t - \sigma|||_1 \leq 4n e^{-(\lambda-\kappa)t}$, reducing the problem to proving oscillator norm decay [s:004].
3. **Establish local conditions** for oscillator norm decay: prove existence of constants $\kappa_{a,b}^c, \gamma_a^c$ such that $\sum_a \sum_{b \neq a} \kappa_{a,b}^c + \sum_a \gamma_a^c \leq \kappa$ with $\kappa < \lambda$ [s:010].
4. **Bound commutators using Lieb-Robinson bounds**: approximate the Lindbladian in space by truncating to radius $r$ balls, showing $\||\mathcal{L}_{\beta,r}^\dagger - \mathcal{L}_{\beta,r-1}^\dagger\||_{\infty \to \infty} \leq \zeta(r)$ with exponentially decaying $\zeta(r)$ [s:012].
5. **Control long-range interactions** by using existing Lieb-Robinson bounds for long-range models, with interaction decay condition $\nu > 4D + 2$ ensuring convergence of the triple sums [s:005].
6. **Prove rapid mixing**: the local conditions guarantee $\|||X_t||| \leq e^{-(\lambda-\kappa)t}|||X|||$, giving logarithmic mixing time in system size [s:004].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified 1D chain with 2 sites ($n=2$) and check the oscillator norm decay bound. The key inequality is $\|||X_t||| \leq e^{-(\lambda-\kappa)t}|||X|||$ where $\lambda$ is the local decay rate and $\kappa$ captures inter-site coupling [s:004]. For a toy check, let's verify that if $\lambda = 1.0$ and $\kappa = 0.3$, then at time $t=5$, the norm decays by factor $e^{-(1.0-0.3) \cdot 5} = e^{-3.5} \approx 0.0302$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from the oscillator norm decay bound
lambda_decay = 1.0  # local decay rate
kappa_coupling = 0.3  # inter-site coupling constant
t = 5.0  # evolution time

# Compute decay factor
exponent = -(lambda_decay - kappa_coupling) * t
decay_factor = np.exp(exponent)

# Verify the bound: decay_factor should equal e^{-3.5}
expected = np.exp(-3.5)
assert np.isclose(decay_factor, expected, rtol=1e-10), f"Decay factor mismatch: {decay_factor} vs {expected}"

# Verify that kappa < lambda is satisfied (required for rapid mixing)
assert kappa_coupling < lambda_decay, "Rapid mixing requires kappa < lambda"

# Check that at t=5, we have significant decay
assert decay_factor < 0.05, f"Expected significant decay at t=5, got {decay_factor}"

print(f"Oscillator norm decay at t={t}: {decay_factor:.6f}")
print(f"Verified: rapid mixing condition kappa={kappa_coupling} < lambda={lambda_decay}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The result is verified through rigorous mathematical proof using Lieb-Robinson bounds to control operator spreading in the lattice [s:012]. The key verification is showing that the constants $\kappa_{a,b}^c$ and $\gamma_a^c$ satisfy $\sum_a \sum_{b \neq a} \kappa_{a,b}^c + \sum_a \gamma_a^c \leq \kappa$ with $\kappa < \lambda$, which guarantees exponential decay of the oscillator norm [s:010]. The proof uses spatial truncation of the Lindbladian to radius $r$ balls and shows the approximation error $\zeta(r)$ decays exponentially in $r$ [s:012]. However, the range of interactions allowed is narrower than the Lieb-Robinson bound itself: the method requires $\nu > 4D + 2$ while the Lieb-Robinson bound holds for $\nu > 2D$, because of overheads in defining $\kappa$ which contain a triple sum of the error term [s:005]. The result also requires high enough temperature (small $\beta$), as the constants $\eta(\beta)$ and $\Delta(r)$ depend on $\beta$ and the method breaks down at low temperatures where $\beta$ is large [s:014]. For long-range systems, the best known rigorous classical runtimes at high temperatures are $\exp(\log^2(n/\epsilon))$, so the quantum algorithm achieves super-polynomial speedup only in this regime [s:006].
