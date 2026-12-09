---
schema_version: '2.1'
id: ARXIV-2407.05460
kind: solved_problem
title: Basins of Attraction in Two-Player Random Ordinal Potential Games
year: 2024
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 0c70c849efc9e8ab8c16634368beab4317382aec280372d4e3b885b1c65c62e8
one_sentence_insight: In large two-player ordinal potential games, the expected basin
  of attraction for the i-th best equilibrium follows a closed-form exponential-of-square-root
  law, concentrating around rank 0.21n.
the_trick: The authors build the random potential incrementally so that the equilibrium
  structure matches a uniform random permutation but admits recursive analysis of
  basin sizes step by step. Combined with the concentration result that equilibria
  divided by n converge to 1/2, this incremental construction reduces an intractable
  combinatorial enumeration to a single-variable asymptotic formula.
counterfactual: Without the incremental construction, exact basin-of-attraction computation
  for fixed n requires tracking all local minima of a random permutation matrix and
  their basins simultaneously, which is combinatorially intractable. The recursive
  structure that makes the asymptotic derivation possible would be lost.
enabling_conditions:
- Strict ordering of the potential (no ties), equivalent to a uniform random permutation
  of {1, ..., n²}
- Symmetric n × n action grid for both players
- Deterministic alternating best-response dynamics (row then column)
- Asymptotic regime n → ∞ with concentration |NE_n|/n → 1/2
problem_structure:
  objects: Uniform random ordinal potential games on an n × n grid, where the potential
    is a random permutation of {1, ..., n²}; equilibria are local minima of this matrix;
    basins of attraction are sets of starting profiles converging to each equilibrium
    under best-response dynamics.
  unknown: The asymptotic expected normalized basin size of the i-th best equilibrium
    as a function of ε = i/n, and equivalently the CDF of the rescaled rank of the
    equilibrium reached by BRD.
  constraints: Potential must be a strict permutation (no ties); both players have
    exactly n actions; dynamics are deterministic alternating best-response; the potential
    is drawn uniformly at random.
  objective: Derive a closed-form asymptotic formula φ(ε) for the expected fraction
    of starting profiles that converge to the ε-ranked equilibrium, and the corresponding
    CDF Φ(ε).
  regime: Asymptotic regime n → ∞ with n actions per player; results hold for ε ∈
    [0, 1/2) where the upper bound is sharp due to equilibrium concentration at 1/2.
  invariants: Basin sizes partition the full n² grid (they sum to n²); BRD always
    converges to a PNE in at most 2n steps; equilibria are exactly the local minima
    of the potential matrix; the number of equilibria divided by n concentrates at
    1/2.
failed_attempts:
- approach: Counting equilibria in iid continuous-payoff random games via Poisson
    convergence
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Classical results showed the number of PNE converges to Poisson(1)
    as players or actions diverge, but these results say nothing about which equilibrium
    BRD actually reaches or how large its basin is, leaving the basin-size distribution
    entirely uncharacterized.
  span: s:010
- approach: Percolation techniques for BRD in many-player two-action random games
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Papers studying BRD in random games with many players and two actions
    used percolation techniques and found phase transitions in equilibrium counts,
    but did not characterize basin sizes, making them inapplicable to the ordinal
    potential setting with n actions per player.
  span: s:012
- approach: Exact computation of basin sizes for fixed n by enumerating all local
    minima
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Exact computation of basin sizes for fixed n requires tracking all
    local minima of a random permutation matrix and their basins simultaneously, a
    task described as quite a complicated endeavor due to the combinatorial explosion
    of equilibrium configurations.
  span: s:009
