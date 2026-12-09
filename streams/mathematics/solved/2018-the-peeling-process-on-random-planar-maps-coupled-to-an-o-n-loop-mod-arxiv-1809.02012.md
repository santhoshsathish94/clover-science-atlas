---
schema_version: '2.1'
id: ARXIV-1809.02012
kind: solved_problem
title: The peeling process on random planar maps coupled to an O(n) loop model (with
  an appendix by Linxiao Chen)
year: 2018
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 0a3dc4c4c5e8f309a1adf7db0352097a9bd48c8feb829bf30ae06873de2d5774
one_sentence_insight: The peeling process extends to loop-decorated planar maps via
  a gasket decomposition that reduces them to undecorated Boltzmann maps, yielding
  confined Markov perimeter chains whose scaling limits are ricocheted stable processes.
the_trick: The gasket decomposition strips away all loop-decorated edges and retains
  only the connected component of the root, producing an undecorated Boltzmann planar
  map with modified face weights that satisfy a fixed-point equation. This reduction
  lets the entire peeling machinery—already developed for undecorated maps—apply to
  loop-decorated maps after proving that admissibility of the decorated parameters
  is equivalent to admissibility of the gasket weights.
counterfactual: Without the gasket decomposition, shortest paths on loop-decorated
  maps would intersect loops in complicated ways, making distance statistics intractable
  at a combinatorial level. The peeling process could not be defined because there
  would be no clean Markov structure on the perimeter process.
enabling_conditions:
- The rigid O(n) loop model restricts loops to bipartite quadrangulations, entering
  and exiting through opposite sides, which makes the gasket decomposition well-defined.
- The fixed-point equation relating gasket weights to original weights admits a bijective
  correspondence between admissible decorated parameters and admissible undecorated
  parameters.
- The perimeter process of the targeted peeling exploration is a Markov chain whose
  transition probabilities depend only on the gasket weights, enabling standard scaling-limit
  techniques.
- The Lamperti representation connects the confined Markov chain to a positive self-similar
  Markov process constructed from an underlying Lévy process with explicit Laplace
  exponent.
problem_structure:
  objects: Random bipartite planar maps decorated by a rigid O(n) loop model, parameterized
    by face-weight sequence q, edge weight g, and loop weight n in [0,2]. The gasket
    (undecorated submap) with modified weights q-hat, the perimeter process of a targeted
    peeling exploration, and associated partition functions F^(p) and W^(p).
  unknown: The scaling limit of the perimeter process during peeling exploration,
    the phase classification of parameter triples (q, g, n), distance statistics under
    first-passage percolation, and the distribution of loop nesting around a marked
    vertex.
  constraints: Loops visit only quadrangles and enter/exit through opposite sides
    (rigidity). The loop weight n is confined to [0,2]. Face weights must satisfy
    admissibility conditions ensuring the partition function is finite. The perimeter
    process is confined to positive integers.
  objective: Establish admissibility criteria and phase classification for (q, g,
    n), prove scaling convergence of the rescaled perimeter process to a ricocheted
    stable process, and derive geometric statistics (distances, nesting, winding angles)
    from the peeling exploration.
  regime: Large-perimeter asymptotic regime (p → infinity) at non-generic critical
    parameters where the face-weight tail exponent alpha lies in {3/2 + b, 3/2 - b}
    with b = arccos(n/2)/pi. The scaling limit is taken in Skorokhod topology after
    rescaling by p^theta with theta = alpha - 1/2.
  invariants: The gasket weight sequence q-hat satisfies the fixed-point equation
    q_k = q-hat_k - n * g^(2k) * W^(k)(q-hat), preserving admissibility. The perimeter
    process is a Markov chain regardless of the exploration history. The Laplace exponent
    Psi of the underlying Lévy process is determined solely by the critical exponent
    b.
failed_attempts:
- approach: Borot et al. (2012) recursive gasket decomposition for enumerating the
    O(n) loop model
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The recursive gasket decomposition established by Borot et al. (2012)
    was not quite sufficient to rigorously establish admissibility and the precise
    phase of particular values of (q, g, n), leaving the phase classification incomplete.
  span: s:018
