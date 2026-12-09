---
schema_version: '2.1'
id: ARXIV-1810.05684
kind: solved_problem
title: Non vanishing of theta functions and sets of small multiplicative energy
year: 2018
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f2e821c42ffc81c8028b0ee65253aceb423c725c5b0e42508d83a16269bb203f
one_sentence_insight: Sieving out small prime factors from the mollifier's support
  set yields a GCD-controlled multiplicative set whose density and arithmetic structure
  together improve the non-vanishing bound from p/log p to p/sqrt(log p).
the_trick: The mollifier support is chosen as integers whose smallest prime factor
  exceeds y = exp(sqrt(log p)), which simultaneously keeps density high (|A| ~ sqrt(p)/sqrt(log
  p) by Brun's sieve) and forces any two non-dividing elements to have GCD less than
  N/y, collapsing the off-diagonal GCD sum. Optimizing the subset density parameter
  alpha = 1/sqrt(log N) then maximizes the ratio R(B) = N|B|^2 / S(B), yielding the
  extra sqrt(log p) saving over the prior bound.
counterfactual: Without sieving out small primes, using all integers gives S(B) ~
  N log N, which inflates the denominator in the Cauchy-Schwarz bound and recovers
  only the weaker p/log p result. Using only primes gives optimal GCD control but
  density ~ N/log N is too sparse to save any logarithmic factor.
enabling_conditions:
- Prime modulus p, so character orthogonality and rapid decay of the theta kernel
  apply cleanly.
- Brun's sieve provides density estimates for integers free of small prime factors.
- Lemma 2.1 bounds multiplicative energy modulo p in terms of GCD, linking arithmetic
  structure to analytic bounds.
- The GCD sum S(B) admits a clean upper bound when the support set has a large smallest-prime-factor
  threshold.
problem_structure:
  objects: Even Dirichlet characters modulo a prime p, their associated theta functions
    theta(1, chi), and multiplicative sets of integers used as mollifier supports.
  unknown: A lower bound on the number of even Dirichlet characters chi mod p for
    which theta(1, chi) does not vanish.
  constraints: Theta functions lack an Euler product, so standard L-function mollification
    does not apply. The mollifier must be built from multiplicative integer sets with
    controlled GCD sums. Character orthogonality and rapid Gaussian decay are available
    only for prime moduli.
  objective: Maximize the ratio M_1(p)^2 / M_2(p) via Cauchy-Schwarz, which lower-bounds
    the count of non-vanishing characters.
  regime: Asymptotic regime of large prime modulus p, with mollifier length N = sqrt(p)
    and sieve threshold y = exp(sqrt(log p)).
  invariants: The GCD structure of the mollifier support set is invariant under the
    choice of subset B within A; the diagonal contribution to S(B) always equals |B|;
    character orthogonality relations are exact for prime moduli.
failed_attempts:
- approach: Standard Euler-product-based mollification for L-functions applied to
    theta functions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Theta functions do not admit an Euler product representation, which
    is the foundational tool for constructing effective mollifiers for Dirichlet L-functions,
    making the standard technique inapplicable.
  span: s:005
- approach: Using all integers up to N as the mollifier support set
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The GCD sum S(B) grows as approximately N log N when all integers
    are used, which inflates the denominator in the Cauchy-Schwarz bound and recovers
    only the weaker p/log p bound from the fourth moment method.
  span: s:025
- approach: Using only primes as the mollifier support set
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Primes give optimal GCD control (all off-diagonal GCDs equal 1) but
    the density is only ~N/log N, which is too sparse to produce any logarithmic improvement
    over the prior bound.
  span: s:025
operator_interface:
  requires:
  - A family indexed by characters or frequencies with orthogonality relations enabling
    first-moment extraction
  - A bilinear or GCD-type sum whose off-diagonal terms can be bounded via a divisibility
    or multiplicative-energy lemma
  - A sieve parameter y balancing density against GCD control, with y in the range
    exp(log^eps N) <= y <= N^eps
  produces:
  - A lower bound of the form >> T / sqrt(log T) on the count of non-vanishing members
    in the family, where T is the modulus or frequency parameter
  - A controlled ratio R(B) = N|B|^2 / S(B) achieving near-trivial upper bound N|B|
  conflicts_with:
  - Composite moduli where character orthogonality and rapid-decay kernel arguments
    fail
  - Non-central evaluation points where the functional equation rescales the kernel
    differently
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Construct a mollifier from a sieved subset of integers (those free
    of small prime factors up to a tunable threshold) to convert a non-vanishing counting
    problem into a ratio of first-to-second mollified moments, where the sieve simultaneously
    maximizes density and minimizes off-diagonal GCD contributions.

    '
  before_state: 'A family of objects indexed by characters modulo a prime, each associated
    with a series lacking an Euler product, and a target to lower-bound the number
    of family members whose associated series does not vanish at a specified point.

    '
  obstacle: 'The absence of an Euler product prevents the standard mollifier construction;
    without it, any mollifier built from a dense set of integers produces a GCD sum
    S(B) ~ N log N that overwhelms the second moment, recovering only a logarithmically
    weaker bound.

    '
  transformation: 'Select the mollifier support as integers whose smallest prime factor
    exceeds y = exp(sqrt(log T)), apply a sieve to obtain density ~ N / sqrt(log T),
    bound the GCD sum via the divisibility constraint gcd(m,n) < N/y for non-divisible
    pairs, and optimize the density parameter to maximize R(B) = N|B|^2 / S(B), then
    apply Cauchy-Schwarz to convert the first-to-second moment ratio into a non-vanishing
    count.

    '
  invariant_exploited: 'Character orthogonality isolates the main diagonal in the
    first mollified moment; the multiplicative structure of integers with large smallest
    prime factors ensures that off-diagonal GCD pairs are sparse and bounded, making
    the diagonal dominate the second moment.

    '
  cost_paid: 'A logarithmic loss of sqrt(log T) in the final count (achieving >> T
    / sqrt(log T) rather than a positive proportion); the sieve threshold y must be
    tuned within a narrow window, and the method is restricted to prime moduli.

    '
  preconditions:
  - The family admits character or frequency orthogonality relations to extract a
    main diagonal term in the first moment
  - A divisibility or multiplicative-energy lemma bounds the number of solutions to
    a congruence in terms of pairwise GCDs
  - Sieve estimates (e.g., Brun's sieve or Mertens' theorem) are available to control
    the density of the sieved set
  failure_modes:
  - If the GCD sum S(B) grows faster than |B| (e.g., when the support set contains
    many integers with small prime factors), the second moment dominates and the method
    yields no improvement
  - The method fails for composite moduli because orthogonality relations and kernel
    decay properties are specific to prime moduli
  - The parameter y must satisfy exp(log^eps N) <= y <= N^eps; outside this window,
    either density or GCD control degrades, collapsing the optimization