operator_interface:
  requires:
  - A finite square interaction grid (n x n) with a single scalar ordering function
    whose local minima define stable fixed points
  - A deterministic alternating best-response (or greedy descent) dynamic that visits
    at most 2n steps before reaching a fixed point
  - Uniform randomness over the ordering (equivalently, a uniform random permutation
    of {1,...,n^2})
  - Equal number of actions for all players (symmetric grid dimension)
  produces:
  - A closed-form asymptotic CDF Phi(eps) for the rescaled rank of the equilibrium
    reached by the dynamic, supported on [0, 1/2]
  - An explicit expected basin-size formula phi(eps) = exp(sqrt(1 - 2*eps)) as a function
    of equilibrium rank fraction
  - A complementary bound on the worst equilibrium's ordering value (at most n*log*(n)
    up to (1+delta))
  conflicts_with:
  - Ties in the ordering function (breaks strict local-minimum uniqueness)
  - Non-square grids or unequal action counts (breaks the permutation encoding)
  - Simultaneous or noisy update dynamics (breaks the deterministic alternating BRD
    structure)
  - Non-uniform distributions over the ordering function
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'An incremental construction of a uniformly random ordering on a
    square grid, combined with a concentration theorem on the count of local minima,
    yields a closed-form asymptotic distribution for the basin-of-attraction size
    of each local minimum ranked by its ordering value under a deterministic alternating
    descent dynamic.

    '
  before_state: 'A uniformly random permutation of {1,...,n^2} placed on an n x n
    grid, inducing a set of local minima (stable fixed points of alternating descent)
    whose number, rank distribution, and basin sizes are all random and combinatorially
    entangled.

    '
  obstacle: 'Exact basin-of-attraction computation for fixed n requires simultaneously
    tracking all local minima of a random permutation matrix and their basins — a
    combinatorially intractable task whose complexity grows super-exponentially with
    grid size, and whose equilibrium rank distribution is non-uniform and concentrated
    on a non-trivial sub-interval.

    '
  transformation: 'Replace the direct combinatorial enumeration with (1) an incremental
    construction that builds the random ordering step-by-step while preserving the
    equilibrium structure of the uniform random permutation, enabling recursive analysis,
    and (2) a concentration result showing the number of local minima divided by n
    converges to a deterministic constant (1/2), which pins the support and enables
    a continuum-limit CDF derivation for the rescaled rank of the equilibrium reached
    by alternating descent.

    '
  invariant_exploited: 'The bijection between strictly-ordered potential games and
    uniform random permutations of {1,...,n^2}, combined with the fact that local
    minima of a random permutation on a grid satisfy a law-of-large-numbers concentration
    (count/n -> 1/2 a.s.), which reduces a combinatorial enumeration problem to a
    recursive probabilistic computation on a one-dimensional rank parameter.

    '
  cost_paid: 'Asymptotic regime only (n -> infinity); the formula is exact in the
    limit but incurs O(1) approximation error at finite n. The incremental construction
    requires careful bookkeeping to ensure the equilibrium distribution is preserved
    exactly at each step, adding a recursive dependency that does not parallelize
    trivially.

    '
  preconditions:
  - The interaction structure must be representable as a square grid with a single
    scalar ordering (strict total order, no ties)
  - The search dynamic must be a deterministic alternating descent that reaches a
    local minimum in finitely many steps
  - The ordering must be drawn uniformly at random (or equivalently, a uniform random
    permutation)
  - Grid dimension must be symmetric (same number of actions for all players)
  failure_modes:
  - Ties in the ordering create degenerate local minima at the same level, breaking
    the strict bijection with permutations
  - Non-square grids (unequal action counts) break the permutation encoding and the
    concentration constant
  - Simultaneous or stochastic update dynamics produce different basin structures
    incompatible with the alternating-descent formula
  - Non-uniform distributions over the ordering invalidate the concentration theorem
    and the recursive construction
sources:
- id: ARXIV-2407.05460
  title: Basins of Attraction in Two-Player Random Ordinal Potential Games
  url: https://arxiv.org/abs/2407.05460
solves:
- P-basins-of-attraction-in-two-player-random-ordinal-potent
uses:
- incremental-random-construction
- local-minimum-equilibrium-identification
- alternating-best-response-dynamics
- asymptotic-concentration-of-counts
breaks_obstacle:
- combinatorial-explosion-of-equilibrium-basin-computation
- non-uniform-rank-distribution-of-equilibria
depends_on: []
combines_with:
- ARXIV-1906.00731
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 57.0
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In a two-player random ordinal potential game with $n$ actions per player, the expected fraction of starting profiles that converge to the $\lfloor \varepsilon n \rfloor$-th ranked equilibrium under best-response dynamics is $\exp(\sqrt{1-2\varepsilon})$ for $\varepsilon \in [0, 1/2)$, giving a closed-form distribution supported on $[0,1/2]$ [s:036].
- **The Trick:** The authors use an "incremental construction" of the random potential that preserves the equilibrium structure of a uniform random potential while enabling recursive analysis, combined with the concentration result that the number of pure Nash equilibria divided by $n$ converges to $1/2$ [s:042][s:025].
- **Counterfactual:** Without the incremental construction, exact basin-of-attraction computation for fixed $n$ is "quite a complicated endeavor" due to the combinatorial structure of equilibrium configurations in a random $n \times n$ potential [s:009].

