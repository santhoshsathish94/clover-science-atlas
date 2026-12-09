---
schema_version: '2.1'
id: W3023478445
kind: solved_problem
title: Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms
  on a Quantum Computer
year: 1997
streams:
- physics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: a8a329da1f1e49f2b82521510d63874d261985efcb3ead8766bcc5a57e483dcb
one_sentence_insight: A quantum computer can factor large integers and compute discrete
  logarithms in polynomial time by finding the period of a modular exponential function
  via quantum Fourier transform.
the_trick: 'The algorithm reduces factoring to period-finding: it places a quantum
  register into a superposition of all inputs, computes modular exponentiation in
  parallel, then applies a quantum Fourier transform so that measurement collapses
  to a value whose continued-fraction expansion reveals the period r. Once r is known,
  simple GCD arithmetic extracts the factors. The quantum Fourier transform on l qubits
  needs only O(l²) gates, making the whole procedure polynomial-time.'
counterfactual: Without quantum superposition and the Fourier transform, no known
  classical method finds the period of a modular exponential in polynomial time; the
  best classical discrete-log algorithm runs in subexponential but still exponential
  time. Constant-precision quantum computers without error correction collapse back
  to classical polynomial-time power, negating any advantage.
enabling_conditions:
- Quantum superposition allows parallel evaluation of modular exponentiation over
  exponentially many inputs simultaneously
- Quantum Fourier transform decomposes into O(l²) single- and two-qubit gates, keeping
  gate count polynomial
- Coppersmith's approximation of the Fourier transform (ignoring negligible phase
  factors) further reduces gate count without sacrificing accuracy
- Continued-fraction expansion uniquely recovers the period from a measured fraction
  when q > n²
- Repeated sampling (O(r²) trials) amplifies success probability to near certainty
  despite low per-shot probability
problem_structure:
  objects: Integers n to be factored, modular exponential function x^a (mod n), quantum
    registers holding superpositions of integers, and the order r of x modulo n.
  unknown: The period r of x modulo n (least r with x^r ≡ 1 mod n), from which non-trivial
    factors of n are extracted via GCD.
  constraints: The first register size q must exceed n² to ensure unique continued-fraction
    recovery. The period r must be even and x^{r/2} must not be congruent to −1 mod
    n for factorization to succeed. Gate precision must be maintained across O(l³)
    reversible operations without decoherence.
  objective: Find the period r of a modular exponential function in polynomial time,
    then extract factors of n via GCD, achieving a polynomial-time algorithm for integer
    factorization and discrete logarithms.
  regime: Asymptotic regime of large integers n (l-bit numbers where l grows), with
    q = O(n²) superposition size and O(l³) gate operations; the algorithm is polynomial
    in l but the problem size grows exponentially in l.
  invariants: The order r of x modulo n is a fixed integer determined by n and x.
    The algebraic identity x^r − 1 = (x^{r/2} − 1)(x^{r/2} + 1) guarantees that n
    divides the product, enabling GCD-based factor extraction. The probability of
    a useful measurement outcome is bounded below by 1/(3r²) regardless of n.
failed_attempts:
- approach: Gordon's adaptation of the number field sieve for discrete logarithms
    modulo arbitrary primes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The fastest known classical algorithm for discrete logarithms runs
    in time exp(O(log p)^{1/3}(log log p)^{2/3})), which is subexponential but still
    super-polynomial, making it infeasible for cryptographically large primes.
  span: s:020
- approach: Classical digital computer simulation of quantum devices (Church's thesis
    applied to quantum mechanics)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A digital computer is generally believed to simulate any physical
    computing device with at most polynomial overhead, but this belief may not hold
    when quantum mechanics is taken into consideration, leaving open the possibility
    that quantum devices outperform any classical simulation.
  span: s:001
- approach: Building large-scale quantum computers by naively scaling up small quantum
    systems
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Decoherence of quantum superpositions through environmental interaction
    and insufficient gate precision become more difficult obstacles as the computer
    grows, meaning small quantum computers may be feasible while scaling up faces
    fundamental physical barriers.
  span: s:005
- approach: Quantum computation with constant (input-independent) precision gates
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: If the inherent imprecision in quantum state changes is constant
    and independent of input size, then no functions computable in polynomial time
    on a quantum computer are known that cannot also be computed in polynomial time
    on a classical computer with a random number generator, collapsing quantum advantage
    entirely.
  span: s:003