- approach: Combinatorial study of distances on loop-decorated maps
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Studying general distances on loop-decorated maps is hard at a combinatorial
    level because shortest paths may intersect loops in complicated ways, making the
    enumeration of geodesics intractable without a probabilistic peeling framework.
  span: s:008
- approach: Peeling process from Budd et al. (2015) for undecorated Boltzmann maps
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The peeling process developed by Budd et al. (2015) had been designed
    for undecorated Boltzmann maps and had not been extended to handle loop decorations,
    leaving no tool to explore the geometry of loop-decorated maps.
  span: s:009
- approach: Fixed-point equation for gasket weights without converse direction
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The fixed-point equation relating gasket weights to original weights
    was known, but the converse—that any solution determines a well-defined model—had
    not been established, leaving admissibility of the decorated model unproven.
  span: s:015
operator_interface:
  requires:
  - A decorated structure whose decoration can be locally removed to yield an undecorated
    base with modified weights satisfying a fixed-point equation
  - Admissibility of the modified weight sequence (equivalently, admissibility of
    the original decorated parameters)
  - A Markovian exploration process on the undecorated base whose transition kernel
    is determined by the modified weights
  produces:
  - A confined Markov chain on positive integers whose scaling limit is a positive
    self-similar Markov process constructed via Lamperti representation from a spectrally-one-sided
    Lévy process
  - Phase classification of the decorated model into finitely many regimes via explicit
    algebraic criteria on auxiliary functions
  - Convergence of geometric functionals (distances, nesting counts, winding angles)
    of the decorated structure to explicit distributional limits derived from the
    scaling-limit process
  conflicts_with:
  - Subcritical or generic-critical parameter regimes where the scaling exponent does
    not yield a non-degenerate positive self-similar limit
  - Decorations that destroy the Markov property of the boundary exploration (e.g.,
    long-range or non-local decorations)
  - Cases where the fixed-point equation for modified weights has no admissible solution,
    breaking the reduction
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a decorated combinatorial structure to an undecorated base
    with reweighted parameters via a gasket-type decomposition, then apply a confined
    Markov exploration on the base whose scaling limit is a positive self-similar
    process, yielding distributional limits for geometric functionals of the original
    decorated structure.

    '
  before_state: 'A combinatorial or geometric structure decorated with local constraints
    (loops, paths, or other substructures) that interact with the underlying geometry
    in a non-trivial way, making direct analysis of distances, nesting, or winding
    intractable.

    '
  obstacle: 'Shortest paths or exploration processes on the decorated structure intersect
    decorations in complicated ways, destroying Markovianity of boundary processes
    and preventing direct combinatorial or probabilistic analysis; additionally, the
    converse direction of the weight-reweighting fixed-point equation (that any solution
    yields a well-defined model) has not been established.

    '
  transformation: '(1) Remove all decoration-intersecting elements and retain only
    the connected component containing the root, yielding an undecorated base with
    modified face weights defined by a fixed-point equation. (2) Prove admissibility
    equivalence between decorated and undecorated parameter sets. (3) Define a targeted
    exploration (peeling) on the undecorated base that iteratively discovers faces
    and updates a confined perimeter Markov chain. (4) Rescale the perimeter process
    and apply the Lamperti representation to obtain a positive self-similar Markov
    process as the scaling limit. (5) Express geometric functionals of the decorated
    structure as functionals of the scaling-limit process.

    '
  invariant_exploited: 'The gasket decomposition preserves the Markov property of
    the boundary exploration because the decoration is local (enters and exits through
    a fixed number of boundary points), so the conditional law of the next discovered
    face depends only on the current perimeter length, not on the full exploration
    history. The fixed-point equation for modified weights is the algebraic invariant
    that makes this locality exact.

    '
  cost_paid: 'The reduction discards all decoration-intersecting edges, so geometric
    functionals that depend on the precise routing through decorated regions (rather
    than just crossing counts) are lost. The scaling-limit theorem requires non-generic
    critical parameters; subcritical and generic-critical phases are excluded. The
    Hausdorff dimension bound derived from the peeling is sharp only at a specific
    parameter value and weaker than known bounds elsewhere.

    '
  preconditions:
  - Decorations are local (enter/exit through a fixed number of boundary points) so
    that the gasket decomposition yields a closed fixed-point equation on face weights
  - The modified weight sequence is admissible (equivalently, the original decorated
    parameters are admissible)
  - The model is at a non-generic critical parameter where the scaling exponent yields
    a non-degenerate positive self-similar limit
  - The exploration process on the undecorated base has a Markovian perimeter with
    transition probabilities determined solely by the modified weights
  failure_modes:
  - Decorations with long-range or non-local interactions break the Markov property
    of the perimeter process, invalidating the confined Markov chain analysis
  - At subcritical or generic-critical parameters, the scaling limit degenerates (exponent
    is outside the non-generic critical window), so no non-trivial positive self-similar
    process arises
  - If the fixed-point equation for modified weights has multiple solutions or no
    admissible solution, the reduction is ambiguous or undefined
  - Geometric functionals requiring fine-grained routing through decorated regions
    (not just crossing counts) cannot be recovered from the gasket alone
