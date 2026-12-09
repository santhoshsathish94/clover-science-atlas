---
schema_version: '2.1'
id: W2946582523
kind: solved_problem
title: How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits
year: 2021
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 5be257117a33993459a28406d6ddc908a7588faf1da7cfe72f6ea5068039acdd
raw_observation:
  what_was_getting_in_the_way: The dominant cost of factoring with Shor's algorithm is the modular exponentiation,
    which decomposes into a long sequence of modular multiplications whose constant factors are enormous
    once realistic noise, error correction overhead, and spacetime layout are accounted for [s:002].
  what_changed: The authors combined nine prior optimizations—Ekerå-Håstad's shorter exponent length,
    windowed multiplication, semiclassical QFT, measurement-based uncomputation, and reaction-limited
    spacetime layouts—into a single end-to-end construction costing ~3 billion CCZ states for a 2048-bit
    RSA modulus [s:001], [s:013].
  what_moved: The estimated resource cost dropped to approximately 20 million noisy physical qubits running
    for 8 hours at a 10⁻³ physical gate error rate with a 1 μs surface code cycle time [s:001].
one_sentence_insight: Factoring 2048-bit RSA is feasible on a large but plausible superconducting quantum
  computer if you aggressively minimize the constant factor in modular exponentiation by combining shorter
  exponents, windowed arithmetic, and a spacetime-aware layout [s:001].
the_trick: Replace Shor's 2n-qubit exponent with Ekerå-Håstad's 1.5n-qubit two-exponent formulation, then
  pipeline modular multiplications through a reaction-limited layout where CCZ factories feed AutoCCZ
  states into a moving operating area that sweeps addition and lookup operations through interleaved qubit
  rows [s:005], [s:011]. The key is that no single optimization alone suffices—each of the nine techniques
  shaves a constant factor, and their combined effect brings the total CCZ state count down to roughly
  3 billion, making the computation fit within an 8-hour window on 20 million physical qubits [s:013].
counterfactual: Without the Ekerå-Håstad exponent reduction, the exponent length would be 2n instead of
  1.5n, proportionally increasing the number of modular multiplications and thus the total CCZ state count
  and runtime [s:005]. Without the spacetime-aware reaction-limited layout, routing overhead on a planar
  nearest-neighbor grid would add further cost not captured in abstract circuit models, pushing the resource
  estimate beyond the 20-million-qubit / 8-hour envelope [s:011].
enabling_conditions:
- Planar grid with nearest-neighbor connectivity and 10⁻³ physical gate error rate [s:001]
- 1 μs surface code cycle time and 10 μs reaction time [s:001]
- Surface code threshold error rate around 1% with factor-10 logical error suppression per +2 code distance
  [s:013], [s:015]
- Ekerå-Håstad two-exponent formulation reducing exponent length from 2n to 1.5n [s:005]
- Windowed multiplication and windowed addition with optimized carry runway management [s:009]
- Semiclassical QFT interleaved with controlled modular multiplications for control qubit recycling [s:006]
problem_structure:
  objects: A 2048-bit RSA modulus N to be factored, a modular exponentiation circuit decomposed into controlled
    modular multiplications, CCZ (controlled-controlled-Z) magic states distilled via surface codes, and
    a planar grid of superconducting qubits with nearest-neighbor connectivity.
  unknown: The total physical resource cost—number of noisy physical qubits, runtime, and required physical
    gate error rate—to factor a 2048-bit RSA integer using Shor's algorithm under realistic noise and
    layout constraints.
  constraints: Planar nearest-neighbor qubit connectivity, 10⁻³ physical gate error rate, 1 μs surface
    code cycle time, 10 μs reaction time, oblivious carry runways in modular arithmetic, and surface code
    threshold error rate around 1% with factor-10 logical error suppression per +2 code distance [s:001],
    [s:013], [s:015].
  objective: Minimize the skewed expected spacetime volume s¹·² · t / (1 − ε), where t is expected runtime,
    ε is error rate, and s is space usage, by choosing code distances, window sizes, and layout parameters
    [s:016].
  regime: Cryptographically relevant scale (n = 2048 bits) under realistic physical noise, not the asymptotic
    limit; practical constant-factor regime where overhead from error correction, routing, and repeated
    attempts dominates [s:001], [s:002].
  invariants: The modular exponentiation must compute f(e₁, e₂) = g^(e₁·y − e₂) over the multiplicative
    group modulo N; the period-finding subroutine must succeed with high probability after repeated attempts;
    CCZ state distillation must maintain total error below 6.4% at the chosen code distances [s:005],
    [s:013].
