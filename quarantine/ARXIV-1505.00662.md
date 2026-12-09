---
schema_version: '2.1'
id: ARXIV-1505.00662
kind: solved_problem
title: Optimal Learning via the Fourier Transform for Sums of Independent Integer Random Variables
year: 2015
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: da5957ce56f8e9b10b05c916a68522b8fa92b6d201f12b4dd983664a6cccd58c
one_sentence_insight: The Fourier transform of any sum of independent bounded integer random variables
  is approximately sparse, enabling near-optimal learning with samples independent of the number of summands.
the_trick: Because the Fourier transform turns convolution (sum of independent variables) into pointwise
  multiplication, the DFT of a k-SIIRV factors as a product of n degree-(k-1) trigonometric polynomials,
  which forces most Fourier coefficients to have negligible magnitude. This approximate sparsity means
  the algorithm only needs to estimate a small set of significant Fourier coefficients rather than the
  full distribution over a domain of size O(nk), collapsing sample complexity from linear in n to Õ(k/ε²).
counterfactual: Without Fourier sparsity, one must learn the empirical distribution over the full domain
  of size O(nk), requiring Θ(nk/ε²) samples — a linear dependence on n that makes learning infeasible
  for large numbers of summands. The multiplicative Fourier structure is the only known handle that breaks
  the domain-size barrier for this distribution family.
enabling_conditions:
- The random variables are independent, so the DFT of their sum factors as a product of individual DFTs.
- Each variable is supported on a bounded integer domain {0, 1, …, k−1}, giving degree-(k−1) trigonometric
  polynomials.
- The variance of the sum is sufficiently large to guarantee rapid decay of Fourier coefficients away
  from zero frequency.
problem_structure:
  objects: 'k-SIIRVs: distributions arising as the sum of n independent random variables each supported
    on {0, 1, …, k−1}. Their discrete Fourier transforms over a domain of size O(nk).'
  unknown: The tight sample complexity Θ((k/ε²)√(log(1/ε))) for learning a k-SIIRV to total variation
    distance ε, and a polynomial-time algorithm achieving it.
  constraints: Each summand is independent and supported on at most k values. The learner receives only
    i.i.d. samples from the unknown sum distribution. Accuracy is measured in total variation distance
    ε.
  objective: Minimize sample complexity and running time simultaneously, matching an information-theoretic
    lower bound, while constructing a proper ε-cover of the distribution family.
  regime: Asymptotic regime with large n (number of summands), arbitrary k (support size per variable),
    and small ε (accuracy parameter). The key regime is n → ∞ with k and ε fixed or growing slowly.
  invariants: The Fourier factorization property (DFT of sum = product of individual DFTs) is exact and
    preserved regardless of n. The approximate sparsity of the Fourier transform depends only on k and
    the variance, not on n, making the effective support size independent of the number of summands.
failed_attempts:
- approach: Metric entropy (covering number) arguments to bound sample complexity of k-SIIRV families.
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Standard metric entropy gives suboptimal upper bounds both quantitatively and qualitatively
    for k-SIIRVs, failing to capture the structural sparsity that reduces sample complexity below the
    domain-size barrier.
  span: s:012
- approach: Prior best algorithm for general k from [DDOST13focs] using Ω(k⁹/ε⁶) samples and time.
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The degree of the polynomial dependence on k and ε was far too high to be tight, leaving
    a massive gap between the achieved sample complexity and the trivial lower bound of Ω(k/ε²) needed
    even to learn a single k-IRV.
  span: s:019
- approach: Prior algorithm for k=2 (Poisson binomial distributions) from [DDS12stoc] achieving Õ(1/ε²)
    samples in quasi-polynomial time.
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: While the sample complexity was near-optimal, the running time was quasi-polynomial (1/ε)^polylog(1/ε),
    leaving a gap between information-theoretic sample complexity and computational feasibility.
  span: s:019
- approach: Searching for a general-purpose complexity measure of distribution families analogous to VC
    dimension for Boolean functions.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: No known complexity measure of a distribution family characterizes its sample complexity
    the way VC dimension does for Boolean functions, so no generic tool was available to exploit structure
    within k-SIIRVs.
  span: s:011