sources:
- id: ARXIV-1810.05684
  title: Non vanishing of theta functions and sets of small multiplicative energy
  url: https://arxiv.org/abs/1810.05684
solves:
- P-non-vanishing-of-theta-functions-and-sets-of-small-multi
uses:
- sieve_density_construction
- gcd_sum_diagonal_dominance
- mollified_moment_cauchy_schwarz
breaks_obstacle:
- missing_euler_product_for_mollifier_construction
- gcd_sum_overwhelms_mollified_second_moment
depends_on: []
combines_with:
- ARXIV-2006.03300
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 58.37
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By constructing a mollifier from a multiplicative set of integers free of small prime factors, one can prove that at least $\gg p/\sqrt{\log p}$ even Dirichlet characters modulo a prime $p$ have non-vanishing theta functions at $x=1$, improving upon the prior $\gg p/\log p$ bound. [s:002]
- **The Trick:** The key construction is choosing the mollifier's support set $\mathcal{A}$ as integers whose smallest prime factor exceeds $y = \exp(\sqrt{\log p})$, which simultaneously maximizes the density $|\mathcal{A}| \sim \sqrt{p}/\sqrt{\log p}$ and controls the GCD sum $S(\mathcal{B})$ via sieve bounds, yielding the optimal ratio $R(\mathcal{A}) \gg p/\sqrt{\log p}$. [s:041]
- **Counterfactual:** Without sieving out small primes, using all integers gives $S(\mathcal{B}) \approx N\log N$ and $R(\mathcal{B}) \approx N^2/\log N$, recovering only the weaker $p/\log p$ bound; using only primes gives $R(\mathcal{B}) \approx N^2/\log N$ but with density too small to save any logarithm. [s:025]