## 1. What Was the Problem?

Consider a two-player game where each player has $n$ actions and both players' preferences are encoded by a single ordinal potential function — a permutation of $\{1, \dots, n^2\}$ over the $n^2$ action profiles [s:007]. Every such game has at least one pure Nash equilibrium (PNE), and best-response dynamics (BRD) always converges to one [s:003]. Each PNE has a basin of attraction (BoA): the set of starting profiles from which BRD lands on that particular equilibrium [s:029]. The problem is to determine, when the potential is drawn uniformly at random, the expected size of the basin of attraction of each equilibrium ranked by its potential value — specifically, what fraction of starting points lead to the $\lfloor \varepsilon n \rfloor$-th best equilibrium as $n \to \infty$ [s:004][s:035]. This is non-trivial because the equilibrium structure of a random ordinal potential is highly non-uniform: equilibria are local minima of the potential, and their number, positions, and basin sizes all fluctuate randomly [s:023].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on random games focused overwhelmingly on counting equilibria, not on the dynamics that find them [s:006][s:010]. Classical results showed that for iid continuous payoffs, the number of PNE converges to Poisson(1) as players or actions diverge [s:010], but these results say nothing about which equilibrium BRD actually reaches. Papers studying BRD in random games with many players and two actions used percolation techniques and found phase transitions in equilibrium counts, but did not characterize basin sizes [s:012]. The key bottleneck for ordinal potential games is that exact computation of basin sizes for fixed $n$ is "quite a complicated endeavor" because of the combinatorial complexity of tracking all local minima and their basins simultaneously [s:009]. Furthermore, the equilibria are not uniformly distributed in rank: the concentration result $|\text{NE}_n|/n \to 1/2$ [s:025] means the ranking of equilibria found by BRD is a non-trivial random variable on $[0,1/2]$, requiring a distributional characterization rather than a single number.

## 3. What Solution Worked

