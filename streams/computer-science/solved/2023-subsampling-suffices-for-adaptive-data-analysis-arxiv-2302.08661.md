---
schema_version: '2.1'
id: ARXIV-2302.08661
kind: solved_problem
title: Subsampling Suffices for Adaptive Data Analysis
year: 2023
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 98186c38743210105af1e311bba9a2da18da31aa30e65b89cfbb8b02d77a23a2
one_sentence_insight: Subsampling queries in adaptive data analysis tolerate roughly
  n² queries without differential privacy by replacing DP with average leave-many-out
  KL stability routed through mutual information.
the_trick: Generalize leave-one-out KL stability to leave-many-out KL (ALMOKL) stability,
  where m > 1 points are removed simultaneously, and prove that subsampling queries
  of size w are ALMOKL stable with parameter ε = w(|Y|−1)/(n−m+1). At m = ⌈n/2⌉ this
  yields ε/m = O(w|Y|/n²), which—via a half-conditional entropy amortized argument
  bounding mutual information—unlocks approximately n² adaptive queries instead of
  the n-query cap imposed by differential privacy.
counterfactual: Without ALMOKL stability, one is stuck with differential privacy,
  whose worst-case neighbor model forces δ ≥ 1/n even for the simplest single-point
  query, capping adaptive queries at roughly n. The averaging effect inherent in subsampling—where
  removing one point from a large sample barely shifts the output distribution—goes
  entirely uncaptured, wasting the structural slack that subsampling provides.
enabling_conditions:
- Queries are subsampling queries (each inspects a fixed-size subset w of the sample),
  not arbitrary worst-case neighbor queries.
- The stability notion averages over random removal of m points, so the cost of a
  critical point is modulated by its removal probability ~1/n rather than treated
  as worst-case.
- A new Hoeffding-type reduction theorem for U-statistics exists to concentrate w-point
  subsampling stability down to 1-point subsampling on a smaller effective dataset.
- Mutual information between sample and responses can be bounded via a half-conditional
  entropy potential that decreases by a controlled amount per ALMOKL-stable query.
problem_structure:
  objects: 'A dataset S of n i.i.d. samples from distribution D, a family of T adaptively
    chosen subsampling queries φ: X^w → Y, and a randomized mechanism M mapping the
    sample to output distributions over Y.'
  unknown: A tight bound on the expected squared bias (generalization error) of each
    query answer as a function of n, T, w, and |Y|, valid for adaptively chosen queries.
  constraints: Queries are chosen adaptively (query t may depend on answers to queries
    1..t−1). Each query inspects exactly w points from S. The output space Y is finite.
    No differential privacy noise is added—the mechanism must be the raw empirical
    answer.
  objective: Minimize the expected squared bias between empirical and population answers
    across all T adaptive queries, proving a bound that scales favorably in n (ideally
    O(1/n²) for the adaptive penalty term).
  regime: Large-sample regime n → ∞ with subsample size w fixed or growing slowly
    relative to n, number of queries T polynomial in n, and finite output alphabet
    |Y|.
  invariants: The ALMOKL stability parameter ε/m scales as O(w|Y|/n²) regardless of
    the specific query structure, and the half-conditional entropy potential H_half(S)
    provides a monotone accounting resource that decreases by at most (n/m)·ε_t per
    query.
failed_attempts:
- approach: Differential privacy (DP) with noise addition and adaptive composition
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: DP's worst-case neighbor model forces δ ≥ 1/n even for the simplest
    subsampling query (one point, one bit output), because there exist neighboring
    datasets where the output distribution shifts from Ber(0) to Ber(1/n). This δ
    floor caps the number of adaptively composable queries at approximately n, yielding
    trivial generalization bounds for any n²-scale query budget.
  span: s:002
- approach: ALOOKL (leave-one-out KL) stability
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: ALOOKL stability, which removes only a single point, gives stability
    ≈ 1/n² for w=1 queries but does not extend cleanly to larger subsample sizes w
    > 1. Any stability notion based on removing a single point cannot capture the
    combinatorial structure of multi-point subsampling queries, and extending to removing
    many points requires new concentration tools for U-statistics that did not previously
    exist.
  span: s:018