## 1. What Was the Problem?
The problem is to determine how many even Dirichlet characters $\chi$ modulo a prime $p$ satisfy $\theta(1,\chi) \neq 0$, where $\theta(x,\chi) = \sum_{n\geq 1} \chi(n)e^{-\pi n^2 x/p}$ is the associated theta series. [s:007] Prior work by Louboutin and the author established that at least $\gg p/\log p$ characters have non-vanishing theta functions at $x=1$, using second and fourth moment computations. [s:008] The goal is to improve this to a positive proportion, i.e., $\gg p/\sqrt{\log p}$ or better, analogous to results for $L$-functions achieved via mollification. [s:005] A major obstacle is that theta functions lack an Euler product representation, which is the standard tool for constructing mollifiers for Dirichlet $L$-functions. [s:005]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard mollification technique for $L$-functions relies on Euler products to construct effective mollifiers, but theta functions do not admit such a representation. [s:005] Without Euler products, one must construct mollifiers from scratch using multiplicative sets of integers. [s:005] The second mollified moment $M_2(p)$ involves a GCD sum $S(\mathcal{B}) = \sum_{m_1,m_2 \in \mathcal{B}} (m_1,m_2)/m_2$ that must be controlled to prevent the denominator from overwhelming the numerator in the Cauchy-Schwarz bound. [s:019] Using all integers up to $N$ gives $S(\mathcal{B}) \approx N\log N$, which recovers only the $p/\log p$ bound from the fourth moment method. [s:025] Using only primes gives optimal GCD control but density $\sim N/\log N$, which is too sparse to improve the logarithmic savings. [s:025]

## 3. What Solution Worked
The solution constructs the mollifier from the set $\mathcal{A} = \{n \leq N : P^-(n) > y\}$ of integers free of prime factors smaller than $y = \exp(\sqrt{\log p})$, where $N = \sqrt{p}$. [s:041] This set has density $|\mathcal{A}| \sim N/\sqrt{\log p}$ by Brun's sieve and Mertens' theorem. [s:041] The key insight is that for $m, n \in \mathcal{A}$ with $m \nmid n$, the GCD satisfies $(m,n) < N/y$, which bounds the off-diagonal contributions to $S(\mathcal{B})$. [s:028] The GCD sum is controlled as $S(\mathcal{B}) \ll \max\{|\mathcal{B}|, N\log N(|\mathcal{B}|/N)^3\}$, and optimizing $|\mathcal{B}| = \alpha N$ with $\alpha = 1/\sqrt{\log N}$ yields $R(\mathcal{B}) \gg N^2/\sqrt{\log N}$. [s:040] This translates to $M_1(p)^2/M_2(p) \gg p/\sqrt{\log p}$, proving the improved bound via Cauchy-Schwarz. [s:041]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define the mollifier $M(\chi) = \sum_{m \leq M} c_m \bar{\chi}(m)$ where $c_m$ is the indicator of a multiplicative set $\mathcal{A}$ and $M = \sqrt{p}$. [s:009]
2. Compute the first mollified moment $M_1(p) = \sum_{\chi} M(\chi)\theta(1,\chi)$ using character orthogonality, obtaining $M_1(p) \gg p|\mathcal{A}|$ from the main diagonal contribution. [s:013]
3. Bound the second mollified moment $M_2(p) = \sum_{\chi} |M(\chi)\theta(1,\chi)|^2$ by reducing to a GCD sum over pairs $(m_1, m_2) \in \mathcal{A}^2$. [s:015]
4. Apply the energy bound to bound the number of solutions to $m_1 n_1 \equiv \pm m_2 n_2 \pmod{p}$ in terms of $(m_1, m_2)$. [s:016]
5. Derive the bound $M_2(p) \ll p|\mathcal{A}|^2 + p^{3/2}\sum_{m_1 \leq m_2} c_{m_1}c_{m_2}(m_1,m_2)/m_2$. [s:019]
6. Choose $\mathcal{A}$ as integers with $P^-(n) > y = \exp(\sqrt{\log p})$ to balance density and GCD control. [s:041]
7. Use Brun's sieve to show $|\mathcal{A}| \sim \sqrt{p}/\sqrt{\log p}$ and the sieve lemma to bound the GCD sum. [s:041]
8. Optimize the parameter $y$ to maximize $R(\mathcal{B}) = N|\mathcal{B}|^2/S(\mathcal{B})$, yielding $\alpha = 1/\sqrt{\log N}$. [s:040]
9. Apply Cauchy-Schwarz: the number of non-vanishing characters is $\gg M_1(p)^2/M_2(p) \gg p/\sqrt{\log p}$. [s:041]