failed_attempts:
- approach: Asymptotic-only circuit analyses ignoring noise, repeated attempts, and spacetime layout
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior work focused on asymptotic improvements or architectural proposals without accounting
    for noise, repeated attempts, or spacetime layout constraints, leaving the hidden constant factors
    substantial and the practical resource cost unknown [s:001], [s:002].
  span: s:002
- approach: Separate treatment of factoring and elliptic curve discrete logarithms without unified cost
    comparison
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous works either focused on factoring or on elliptic curve discrete logarithms,
    making it hard to compare cost estimates for the general discrete logarithm problem in multiplicative
    groups of finite fields [s:004].
  span: s:004
- approach: Abstract circuit models without spacetime-aware physical layout
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Without a spacetime-aware layout, the physical arrangement of qubits and the routing
    of operations on a planar nearest-neighbor grid would introduce additional overhead not captured in
    abstract circuit models [s:011].
  span: s:011
- approach: Using multipliers with asymptotically lower Toffoli counts at practical sizes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Multipliers with asymptotically lower Toffoli counts may not help at practical sizes
    such as n = 2048 bits, but only a careful investigation can properly determine the answer [s:020].
  span: s:020
operator_interface:
  requires:
  - A periodicity-finding subroutine whose dominant cost is a long sequence of modular arithmetic operations
    on an n-bit operand
  - A physical substrate with nearest-neighbor planar connectivity, a known physical gate error rate,
    and a fixed cycle time
  - A fault-tolerance scheme with a known threshold error rate and a per-distance-layer logical error
    suppression factor
  - A distillation factory capable of producing magic states at a controlled error rate with known code
    distances
  produces:
  - A concrete estimate of physical qubit count, runtime, and acceptable error rate for a given problem
    size under stated hardware assumptions
  - A resource-cost scaling rule V(p) ≈ V(p₀)/(−log₁₀(p) − k)³ for translating estimates across error
    rates
  - A spacetime volume objective s^α · t / (1 − ε) whose minimization yields optimal code distances, window
    sizes, and layout parameters
  conflicts_with:
  - Hardware platforms whose connectivity graph is not planar nearest-neighbor (routing overhead model
    breaks)
  - Physical gate error rates substantially above the assumed 10⁻³ (distillation overhead explodes superlinearly)
  - Problem sizes where asymptotically sub-Toffoli multipliers dominate (the constant-factor optimization
    landscape changes qualitatively)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduce the resource cost of a known polynomial-time algorithm (period-finding
    via modular exponentiation) to a concrete spacetime-volume minimization problem over nine jointly
    tunable parameters (code distances, window sizes, layout geometry, error budget), unifying algorithmic,
    arithmetic, and physical-layer optimizations into a single end-to-end cost model.
  abstract_form: 'Compose multiple independent constant-factor reductions—each shrinking one multiplicative
    factor in a resource-cost expression—into a single end-to-end construction whose total cost is the
    product of all reduced factors, then minimize the resulting spacetime-volume objective over all tunable
    parameters jointly.

    '
  before_state: 'A known algorithm with polynomial asymptotic complexity but enormous hidden constant
    factors, where each modular arithmetic step requires a separate, individually optimized implementation
    with no unified cost model spanning algorithmic structure, arithmetic layout, and physical error-correction
    overhead.

    '
  obstacle: 'The dominant computational subroutine decomposes into a long sequence of operations whose
    per-step cost, when multiplied by the step count and inflated by error-correction overhead, routing
    constraints, and repeated-attempt factors, yields a total resource estimate that is polynomially correct
    but physically infeasible at cryptographically relevant input sizes.

    '
  transformation: '(1) Shorten the exponent register by reformulating the periodicity problem to use a
    shorter combined exponent (reducing step count by 25%). (2) Apply windowed arithmetic to batch multiple
    operations into precomputed lookup steps (reducing step count by a tunable factor). (3) Replace the
    full coherent transform with a semiclassical version that recycles control qubits (reducing qubit
    count). (4) Shrink oblivious carry runways to a single qubit before reuse (reducing iteration width).
    (5) Arrange data into a reaction-limited spacetime layout with interleaved access hallways and a moving
    operating area (eliminating routing overhead). (6) Distill magic states through a two-level code-distance
    factory with a controlled error budget. (7) Define a joint objective s^α · t / (1 − ε) and optimize
    all parameters simultaneously.

    '
  invariant_exploited: 'The modular exponentiation decomposes into a sequence of modular multiplications
    whose total count is the product of exponent length and per-multiplication step count; each factor
    in this product can be independently reduced by a distinct algebraic or structural optimization, and
    the reductions are composable (multiplicative, not additive), so the total cost is the product of
    all individual reduction factors.

    '
  cost_paid: 'Precomputed lookup tables whose size grows exponentially with window width c_exp; additional
    classical post-processing to combine two shorter-period results into a full period; a 6.4% total distillation
    error budget that must be absorbed by the error-correction code distances; a spacetime layout that
    requires interleaved access hallways consuming physical qubit area; and the assumption that each +2
    increase in code distance suppresses logical error by exactly a factor of 10 (a rule of thumb, not
    a proven bound).

    '
  preconditions:
  - The problem must reduce to finding the period of a modular exponentiation function (or a structurally
    equivalent periodicity problem)
  - The physical substrate must support a planar nearest-neighbor qubit grid with a known gate error rate
    below the fault-tolerance threshold
  - A magic-state distillation factory with known code distances and error suppression rates must be available
  - The modular arithmetic must be expressible as a sequence of add-and-double operations with manageable
    carry runways
  failure_modes:
  - If the physical gate error rate exceeds the assumed value, the distillation overhead grows superlinearly
    and the spacetime volume estimate becomes invalid
  - If the hardware connectivity is not planar nearest-neighbor, the reaction-limited layout model and
    its routing-cost assumptions break down
  - If the problem size is small enough that asymptotically sub-Toffoli multipliers dominate, the constant-factor
    optimization landscape changes and this construction may be suboptimal
  - The rule-of-thumb error suppression factor of 10 per +2 code distance is unproven; if the true suppression
    is weaker, the error budget is insufficient
  - The semiclassical QFT recycling assumes control qubits can be measured and reused without back-action;
    if measurement latency exceeds the cycle time, the pipeline stalls