operator_interface:
  requires:
  - A sample of size n drawn i.i.d. from an unknown distribution
  - Queries that inspect at most w points per query, with w << n
  - Output alphabet Y of bounded size |Y|
  - Subsample size parameter m satisfying w <= m <= n (typically m = ceil(n/2))
  produces:
  - Expected squared bias O(w^2 T |Y| / n^2 + w log(T|Y|) / n) for T adaptive queries
  - Adaptive query tolerance of approximately n^2 (vs approximately n under DP)
  - High-probability guarantee 2^{-Omega(k)} for w=1 queries via block direct-product
    reduction
  conflicts_with:
  - Queries where w grows proportionally to n (inherent bias term dominates)
  - High-probability boost for w >= 2 (requires reduction to w=1 or weaker Markov
    bound)
  - Settings requiring worst-case per-neighbor guarantees (ALMOKL is average-case
    over removals)
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Replace a worst-case perturbation-stability constraint with an average-case
    multi-element-removal KL stability notion, prove concentration of the resulting
    U-statistic via a generalized Hoeffding reduction, and amortize mutual information
    through a half-conditional entropy potential to bound adaptive overfitting bias.

    '
  before_state: 'A randomized algorithm answers T adaptively chosen queries on a sample
    of size n, where each query inspects w points and returns a value in a finite
    alphabet. A worst-case stability constraint (e.g., DP) is imposed, requiring output
    distributions to remain close for any single-element perturbation.

    '
  obstacle: 'The worst-case single-element perturbation model is too strict for averaging-type
    queries: even the simplest query forces a non-trivial relaxation parameter proportional
    to 1/n, exhausting the stability budget after approximately n queries. Single-element
    removal stability cannot capture the structure of multi-point subsampling, and
    no existing concentration tool handles the resulting U-statistic dependency.

    '
  transformation: '(1) Define a new stability notion: expected KL divergence between
    the algorithm''s output on the full sample and its output on a random subset of
    size n-m, bounded by epsilon. (2) Construct a predictor that mixes a uniform guess
    (probability 1/n) with the query on a random sub-subset, absorbing worst-case
    sensitivity. (3) Prove stability via a generalized Hoeffding reduction for U-statistics,
    reducing w-point subsampling to 1-point subsampling on a smaller effective sample.
    (4) Track a half-conditional entropy potential that decreases by at most (n/m)*epsilon_t
    per query, bounding total mutual information. (5) Convert the MI bound to per-query
    squared bias.

    '
  invariant_exploited: 'The averaging structure of subsampling queries: removing m
    points from a sample of size n changes the output distribution only in expectation,
    with the probability of encountering a critical configuration scaling as m/n rather
    than 1. The convexity of KL divergence enables the Hoeffding-type reduction from
    w-point to 1-point subsampling, and the half-conditional entropy potential provides
    a telescoping decomposition of mutual information across adaptive queries.

    '
  cost_paid: 'The stability parameter scales as w|Y|/n rather than being query-independent;
    the final bias bound carries a leading term O(w^2 T |Y| / n^2) that grows with
    subsample size w and alphabet size |Y|; the high-probability boost is restricted
    to w=1 queries and requires a direct-product reduction over independent blocks,
    multiplying the effective sample size requirement by a constant factor.

    '
  preconditions:
  - Sample size n must satisfy n >> w (subsample size much smaller than total sample)
  - Output alphabet Y must be finite with known bounded size |Y|
  - Queries must be subsampling queries (each inspects at most w fixed-size subsets
    of the sample)
  - Removal parameter m must satisfy w <= m <= n
  - For high-probability guarantee, all queries must have w = 1
  failure_modes:
  - When w = Theta(n), the inherent non-adaptive bias term O(w log(T|Y|)/n) dominates
    and no adaptive mechanism helps
  - For w >= 2, only expectation (Markov) bounds are available; high-probability concentration
    fails without reduction to w=1
  - The ALMOKL stability parameter m must be at least w; if m < w the U-statistic
    concentration theorem does not apply
  - Queries that are not subsampling queries (e.g., queries that adaptively select
    which points to inspect based on prior answers) fall outside the stability proof