## 5. Concrete Walkthrough / Core Equation
Consider a toy example with $N = 100$ and $y = 10$, so $\mathcal{A} = \{n \leq 100 : P^-(n) > 10\}$ consists of integers with all prime factors greater than 10. [d:toy_check] The set $\mathcal{A}$ includes primes $11, 13, 17, \ldots, 97$ and products like $11 \times 11 = 121 > 100$, so $\mathcal{A}$ is essentially the set of primes in $(10, 100]$. [d:toy_check] For any two distinct $m, n \in \mathcal{A}$ with $m \nmid n$, we have $(m,n) = 1 < N/y = 10$, verifying the GCD bound from the paper. [d:toy_check] The GCD sum $S(\mathcal{B}) = \sum_{m_1 \leq m_2 \in \mathcal{B}} (m_1,m_2)/m_2$ is dominated by diagonal terms $(m,m)/m = 1$, giving $S(\mathcal{B}) \approx |\mathcal{B}|$. [d:toy_check] The ratio $R(\mathcal{B}) = N|\mathcal{B}|^2/S(\mathcal{B}) \approx N|\mathcal{B}|$ achieves the trivial upper bound from the paper. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def smallest_prime_factor(n):
    """Return smallest prime factor of n, or n if n is prime."""
    if n < 2:
        return n
    for i in range(2, int(np.sqrt(n)) + 1):
        if n % i == 0:
            return i
    return n

def gcd(a, b):
    """Compute GCD of a and b."""
    while b:
        a, b = b, a % b
    return a

# Toy parameters
N = 100
y = 10

# Construct set A: integers <= N with smallest prime factor > y
A = [n for n in range(2, N + 1) if smallest_prime_factor(n) > y]

# Verify GCD bound: for m, n in A with m < n and m does not divide n,
# we have gcd(m, n) < N/y
for i, m in enumerate(A):
    for n in A[i+1:]:
        if n % m != 0:  # m does not divide n
            assert gcd(m, n) < N / y, f"GCD bound violated: gcd({m}, {n}) = {gcd(m, n)}"

# Compute GCD sum S(B) = sum_{m1 <= m2} gcd(m1, m2) / m2
S_B = sum(gcd(m1, m2) / m2 for i, m1 in enumerate(A) for m2 in A[i:])

# Compute density ratio
density = len(A) / N
R_B = N * len(A)**2 / S_B

# Verify R(B) is close to trivial bound N * |B|
assert R_B <= N * len(A) + 1, "R(B) exceeds trivial bound"
assert R_B > 0.5 * N * len(A), "R(B) too far from trivial bound for primes-only set"

print(f"|A| = {len(A)}, density = {density:.3f}")
print(f"S(B) = {S_B:.2f}, R(B) = {R_B:.2f}")
print(f"Trivial bound N*|B| = {N * len(A)}")
``` [d:toy_check]

## 6. Verification & Where It Breaks
The proof relies on three key ingredients: character orthogonality to extract the main term in $M_1(p)$, the energy bound to control multiplicative energy modulo $p$, and sieve estimates for the density and GCD sum of $\mathcal{A}$. [s:012] [s:016] [s:030] The method breaks down if the GCD sum $S(\mathcal{B})$ grows faster than $|\mathcal{B}|$, which happens when $\mathcal{B}$ contains many integers with small prime factors. [s:024] The parameter $y$ must satisfy $\exp(\log^\epsilon N) \leq y \leq N^\epsilon$ to balance the two terms in the bound for $S(\mathcal{B})$. [s:038] The result does not extend to composite moduli because the character orthogonality relations and the rapid decay of $e^{-\pi n^2 x/p}$ are specific to prime moduli. [s:012] The method also does not address the case of vanishing at non-central points $x \neq 1$, where the functional equation relates $\theta(x,\chi)$ to $\theta(1/x,\bar{\chi})$ with a different normalization. [s:007]