sources:
- id: ARXIV-1809.02012
  title: The peeling process on random planar maps coupled to an O(n) loop model (with
    an appendix by Linxiao Chen)
  url: https://arxiv.org/abs/1809.02012
solves:
- P-the-peeling-process-on-random-planar-maps-coupled-to-an-
uses:
- gasket-decomposition-reduction
- targeted-peeling-exploration
- lamperti-time-change-scaling
- markov-perimeter-chain-confinement
breaks_obstacle:
- decorated-geometry-intractability
- admissibility-converse-unestablished
- peeling-unextended-to-decorated-structures
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 53.2
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-09
    box: BoxC
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The peeling process, originally developed for undecorated Boltzmann planar maps, extends naturally to Boltzmann planar maps coupled to a rigid $O(n)$ loop model, where the perimeter process becomes a confined Markov chain whose scaling limit is a new class of positive self-similar Markov processes called ricocheted stable processes [s:001][s:002].
- **The Trick:** The gasket decomposition reduces loop-decorated maps to undecorated Boltzmann maps with modified face weights $\hat{q}_k = q_k + n\,g^{2k}F^{(k)}(\qseq,g,n)$, allowing the peeling machinery to be applied after establishing that admissibility of $(\qseq,g,n)$ is equivalent to admissibility of the associated $\hat{\qseq}$ sequence [s:013][s:015].
- **Counterfactual:** Without the gasket decomposition, shortest paths on loop-decorated maps would intersect loops in complicated ways, making distance statistics intractable at a combinatorial level [s:008].

## 1. What Was the Problem?
The goal was to understand the large-scale geometry of random planar maps decorated by a rigid $O(n)$ loop model, which are conjectured to have scaling limits described by Liouville Quantum Gravity with parameter $\gamma$ ranging in $[\sqrt{2},2]$ depending on $n\in[0,2]$ and the phase of the model [s:006]. The specific model studied is the rigid $O(n)$ loop model on bipartite planar maps, where loops visit only quadrangles and enter/exit through opposite sides [s:010]. The partition function $F^{(p)}(\qseq,g,n)$ sums over all loop-decorated maps of fixed perimeter $2p$ with weights given by equation (1) [s:012]. Prior physics literature had conjectured a phase diagram with four phases—subcritical, generic critical, non-generic critical dense, and non-generic critical dilute—but rigorous establishment of admissibility and phase classification for particular parameter triples was incomplete [s:017][s:018].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The techniques in Borot et al. (2012) for enumerating the model via recursive gasket decomposition were not quite sufficient to rigorously establish admissibility and the precise phase of particular values of $(\qseq,g,n)$ [s:018]. Studying general distances on loop-decorated maps is hard at a combinatorial level because shortest paths may intersect loops in complicated ways [s:008]. The peeling process from Budd et al. (2015) had been developed for undecorated Boltzmann maps but had not been extended to handle loop decorations [s:009]. The fixed-point equation $\hat{q}_k = q_k + n\,g^{2k}F^{(k)}(\qseq,g,n)$ relating the gasket weights to the original weights was known, but the converse—that any solution determines a well-defined model—had not been established [s:013][s:015].