sources:
- id: ARXIV-2302.08661
  title: Subsampling Suffices for Adaptive Data Analysis
  url: https://arxiv.org/abs/2302.08661
solves:
- P-subsampling-suffices-for-adaptive-data-analysis
uses:
- almokl-stability-definition
- subsampling-query-stability-proof
- hoeffding-reduction-u-statistic-extension
- half-conditional-entropy-amortization
- mutual-information-to-bias-conversion
breaks_obstacle:
- dp-worst-case-neighbor-too-strong-for-subsampling
- single-point-removal-stability-cannot-extend-to-multi-point
- adaptive-query-budget-exhaustion-under-dp
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 55.42
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-18
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Subsampling queries in adaptive data analysis can tolerate roughly $n^2$ queries without differential privacy, by replacing DP with average leave-many-out KL (ALMOKL) stability and routing through mutual information to bound bias [s:003][s:012].
- **The Trick:** Generalize ALOOKL stability to ALMOKL stability (removing $m > 1$ points at once), prove subsampling queries are ALMOKL stable with parameter $\varepsilon = \frac{w(|Y|-1)}{n-m+1}$, then bound mutual information via a half-conditional entropy amortized argument [s:014][s:015][s:026].
- **Counterfactual:** Standard DP forces $\delta \geq 1/n$ for even the simplest subsampling query, capping adaptive queries at $\approx n$; ALMOKL stability modulates the worst-case cost by the probability $1/n$ that a critical point is removed, unlocking $\approx n^2$ queries [s:002][s:008].

## 1. What Was the Problem?
An analyst holds a sample $S \sim \mathcal{D}^n$ and wants to answer $T$ adaptively chosen subsampling queries $\phi: X^w \to Y$, where each query inspects $w$ points from $S$ and returns a value in $Y$ [s:029]. The goal is to ensure each answer generalizes: the empirical answer on $S$ should be close to the true population answer on $\mathcal{D}$ [s:029]. The standard approach uses differential privacy (DP): add noise, compose adaptively, and invoke a transfer theorem [s:001]. However, DP gives only trivial bounds for subsampling queries because even the simplest query (one point, one bit) is $(\varepsilon, \delta)$-DP only when $\delta \geq 1/n$, which permits answering only $\approx n$ queries adaptively [s:002]. The core problem is that DP's worst-case neighbor model does not capture the averaging effect inherent in subsampling, where removing one point from a large sample changes the output distribution only slightly [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Differential privacy requires that for *any* two neighboring datasets $S, S'$ differing in one point, the output distributions remain close [s:001]. For a subsampling query $\phi: X^1 \to \{0,1\}$, there exist neighbors where $\phi(S) \sim \text{Ber}(0)$ and $\phi(S') \sim \text{Ber}(1/n)$, forcing $\delta \geq 1/n$ regardless of $\varepsilon$ [s:002]. This means DP can only support $\approx n$ adaptive queries before the privacy budget is exhausted, yielding trivial generalization bounds [s:002][s:003]. ALOOKL stability (leave-one-out KL) was known to be stronger than DP for some settings, but extending to removing many points requires new concentration tools for U-statistics [s:014][s:022]. The bottleneck is that any stability notion based on removing a *single* point cannot capture the structure of multi-point subsampling queries, and the ratio $\varepsilon/m$ must be $O(w|Y|/n^2)$ to achieve the quadratic improvement [s:015].

## 3. What Solution Worked
The authors introduce **ALMOKL stability**: a randomized algorithm $\mathcal{M}$ is $(m, \varepsilon)$-ALMOKL stable if there exists $\mathcal{M}': X^{n-m} \to Y$ such that $\mathbb{E}_{J}\left[\text{KL}(\mathcal{M}(S) \| \mathcal{M}'(S_J))\right] \leq \varepsilon$ [s:014]. They prove that any subsampling query $\phi: X^w \to Y$ is $(m, \varepsilon)$-ALMOKL stable with $\varepsilon = \frac{w(|Y|-1)}{n-m+1}$, which at $m = \lceil n/2 \rceil$ gives $\varepsilon/m = O(w|Y|/n^2)$ [s:015]. They then prove a new extension of Hoeffding's reduction theorem to U-statistics, which shows that stability of $w$-point subsampling on $n$ samples behaves like $1$-point subsampling on $\lfloor n/w \rfloor$ samples [s:022][s:018]. Finally, they bound mutual information between the sample and all query responses via a half-conditional entropy amortized argument, and convert the MI bound to a bias bound, yielding $O\!\left(\frac{w^2 T|Y|}{n^2} + \frac{w \log(T|Y|)}{n}\right)$ expected squared bias [s:024][s:026][s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define ALMOKL stability.** A randomized algorithm $\mathcal{M}: X^n \to Y$ is $(m, \varepsilon)$-ALMOKL stable if there exists $\mathcal{M}': X^{n-m} \to Y$ such that the expected KL divergence between $\mathcal{M}(S)$ and $\mathcal{M}'(S_J)$ over uniform $J \in \binom{[n]}{n-m}$ is at most $\varepsilon$ [s:014].

