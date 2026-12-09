---
schema_version: '2.1'
id: ARXIV-2104.04850
kind: solved_problem
title: Lower tails via relative entropy
year: 2021
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: fdc6ea46b9d3ec210463a6b2262a3861e046a0c0596176ef967eadbe8c3400f4
one_sentence_insight: Conditioning a random graph on a lower-tail event approximately
  decomposes it into a mixture of product measures whose entropy cost captures the
  tail probability.
the_trick: Reveal edges in vertex-indexed chunks and track conditional entropy decrease
  at each scale; find a chunk size where the entropy drop is negligible, proving that
  conditioning on the tail event forces near-independence among edge variables. A
  strengthened Pinsker-type inequality then converts this approximate independence
  into a clean product-measure approximation, reducing the tail probability to a tractable
  variational problem over product distributions.
counterfactual: Without the chunking-and-entropy-decrease mechanism, the conditional
  distribution remains an intractable mixture of product measures, and no single product
  measure can be extracted to close the entropy bound. Standard regularity or entropy
  methods cannot bridge the gap between the mixture and a clean product-measure lower
  bound.
enabling_conditions:
- Edge density p is at least on the order of n^{-1/m_2(H)}, keeping the graph in the
  sparse-but-viable regime where Harris-type inequalities do not dominate.
- Maximum degree condition Delta_s(H) <= K(lambda p)^{s-1} e(H)/v(H) on the weighted
  hypergraph controls dependencies across random vertex chunks.
- A conditioning schedule that reveals edges in vertex-indexed chunks of size r <=
  sqrt(n) exists, guaranteeing a scale where conditional entropy decrease is O(1/sqrt(n)).
