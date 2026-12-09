---
schema_version: '2.1'
id: W2165037242
kind: solved_problem
title: FastJet user manual
year: 2012
streams:
- physics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 836bf72bad4330831976338c864b4ceb118eeeb1fec60c1018bde21073ca6d7b
one_sentence_insight: FastJet reduces jet clustering from O(N²) to O(N ln N) by factorising
  the distance measure into momentum and geometry parts, then using Delaunay triangulation
  to find nearest neighbours efficiently.
the_trick: For any particle i, the smallest pairwise distance d_ij is achieved by
  choosing j that minimises the angular separation ΔR_ij on the y–φ cylinder — i.e.,
  i's geometrical nearest neighbour — because the geometric constraint guarantees
  that spatially close particles are also close in the full distance measure. This
  factorisation lets FastJet delegate the neighbour search to CGAL's Delaunay triangulation,
  which operates on a much smaller candidate set than brute-force all-pairs comparison.
counterfactual: Without the geometric factorisation, every clustering step requires
  O(N²) distance comparisons, making total clustering cost O(N³) and rendering high-multiplicity
  events (N ≳ 30,000) computationally prohibitive for real-time experimental use.
enabling_conditions:
- The distance measure d_ij factorises into a momentum-dependent prefactor and a purely
  geometric ΔR_ij² term, so minimising d_ij reduces to a nearest-neighbour search
  on the y–φ cylinder.
- CGAL's Delaunay triangulation library provides efficient O(N ln N) construction
  and incremental update of the nearest-neighbour structure on the y–φ plane.
- The geometric constraint that if i is close to k and j is close to k then i and
  j are also geometrically close, bounding the candidate set for each particle's nearest
  neighbour.
problem_structure:
  objects: Sets of stable particles from high-energy collider events, each characterised
    by four-momentum (pT, y, φ), to be grouped into jets via sequential pairwise recombination.
  unknown: The correct clustering sequence — which pairs to recombine and when to
    declare a jet — for a given algorithm definition (distance measure, radius R,
    stopping criterion).
  constraints: Particles live on a (y, φ) cylinder with periodic φ; the distance measure
    d_ij must respect the algorithm's momentum-geometry factorisation; recombination
    must conserve four-momentum; the algorithm must be infrared-and-collinear safe.
  objective: Identify the pair (i, j) or beam-i with the globally smallest distance
    at each step, then recombine or declare a jet, repeating until all distances exceed
    the cut.
  regime: High-multiplicity collider events with N ranging from hundreds to tens of
    thousands of particles per event, requiring real-time or near-real-time processing.
  invariants: Total four-momentum is conserved under recombination; the number of
    pseudo-jets decreases by one per clustering step; the Delaunay tessellation on
    the y–φ plane remains valid after each recombination update.
failed_attempts:
- approach: Brute-force all-pairs nearest-neighbour search at each clustering step
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: A naive implementation requires O(N²) distance comparisons per clustering
    step, leading to O(N³) total cost, which becomes computationally prohibitive for
    the high-multiplicity events produced at modern colliders.
  span: s:004
- approach: Experiment-specific cone algorithm implementations with ad-hoc split–merge
    and seed-threshold procedures
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Cone algorithms suffered from conceptual ambiguities — such as how
    to handle particles found in multiple stable cones, whether to use iterative or
    exhaustive seed search, and how to apply split–merge — and these were scattered
    across experiment-specific codes with no standardised interface, making results
    non-comparable and implementations fragile.
  span: s:003