The authors adopt an asymptotic approach as $n \to \infty$ [s:009]. They leverage two key ingredients: (1) the concentration theorem showing $|\text{NE}_n|/n \to 1/2$ with high probability [s:025], and (2) an "incremental construction" of the random potential that produces a game with the same set of equilibrium potentials as a uniformly distributed potential but is easier to analyze recursively [s:042]. The main result is that for all $\varepsilon \in [0, 1/2)$, the expected normalized basin size of the $\lfloor \varepsilon n \rfloor$-th ranked equilibrium converges to $\phi(\varepsilon) = \exp(\sqrt{1-2\varepsilon})$ [s:036]. This yields the CDF of the rescaled rank of the equilibrium found by BRD as $\Phi(\varepsilon) = (1-\sqrt{1-2\varepsilon})\exp(\sqrt{1-2\varepsilon})$, with expected rescaled rank equal to $e^{-5/2} \approx 0.21$ [s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Encode the game as a random permutation.** A strictly-ordered ordinal potential game with $n$ actions per player is equivalent to a uniform random permutation of $\{1, \dots, n^2\}$ over the $n \times n$ grid [s:007][s:022].
2. **Identify equilibria as local minima.** A profile $(a^*, b^*)$ is a PNE if and only if its potential value is the smallest in both its row and column — a local minimum of the potential matrix [s:021].
3. **Concentration of equilibrium count.** The number of PNE divided by $n$ converges to $1/2$ with high probability as $n \to \infty$ [s:025]. This pins the support of the rescaled rank to $[0, 1/2]$.
4. **Define BRD deterministically.** Starting from any profile, BRD alternates row-player and column-player best responses (each minimizing potential), reaching a PNE in at most $2n$ steps [s:027][s:028].
5. **Incremental construction.** Build the random potential incrementally so that the equilibrium set matches that of a uniform potential, enabling recursive computation of basin sizes [s:042].
6. **Derive the asymptotic basin formula.** Using the incremental construction and the $1/2$ concentration, compute $\mathbb{E}[|\text{BoA}(\text{equil}_{\lfloor \varepsilon n \rfloor})|]/n \to \exp(\sqrt{1-2\varepsilon})$ [s:036].
7. **Convert to CDF.** The CDF of the rescaled rank is $\Phi(\varepsilon) = (1-\sqrt{1-2\varepsilon})\exp(\sqrt{1-2\varepsilon})$, and its expectation is $e^{-5/2} \approx 0.21$ [s:038].

## 5. Concrete Walkthrough / Core Equation

Let us construct a tiny $n=3$ ordinal potential game and verify the BRD basin structure. We use a $3 \times 3$ potential matrix where entries are a permutation of $\{1, \dots, 9\}$, lower values are better, and equilibria are local minima (smallest in both row and column) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# 3x3 potential matrix (permutation of 1..9, lower = better)
# Equilibria = local minima (smallest in row AND column)
potential = np.array([
    [5, 3, 8],
    [7, 9, 2],
    [4, 6, 1]
])

n = 3

def find_equilibria(pot):
    """Find all local minima (PNE) of the potential matrix."""
    eqs = []
    for i in range(n):
        for j in range(n):
            if pot[i, j] == pot[i, :].min() and pot[i, j] == pot[:, j].min():
                eqs.append((i, j))
    return eqs

def run_brd(pot, start):
    """Run best-response dynamics: alternate row then column player."""
    a, b = start
    for step in range(2 * n):
        # Row player (even steps): minimize potential in current column
        if step % 2 == 0:
            col = pot[:, b]
            min_val = col.min()
            if min_val < col[a]:
                a = np.where(col == min_val)[0][0]
        else:
            # Column player (odd steps): minimize potential in current row
            row = pot[a, :]
            min_val = row.min()
            if min_val < row[b]:
                b = np.where(row == min_val)[0][0]
    return (a, b)

# Find equilibria
eqs = find_equilibria(potential)
print(f"Equilibria (local minima): {eqs}")

# Compute basins of attraction
basins = {eq: [] for eq in eqs}
for i in range(n):
    for j in range(n):
        result = run_brd(potential, (i, j))
        basins[result].append((i, j))

for eq, basin in basins.items():
    print(f"  Equilibrium {eq} (potential={potential[eq]}): basin size = {len(basin)}")

# Verify: total basin sizes sum to n^2
total = sum(len(b) for b in basins.values())
assert total == n**2, f"Basin sizes sum to {total}, expected {n**2}"

# Verify: each equilibrium is indeed a local minimum
for eq in eqs:
    i, j = eq
    assert potential[i, j] == potential[i, :].min(), f"({i},{j}) not row min"
    assert potential[i, j] == potential[:, j].min(), f"({i},{j}) not col min"

# Verify: BRD from any starting point reaches an equilibrium
for i in range(n):
    for j in range(n):
        result = run_brd(potential, (i, j))
        assert result in eqs, f"BRD from ({i},{j}) reached {result}, not an equilibrium"

print("All assertions passed!")
```

The toy example confirms that BRD from every starting profile converges to a local minimum of the potential, and basins partition the full $n^2$ grid [d:toy_check]. The asymptotic formula $\phi(\varepsilon) = \exp(\sqrt{1-2\varepsilon})$ governs how basin sizes scale with equilibrium rank as $n \to \infty$ [s:036].

## 6. Verification & Where It Breaks

The main asymptotic formula $\phi(\varepsilon) = \exp(\sqrt{1-2\varepsilon})$ is verified through the incremental construction and relies critically on the concentration $|\text{NE}_n|/n \to 1/2$ [s:025][s:042]. The result holds for $\varepsilon \in [0, 1/2)$ — the upper bound $1/2$ is sharp because equilibria cannot have rescaled rank exceeding $1/2$ asymptotically [s:036]. The result about the worst equilibrium's potential being at most $n \log n$ (up to $1+\delta$) provides a complementary bound on how bad the worst equilibrium can be [s:041]. The framework breaks down if: (1) the strict ordering assumption is relaxed (ties in the potential create multiple equilibria at the same level), (2) players have unequal numbers of actions (the symmetry $n \times n$ is essential for the permutation encoding), or (3) the dynamics are changed (BRD's deterministic alternating structure is crucial — noisy or simultaneous-update dynamics would produce different basins) [s:020][s:027]. The result also assumes the potential is drawn uniformly, which is equivalent to a uniform random permutation of $\{1, \dots, n^2\}$ [s:022].