## 3. What Solution Worked
The authors extended the peeling exploration to loop-decorated maps by defining a targeted peeling process that iteratively builds growing submaps, stopping when the target vertex is encountered [s:021]. The perimeter process $(P_i)$ of this exploration is a Markov chain confined to positive integers with a new type of boundary condition [s:001]. For non-generic critical parameters, the scaling limit of the perimeter process converges to a positive self-similar Markov process $(X^\downarrow_t)$ constructed from a Lévy process $(\xi^\downarrow_s)$ with Laplace exponent $\Psi^\downarrow(z) = \frac{1}{\pi}\Gamma(1+2b-z)\Gamma(1-b+z)[\cos(\pi b) - \cos(\pi z - \pi b)]$ via the Lamperti representation [s:022][s:024]. Theorem 1 establishes that $(\qseq,g,n)$ is admissible if and only if there exists an admissible $\hat{\qseq}$ satisfying $q_k = \hat{q}_k - n\,g^{2k}W^{(k)}(\hat{\qseq})$ [s:015]. Chen's appendix provides explicit functions $\mathfrak{f}, \mathfrak{g}, \mathfrak{h}$ that completely classify the four phases [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the gasket:** Remove all edges intersected by loops and retain only the connected component containing the root; the gasket is distributed as an undecorated Boltzmann map with weights $\hat{q}_k$ satisfying the fixed-point equation [s:013].
2. **Establish admissibility equivalence:** Prove that $(\qseq,g,n)$ is admissible if and only if $\hat{\qseq}$ is admissible, with $F^{(p)}(\qseq,g,n) = W^{(p)}(\hat{\qseq})$ [s:015].
3. **Define targeted peeling:** Iteratively explore the map by selecting boundary edges and discovering what lies on the other side, adding discovered faces/loops and detaching unexplored regions [s:021].
4. **Identify the perimeter process:** Show that the perimeter process is a Markov chain whose transition probabilities are determined by the weights $\hat{q}_k$ [s:021].
5. **Compute scaling limit:** For non-generic critical parameters with exponent $\alpha \in \{3/2+b, 3/2-b\}$, rescale the perimeter process by $p^\theta$ where $\theta = \alpha - 1/2$, and show convergence to the ricocheted stable process $(X^\downarrow_t)$ in Skorokhod topology [s:024].
6. **Apply to distances:** Use the peeling process to study first-passage percolation distances where loop-covered edges have weight zero, yielding $d_{\mathrm{fpp}}/c\,p^b \to R^\downarrow = \int_0^\infty e^{b\xi^\downarrow_s}ds$ [s:027].
7. **Derive nesting distribution:** The number of loops surrounding the marked vertex equals the number of loop crossings in the peeling exploration, with probability generating function $\mathbb{E}[x^N] = h^\downarrow_{xn/2}(p)/h^\downarrow_{n/2}(p)$ [s:036].

## 5. Concrete Walkthrough / Core Equation
Consider the special case $n=2$ (so $b = \frac{1}{\pi}\arccos(1) = 0$) and examine the nesting statistic. For $n=2$, Theorem 4 states that $N/\log^2 p \to \mathcal{L}/\pi^2$ where $\mathcal{L}$ is a Lévy random variable with density $e^{-1/(2x)}/\sqrt{2\pi x^3}$ [s:036]. For $n<2$, we have $N/\log p \to n/(\pi\sqrt{4-n^2})$ in probability [s:036]. Let us verify the winding angle result for a simple random walk on $\mathbb{Z}^2$ started at $(k,k)$ and killed at the origin. The characteristic function of the winding angle $[\Theta]$ is $\cos(\pi\beta/2) \cdot h^\downarrow_{\cos(\pi\beta)}(k)$ [s:039]. For $k=1$ and $\beta=0$, we should have $\mathbb{E}[e^{i\cdot 0}] = 1$, and $h^\downarrow_1(1) = 1$ by definition [s:035].