sources:
- id: W2946582523
  title: How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits
  url: https://doi.org/10.22331/q-2021-04-15-433
solves:
- P-how-to-factor-2048-bit-rsa-integers-in-8-hours-using-20-
uses:
- semiclassical-periodic-phase-recycling
- windowed-lookup-table-arithmetic
- reaction-limited-spacetime-streaming
- ccz-state-distillation-factory
breaks_obstacle:
- quantum-decoherence-and-gate-precision-scaling
depends_on:
- id: W3023478445
  span: s:002
  reason: '[s:002] explicitly frames the modular exponentiation cost of Shor''s algorithm (the paper cited
    as W3023478445) as the dominant bottleneck this work optimizes.'
combines_with: []
provenance:
  memory_snapshot_sha: eee500a0fbae
  domain_engineer:
    role: eng-04
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 62.01
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-10
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-10
    box: BoxC
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The dominant cost of factoring with Shor's algorithm is the modular exponentiation, which decomposes into a long sequence of modular multiplications whose constant factors are enormous once realistic noise, error correction overhead, and spacetime layout are accounted for [s:002].
- **What Changed:** The authors combined nine prior optimizations—Ekerå-Håstad's shorter exponent length, windowed multiplication, semiclassical QFT, measurement-based uncomputation, and reaction-limited spacetime layouts—into a single end-to-end construction costing ~3 billion CCZ states for a 2048-bit RSA modulus [s:001], [s:013].
- **What Moved:** The estimated resource cost dropped to approximately 20 million noisy physical qubits running for 8 hours at a 10⁻³ physical gate error rate, with a 1 μs surface code cycle time [s:001].
- **One-Sentence Insight:** Factoring 2048-bit RSA is feasible on a large but plausible superconducting quantum computer if you aggressively minimize the constant factor in modular exponentiation by combining shorter exponents, windowed arithmetic, and a spacetime-aware layout [s:001].
- **The Trick:** Replace Shor's 2n-qubit exponent with Ekerå-Håstad's 1.5n-qubit two-exponent formulation, then pipeline modular multiplications through a reaction-limited layout where CCZ factories feed AutoCCZ states into a moving operating area that sweeps addition and lookup operations through interleaved qubit rows [s:005], [s:011].
- **Counterfactual:** Without the Ekerå-Håstad exponent reduction, the exponent length would be 2n instead of 1.5n, proportionally increasing the number of modular multiplications and thus the total CCZ state count and runtime [s:005].