operator_interface:
  requires:
  - A set of N items each carrying a scalar weight and a position in a bounded metric
    space
  - A well-defined pairwise distance function that factorises into a weight-dependent
    prefactor and a geometry-dependent term
  - A stopping criterion (threshold or target count) on the iterative pairwise merging
    process
  produces:
  - A hierarchical clustering partition of the input set into groups, with expected
    O(N ln N) construction cost
  - A nested tree structure encoding merge order, enabling extraction at arbitrary
    granularity
  conflicts_with:
  - Distance measures that do not factorise into weight × geometry (e.g., entangled
    momentum-geometry metrics)
  - Regimes where Delaunay triangulation overhead dominates (very low N)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'An iterative pairwise-merging process over N weighted items in a
    metric space is reduced to a sequence of nearest-neighbour queries in a lower-dimensional
    geometric projection, exploiting the factorisation of the pairwise distance into
    a weight prefactor and a geometric term so that the geometrically nearest neighbour
    is always the distance-minimising candidate, thereby reducing per-step search
    from O(N) to O(1) amortised via Delaunay triangulation and achieving O(N ln N)
    total cost.

    '
  before_state: 'A set of N items, each with a scalar weight and a coordinate in a
    bounded metric space, together with a pairwise distance function coupling weight
    and geometry. The goal is to iteratively merge the closest pair until a stopping
    criterion is met.

    '
  obstacle: 'At each of up to N merging steps, identifying the globally closest pair
    requires comparing O(N^2) distances, yielding O(N^3) total cost — computationally
    prohibitive for large N.

    '
  transformation: 'Factorise the pairwise distance d(i,j) = f(w_i, w_j) · g(x_i, x_j)
    into a weight-dependent prefactor and a geometry-only term. Observe that for each
    item i, the candidate j minimising d(i,j) is found by locating i''s nearest neighbour
    in the geometry-only metric g (via Delaunay triangulation on the projected coordinates),
    reducing the candidate set from N to O(1) per item. After each merge, update the
    triangulation. Repeat until the stopping criterion is satisfied.

    '
  invariant_exploited: 'The multiplicative factorisation of the distance measure:
    if the geometry-only term g(x_i, x_j) is minimised, then d(i,j) is minimised for
    fixed weight prefactor structure. This is valid because the weight prefactor is
    monotone in each weight, so the nearest neighbour in g-space is guaranteed to
    be a candidate for the global minimum of d — the geometric constraint that spatial
    proximity implies distance-measure proximity.

    '
  cost_paid: 'Delaunay triangulation construction and incremental update cost (O(N
    ln N) amortised in fixed low dimension); overhead of the geometric data structure
    dominates at low N, making brute-force O(N^2) preferable below a crossover multiplicity
    (~30000 in the source domain). The factorisation restricts applicability to distance
    measures that decompose into weight × geometry.

    '
  preconditions:
  - The pairwise distance function must factorise into a weight-dependent prefactor
    and a geometry-only term (g depends only on projected coordinates).
  - The geometry-only metric must be embeddable in a low-dimensional bounded space
    suitable for Delaunay triangulation.
  - The weight prefactor must be monotone in each item's weight so that geometric
    nearest-neighbour implies distance-measure nearest-neighbour candidacy.
  failure_modes:
  - Distance measures that entangle weight and geometry non-multiplicatively (e.g.,
    additive coupling) break the factorisation, invalidating the nearest-neighbour
    reduction.
  - At very low N, Delaunay construction and update overhead exceeds brute-force cost,
    negating the speedup.
  - If the geometric projection is high-dimensional or unbounded, Delaunay triangulation
    becomes expensive (curse of dimensionality), degrading to near-brute-force performance.
sources:
- id: W2165037242
  title: FastJet user manual
  url: https://doi.org/10.1140/epjc/s10052-012-1896-2
solves:
- P-fastjet-user-manual
uses:
- delaunay-triangulation-nearest-neighbour-search
- metric-factorisation-into-momentum-and-geometry
breaks_obstacle:
- brute-force-quadratic-nearest-neighbour-scaling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6f641d0214bd
  domain_engineer:
    role: eng-04
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 60.94
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** FastJet achieves expected $N \ln N$ timing for many sequential recombination jet algorithms by factorising the clustering problem into momentum and geometrical parts, enabling the use of Delaunay triangulation from the Computational Geometry Algorithms Library (CGAL) to search for minima among a much smaller set of distances. [s:004]
- **The Trick:** For any particle $i$, the smallest $d_{ij}$ is found by choosing the $j$ that minimises $\Delta R_{ij}$ — i.e., by identifying $i$'s geometrical nearest neighbour on the $y$–$\phi$ cylinder — which exploits the geometric constraint that if $i$ is close to $k$ and $j$ is close to $k$, then $i$ and $j$ are also geometrically close. [s:004]
- **Counterfactual:** Without this geometric factorisation, brute-force nearest-neighbour search would scale as $O(N^2)$, making clustering of high-multiplicity events ($N \gtrsim 30000$) computationally prohibitive for real-time experimental use. [s:004]

## 1. What Was the Problem?
High-energy collider experiments produce enormous numbers of particles per collision event, and physicists need to reconstruct the original quarks and gluons ("jets") from these particles using well-defined algorithms. [s:003] Multiple jet algorithms exist — sequential recombination algorithms (which differ in their distance measures and stopping criteria) and cone algorithms (which group particles within conical angular regions) — and each had been implemented separately, inefficiently, by different experiments. [s:003] There was no single, efficient, extensible C++ library providing all widely used $2 \to 1$ sequential recombination algorithms for both $pp$ and $e^+e^-$ collisions, along with tools for jet substructure, background subtraction, and area computation. [s:001]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core computational bottleneck was the nearest-neighbour search required at each clustering step: for $N$ particles, a naive implementation requires $O(N^2)$ distance comparisons per step, leading to $O(N^3)$ total clustering cost. [s:004] The key insight that geometry constrains the problem — that spatial proximity on the $y$–$\phi$ cylinder implies proximity in the distance measure $d_{ij}$ — was not systematically exploited in earlier implementations. [s:004] Additionally, cone algorithms suffered from conceptual ambiguities (e.g., how to handle particles found in multiple stable cones, whether to use iterative or exhaustive search, split–merge procedures), and these were scattered across experiment-specific codes with no standardised interface. [s:003]

