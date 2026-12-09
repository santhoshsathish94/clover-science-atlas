---
schema_version: '2.1'
id: ARXIV-2011.01030
kind: solved_problem
title: A probabilistic way to discover the rainbow
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 88f90d6655c42cc1cbcbfdac6f393ef59ff56c4381c4c7d5f80183f842a5c0dd
one_sentence_insight: Two independently filled candy packs match with probability equal to a sum of squared
  multinomial coefficients divided by d to the 2n, computable via a clean dimension recursion.
the_trick: Reinterpret each pack of n candies as an n-step lattice path in Z^d, where each step moves
  one unit in the coordinate direction corresponding to a colour. This converts "same colour composition"
  into "same endpoint," making every path equally likely (probability d^{-n}) and allowing ordered-path
  counting instead of unordered multiset enumeration. The Vandermonde identity then collapses the d=2
  sum of squared binomials into a single binomial coefficient, and a recursion reduces d dimensions to
  d-1.
counterfactual: Without the path reinterpretation, one must enumerate unordered multisets of size n from
  d colours and compute collision probabilities over a non-uniform distribution, which has no clean closed
  form and obscures the recursive structure across dimensions.
enabling_conditions:
- Each candy independently selects one of d colours with uniform probability 1/d
- Every pack contains exactly n candies (fixed pack size)
- Two packs are identical if and only if they share the same count of each colour (order-independent)
- Ordered lattice paths are equally likely, each with probability d^{-n}
problem_structure:
  objects: Ordered n-step lattice paths in Z^d (one step per candy in a colour direction), colour compositions
    as lattice endpoints on the hyperplane x_1 + ... + x_d = n, and pairs of independent paths sharing
    an endpoint.
  unknown: The probability P[E_n^d] that two independently drawn packs of n candies from d colours have
    identical colour composition, and the expected number of packs until the first match.
  constraints: Each pack has exactly n candies; each candy independently picks one of d colours uniformly;
    compositions are unordered multisets; pairwise match events are not independent, blocking a closed
    form for the expected waiting time.
  objective: Derive a closed-form expression for P[E_n^d] as a sum of squared multinomial coefficients
    divided by d^{2n}, establish a recursion in d, and bound the expected number of packs until the first
    match.
  regime: Exact combinatorial regime for all positive integers n and d; realistic parameters are d=5 colours
    and n=60 candies per pack, yielding match probability approximately 0.00009752.
  invariants: The endpoint of any n-step path lies on the hyperplane x_1 + ... + x_d = n; the number of
    paths to a fixed endpoint equals the multinomial coefficient C(n; k_1,...,k_d); the total number of
    paths is d^n regardless of d.
failed_attempts:
- approach: Count distinct pack types as C(n+d-1, d-1) and assume uniform probability over types
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Different compositions are not equally likely—a monochromatic pack is far less probable
    than a balanced one—so the uniform-over-types assumption gives the wrong probability.
  span: s:029
- approach: Birthday-problem-style independence argument multiplying (1-p)^{C(l-1,2)} for l-1 distinct
    packs
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The pairwise match events A_{ij} are not independent, so one cannot simply multiply survival
    probabilities; moreover the uniform distribution maximizes pairwise distinctness but minimizes the
    conditional match probability on the l-th draw, so bounding one factor does not bound the other.
  span: s:025
operator_interface:
  requires:
  - A finite set of d distinguishable categories with uniform independent sampling probability per item
  - Fixed item count n per container (or a known size distribution for mixture extension)
  - Identity defined as unordered multiset equality (order of items within a container is irrelevant)
  produces:
  - Exact closed-form probability P[E_n^d] = |E_n^d| / d^{2n} via sum of squared multinomial coefficients
  - Dimension-reducing recursion |E_n^d| = sum_k C(n,k)^2 |E_{n-k}^{d-1}| enabling O(d) computation from
    O(1) base case
  - Generating-function certificate for independent algebraic verification
  conflicts_with:
  - Non-uniform category probabilities (breaks the equiprobable ordered-path assumption)
  - Variable container sizes without mixture decomposition over fixed-n results
  - Pairwise-match independence assumption (events are dependent, blocking exact birthday-problem closed
    form)