## 1. What Was the Problem?
Shor's algorithm factors integers in polynomial time, but the hidden constant factors make it impractical at cryptographically relevant sizes like 2048 bits [s:002]. The main hurdle is implementing modular exponentiations efficiently, as these dominate the overall cost [s:002]. Prior work focused on asymptotic improvements or architectural proposals without accounting for noise, repeated attempts, or spacetime layout constraints [s:001]. The authors needed to estimate the actual resource cost—physical qubit count, runtime, and error rate—under plausible assumptions for large-scale superconducting qubit platforms [s:001]. They targeted a planar grid with nearest-neighbor connectivity, a 10⁻³ physical gate error rate, a 1 μs surface code cycle time, and a 10 μs reaction time [s:001]. The goal was to produce concrete numbers for factoring 2048-bit RSA integers and solving discrete logarithms in finite fields, accounting for all factors normally ignored in abstract circuit analyses [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous works either focused on factoring or on elliptic curve discrete logarithms, making it hard to compare cost estimates for the general discrete logarithm problem in multiplicative groups of finite fields [s:004]. The constant factors hidden by asymptotic notation remained substantial and had to be overcome by heavy optimization at all levels [s:002]. Modular exponentiations dominate the cost, and each exponentiation decomposes into modular multiplications whose implementation requires careful management of carry runways, padding qubits, and lookup tables [s:008], [s:009]. Without a spacetime-aware layout, the physical arrangement of qubits and the routing of operations would introduce additional overhead not captured in abstract circuit models [s:011]. The authors needed to account for distillation error, topological error, and the need for repeated attempts due to noise, all of which inflate the practical cost beyond theoretical estimates [s:013], [s:016].

## 3. What Solution Worked
The authors combined several novel and existing optimizations to reduce the cost of implementing Shor's algorithm [s:002]. They used the Ekerå-Håstad variant, which reduces the total exponent length to 1.5n qubits compared to 2n in Shor's algorithm, by splitting the exponent into two registers of lengths 2m and m where m = 0.5n + O(1) [s:005]. They applied windowed multiplication with a window size c_exp, windowed addition with a window size c_mul, and optimized carry runway management [s:009]. The quantum Fourier transform was implemented semi-classically and interleaved with controlled modular multiplications, allowing control qubits to be recycled [s:006]. The spacetime layout was derived from reaction-limited designs, where data qubits are arranged into rows, lookup operations run at double speed using interleaved access hallways, and an operating area sweeps through the data while applying MAJ and UMA sweeps of Cuccaro's adder [s:011]. The implementation requires approximately 3 billion CCZ states for a 2048-bit RSA modulus, distilled using a level 1 code distance of 17 and a level 2 code distance of 27, with a total distillation error of 6.4% [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Reduce exponent length:** Use Ekerå-Håstad's two-exponent formulation with total exponent length 1.5n instead of Shor's 2n, cutting the number of modular multiplications by 25% [s:005].
2. **Windowed multiplication:** Apply a window size c_exp to reduce the number of multiplications by a factor of the window size, at the cost of precomputed lookup tables [s:007].
3. **Semi-classical QFT:** Implement the quantum Fourier transform semi-classically, interleaving it with controlled modular multiplications so that control qubits can be recycled [s:006].
4. **Carry runway optimization:** Temporarily reduce oblivious carry runways to a single qubit before using a register as an input factor in multiply-add operations, minimizing the number of qubits that must be iterated over [s:008], [s:009].
5. **Reaction-limited spacetime layout:** Arrange data qubits into rows with interleaved access hallways, allowing lookup operations to run at double speed while streaming data through a moving operating area that applies MAJ and UMA sweeps [s:011].
6. **CCZ state distillation:** Use a level 1 code distance of 17 and level 2 code distance of 27 to distill approximately 3 billion CCZ states with a total distillation error of 6.4% [s:013].
7. **Error correction and topological error:** Assume a physical gate error rate of 10⁻³ and a logical error suppression factor of 10 per increase of 2 in code distance, based on the surface code threshold error rate of around 1% [s:013], [s:015].
8. **Optimization objective:** Minimize the skewed expected spacetime volume s¹·² · t / (1 − ε), where t is the expected runtime, ε is the error rate, and s is the space usage, choosing parameters (d₁, d₂, δ_off, c_mul, c_exp, c_sep) that balance runtime and space [s:016].