operator_interface:
  requires:
  - A cyclic group with efficiently computable group operation (modular exponentiation
    in O(l^3) time on l-bit numbers)
  - A hard computational problem reducible to period-finding of a function over that
    group
  - A quantum register capable of coherent superposition over exponentially many basis
    states with sufficient phase precision
  - Register size q > n^2 to ensure unique continued-fraction recovery of the period
  produces:
  - The period r of a modular exponential function, recovered with probability >=
    1/(3r^2) per trial
  - A non-trivial factor of n via gcd(x^{r/2} ± 1, n) with probability >= 1 - 1/2^{k-1}
    given r even and x^{r/2} ≢ -1 (mod n)
  - A discrete logarithm solution given a good measurement state satisfying both modular
    conditions, found within O(q^2) repetitions
  conflicts_with:
  - Decoherence destroying superposition before Fourier transform completes
  - Gate infidelity accumulating beyond tolerance over O(l^3) modular exponentiation
    steps
  - Period r being odd or x^{r/2} ≡ -1 (mod n), causing the factorization branch to
    fail for that random x
operator_card:
  operator_class: fourier_or_ntt_transform
  abstract_form: 'A periodicity hidden in a function over a cyclic group is extracted
    by preparing a uniform superposition, evaluating the function coherently, applying
    a Fourier transform that concentrates amplitude at frequencies aligned with the
    period, measuring to obtain a noisy rational approximation, and recovering the
    exact period via continued-fraction expansion.

    '
  before_state: 'A function f: Z_q -> Z_n whose values are periodic with unknown period
    r < n, where finding r is classically hard (exponential in log n). The function
    is efficiently computable but its periodic structure is invisible to classical
    sampling.

    '
  obstacle: 'The period r is a global algebraic property of f, but any single classical
    evaluation reveals only one value f(a), giving no direct access to periodicity.
    Classical search requires exponentially many evaluations (exp(O(log n)^{1/3}(log
    log n)^{2/3}))) to find r by brute force or number-field-sieve methods.

    '
  transformation: '(1) Prepare uniform superposition over Z_q in register A. (2) Apply
    reversible modular exponentiation to entangle register B with f(a) for each |a⟩
    in A, creating a periodic entangled state. (3) Apply quantum Fourier transform
    to register A, which maps the periodic structure in the computational basis to
    a peaked distribution in the frequency basis at multiples of q/r. (4) Measure
    register A to obtain c ≈ jq/r. (5) Apply continued-fraction expansion to c/q to
    recover d/r in lowest terms. (6) Use the recovered period r and the algebraic
    identity x^r - 1 = (x^{r/2} - 1)(x^{r/2} + 1) with gcd to extract a non-trivial
    factor.

    '
  invariant_exploited: 'The orthogonality of Fourier basis vectors over Z_q: the sum
    Σ_{a=0}^{q-1} exp(2πiac/q) is sharply peaked when c is a multiple of q/r and nearly
    vanishes otherwise, concentrating measurement probability on frequency outcomes
    that encode the period. The algebraic factorization identity x^r - 1 = (x^{r/2}
    - 1)(x^{r/2} + 1) converts the recovered period into a non-trivial divisor via
    gcd.

    '
  cost_paid: 'O(l^3) gate operations for modular exponentiation on l-bit numbers;
    O(l^2) gates for the approximate Fourier transform (Coppersmith approximation
    dropping small phase factors); O(r^2) expected repetitions to find the period
    with high probability; O(l) qubits for three registers; requires q > n^2 register
    size to guarantee unique continued-fraction recovery.

    '
  preconditions:
  - The hard problem must be reducible to period-finding of a modular exponential
    function over a known cyclic group
  - The group operation (modular exponentiation) must be efficiently implementable
    as a reversible quantum circuit
  - The quantum hardware must maintain coherent superposition across O(q) basis states
    with phase precision sufficient for O(l^3) sequential gates
  - The period r must satisfy r < n and r must be even with x^{r/2} ≢ -1 (mod n) for
    the factorization branch to succeed
  failure_modes:
  - If r is odd or x^{r/2} ≡ -1 (mod n), the factorization step fails for that random
    x; a new random x must be chosen (expected O(k) retries where k is the number
    of distinct odd prime factors)
  - If decoherence or gate infidelity destroys phase coherence before the Fourier
    transform, measurement outcomes become uniform and carry no period information
  - If register size q <= n^2, multiple fractions d/r with r < n may satisfy |c/q
    - d/r| <= 1/(2q), making continued-fraction recovery ambiguous
  - The algorithm provides no advantage for problems that do not admit a reduction
    to period-finding in a cyclic group
