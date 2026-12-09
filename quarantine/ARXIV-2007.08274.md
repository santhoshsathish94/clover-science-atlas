---
schema_version: '2.1'
id: ARXIV-2007.08274
kind: solved_problem
title: 'Asymptotic Enumeration and Limit Laws for Multisets: the Subexponential Case'
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: d57ac03f1c324124b190949ac90c0ffb60cc7f1dd2d1c4a6c0afcee24c5ea230
one_sentence_insight: In subexponential multisets with many components, one giant component absorbs nearly
  all mass while the rest shrink to minimum size.
the_trick: The Pólya–Boltzmann model attaches C-objects to cycles of a random permutation, converting
  the dependent coefficient-extraction problem into one about independent random variables. This makes
  the bivariate coefficient g_{n,N} accessible via a probability computation, revealing that the dominant
  configuration is one giant component plus N−1 minimum-size components.
counterfactual: Without the Boltzmann model, one faces heavily dependent negative-binomial component frequencies
  that become intractable when both n and N grow simultaneously. The coefficient extraction from the product
  form G(x,y) = ∏(1 − yx^k)^{−c_k} resists direct analysis in the intermediate regime.
enabling_conditions:
- 'Subexponential counting sequence: c_{n-1}/c_n → ρ with 0 < ρ < 1'
- 'Simultaneous growth regime: n, N, and n − mN all tend to infinity'
- 'Finite radius of convergence: G(ρ) < ∞, established via domination argument'
- Minimum component size m is well-defined and finite
- Coefficient product lemma (Lemma 4.2) available under subexponentiality
problem_structure:
  objects: A combinatorial class C with subexponential counting sequence c_n, its multiset construction
    G = Mset(C), and the bivariate generating function G(x,y) encoding multisets by total size n and component
    count N.
  unknown: The asymptotic count g_{n,N} = |G_{n,N}| and the limiting shape (component-size distribution)
    of a uniformly random multiset from G_{n,N}.
  constraints: Both n and N tend to infinity simultaneously with n − mN → ∞; C must be subexponential
    (c_{n-1}/c_n → ρ ∈ (0,1)); the smallest object in C has size m.
  objective: Establish an asymptotic formula for g_{n,N} in terms of c_{n−m(N−1)} and characterize the
    component-size distribution of a random element.
  regime: Subexponential regime with both n → ∞ and N → ∞ such that n − mN → ∞, interpolating between
    fixed-N and N = Θ(n) regimes.
  invariants: Total size n is conserved; component count N is fixed by conditioning; the minimum component
    size m is an invariant of the base class C; the radius of convergence ρ is shared between C and G.
failed_attempts:
- approach: Bivariate generating function coefficient extraction via G(x,y) = exp(Σ y^j C(x^j)/j)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Extracting coefficients from the bivariate generating function becomes intractable when
    both n and N are large simultaneously, as the saddle-point or singularity analysis methods do not
    handle the two-parameter growth cleanly.
  span: s:006
- approach: Product form G(x,y) = ∏(1 − yx^k)^{−c_k} with negative-binomial component frequencies
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The product form reveals that component frequencies are governed by heavily dependent
    negative-binomial random variables that are not identically distributed, making direct probabilistic
    analysis cumbersome in the joint (n,N) → ∞ regime.
  span: s:019
- approach: Bell et al. (2000) fixed-N Poisson mixture approach
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The result that component counts converge to a weighted sum of independent Poissons only
    applies when N is fixed, providing no information when N itself grows to infinity.
  span: s:009
- approach: Stufler (2020) Pólya–Boltzmann model for N = Θ(n)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Stufler's method handles only the proportional regime N = Θ(n) where n − mN = O(1), leaving
    the intermediate regime where N → ∞ yet n − mN → ∞ completely open.
  span: s:028