operator_interface:
  requires:
  - Target distribution is expressible as a sum of independent components (additive decomposition exists)
  - Each component has bounded support size k (finite-dimensional per-component representation)
  - Variance of the aggregate distribution is sufficiently large to ensure transform concentration
  produces:
  - Sparse representation of the distribution in the Fourier domain with effective support O(k)
  - Sample complexity O((k/eps^2) * sqrt(log(1/eps))) for learning within TV distance eps
  - Efficient approximate sampler and evaluation oracle from the sparse spectral representation
  conflicts_with:
  - Components are dependent (multiplicative Fourier factorization fails)
  - Domain is continuous or unbounded (discrete DFT does not apply)
  - Variance is near-zero (transform does not concentrate, effective support becomes full domain)
operator_card:
  operator_class: fourier_or_ntt_transform
  abstract_form: 'A distribution over a large domain, formed as the sum of n independent bounded-support
    components, is transformed into the Fourier domain where its multiplicative factorization forces approximate
    sparsity, enabling learning from O(k/eps^2) samples instead of O(nk/eps^2).

    '
  before_state: 'An unknown distribution D over a domain of size O(nk), formed as the convolution of n
    independent distributions each supported on k points, with no structural handle for efficient learning.

    '
  obstacle: 'The domain size O(nk) grows linearly with n, so naive empirical estimation requires Omega(nk/eps^2)
    samples; metric entropy of the distribution family gives suboptimal bounds both quantitatively and
    qualitatively, and no known complexity measure characterizes the sample complexity of this family.

    '
  transformation: 'Map the distribution to its discrete Fourier transform, exploiting the identity FT(sum
    of independent variables) = product of individual FTs, which concentrates the transform''s energy
    on an effective support of size O(k) regardless of n; then estimate only the significant Fourier coefficients
    via sparse recovery.

    '
  invariant_exploited: 'The convolution theorem (multiplicative structure of the Fourier transform over
    independent sums) combined with the decay of products of bounded-magnitude complex numbers away from
    zero frequency, which forces approximate sparsity when variance is large.

    '
  cost_paid: 'Exponential-in-k running time for general k (only k=2 achieves sample-linear time); a sqrt(log(1/eps))
    overhead above the naive k/eps^2 bound arising from the quasi-polynomial covering number; reliance
    on variance being sufficiently large for concentration.

    '
  preconditions:
  - The target distribution decomposes as a sum of independent random variables (additive independence)
  - Each summand has finite support of bounded size k
  - The aggregate variance is large enough that the Fourier transform concentrates on a small effective
    support
  - The domain is discrete and finite (supporting a well-defined DFT)
  failure_modes:
  - If summands are dependent, the multiplicative Fourier factorization breaks and the transform no longer
    concentrates
  - If variance is near-zero (e.g., all summands are near-deterministic), the effective support of the
    transform expands toward the full domain, negating the sparsity advantage
  - For large k, the running time becomes exponential in k, making the method computationally infeasible
    despite optimal sample complexity
  - The method does not extend to continuous or dependent-sum settings where the discrete Fourier factorization
    identity does not hold
sources:
- id: ARXIV-1505.00662
  title: Optimal Learning via the Fourier Transform for Sums of Independent Integer Random Variables
  url: https://arxiv.org/abs/1505.00662
solves:
- P-optimal-learning-via-the-fourier-transform-for-sums-of-i
uses:
- fourier-factorization-of-independent-sums
- approximate-sparsity-of-transformed-distribution
- sparse-coefficient-estimation
- geometric-covering-number-characterization
breaks_obstacle:
- domain-size-sample-complexity-barrier
- quasi-polynomial-time-gap-for-special-case
- metric-entropy-suboptimality-for-structured-distributions
depends_on: []
combines_with:
- ARXIV-1911.03858
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.74
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The Fourier transform of any $k$-SIIRV is approximately sparse — it has small magnitude outside a small set — which means the distribution can be learned by estimating only its Fourier coefficients in the effective support, yielding sample complexity $\widetilde{O}(k/\eps^2)$ instead of the naive $O(n/\eps^2)$ [s:002][s:026].
- **The Trick:** Exploit the multiplicative structure of the Fourier transform over independent sums: since the FT of a sum of independent variables equals the product of individual FTs, the resulting transform concentrates energy on a small effective support, enabling sparse recovery [s:041][s:027].
- **Counterfactual:** Without Fourier sparsity, one would fall back to learning the empirical distribution over the full domain of size $O(nk)$, requiring $\Theta(nk/\eps^2)$ samples — a linear dependence on $n$ that the Fourier approach eliminates entirely [s:042][s:002].