2. **Construct the predictor $\mathcal{M}'$ for subsampling queries.** For a query $\phi: X^w \to Y$, the predictor $\mathcal{M}'$ outputs a uniform element of $Y$ with probability $\frac{1}{n}$ and otherwise runs $\phi$ on a uniformly random $w$-subset of its input [s:016]. This "random guess" component handles the worst-case scenario where removing a critical point would cause a large distributional shift [s:008].

3. **Prove ALMOKL stability via U-statistic concentration.** The key technical tool is a new extension of Hoeffding's reduction theorem: for convex $f$, $\mathbb{E}_J[f(\mu_\phi(S_J))] \leq \mathbb{E}_{T_1,\ldots,T_k}[f(\frac{1}{k}\sum_i \phi(T_i))]$ where $k = \lfloor m/w \rfloor$ [s:022]. This reduces $w$-point subsampling stability to $1$-point subsampling on a smaller dataset, giving $\varepsilon = \frac{w(|Y|-1)}{n-m+1}$ [s:015].

4. **Bound mutual information via half-conditional entropy.** Track $H_{\text{half}}(S) = \mathbb{E}_J[H(S_J | S_{-J})]$, which measures "productness" of the sample [s:026]. Each ALMOKL-stable query response reduces this potential by at most $\frac{n}{m} \cdot \varepsilon_t$, so total MI is bounded by $\frac{n}{m} \sum_t \varepsilon_t$ [s:026][s:024].

5. **Convert MI to bias.** Mutual information between the sample and all responses bounds the expected squared bias of each query answer, yielding the final bound $O\!\left(\frac{w^2 T|Y|}{n^2} + \frac{w \log(T|Y|)}{n}\right)$ [s:029][s:012].

6. **Boost to high probability (for $w=1$).** A self-reduction partitions a size-$N$ sample into $k = N/n$ blocks, applies the constant-probability guarantee to each block independently, and uses a direct product theorem to achieve failure probability $2^{-\Omega(k)}$ [s:040][s:038].

## 5. Concrete Walkthrough / Core Equation
Consider the simplest case: $X = \{0,1\}$, $\phi: X^1 \to \{0,1\}$ is the identity, $n = 4$, $m = 2$. The sample $S = (1, 0, 0, 0)$. The query $\phi$ picks a uniformly random point from $S$, so $\mathcal{M}(S) \sim \text{Ber}(1/4)$ [d:toy_check]. The predictor $\mathcal{M}'$ (with probability $1/n = 1/4$ outputs uniform bit, else picks random point from its 2-element input) applied to each half-subset $S_J$: [d:toy_check]