- The strengthened Pinsker inequality (inspired by Janson's inequality) applies to
  rare events, converting small entropy decrease into approximate independence for
  low-probability edge configurations.
problem_structure:
  objects: Subgraph counts X = N_H(G(n,p)) in Erdős–Rényi random graphs, product measures
    on edge spaces, weighted hypergraphs encoding subgraph structure, and conditional
    entropy profiles across vertex-indexed edge chunks.
  unknown: The logarithmic lower tail probability -log Pr(X <= eta * E[X]) for subgraph
    counts in sparse random graphs, specifically its leading-order asymptotic as n
    grows.
  constraints: Edge density p must satisfy p >= L n^{-1/m_2(H)} (the 2-density threshold).
    The hypergraph degree condition Delta_s(H) <= K(lambda p)^{s-1} e(H)/v(H) must
    hold. Harris inequality provides a floor on Pr(X=0) that must not dominate the
    variational bound.
  objective: Show that the mean-field variational formula — minimizing relative entropy
    (KL divergence) over product measures subject to reducing the expected subgraph
    count — correctly predicts the leading term of the log lower tail probability.
  regime: Sparse random graph regime where p ranges from n^{-1/m_2(H)} up to constant;
    asymptotic in n with subgraph H fixed. Extends to arithmetic progressions in random
    integer subsets.
  invariants: The 2-density m_2(H) = max over subgraphs F of H of (e(F)-1)/(v(F)-2)
    is the critical density threshold. The expected count E[X] scales deterministically
    with n and p. The variational cost Phi_{n,p}^H(t) is the minimum KL divergence
    over product measures achieving expected count at most t.
failed_attempts:
- approach: Chatterjee–Varadhan approach via Szemerédi's regularity lemma
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The regularity lemma requires edge density p >= (log n)^{-c}, which
    excludes the sparse regime p ~ n^{-1/m_2(H)} where the lower tail problem is most
    interesting.
  span: s:005
- approach: Chatterjee–Dembo extension and subsequent refinements (Augeri, Cook–Dembo,
    Harel–Mousset–Samotij)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These techniques extended the density range to p >= n^{-alpha} but
    were designed exclusively for upper tail large deviations; their machinery does
    not transfer to lower tail conditioning where the conditional distribution becomes
    a mixture rather than a tilted product measure.
  span: s:006
- approach: Direct entropy-based bounding without product-measure extraction
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Lower tail conditioning produces a complex mixture of product measures,
    and without a mechanism to extract a single dominant product measure from the
    mixture, entropy-based bounds cannot be closed into a tight variational formula.
  span: s:037
operator_interface:
  requires:
  - A random variable decomposable as a function of independent or weakly dependent
    binary/finite-state components
  - A tractable variational problem minimizing relative entropy over product measures
    subject to a tail constraint
  - A conditioning schedule that reveals components in chunks of controlled size (≤
    √n scale)
  produces:
  - Logarithmic lower tail probability bounded by the minimum KL divergence over product
    measures achieving the tail constraint
  - Approximate independence of conditioned components quantified via Pinsker-type
    entropy decrease
  conflicts_with:
  - When the component density falls below the threshold where a secondary concentration
    inequality (e.g., Harris) dominates the variational bound
  - When the tail parameter is so extreme that the product-measure minimizer does
    not capture the true rare-event probability
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Condition a system of weakly dependent components on a rare-event
    constraint, then use a strengthened Pinsker inequality to show the conditioned
    distribution is approximately a product measure, reducing the log-probability
    of the rare event to a minimum relative entropy over all product measures satisfying
    the constraint.

    '
  before_state: 'A collection of weakly dependent binary (or finite-state) components
    whose joint distribution is governed by a product reference measure, and a scalar
    statistic of these components conditioned on a lower-tail event.

    '
  obstacle: 'Conditioning on the tail event produces a complex mixture of product
    measures rather than a single product measure; standard entropy or regularity-based
    methods cannot extract a clean product-measure approximation, and regularity-partition
    approaches require component density above a logarithmic threshold.

    '
  transformation: '(1) Reveal components in ordered chunks and track conditional entropy
    decrease at each scale. (2) Identify a chunk size where the entropy decrease per
    step is O(1/√n), so by a strengthened Pinsker inequality the conditioned distribution
    is close to a product measure. (3) Bound the entropy of the conditioned distribution
    by the entropy of the optimal product measure, which equals the minimum KL divergence
    over product measures satisfying the tail constraint. (4) For sparse regimes,
    replace entropy with KL divergence and use Harris-type monotonicity to control
    component probabilities.

    '
  invariant_exploited: 'The subadditivity of conditional entropy under sequential
    conditioning, combined with a Pinsker-type inequality that converts small entropy
    decrease into approximate independence (total variation closeness to a product
    measure).

    '
  cost_paid: 'The chunking schedule introduces an O(√n) scale cutoff; the Pinsker
    bound is lossy for extremely rare events; the variational minimization over product
    measures may not capture the exact probability when the minimizer is degenerate
    (e.g., zero-probability configurations).

    '
  preconditions:
  - Components are binary or finite-state with a product reference measure parameterized
    by edge probabilities
  - The statistic is a sum of local indicators over a hypergraph with bounded maximum
    degree relative to the density
  - The density parameter is above the threshold where a secondary concentration inequality
    does not dominate the variational bound
  failure_modes:
  - When component density drops below the threshold where a secondary subgraph concentration
    bound forces the tail probability below the variational prediction
  - When the tail parameter approaches zero and the product-measure minimizer fails
    to capture the true probability of the exact-zero event
  - When the hypergraph degree condition is violated, so that chunking cannot control
    inter-component dependencies
sources:
- id: ARXIV-2104.04850
  title: Lower tails via relative entropy
  url: https://arxiv.org/abs/2104.04850
solves:
- P-lower-tails-via-relative-entropy
uses:
- relative-entropy-variational-principle
- conditional-entropy-chunking
- strengthened-pinsker-inequality
- harris-inequality-monotonicity
breaks_obstacle:
- sparse-regime-lower-tail-inaccessibility
- mixture-to-product-measure-extraction
depends_on: []
combines_with:
- ARXIV-2101.07025
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 49.62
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
    exec_on: eng-11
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
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Conditioning a random graph on a lower-tail event approximately decomposes it into a mixture of product measures, and the entropy cost of this decomposition precisely captures the logarithmic lower tail probability [s:003][s:004].
- **The Trick:** Use relative entropy (Kullback–Leibler divergence) and a strengthened Pinsker-type inequality to show that conditioning on a tail event forces approximate independence among edge variables, allowing the tail probability to be bounded by a variational problem over product measures [s:039][s:041].
- **Counterfactual:** Without conditioning to select a product measure from the mixture, the conditional distribution remains a complex mixture, and standard entropy or regularity-based methods cannot extract a clean product-measure approximation [s:037][s:005].

## 1. What Was the Problem?
The problem is to determine the logarithmic lower tail probability $\Pr(X \le \eta \Ex[X])$ for subgraph counts $X = N_H(G(n,p))$ in sparse random graphs, where $p$ can be as small as $Ln^{-1/m_2(H)}$ [s:011]. Prior work had resolved upper tails for all densities down to this threshold, but lower tails remained open in the sparse regime [s:007]. The goal is to show that the naive mean-field approximation — minimizing relative entropy over product measures that reduce the expected count — correctly predicts the leading term of $-\log \Pr(X \le \eta \Ex[X])$ across the full viable density range [s:001][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Chatterjee–Varadhan approach via Szemerédi’s regularity lemma fails for sparse graphs because regularity partitions require $p \ge (\log n)^{-c}$ [s:005]. Chatterjee–Dembo extended the range to $p \ge n^{-\alpha}$, but their techniques and subsequent refinements (Augeri, Cook–Dembo, Harel–Mousset–Samotij) were designed for upper tails and do not apply to lower tails [s:006][s:007]. The core bottleneck is that lower tail conditioning produces a mixture of product measures, and without a mechanism to extract a single product measure, entropy-based bounds cannot be closed [s:003][s:037].

## 3. What Solution Worked
The solution is an entropy-based method using relative entropy (KL divergence) and a key lemma that relates conditional entropy decrease to approximate independence [s:008][s:041]. The main technical result (Theorem 3.1) gives sufficient conditions on maximum degrees of a weighted hypergraph $\cH$ to guarantee that the lower tail probability is well-approximated by minimizing KL divergence over product distributions [s:024]. This yields tight lower tail bounds for subgraph counts in $G(n,p)$ for all $p \ge Ln^{-1/m_2(H)}$, and extends to arithmetic progressions in random subsets of integers [s:011][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Condition the random graph on the lower tail event $\{X \le t\}$, yielding a distribution $Y$ that is a mixture of product measures [s:034][s:037].
2. Use a conditioning schedule: reveal edges in chunks $S_r$ (edges with at least one endpoint in $\{n-r+1, \dots, n\}$), and track conditional entropy $h_r = H(Y_{12} \mid S_r)$ [s:034].
3. Find a scale $r \le \sqrt{n}$ where $h_r - h_{r+1} \le C/\sqrt{n}$, so conditioning on $S_r$ makes edge variables approximately independent [s:035].
4. Apply Pinsker’s inequality: small conditional entropy decrease implies approximate independence, so the conditional distribution is close to a product measure [s:035].
5. Bound the entropy of $Y$ by the entropy of the product measure, which is at most $-\Phi_n(t+o(t)) + \binom{n}{2}\log 2$ [s:036].
6. For general $p$, replace entropy with KL divergence and use a strengthened Pinsker inequality for rare events, leveraging Harris’s inequality to control edge probabilities [s:039][s:040].
7. Generalize to hypergraphs by chunking vertices randomly and using a key lemma (an improvement of Pinsker’s inequality inspired by Janson’s inequality) to relate entropy decrease to independence [s:041].

## 5. Concrete Walkthrough / Core Equation
Consider $n=4$ vertices, $p=1/2$, and $H=K_3$ (triangle). The expected triangle count is $\Ex[X] = \binom{4}{3} p^3 = 4 \cdot (1/8) = 0.5$. We want $\Pr(X \le 0)$, i.e., the probability that $G(4,1/2)$ is triangle-free. [d:toy_check] The variational problem minimizes $\sum_{e} i_p(q_e)$ over $q$ such that $\Ex[N_{K_3}(G(4,q))] \le 0$. The minimum is achieved by setting $q_e = 0$ for edges in a triangle-free graph with maximum edges. The triangle-free graph on 4 vertices with maximum edges is $K_{2,2}$ (complete bipartite), which has 4 edges and no triangles. Setting $q_e = 0$ for these 4 edges and $q_e = 1/2$ for the other 2 edges gives $\Ex[N_{K_3}] = 0$ and cost $4 \cdot i_{1/2}(0) = 4 \cdot \log 2$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np
from itertools import combinations

def i_p(q, p):
    if q == 0:
        return np.log(1/(1-p))
    elif q == 1:
        return np.log(1/p)
    else:
        return q * np.log(q/p) + (1-q) * np.log((1-q)/(1-p))

n = 4
p = 0.5
edges = list(combinations(range(n), 2))
triangles = list(combinations(range(n), 3))

# K_{2,2} on vertices {0,1} vs {2,3}: edges between parts
bipartite_edges = {(0,2), (0,3), (1,2), (1,3)}
# Set q=0 for bipartite edges, q=p for others
q = {e: (0.0 if e in bipartite_edges else p) for e in edges}

# Check no triangles
def count_triangles(q_dict):
    count = 0
    for tri in triangles:
        e1, e2, e3 = (tri[0],tri[1]), (tri[0],tri[2]), (tri[1],tri[2])
        if all(q_dict[e] > 0 for e in [e1,e2,e3]):
            count += q_dict[e1] * q_dict[e2] * q_dict[e3]
    return count

exp_triangles = count_triangles(q)
cost = sum(i_p(q[e], p) for e in edges)

# Expected cost for Phi_4(0) should be 4*log(2)
expected_cost = 4 * np.log(2)

assert abs(exp_triangles) < 1e-10, f"Expected 0 triangles, got {exp_triangles}"
assert abs(cost - expected_cost) < 1e-10, f"Expected cost {expected_cost}, got {cost}"
print(f"Verified: cost = {cost:.6f}, expected = {expected_cost:.6f}")
``` [d:toy_check]

## 6. Verification & Where It Breaks
The method breaks when $p \ll n^{-1/m_2(H)}$, because Harris’s inequality then forces $\Pr(X=0) \ge \exp(-2n^{v_F}p^{e_F})$ for some subgraph $F \subseteq H$, which is much smaller than $\Phi_{n,p}^H(\eta) \ge cn^2p$ [s:012]. The degree condition $\Delta_s(\cH) \le K(\lambda p)^{s-1} e(\cH)/v(\cH)$ in Theorem 3.1 is necessary to ensure that conditioning on random chunks controls dependencies [s:024]. For $\eta$ very close to zero, the bound $\Phi_p^{\cH}(\eta+\epsilon)$ cannot be replaced by $\Phi_p^{\cH}(\eta)$ because the minimum over product measures may not capture the true probability of rare events like $X=0$ [s:027].