## 1. What Was the Problem?

The task is to learn an unknown $k$-SIIRV — the distribution of a sum of $n$ independent random variables each supported on $\{0, 1, \dots, k-1\}$ — from independent samples, within total variation distance $\eps$ [s:001][s:006]. The key question is how many samples are required and whether a computationally efficient algorithm exists [s:002]. Prior to this work, the best known algorithm for general $k$ used $\Omega(k^9/\eps^6)$ samples and time, which is far from the trivial lower bound of $\Omega(k/\eps^2)$ needed even to learn a single $k$-IRV [s:019]. For the special case $k=2$ (Poisson binomial distributions), a prior algorithm achieved $\widetilde{O}(1/\eps^2)$ samples but ran in quasi-polynomial time $(1/\eps)^{\text{polylog}(1/\eps)}$ [s:019]. The goal was to simultaneously achieve near-optimal sample complexity and polynomial running time [s:013][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The classical tool for bounding sample complexity is metric entropy — the log-size of the smallest $\eps$-cover — but this gives suboptimal upper bounds both quantitatively and qualitatively for $k$-SIIRVs [s:012]. The prior best algorithm for general $k$ from [DDOST13focs] used $\Omega(k^9/\eps^6)$ samples, a degree far too high to be tight [s:019]. For $k=2$, the prior algorithm from [DDS12stoc] achieved good sample complexity but required quasi-polynomial time, leaving a gap between information-theoretic and computational complexity [s:019]. No known complexity measure of a distribution family characterizes its sample complexity the way VC dimension does for Boolean functions [s:011]. The fundamental bottleneck was the lack of structural understanding of the space of $k$-SIIRVs — specifically, no one had identified a property of these distributions that could be exploited algorithmically to reduce sample complexity below the domain-size barrier [s:014][s:009].

## 3. What Solution Worked

The solution exploits the approximate sparsity of the Fourier transform of $k$-SIIRVs: the algorithm learns the distribution by estimating its DFT coefficients only on the effective support, where the transform has significant magnitude [s:002][s:026]. This yields a learning algorithm using $\widetilde{O}(k/\eps^2)$ samples in time $\widetilde{O}(k^3/\eps^2)$ [s:017]. The tight sample complexity is then established as $\Theta((k/\eps^2)\sqrt{\log(1/\eps)})$ — a matching upper and information-theoretic lower bound [s:021][s:022]. For $k=2$ (PBDs), a sample-optimal algorithm runs in sample-linear time $O((1/\eps^2)\sqrt{\log(1/\eps)})$ [s:024]. The approach also yields a proper $\eps$-cover of size $n \cdot (1/\eps)^{O(k\log(1/\eps))}$ constructible in polynomial time, with a matching lower bound proving cover optimality [s:030][s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Fourier factorization:** The DFT of a sum of $n$ independent $k$-IRVs equals the product of their individual DFTs, so the transform of any $k$-SIIRV is a product of $n$ degree-$(k-1)$ trigonometric polynomials [s:041].
2. **Approximate sparsity established:** Any $k$-SIIRV with "large" variance has a Fourier transform with "small" effective support — meaning most Fourier coefficients have negligible magnitude [s:027][s:028].
3. **Sparse Fourier estimation:** The algorithm estimates only the significant Fourier coefficients within the effective support, using $O(k/\eps^2)$ samples per coefficient region, avoiding the full domain of size $O(nk)$ [s:002][s:017].
4. **Hypothesis output via DFT:** The learned hypothesis $\hat{h}$ is represented by its sparse DFT, which immediately gives a fast evaluation oracle and an efficient approximate sampler [s:018][s:039].
5. **Tight lower bound via geometric characterization:** A novel geometric characterization of the space of $k$-SIIRVs enables proving that any $\eps$-cover must have size at least $n \cdot (1/\eps)^{\Omega(k\log(1/\eps))}$, which translates into the $\Omega((k/\eps^2)\sqrt{\log(1/\eps)})$ sample lower bound [s:033][s:034][s:021].
6. **Sharp $\sqrt{\log(1/\eps)}$ factor:** The covering number's quasi-polynomial dependence on $1/\eps$ — rather than polynomial — produces the $\sqrt{\log(1/\eps)}$ gap above the naive $k/\eps^2$ bound, a fact unachievable through standard metric entropy arguments [s:022][s:034].

## 5. Concrete Walkthrough / Core Equation

Consider a toy case: $k=2$, $n=3$, so we sum 3 independent Bernoulli-like variables each on $\{0,1\}$. The DFT of a single $k$-IRV $X_i$ at frequency $j$ is $\hat{X}_i(j) = \mathbb{E}[\omega^{jX_i}]$ where $\omega = e^{2\pi i / (nk)}$. For a sum $X = X_1 + X_2 + X_3$, the DFT factors as $\hat{X}(j) = \prod_{i=1}^3 \hat{X}_i(j)$ [s:041]. If each $X_i$ has mean $p_i$, then $\hat{X}_i(j) = (1-p_i) + p_i \omega^j$, and the product structure means the transform's magnitude decays rapidly away from $j=0$ when the variance is large — this is the approximate sparsity [s:027].

```python
# [d:toy_check]
import numpy as np

# Toy: k=2, n=3, three independent Bernoulli(0.7) variables
p = 0.7
n, k = 3, 2
N = n * k  # domain size = 6, support {0,...,5}

# True distribution: convolution of 3 Bernoulli(0.7) on {0,1}
single = np.array([1 - p, p])
dist = single.copy()
for _ in range(n - 1):
    dist = np.convolve(dist, single)

# Compute DFT of the full distribution over domain of size N=6
omega = np.exp(2j * np.pi / N)
frequencies = np.arange(N)
dft_full = np.array([np.sum(dist * omega**(j * frequencies)) for j in range(N)])

# Compute DFT of a single k-IRV over the SAME domain size N=6
# (embed the 2-point pmf into length-N array, then take N-point DFT)
single_embedded = np.zeros(N)
single_embedded[0] = 1 - p
single_embedded[1] = p
single_dft = np.array([np.sum(single_embedded * omega**(j * frequencies)) for j in range(N)])

# Fourier factorization: DFT of sum = product of individual DFTs
dft_product = single_dft ** n

# Verify the factorization property
assert np.allclose(dft_full, dft_product, atol=1e-12), "Fourier factorization failed"

# Verify approximate sparsity: energy concentrates at low frequencies
magnitudes = np.abs(dft_full)
energy_at_zero = magnitudes[0] / np.sum(magnitudes)
assert energy_at_zero > 0.3, "Expected concentration at low frequencies"
print("Fourier factorization and approximate sparsity verified.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The approach is verified by matching upper and lower bounds: the algorithm achieves $O((k/\eps^2)\sqrt{\log(1/\eps)})$ samples and the information-theoretic lower bound is $\Omega((k/\eps^2)\sqrt{\log(1/\eps)})$, so the characterization is tight up to constants [s:021][s:022]. The cover upper bound $n \cdot (1/\eps)^{O(k\log(1/\eps))}$ matches the lower bound $n \cdot (1/\eps)^{\Omega(k\log(1/\eps))}$, confirming optimality of the construction [s:030][s:033]. However, the sample-optimal algorithm for general $k$ (Theorem 2) runs in time exponential in $k$ — only the $k=2$ case achieves sample-linear time [s:023][s:024]. The Fourier sparsity property depends on the variance being "large"; for $k$-SIIRVs with very small variance, the effective support of the Fourier transform may be larger, potentially degrading the algorithm's efficiency [s:027]. The method also does not extend trivially beyond sums of independent integer random variables — the multiplicative Fourier structure is essential and does not apply to dependent or continuous-sum settings [s:041][s:026].