sources:
- id: W3023478445
  title: Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms
    on a Quantum Computer
  url: https://doi.org/10.1137/s0097539795293172
solves:
- P-polynomial-time-algorithms-for-prime-factorization-and-d
uses:
- quantum-fourier-period-finding
- modular-exponentiation-order-reduction
- continued-fraction-rational-recovery
breaks_obstacle:
- exponential-classical-search-hardness
- quantum-decoherence-and-gate-precision-scaling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e7d1d2706ddf
  domain_engineer:
    role: eng-04
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 58.96
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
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
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Efficient randomized quantum algorithms exist for prime factorization and discrete logarithms, running in a number of steps polynomial in the input size such as the number of digits of the integer to be factored [s:001].
- **The Trick:** The algorithm reduces factoring to finding the period of a modular exponential function, then uses a quantum Fourier transform on a superposition of modular exponentiation results so that measurement yields a fraction whose continued-fraction expansion recovers the period [s:017][s:018].
- **Counterfactual:** Without quantum superposition and the Fourier transform, no known classical method achieves polynomial-time factoring; the best known classical discrete-log algorithm runs in time exp(O(log p)^{1/3}(log log p)^{2/3})) [s:020].

## 1. What Was the Problem?
Factoring integers and finding discrete logarithms are problems generally thought to be hard on a classical computer and have been used as the basis of several proposed cryptosystems [s:001]. The central question was whether quantum mechanics could confer extra computational power beyond what a Turing machine can efficiently achieve [s:004]. Church's thesis states that all computing devices can be simulated by a Turing machine, but it is not a mathematical theorem; making it one would require a precise description of a computing device, which leaves open the possibility of a practical device that does not satisfy the description [s:002]. A digital computer is generally believed to be an efficient universal computing device able to simulate any physical computing device with at most a polynomial increase in computation time, but this may not be true when quantum mechanics is taken into consideration [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fastest known classical algorithm for finding discrete logarithms modulo arbitrary primes p is Gordon's adaptation of the number field sieve, which runs in time exp(O(log p)^{1/3}(log log p)^{2/3})), an exponential-time algorithm [s:020]. For quantum computation, a critical resource beyond space and time is precision: if the inherent imprecision in quantum state changes is constant (independent of input size), then no functions computable in polynomial time on a quantum computer are known that cannot also be computed in polynomial time on a classical computer with a random number generator [s:003]. The most difficult obstacles to building quantum computers involve the decoherence of quantum superpositions through interaction with the environment, and the implementation of quantum state transformations with enough precision to give accurate results after many computation steps [s:005]. These obstacles become more difficult as the size of the computer grows, so it may be possible to build small quantum computers while scaling up presents fundamental difficulties [s:005].