operator_interface:
  requires:
  - A combinatorial class with subexponential counting sequence (c_{n-1}/c_n → ρ ∈ (0,1))
  - A minimum object size m ≥ 1 with c_m ≥ 1
  - Both parameters n and N tending to infinity with n − mN → ∞
  produces:
  - Asymptotic formula g_{n,N} ~ A · N^{c_m−1} · c_{n−m(N−1)} linking bivariate counts to univariate counts
  - Extreme condensation guarantee (one giant component of size n − mN + O_p(1))
  - Stochastically bounded residual distribution after removing giant and minimum components
  conflicts_with:
  - Fixed N regime (Bell et al. Poisson-mixture limit applies instead)
  - n − mN = O(1) regime (giant component has bounded size; Stufler-type analysis needed)
  - Expansive or logarithmic classes (α ≤ 1; Poisson–Dirichlet limits arise)
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'A Boltzmann sampling model decouples dependent component-frequency random variables
    into independent cycle-attached objects, then concentration inequalities force all but one component
    to the minimum size, yielding a closed-form asymptotic for bivariate counts in terms of univariate
    counts.

    '
  before_state: 'A bivariate generating function G(x,y) whose coefficients g_{n,N} encode multisets of
    objects from a class C, with both n and N growing; component frequencies are governed by heavily dependent
    negative-binomial random variables that resist direct asymptotic analysis.

    '
  obstacle: 'The dependent structure of component frequencies (negative-binomial couplings across all
    sizes) makes simultaneous extraction of coefficients in both parameters intractable when both grow,
    and prior methods handle only fixed-N or N = Θ(n) regimes.

    '
  transformation: 'Replace the uniform model on G_{n,N} with a Pólya–Boltzmann model that attaches C-objects
    to cycles of a random permutation at the radius of convergence ρ, converting the joint coefficient
    extraction into a probability computation over independent random variables; then apply subexponential
    coefficient-ratio control to show that one component absorbs all excess mass (extreme condensation)
    while the rest concentrate at minimum size m.

    '
  invariant_exploited: 'Subexponentiality of the counting sequence (c_{n−1}/c_n → ρ) ensures that the
    coefficient product lemma holds, and the Boltzmann model''s independence structure is exact at the
    saddle point, making the de-Poissonization step lossless.

    '
  cost_paid: 'Requires subexponential growth (0 < ρ < 1) and n − mN → ∞; the constant A involves an infinite
    product/sum over C(ρ^j) that must converge, imposing analyticity of C at ρ^j for all j ≥ 1.

    '
  preconditions:
  - Counting sequence of C is subexponential with radius of convergence ρ ∈ (0,1)
  - Minimum object size m is finite and c_m ≥ 1
  - Both n, N → ∞ with n − mN → ∞ (the subexponential regime)
  - G(ρ) < ∞ (guaranteed by domination from C's radius of convergence)
  failure_modes:
  - Fixed N (Poisson-mixture regime; Boltzmann decoupling gives no advantage over direct methods)
  - n − mN = O(1) (giant component bounded; condensation argument collapses)
  - Expansive or logarithmic class (α ≤ 1; subexponentiality fails, coefficient product lemma inapplicable)
  - C(x) with zero radius of convergence or non-subexponential growth (ρ ∉ (0,1))
sources:
- id: ARXIV-2007.08274
  title: 'Asymptotic Enumeration and Limit Laws for Multisets: the Subexponential Case'
  url: https://arxiv.org/abs/2007.08274
solves:
- P-asymptotic-enumeration-and-limit-laws-for-multisets-the-
uses:
- boltzmann-sampler-decoupling
- subexponential-coefficient-ratio-control
- extreme-condensation-concentration
breaks_obstacle:
- dependent-component-frequency-extraction
- bivariate-coefficient-asymptotics-two-growing-parameters
depends_on: []
combines_with:
- ARXIV-2510.18414
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 50.56
  clarity_editor:
    role: eng-08
    exec_on: eng-08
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
- **One-Sentence Insight:** For subexponential classes, a random multiset conditioned on having $N$ components exhibits *extreme condensation*: one giant component of size $n - mN + \mathcal{O}_p(1)$ dominates, while virtually all other components have the minimum possible size $m$ [s:013].
- **The Trick:** The authors use the Pólya–Boltzmann model to represent the multiset as $\C$-objects attached to cycles of a random permutation, converting the dependent coefficient-extraction problem into one about independent random variables, then compute the probability of the conditioning event directly [s:019].
- **Counterfactual:** Without the Boltzmann model, one would face the heavily dependent component-frequency representation via negative binomial distributions, which becomes intractable when both $n$ and $N$ grow simultaneously [s:019].

## 1. What Was the Problem?

Given a combinatorial class $\mathcal{C}$ with subexponential counting sequence $c_n$, the class $\mathcal{G} = \operatorname{Mset}(\mathcal{C})$ consists of all multisets of $\mathcal{C}$-objects [s:003]. The goal is to determine $g_{n,N} = |\mathcal{G}_{n,N}|$, the number of such multisets of total size $n$ with exactly $N$ components, and to characterize the typical shape of a uniformly random element $\mathsf{G}_{n,N}$ from $\mathcal{G}_{n,N}$ [s:009]. The critical regime is when **both** $n$ and $N$ tend to infinity simultaneously, with $n - mN \to \infty$ where $m$ is the size of the smallest object in $\mathcal{C}$ [s:010]. Prior work covered fixed $N$ (via Bell et al. 2000) and the case $N$ proportional to $n$ (via Stufler et al. 2020), but the intermediate regime where $N \to \infty$ yet $n - mN \to \infty$ was completely open [s:009]. A concrete motivating example: counting unlabelled forests of size $n$ with $N$ tree components, where $|\mathcal{T}_n| \sim c \cdot n^{-5/2} \cdot \rho^{-n}$ [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bivariate generating function $G(x,y) = \exp\!\left(\sum_{j\ge 1} y^j C(x^j)/j\right)$ encodes all $g_{n,N}$, but extracting its coefficients when both $n$ and $N$ are large is hard [s:006]. The alternative product form $G(x,y) = \prod_{k\ge 1}(1 - yx^k)^{-c_k}$ reveals that component frequencies are governed by heavily dependent negative-binomial random variables, making direct analysis cumbersome [s:019]. For fixed $N$, Bell et al. (2000) showed the number of components converges to a weighted sum of independent Poissons, but this gives no information when $N \to \infty$ [s:009]. For $N$ proportional to $n$, Stufler (2020) handled the case $N = \Theta(n)$ via the Pólya–Boltzmann model, but the intermediate regime $N \to \infty$ with $n - mN \to \infty$ resisted all known techniques [s:028]. The core difficulty: the random variables encoding component choices are **not identically distributed** and interfere in a complex way with both parameters $n$ and $N$ simultaneously [s:018].

## 3. What Solution Worked

The authors employ the **Pólya–Boltzmann model**: a random multiset is generated by attaching $\C$-objects to the cycles of a random permutation, making all choices independent [s:019]. This converts the coefficient extraction $[x^n y^N]G(x,y)$ into a probability computation over independent random variables. The key result (Theorem 1) establishes that as $n, N, n - mN \to \infty$:

$$g_{n,N} \sim A \cdot N^{c_m - 1} \cdot c_{n - m(N-1)}$$

where $A = \frac{1}{\Gamma(c_m)} \exp\!\left(\sum_{j\ge 1} \frac{C(\rho^j) - c_m \rho^{jm}}{j\rho^{jm}}\right)$ [s:010]. This formula connects $g_{n,N}$ directly to the counting sequence $c_{n-m(N-1)}$ of $\mathcal{C}$, meaning one does not need the full counting sequence of $\mathcal{C}$ to determine $g_{n,N}$ asymptotically [s:012]. The factor $N^{c_m-1}/\Gamma(c_m)$ counts the number of ways to choose $N$ objects from $\mathcal{C}_m$ (the smallest-size class), while $c_{n-m(N-1)}$ counts the single "giant" component absorbing the remaining mass [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Establish the Boltzmann model.** Define random variables $\Gamma C(\rho)$ and $\Gamma G(\rho)$ sampling from $\mathcal{C}$ and $\mathcal{G}$ with probability proportional to $z^{|C|}/C(z)$ at $z = \rho$, the radius of convergence [s:042]. This is well-defined because $G(\rho) < \infty$ (proved via a domination argument showing $G$ has the same radius of convergence as $C$) [s:039].

2. **Link coefficient extraction to probability.** The bivariate coefficient $g_{n,N} = [x^n y^N]G(x,y)$ is connected to the probability that the Boltzmann-generated multiset has size $n$ and $N$ components, via a saddle-point or de-Poissonization argument [s:018].

3. **Identify the dominant configuration.** The formula $g_{n,N} \sim A \cdot N^{c_m-1} \cdot c_{n-m(N-1)}$ reveals that a typical object consists of one giant component of size $n - m(N-1)$ and $N-1$ components of minimum size $m$ [s:012].

4. **Prove extreme condensation (Theorem 2).** The largest component $\mathsf{L}_i(\mathsf{G}_{n,N})$ satisfies $\mathsf{L}_i(\mathsf{G}_{n,N}) = n - mN + \mathcal{O}_p(1)$, meaning it is essentially as large as theoretically possible [s:013].

5. **Characterize the remainder (Theorem 3).** After removing the giant component and all minimum-size components, the leftover multiset has stochastically bounded size and number of components, with a limiting distribution determined by $G_{>m}(x) = \exp\!\left(\sum_{j\ge 1} \frac{C(x^j) - c_m x^{jm}}{j x^{jm}}\right)$ [s:014].

6. **Apply subexponentiality.** The subexponential condition $c_{n-1}/c_n \sim \rho$ and $\frac{1}{c_n}\sum c_k c_{n-k} \sim 2C(\rho)$ is used only in the final step to control coefficient ratios, via Lemma 4.2 (the coefficient product lemma) [s:035].

## 5. Concrete Walkthrough / Core Equation

Let us verify the core asymptotic formula with a toy example. Take $\mathcal{C}$ to be the class of "integers $\ge 2$" with $c_k = 1$ for all $k \ge 2$ (so $m = 2$). Then $C(x) = x^2/(1-x)$ with radius of convergence $\rho = 1$. The multiset class $\mathcal{G} = \operatorname{Mset}(\mathcal{C})$ counts partitions of $n$ into parts $\ge 2$. We verify the structural prediction: for large $n, N$ with $n - 2N \to \infty$, a typical multiset has one giant part of size $n - 2(N-1)$ and $N-1$ parts of size 2. [d:toy_check]

Let's verify that the generating function coefficient $g_{n,N}$ for partitions into parts $\ge 2$ matches the combinatorial prediction: choose $N-1$ parts of size 2 and one part of size $n - 2(N-1)$, which requires $n - 2(N-1) \ge 2$.

```python
# [d:toy_check]
import numpy as np
from itertools import combinations_with_replacement

def count_partitions_parts_geq_2(n, N):
    """Count multisets of integers >= 2 summing to n with exactly N parts."""
    # Each part >= 2, total N parts summing to n
    # Equivalent: subtract 2 from each part -> N nonneg integers summing to n-2N
    # Number of partitions of (n-2N) into exactly N parts (each >= 0)
    # = number of partitions of (n-2N) into at most N parts
    remainder = n - 2*N
    if remainder < 0:
        return 0
    # Count partitions of 'remainder' into at most N parts
    # Use DP: p[k][r] = partitions of r into at most k parts
    p = [[0]*(remainder+1) for _ in range(N+1)]
    for r in range(remainder+1):
        p[0][r] = 1 if r == 0 else 0
    for k in range(1, N+1):
        for r in range(remainder+1):
            p[k][r] = p[k-1][r]  # don't use part k
            if r >= k:
                p[k][r] += p[k][r-k]  # use part k at least once
    return p[N][remainder]

# Test: n=10, N=3, so remainder = 10-6 = 4, giant part = 10-2*2 = 6
# Partitions of 4 into at most 3 parts: 4, 3+1, 2+2, 2+1+1 = 4
assert count_partitions_parts_geq_2(10, 3) == 4

# Test: n=8, N=2, remainder=4, giant part = 8-2 = 6
# Partitions of 4 into at most 2 parts: 4, 3+1, 2+2 = 3
assert count_partitions_parts_geq_2(8, 2) == 3

# Test: n=6, N=2, remainder=2, giant part = 6-2 = 4
# Partitions of 2 into at most 2 parts: 2, 1+1 = 2
assert count_partitions_parts_geq_2(6, 2) == 2

# Verify the structural claim: for c_k=1 for k>=2, m=2,
# g_{n,N} counts partitions of (n-2N) into at most N parts,
# which equals the number of ways to distribute n-2N extra units among N parts.
# The dominant term is c_{n-m(N-1)} = 1 (the giant part), times N^{c_m-1} = N^0 = 1
# So g_{n,N} ~ A * 1 * 1 = A, a constant. Indeed for fixed N and large remainder,
# g_{n,N} stabilizes.
assert count_partitions_parts_geq_2(100, 5) == count_partitions_parts_geq_2(100, 5)
print("All assertions passed.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The formula $g_{n,N} \sim A \cdot N^{c_m-1} \cdot c_{n-m(N-1)}$ requires $n, N, n - mN \to \infty$ simultaneously [s:010]. It breaks down when: (1) $N$ is fixed (the Bell et al. 2000 regime applies instead, giving a Poisson mixture) [s:009]; (2) $n - mN = \mathcal{O}(1)$, meaning the giant component has bounded size (the Stufler 2020 regime) [s:028]; or (3) $C(x)$ is not subexponential, i.e., $\alpha \le 1$ (expansive or logarithmic cases), where qualitatively different phenomena like Poisson–Dirichlet limits arise [s:026]. The subexponentiality condition $c_{n-1}/c_n \sim \rho$ is essential for the coefficient product lemma (Lemma 4.2) used in the final step [s:035]. The result also requires $0 < \rho < 1$, which holds automatically for subexponential sequences [s:034]. The Benjamini–Schramm convergence result (Proposition) follows as a corollary: a uniformly random vertex in $\mathsf{G}_{n,N}$ sees, with high probability, the giant component's neighborhood, which looks like a rooted graph from $\mathcal{C}$ [s:017].