## 3. What Solution Worked
FastJet provides a unified C++ library with efficient native implementations of all widely used $2 \to 1$ sequential recombination jet algorithms for $pp$ and $e^+e^-$ collisions, plus a plugin mechanism for third-party cone algorithms. [s:001] The critical performance breakthrough is the $N \ln N$ clustering strategy: by factorising the problem into momentum and geometrical parts, FastJet uses CGAL's Delaunay triangulation to identify nearest neighbours on the $y$–$\phi$ cylinder, reducing the set of distances that must be searched. [s:004] This is supplemented by additional geometry-based implementations that optimise speed for moderate multiplicities ($N \lesssim 30000$). [s:004] The library also provides jet areas, background estimation and subtraction, substructure tools, and a selectors framework — all through a consistent, extensible API built around three core classes: `PseudoJet`, `JetDefinition`, and `ClusterSequence`. [s:005]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the jet algorithm** via `JetDefinition`, specifying the algorithm type (e.g., `antikt_algorithm`), radius parameter $R$, and recombination scheme (e.g., `E_scheme`). [s:006]
2. **Construct a `ClusterSequence`** from the input particle list and jet definition, which triggers the clustering procedure. [s:006]
3. **At each clustering step**, compute $d_{ij}$ between all particle pairs and $d_{iB}$ between each particle and the beam; the smallest distance determines whether to recombine ($d_{ij}$) or declare a jet ($d_{iB}$). [s:015]
4. **Exploit geometry**: for each particle $i$, find its nearest neighbour on the $y$–$\phi$ cylinder using Delaunay triangulation (CGAL), which gives the candidate for the smallest $d_{ij}$ without checking all $N$ pairs. [s:004]
5. **Recombine** the closest pair according to the chosen recombination scheme (e.g., $E$-scheme sums four-momenta), then update the Delaunay tessellation. [s:012]
6. **Repeat** until all remaining $d_{ij}, d_{iB} > d_{\text{cut}}$ (exclusive) or all particles are clustered (inclusive). [s:010]
7. **Extract jets** via `cs.inclusive_jets()` or `cs.exclusive_jets(njets)`, and access substructure (constituents, subjets, areas) through `PseudoJet` member functions. [s:010] [s:012]

## 5. Concrete Walkthrough / Core Equation
Consider two particles in a $pp$ collision with momenta defined by their transverse momentum $p_T$ and rapidity–azimuth coordinates $(y, \phi)$. The anti-$k_T$ distance measures are: [d:toy_check]

$$d_{ij} = \min\!\left(\frac{1}{p_{T,i}^2}, \frac{1}{p_{T,j}^2}\right) \frac{\Delta R_{ij}^2}{R^2}, \qquad d_{iB} = \frac{1}{p_{T,i}^2}$$

where $\Delta R_{ij}^2 = (y_i - y_j)^2 + (\phi_i - \phi_j)^2$. The algorithm recombines the pair with the smallest $d_{ij}$; if all $d_{iB}$ are smaller than all $d_{ij}$, all particles become jets. [s:015]

```python
# [d:toy_check]
import numpy as np

# Two particles: (pT, y, phi)
pT = np.array([100.0, 10.0])
y  = np.array([0.5, 0.3])
phi = np.array([1.0, 1.1])

R = 0.7  # jet radius parameter

# Compute d_ij (anti-kt)
dR2 = (y[0] - y[1])**2 + (phi[0] - phi[1])**2
d_ij = min(1.0/pT[0]**2, 1.0/pT[1]**2) * dR2 / R**2

# Compute d_iB for each particle
d_iB = np.array([1.0/pT[0]**2, 1.0/pT[1]**2])

# In anti-kt, d_iB < d_ij always for hard particles,
# so the soft particle (index 1) becomes a jet first
assert d_iB[1] > d_ij, "Soft particle should be clustered first in anti-kt"
# Verify: d_iB[0] = 1e-4, d_ij = min(1e-4, 1e-2)*dR2/R^2
assert np.isclose(d_iB[0], 1e-4), "d_iB for hard particle"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The CMS plugin was validated by clustering 1000 events with the original CMS software and comparing output to the FastJet plugin: jet contents were identical in all cases, though jet momenta differed at a relative precision level of $10^{-7}$ due to single-precision arithmetic in the original CMS code versus FastJet's double precision. [s:022] The $N \ln N$ strategy is supplemented by alternative implementations for moderate multiplicities ($N \lesssim 30000$), suggesting the Delaunay approach has overhead that dominates at low $N$. [s:004] Several cone algorithms are explicitly flagged as unsafe: the Run II cone is $R^{3+1}$ unsafe in the limit of zero seed threshold, the DØ Run I cone is $R^{2+1}$ unsafe, and the CMS cone is $\text{Coll}^{3+1}$ unsafe — all are to be deprecated for new analyses. [s:020] [s:021] [s:022] The library's area and background-subtraction tools are available simultaneously with jet finding by providing an "area definition" alongside the jet definition. [s:005]