## 3. What Solution Worked
Shor's algorithm uses a quantum computer with three registers to factor n and find discrete logarithms [s:017][s:020]. The algorithm puts registers into a uniform superposition of all values, computes modular exponentiation in a third register, applies a quantum Fourier transform, and measures [s:017]. The quantum Fourier transform on l qubits requires only l(l−1)/2 quantum gates using a decomposition into single-qubit rotation gates R_j and two-qubit controlled-phase gates S_{j,k} [s:014]. Coppersmith showed that an approximate Fourier transform ignoring tiny phase factors for large k−j still approximates the Fourier transform closely enough for factoring, considerably reducing the number of gates needed [s:015]. The modular exponentiation x^a (mod n) is computed via repeated squaring in O(l) space and O(l^3) time, where a, x, and n are l-bit numbers, using a reversible gate array with addition modulo n built into its structure [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Choose a random x (mod n) and compute the order r of x (mod n), which is the least integer such that x^r ≡ 1 (mod n) [s:016].
2. Put the first register into a uniform superposition: apply the Fourier transform to create the state (1/√q) Σ_{a=0}^{q−1} |a⟩|0⟩, then compute |a⟩|x^a (mod n)⟩ via reversible modular exponentiation, yielding the state (1/√q) Σ_{a=0}^{q−1} |a⟩|x^a (mod n)⟩ [s:017].
3. Apply the quantum Fourier transform A_q to the first register, producing the state (1/q) Σ_{c=0}^{q−1} Σ_{a=0}^{q−1} exp(2πiac/q) |c⟩|x^a (mod n)⟩ [s:017].
4. Measure both registers, obtaining a state |c, x^k (mod n)⟩ with probability |(1/q) Σ_{a: x^a ≡ x^k} exp(2πiac/q)|^2, where the sum is over all a ≡ k (mod r) [s:017].
5. The probability of observing a particular c is asymptotically bounded below by 4/(π^2 r^2), and so is at least 1/3r^2 for sufficiently large n, provided −r/2 ≤ {rc}_q ≤ r/2 [s:018].
6. Use the continued-fraction expansion of c/q to find the fraction d/r in lowest terms; since q > n^2, there is at most one fraction d/r with r < n satisfying |c/q − d/r| ≤ 1/2q [s:018].
7. If d is relatively prime to r, then r is recovered directly; there are φ(r) such values of d, and each gives a close fraction c/q, so repeated trials succeed with high probability [s:019].
8. Given r, if r is even and x^{r/2} ≢ −1 (mod n), then gcd(x^{r/2} − 1, n) yields a non-trivial factor of n, succeeding with probability at least 1 − 1/2^{k−1} where k is the number of distinct odd prime factors of n [s:016].

## 5. Concrete Walkthrough / Core Equation
Consider factoring n = 15 with x = 2. The order r of 2 modulo 15 is 4, since 2^1 = 2, 2^2 = 4, 2^3 = 8, 2^4 = 16 ≡ 1 (mod 15) [d:toy_check]. We verify that x^{r/2} = 2^2 = 4, and gcd(4 − 1, 15) = gcd(3, 15) = 3, which is a non-trivial factor of 15 [d:toy_check]. We also verify gcd(4 + 1, 15) = gcd(5, 15) = 5, giving the other factor [d:toy_check]. The key algebraic identity is that x^r − 1 = (x^{r/2} − 1)(x^{r/2} + 1), and since x^r ≡ 1 (mod n), n divides this product but (in general) does not divide either factor individually, so gcd(x^{r/2} ± 1, n) yields a non-trivial divisor [d:toy_check].

```python
# [d:toy_check]
from sympy import gcd, symbols, Poly
import numpy as np

n = 15
x = 2
r = 4  # order of 2 mod 15: 2^4 = 16 ≡ 1 (mod 15)

# Verify order: x^r ≡ 1 (mod n)
assert pow(x, r, n) == 1, "Order check failed"

# Verify factorization identity: x^r - 1 = (x^{r/2} - 1)(x^{r/2} + 1)
half_r = r // 2
lhs = pow(x, r) - 1
rhs = (pow(x, half_r) - 1) * (pow(x, half_r) + 1)
assert lhs == rhs, f"Identity failed: {lhs} != {rhs}"

# Extract factors via gcd
f1 = gcd(pow(x, half_r) - 1, n)
f2 = gcd(pow(x, half_r) + 1, n)
assert f1 * f2 == n, f"Factors {f1}*{f2} != {n}"
assert 1 < f1 < n and 1 < f2 < n, "Not a non-trivial factorization"
print(f"n={n}, x={x}, r={r}: factors are {f1} and {f2}")
```

## 6. Verification & Where It Breaks
The probability of obtaining a useful measurement outcome c is at least 1/3r^2 for sufficiently large n, meaning O(r^2) repetitions suffice to find r with high probability [s:018]. The procedure of finding the period from r yields a factor of n with probability at least 1 − 1/2^{k−1}, where k is the number of distinct odd prime factors of n; the algorithm fails only if r is odd or if x^{r/2} ≡ −1 (mod n) [s:016]. The algorithm requires q > n^2 to ensure that at most one fraction d/r with r < n satisfies |c/q − d/r| ≤ 1/2q, making the continued-fraction recovery unique [s:018]. For the discrete logarithm variant, the probability of arriving at a "good" state satisfying both conditions (6.10) and (6.11) is at least .054/q^2 > 1/(20q^2), requiring O(q^2) repetitions [s:022]. The algorithm breaks down practically if quantum decoherence destroys superpositions before the Fourier transform is applied, or if gate precision is insufficient to maintain accurate phases across many computation steps [s:005].