operator_card:
  operator_class: change_of_representation
  abstract_form: 'Reinterpret each unordered multiset of n items drawn from d categories as an ordered
    n-step lattice path in Z^d, converting multiset-equality into endpoint-equality and enabling exact
    counting via multinomial coefficients and combinatorial identities.

    '
  before_state: 'A collection of unordered multisets of size n drawn from d categories, where each multiset
    type has a non-uniform probability determined by its multinomial multiplicity, making direct enumeration
    of collision probabilities intractable.

    '
  obstacle: 'Distinct multiset types are not equally likely under uniform sampling of ordered sequences,
    so counting types and inverting gives the wrong probability; moreover, pairwise-match events across
    multiple containers are statistically dependent, blocking a simple birthday-problem-style closed form.

    '
  transformation: 'Map each multiset (k_1, ..., k_d) with sum k_i = n to the set of all n!/(k_1! ... k_d!)
    ordered lattice paths in Z^d ending at (k_1, ..., k_d). Two multisets are identical iff their paths
    share an endpoint. Counting matching pairs reduces to summing squared multinomial coefficients over
    all compositions of n into d parts, which admits a Vandermonde collapse for d=2 and a dimension-reducing
    recursion for general d.

    '
  invariant_exploited: 'The Vandermonde convolution identity sum_x C(n,x)^2 = C(2n,n), which holds because
    decomposing a 2n-step path at a hyperplane crossing partitions it into two independent n-step sub-paths;
    this identity is the algebraic engine that collapses the double sum into a single binomial coefficient.

    '
  cost_paid: 'The representation lifts the problem from O(number of multiset types) to O(d^n) ordered
    paths, but the algebraic identities (Vandermonde, recursion) recover a closed form or O(d·n) recursion;
    no approximation is introduced—the result is exact integer arithmetic.

    '
  preconditions:
  - Each item is independently assigned to one of d categories with equal probability 1/d
  - Each container holds exactly n items (fixed size)
  - Identity between containers is defined as multiset equality (order within a container is unobserved)
  failure_modes:
  - Non-uniform category probabilities invalidate the equiprobable ordered-path model and the multinomial
    counting formula
  - Variable container sizes require a separate mixture decomposition; the fixed-n formula does not directly
    apply
  - Exact expected waiting time for first match among many containers remains open due to dependence among
    pairwise-match events; only bounds are available
  dimension_preserving: false
  bijective: false
sources:
- id: ARXIV-2011.01030
  title: A probabilistic way to discover the rainbow
  url: https://arxiv.org/abs/2011.01030
solves:
- P-a-probabilistic-way-to-discover-the-rainbow
uses:
- lattice-path-encoding-of-multiset-composition
- ordered-path-counting-via-multinomial-coefficients
- vandermonde-identity-collapse
- dimension-reducing-recursion
breaks_obstacle:
- non-uniform-multiset-probability
- dependent-pairwise-match-events
depends_on: []
combines_with:
- ARXIV-2609.32176
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 54.46
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The probability that two independently filled packs of $n$ Skittles with $d$ colours are identical equals $|E_n^d|/d^{2n}$, where $|E_n^d|$ counts pairs of $n$-step lattice paths in $\mathbb{Z}^d$ sharing an endpoint, and this quantity admits both a closed-form multinomial sum and a clean recursion in $d$ [s:009][s:018].
- **The Trick:** Reinterpret each pack as a lattice path (one step per colour direction), so that "same composition" becomes "same endpoint," which lets you count ordered paths instead of unordered multisets and apply the Vandermonde identity to collapse $\sum_x \binom{n}{x}^2$ into $\binom{2n}{n}$ [s:006][s:012].
- **Counterfactual:** Without the path reinterpretation, one would need to enumerate unordered multisets of size $n$ from $d$ colours and compute collision probabilities over a non-uniform distribution, which has no clean closed form and obscures the recursive structure across dimensions [s:009][s:029].