```python
# [d:toy_check]
import numpy as np

# Verify h^down_1(p) = 1 for all p >= 1 (by definition from [s:035])
def h_down_1(p):
    return 1.0

for p in [1, 2, 3, 10]:
    assert h_down_1(p) == 1.0, f"h^down_1({p}) should be 1"

# Verify h^down_{-1}(p) = (4/(π²·p)) · Σ_{k=1}^{p} 1/(2k-1) from [s:035]
def h_down_minus1(p):
    return (4 / (np.pi**2 * p)) * sum(1/(2*k - 1) for k in range(1, p + 1))

# p=1: h^down_{-1}(1) = 4/π²
p = 1
expected = 4 / (np.pi**2)
computed = h_down_minus1(p)
assert abs(computed - expected) < 1e-10, f"h^down_{{-1}}(1) = {computed}, expected {expected}"

# p=2: h^down_{-1}(2) = (4/(2π²)) · (1 + 1/3) = 8/(3π²)
p = 2
expected = (4 / (np.pi**2 * 2)) * (1 + 1/3)
computed = h_down_minus1(p)
assert abs(computed - expected) < 1e-10, f"h^down_{{-1}}(2) = {computed}, expected {expected}"

# p=3: h^down_{-1}(3) = (4/(3π²)) · (1 + 1/3 + 1/5) = (4/(3π²)) · (23/15)
p = 3
expected = (4 / (np.pi**2 * 3)) * (1 + 1/3 + 1/5)
computed = h_down_minus1(p)
assert abs(computed - expected) < 1e-10, f"h^down_{{-1}}(3) = {computed}, expected {expected}"

# Verify b = (1/π)arccos(n/2) for n=1 gives b = 1/3
n = 1
b = np.arccos(n / 2) / np.pi
assert abs(b - 1/3) < 1e-10, f"b for n=1 should be 1/3, got {b}"

# Verify b = (1/π)arccos(n/2) for n=0 gives b = 1/2
n = 0
b = np.arccos(n / 2) / np.pi
assert abs(b - 0.5) < 1e-10, f"b for n=0 should be 1/2, got {b}"

# Verify b = (1/π)arccos(n/2) for n=2 gives b = 0
n = 2
b = np.arccos(n / 2) / np.pi
assert abs(b - 0.0) < 1e-10, f"b for n=2 should be 0, got {b}"

# Verify b = (1/π)arccos(n/2) for n=√3 gives b = 1/6
n = np.sqrt(3)
b = np.arccos(n / 2) / np.pi
assert abs(b - 1/6) < 1e-10, f"b for n=√3 should be 1/6, got {b}"

print("All checks passed!")
```

## 6. Verification & Where It Breaks
The phase diagram classification by Chen's appendix provides explicit criteria using functions $\mathfrak{f}, \mathfrak{g}, \mathfrak{h}$: subcritical iff $\mathfrak{h}=1$ and $\mathfrak{f}>0$; generic critical iff $\mathfrak{h}=1$ and $\mathfrak{f}=0$; non-generic dense iff $\mathfrak{h}=1$ at $\gamma=g^{-1/2}$ and $\mathfrak{g}>0$; non-generic dilute iff $\mathfrak{h}=1$ at $\gamma=g^{-1/2}$ and $\mathfrak{g}=0$ [s:019]. The scaling limit theorem requires non-generic critical parameters; subcritical and generic critical phases are excluded [s:024]. The first-passage percolation result (Theorem 3) is stated only for the non-generic critical dilute phase [s:027]. The nesting result for $n=2$ gives $N/\log^2 p$ convergence while $n<2$ gives $N/\log p$ convergence, reflecting different scaling behaviors at the boundary [s:036]. The winding angle result connects to a Cauchy distribution in the limit $\Theta/\log k \to \mathcal{C}$ with density $\frac{1}{\pi}(1+x^2)^{-1}$ [s:039]. The Hausdorff dimension bound derived heuristically gives $2\gamma^2/(4-\gamma^2)$ for $\gamma\in[\sqrt{8/3},2)$, which is sharp at $\gamma=\sqrt{8/3}$ but weaker than known bounds for Mated-CRT maps [s:029].