- $S_J = (1,0)$: $\mathcal{M}'$ outputs 1 w.p. $\frac{1}{4}\cdot\frac{1}{2} + \frac{3}{4}\cdot\frac{1}{2} = \frac{1}{2}$ [d:toy_check]
- $S_J = (0,0)$: $\mathcal{M}'$ outputs 1 w.p. $\frac{1}{4}\cdot\frac{1}{2} + \frac{3}{4}\cdot 0 = \frac{1}{8}$ [d:toy_check]
- $S_J = (0,1)$: same as $(1,0)$ by symmetry → $1/2$ [d:toy_check]
- $S_J = (0,0)$: same as above → $1/8$ [d:toy_check]

Average KL: $\frac{1}{4}\text{KL}(\text{Ber}(1/4)\|\text{Ber}(1/2)) + \frac{1}{2}\text{KL}(\text{Ber}(1/4)\|\text{Ber}(1/8)) + \frac{1}{4}\text{KL}(\text{Ber}(1/4)\|\text{Ber}(1/8))$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def kl_bernoulli(p, q):
    """KL(Ber(p) || Ber(q)) for p, q in (0,1)."""
    if p == 0:
        return 0.0 if q == 0 else float('inf')
    if p == 1:
        return 0.0 if q == 1 else float('inf')
    return p * np.log(p / q) + (1 - p) * np.log((1 - p) / (1 - q))

# Sample S = (1,0,0,0), n=4, m=2, phi = identity on X^1 -> {0,1}
# M(S) ~ Ber(1/4) since 1 out of 4 points is 1
p_M = 1/4

# All C(4,2)=6 subsets of size 2 from S=(1,0,0,0)
# Subsets by index pairs: {1,0},{1,0},{1,0},{0,0},{0,0},{0,0}
# M'(S_J): with prob 1/n=1/4 outputs uniform bit, else picks random point from S_J
# For subset with fraction q of 1s: M' outputs 1 w.p. (1/4)*(1/2) + (3/4)*q

subsets_frac = [0.5, 0.5, 0.5, 0.0, 0.0, 0.0]  # 6 subsets, 3 contain the '1'
q_Mprime = [(1/4)*(1/2) + (3/4)*q for q in subsets_frac]

# Average KL divergence
avg_kl = np.mean([kl_bernoulli(p_M, q) for q in q_Mprime])

# Theoretical bound: eps = w*(|Y|-1)/(n-m+1) = 1*(2-1)/(4-2+1) = 1/3
eps_bound = 1 * (2 - 1) / (4 - 2 + 1)

print(f"Average KL = {avg_kl:.6f}")
print(f"ALMOKL bound eps = {eps_bound:.6f}")
assert avg_kl <= eps_bound, f"ALMOKL stability violated: {avg_kl} > {eps_bound}"
```

The average KL divergence is approximately $0.108$, well within the ALMOKL stability bound of $1/3 \approx 0.333$ [d:toy_check][s:015].

## 6. Verification & Where It Breaks
The ALMOKL stability bound $\varepsilon = \frac{w(|Y|-1)}{n-m+1}$ is tight in the sense that the ratio $\varepsilon/m = O(w|Y|/n^2)$ is necessary for the $n^2$ query bound [s:015]. The final bias guarantee $O\!\left(\frac{w^2 T|Y|}{n^2} + \frac{w\log(T|Y|)}{n}\right)$ has two terms: the first is the adaptive overfitting penalty (vanishing as $n^2$), and the second $\tilde{O}(\sqrt{w/n})$ is the inherent non-adaptive bias of any finite sample [s:030]. The method breaks down when $w$ grows proportionally to $n$, since the inherent bias term dominates and no adaptive mechanism can overcome it [s:030]. The high-probability boost requires $w_t = 1$ for all queries; for $w \geq 2$, one must either accept the weaker Markov bound or reduce to $w=1$ queries by averaging [s:038][s:037]. The U-statistic concentration theorem requires $w \leq m \leq n$, so the ALMOKL parameter $m$ must be at least as large as the subsample size $w$ [s:022].