## 5. Concrete Walkthrough / Core Equation
The Ekerå-Håstad algorithm uses two exponents e₁ and e₂ of lengths 2m and m qubits respectively, where m = 0.5n + O(1), giving a total exponent length of 3m = 1.5n qubits [s:005]. For a 2048-bit RSA modulus, this means n = 2048, so m ≈ 1024 and the total exponent length is approximately 3072 qubits, compared to 4096 qubits in Shor's algorithm [s:005]. The period finding is performed against the function f(e₁, e₂) = g^(e₁·y − e₂) rather than f(e) = g^e [s:005]. This reduction in exponent length translates directly into a reduction in the overall number of multiplications performed quantumly [s:005].

```python
# [d:toy_check]
import numpy as np

# Verify the exponent length reduction for n=2048
n = 2048
m = 0.5 * n  # m = 0.5n + O(1), ignoring O(1) for large n
shor_exponent_length = 2 * n  # Shor uses 2n qubits
eh_exponent_length = 3 * m    # Ekerå-Håstad uses 3m = 1.5n qubits

# Check that Ekerå-Håstad uses 25% fewer exponent qubits
assert eh_exponent_length == 1.5 * n, f"Expected {1.5*n}, got {eh_exponent_length}"
assert shor_exponent_length == 2 * n, f"Expected {2*n}, got {shor_exponent_length}"
assert eh_exponent_length < shor_exponent_length, "EH should use fewer qubits"

# Verify the ratio
ratio = eh_exponent_length / shor_exponent_length
assert abs(ratio - 0.75) < 1e-10, f"Expected ratio 0.75, got {ratio}"

# For n=2048, check concrete values
assert m == 1024, f"Expected m=1024, got {m}"
assert eh_exponent_length == 3072, f"Expected 3072, got {eh_exponent_length}"
assert shor_exponent_length == 4096, f"Expected 4096, got {shor_exponent_length}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The authors verified their cost estimates using plausible physical assumptions for large-scale superconducting qubit platforms, including a planar grid with nearest-neighbor connectivity, a 10⁻³ physical gate error rate, a 1 μs surface code cycle time, and a 10 μs reaction time [s:001]. They accounted for factors normally ignored such as noise, the need to make repeated attempts, and the spacetime layout of the computation [s:001]. The estimates assume that each increase of the code distance by 2 suppresses logical errors per surface code cycle by a factor of 10, based on the surface code threshold error rate of around 1% [s:013], [s:015]. The rule of thumb for translating to other error rates is V(p) ≈ V(0.1%)/(−log₁₀(p) − 2)³, where V(p) is the expected spacetime volume [s:015]. The construction breaks down if the physical assumptions are substantially different, as most previous works focus either on factoring or on elliptic curve discrete logarithms, making it hard to compare cost estimates across different hardware platforms [s:004]. The authors also note that multipliers with asymptotically lower Toffoli counts may not help at practical sizes such as n = 2048 bits, but only a careful investigation can properly determine the answer [s:020].