## 1. What Was the Problem?

A blogger found two identical packs of Skittles among 468 packs containing 27,740 candies total, motivating a precise probabilistic model [s:001]. The core question is: given $n$ candies per pack drawn uniformly and independently from $d$ colours, what is the probability that two randomly chosen packs have the same colour composition? [s:005]. A second question asks for the expected number of packs one must buy before finding the first match [s:023]. The model assumes each pack has exactly $n$ Skittles and each candy independently picks one of $d$ colours with probability $1/d$ [s:005]. Two packs are "identical" if they contain the same count of each colour, regardless of order [s:005]. For realistic values $d=5$ and $n=60$, the match probability is approximately $0.00009752$, or about $0.01\%$ [s:022].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The naive approach—counting distinct pack types as $\binom{n+d-1}{d-1}$ and inverting—fails because different compositions are not equally likely [s:029]. For example, a monochromatic pack is far less probable than a balanced one, so the uniform-over-types assumption gives the wrong probability [s:029]. A second pitfall arises in the birthday-problem-style question: the events $A_{ij} = \{W_i \sim W_j\}$ (packs $i$ and $j$ match) are **not independent**, so one cannot simply multiply $(1-p)^{\binom{\ell-1}{2}}$ to get the probability that $\ell-1$ packs are all distinct [s:025][s:033]. Furthermore, the uniform distribution maximizes the probability of pairwise distinctness but minimizes the conditional probability of a match on the $\ell$-th draw, so bounding one factor does not bound the other [s:026]. This interdependence blocks any clean closed-form for $\mathbb{E}[Z]$.

## 3. What Solution Worked

The key move is to model each pack as an $n$-step random walk on $\mathbb{Z}^d$, where each step moves one unit in the direction corresponding to a colour [s:006][s:016]. Two packs are identical if and only if their walks end at the same lattice point on the hyperplane $x_1 + \cdots + x_d = n$ [s:009]. This ordered-path model makes every path equally likely (probability $d^{-n}$), converting the problem into counting pairs of paths with a shared endpoint [s:009][s:018]. For $d=2$, the Vandermonde identity collapses $\sum_{x=0}^n \binom{n}{x}^2$ into $\binom{2n}{n}$, giving $\mathbb{P}[E_n^2] = \binom{2n}{n}/2^{2n}$ [s:012]. For general $d$, a recursion $|E_n^d| = \sum_{k=0}^n \binom{n}{k}^2 |E_{n-k}^{d-1}|$ reduces the $d$-dimensional count to $(d-1)$-dimensional counts [s:017]. The closed-form is $|E_n^d| = \sum_{k_1+\cdots+k_d=n} \binom{n}{k_1,\ldots,k_d}^2$, a sum of squared multinomial coefficients [s:017][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model packs as lattice paths.** Each of $n$ candies corresponds to one unit step in one of $d$ coordinate directions; the endpoint $(k_1,\ldots,k_d)$ with $\sum k_i = n$ encodes the colour composition [s:006][s:016].
2. **Count paths to a fixed endpoint.** The number of $n$-step paths ending at $(k_1,\ldots,k_d)$ is the multinomial coefficient $\binom{n}{k_1}\binom{n-k_1}{k_2}\cdots\binom{n-k_1-\cdots-k_{d-1}}{k_d} = \binom{n}{k_1,\ldots,k_d}$ [s:017].
3. **Count matching pairs.** Two independent walks end at the same point $(k_1,\ldots,k_d)$ with probability $\binom{n}{k_1,\ldots,k_d}^2 / d^{2n}$; summing over all compositions gives $|E_n^d|/d^{2n}$ [s:009][s:018].
4. **Collapse $d=2$ via Vandermonde.** A $2n$-step walk ending at $(n,n)$ must cross the line $x+y=n$ at some $(x,y)$; decomposing by that crossing point yields $\sum_x \binom{n}{x}^2 = \binom{2n}{n}$ [s:010][s:012].
5. **Recursion for general $d$.** Fix $k$ steps in direction $x_1$; the remaining $n-k$ steps form a $(d-1)$-dimensional walk, giving $|E_n^d| = \sum_{k=0}^n \binom{n}{k}^2 |E_{n-k}^{d-1}|$ [s:017].
6. **Generate-function verification.** The coefficient of $x^{2n}/(n!)^2$ in $\left(\sum_{k\ge 0} (x^k/k!)^2\right)^d$ equals $|E_n^d|/d^{2n}$, confirming the closed form [s:027].

## 5. Concrete Walkthrough / Core Equation

Let us verify the core formula for $n=2$, $d=2$ [d:toy_check]. The formula states $|E_2^2| = \sum_{k_1+k_2=2} \binom{2}{k_1,k_2}^2 = \binom{2}{0,2}^2 + \binom{2}{1,1}^2 + \binom{2}{2,0}^2 = 1 + 4 + 1 = 6$ [s:019]. The probability is $|E_2^2|/2^{4} = 6/16 = 0.375$, matching Table 2 [s:021]. We also verify the Vandermonde identity: $\binom{4}{2} = 6 = \sum_{x=0}^2 \binom{2}{x}^2$ [s:012].

```python
# [d:toy_check]
from math import comb, factorial

def multinomial(n, *ks):
    """Multinomial coefficient C(n; k1, ..., kd) = n! / (k1! ... kd!)."""
    assert sum(ks) == n, f"Parts {ks} do not sum to {n}"
    denom = 1
    for k in ks:
        denom *= factorial(k)
    return factorial(n) // denom

# Verify |E_2^2| = 6 via closed-form multinomial sum
E_2_2 = sum(multinomial(2, k1, 2 - k1)**2 for k1 in range(3))
assert E_2_2 == 6, f"Expected 6, got {E_2_2}"

# Verify Vandermonde: sum_{x=0}^{2} C(2,x)^2 = C(4,2)
vandermonde = sum(comb(2, x)**2 for x in range(3))
assert vandermonde == comb(4, 2) == 6, "Vandermonde check failed"

# Verify P[E_2^2] = 6/16 = 0.375
P = E_2_2 / 2**4
assert abs(P - 0.375) < 1e-12, f"Probability mismatch: {P}"

# Verify recursion: |E_3^3| = sum_{k=0}^{3} C(3,k)^2 * |E_{3-k}^2|
# Table 1 gives |E_0^2|=1, |E_1^2|=2, |E_2^2|=6, |E_3^2|=20
E2 = {0: 1, 1: 2, 2: 6, 3: 20}
E_3_3 = sum(comb(3, k)**2 * E2[3 - k] for k in range(4))
assert E_3_3 == 93, f"Expected 93, got {E_3_3}"
```

The recursion check confirms $|E_3^3| = 93$, matching Table 1 [s:020]. Each step uses only integer arithmetic, so the verification is exact [d:toy_check].

## 6. Verification & Where It Breaks

The closed-form and recursive formulas are verified against Tables 1 and 2 for $1 \le n, d \le 5$ [s:020][s:021]. The generating-function identity in Section 5 of the paper provides an independent algebraic confirmation [s:027]. However, the model assumes every pack has exactly $n$ candies; real packs vary in size, which decreases the match probability further [s:022][s:028]. When pack sizes are random with density $f(n)$, the match probability becomes $\sum_n f(n)^2 \mathbb{P}[E_n^d]$, a mixture over the fixed-$n$ results [s:028]. The expected number of packs until the first match $\mathbb{E}[Z]$ has no exact closed form because the pairwise-match events are dependent [s:025][s:033]; only bounds are available, specifically $\sqrt{\pi/(2p) - 2/5} < \mathbb{E}[Z] \le 2/\sqrt{p}$ where $p = \mathbb{P}[E_n^d]$ [s:026]. The formula also assumes uniform colour distribution; any bias in the filling process would change the endpoint distribution and invalidate the multinomial counting [s:005].
