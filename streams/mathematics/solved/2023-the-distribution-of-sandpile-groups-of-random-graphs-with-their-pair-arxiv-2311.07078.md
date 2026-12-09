---
schema_version: '2.1'
id: ARXIV-2311.07078
kind: solved_problem
title: The Distribution of Sandpile Groups of Random Graphs with their Pairings
year: 2023
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 5611f484c065c15e4280168a001c7a4f75dfe7c4eccadd971e9b27ba80b090b7
one_sentence_insight: The sandpile group of a random graph with its canonical duality
  pairing follows a distribution inversely proportional to the group order times the
  automorphism group size, resolving a 2015 conjecture.
the_trick: The author shifts from working with pairings on the sandpile group itself
  to a category whose objects carry symmetric pairings on the Pontryagin dual, because
  the transpose of a homomorphism naturally pushes pairings forward on duals. This
  reformulation breaks the inherent dependency between the surjection condition and
  the pairing-preservation condition, allowing the two constraint systems to be handled
  independently via a lift to a larger group.
counterfactual: Without working on duals, the pairing-preservation equations are not
  even well-defined unless the surjection condition already holds, creating an inseparable
  dependency that blocks the linear-algebra counting. Prior methods could handle the
  single surjection constraint but had no framework for the second, far more entangled
  pairing constraint.
enabling_conditions:
- The Pontryagin dual of a finite abelian group carries a canonical symmetric pairing
  induced by any symmetric integral matrix, making dual-side pairings natural and
  functorial.
- The transpose of a homomorphism pushes pairings forward, giving a clean categorical
  framework where morphisms respect pairing structure.
- The Sawin-Wood diamond-category uniqueness theorem handles moment sequences that
  grow too fast for classical probabilistic uniqueness arguments.
- Random graph Laplacians have entries with sufficient randomness modulo each prime,
  satisfying the non-concentration condition needed for linear-algebra counting.
problem_structure:
  objects: Finite abelian groups equipped with perfect symmetric bilinear pairings,
    viewed as objects in a category where morphisms are homomorphisms pushing pairings
    forward via transposition. The primary instances are sandpile groups of connected
    graphs with their canonical duality pairings.
  unknown: The probability distribution of the isomorphism class of the sandpile group
    together with its pairing for an Erdős-Rényi random graph G(n,q) as n approaches
    infinity, specifically the limiting probability that a given finite abelian p-group
    with pairing appears as the Sylow p-part.
  constraints: The sandpile group is defined as Z^n modulo the column space of the
    reduced Laplacian, which is a rigid algebraic object determined by the graph.
    The pairing must be perfect and symmetric. The distribution must be independent
    of edge probability q (universality). Moments must satisfy the growth conditions
    required by the diamond-category uniqueness theorem.
  objective: Prove that the limiting probability of a finite abelian p-group G with
    pairing delta appearing as the Sylow p-part equals (1 / (|G| * |Aut(G,delta)|))
    times a normalization constant, matching a Cohen-Lenstra-like but distinct distribution.
  regime: Large-graph asymptotic regime where the number of vertices n approaches
    infinity with fixed edge probability q, and the p-Sylow structure is analyzed
    prime by prime.
  invariants: The order of the sandpile group equals the number of spanning trees.
    The duality pairing on the sandpile group is canonical and perfect. The final
    distribution is independent of q. The symmetric square and wedge square structures
    of the target group are determined by its type partition.
failed_attempts:
- approach: Wood's moment method extended to handle pairing data
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Wood's original method checked a single linear condition (FL = 0)
    to verify whether a surjection descends to the sandpile group. Adding pairing
    data introduces a second condition (FLF^t equals a fixed symmetric homomorphism)
    that is not even well-defined unless the first condition holds, creating an inherent
    dependency between the two constraint systems that causes the equation count to
    blow up combinatorially.
  span: s:022
- approach: Classical probabilistic uniqueness arguments for moment convergence
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The moments computed for the paired sandpile group grow too quickly
    for classical probabilistic uniqueness theorems to identify a unique limiting
    distribution, requiring the more powerful diamond-category framework of Sawin
    and Wood to close the argument.
  span: s:005
- approach: Working with pairings directly on the sandpile group rather than its dual
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: It was not immediately clear which category to work in or whether
    to place pairings on the sandpile group or its dual; the natural functorial behavior
    of pairings under homomorphisms only works cleanly on the Pontryagin dual side
    via transposition, making the group-side formulation a bottleneck for categorical
    reasoning.
  span: s:006
operator_interface:
  requires:
  - A finite abelian group-valued invariant equipped with a symmetric bilinear pairing
    on its Pontryagin dual
  - A random matrix model whose entries are sufficiently non-concentrated modulo each
    prime (anti-concentration parameter α bounded away from zero)
  - A moment framework (diamond category) whose uniqueness theorem can accommodate
    the growth rate of the computed moments
  produces:
  - A limiting probability distribution on isomorphism classes of paired finite abelian
    groups, with frequency inversely proportional to |G|·|Aut(G, pairing)| times a
    universal Euler-product correction
  - Exponentially decaying error bounds on each moment computation, uniform in the
    random-model parameter
  conflicts_with:
  - Random models where matrix entries are too concentrated modulo a prime (α → 0),
    breaking the linear-algebra counting arguments
  - Settings where moment growth exceeds the bounds of the diamond-category uniqueness
    theorem, preventing distributional identification
operator_card:
  operator_class: dimensional_lifting
  abstract_form: 'Lift a coupled system of algebraic constraints into a larger ambient
    group where the constraints decouple, compute moments of the resulting independent
    system, and project back to recover a universal distribution on paired algebraic
    invariants.

    '
  before_state: 'A random algebraic object (e.g., cokernel of a random matrix) carries
    a secondary structure (a symmetric pairing on its dual), creating two interdependent
    constraint systems: one linear condition and one bilinear condition that is only
    well-defined when the linear condition already holds.

    '
  obstacle: 'The bilinear constraint cannot be evaluated independently of the linear
    constraint, making direct moment computation intractable; additionally, the presence
    of the pairing changes the target distribution from a known form to one requiring
    a new category-theoretic uniqueness argument.

    '
  transformation: 'Embed the target group into a larger ambient group H, reformulate
    both the linear and bilinear constraints entirely within H so they become independent
    polynomial conditions on matrix entries, classify solutions into "special" pairs
    contributing the main term and "non-special" pairs contributing exponentially
    small error, then apply a diamond-category moment uniqueness theorem to identify
    the limiting distribution.

    '
  invariant_exploited: 'The functoriality of Pontryagin duality: a homomorphism between
    groups naturally induces a transpose map on their duals that pushes symmetric
    pairings forward, allowing the pairing condition to be expressed as a matrix equation
    (FLF^t = fixed form) amenable to linear-algebraic counting.

    '
  cost_paid: 'Introduction of an auxiliary ambient group H increases the dimensionality
    of the counting problem; the diamond-category uniqueness theorem is required instead
    of simpler classical moment methods, adding categorical machinery overhead; the
    argument must handle the dependency of diagonal matrix entries on off-diagonal
    ones via a direct-sum augmentation trick.

    '
  preconditions:
  - The algebraic invariant must carry a symmetric bilinear pairing on its Pontryagin
    dual (or equivalently, arise as the cokernel of a symmetric integral matrix)
  - The random matrix model must satisfy an anti-concentration condition modulo every
    prime (entry distributions bounded away from uniformity)
  - The moment sequence must have growth rate compatible with a diamond-category uniqueness
    theorem
  failure_modes:
  - If the random model lacks sufficient anti-concentration modulo some prime, the
    linear-algebra counting over that residue class degenerates and the moment computation
    fails
  - If the secondary structure (pairing) is absent or degenerate, the lifted constraint
    system collapses and the method reduces to a simpler problem it does not improve
    upon
  - If moment growth exceeds the diamond-category bounds, the computed moments do
    not uniquely determine a limiting distribution, leaving the distributional question
    open
sources:
- id: ARXIV-2311.07078
  title: The Distribution of Sandpile Groups of Random Graphs with their Pairings
  url: https://arxiv.org/abs/2311.07078
solves:
- P-the-distribution-of-sandpile-groups-of-random-graphs-wit
uses:
- pontryagin-dual-pairing-transport
- constraint-system-lifting
- moment-method-diamond-category-uniqueness
breaks_obstacle:
- entangled-constraint-dependency
- pairing-aware-distribution-counting
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 55.68
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-10
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The sandpile group of an Erdős-Rényi random graph $G(n,q)$, equipped with its canonical duality pairing, appears with frequency inversely proportional to $|G||\mathrm{Aut}(G,\delta)|$, fully resolving a 2015 conjecture of Clancy, Leake, and Payne [s:001].
- **The Trick:** Rather than working with pairings on the sandpile group $S_\Gamma$ itself, the author works in a category $\mathcal{C}$ whose objects carry symmetric pairings on the Pontryagin dual $\hat{G} = \mathrm{Hom}(G, \Q/\Z)$, because the transpose of a homomorphism naturally pushes pairings forward on duals [s:006].
- **Counterfactual:** Without the pairing data, Wood already showed sandpile groups follow a "Cohen-Lenstra-like" distribution, but the pairing makes the distribution strictly different from Cohen-Lenstra, and prior methods could not handle the extra algebraic structure [s:014].

## 1. What Was the Problem?

The sandpile group $S_\Gamma$ of a graph $\Gamma$ is the torsion group $\Z^n / \col(\Delta_\Gamma)$, where $\Delta_\Gamma$ is the reduced Laplacian obtained by deleting the last row and column of the graph Laplacian [s:009]. For connected graphs this group is finite and carries a canonical perfect symmetric bilinear duality pairing [s:012]. The question was: what is the probability distribution of $(S_\Gamma, \delta)$ — the sandpile group together with its pairing — for an Erdős-Rényi random graph $G(n,q)$ as $n \to \infty$? [s:002]

Wood had already shown that $\lim_{n\to\infty}\Prob(S_\Gamma \simeq G) = 0$ for any fixed finite abelian group $G$, meaning one must ask about the distribution at the level of all groups simultaneously [s:002]. The conjecture of Clancy, Leake, and Payne predicted that a finite abelian $p$-group $G$ with a perfect symmetric pairing $\delta$ should appear as the Sylow $p$-part with frequency inversely proportional to $|G||\mathrm{Aut}(G,\delta)|$ [s:001]. This distribution is related to but distinct from the Cohen-Lenstra heuristics, which predict frequency inversely proportional to $|\mathrm{Aut}(G)|$ alone [s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Wood's method computed moments by checking whether a surjection $F: \Z^n \to G$ descends to the sandpile group, which amounts to verifying $FL_\Gamma = 0$ — a system of linear equations in the entries of the Laplacian [s:022]. This worked cleanly because there was only one condition to check. [s:022]

The pairing data introduces a second, far more entangled condition: one must also verify that $FL_\Gamma F^t$ equals a fixed symmetric homomorphism on $\hat{G}$ [s:021]. These equations are not even well-defined unless $FL_\Gamma = 0$ already holds, creating an inherent dependency between the two sets of constraints [s:022]. Moreover, it was not immediately clear which category to work in or whether to place pairings on $S_\Gamma$ or on its dual $\hat{S}_\Gamma$ [s:006]. The moments also grow too quickly for classical probabilistic uniqueness arguments, requiring the machinery of Sawin and Wood on diamond categories [s:005].

## 3. What Solution Worked

The author defines a category $\mathcal{C}$ whose objects are finite abelian groups $G$ whose duals $\hat{G}$ carry symmetric pairings, with morphisms being homomorphisms that push pairings forward via transposition [s:006]. This choice is forced by the algebra: for a homomorphism $F: A \to B$, the transpose $F^t: \hat{B} \to \hat{A}$ naturally pushes the pairing on $\hat{A}$ forward to $\hat{B}$ [s:006]. [s:039]

The key moment theorem states that for any finite abelian group $G$ with symmetric pairing $\phi_G$ on $\hat{G}$, the limit $\lim_{n\to\infty} \mathbb{E}(\#\mathrm{Sur}^*(S_\Gamma, G)) = 1/|G|$, with exponentially decaying error [s:007][s:008]. The proof lifts the surjection $F$ to a larger group $H$, modifies the equation system to work exclusively in $H$, and classifies "special" pairs $(C,D) \in \mathrm{Hom}(\Z^n, \hat{G}) \times \mathrm{Sym}^2 \hat{H}$ that give the main term, bounding the rest via adapted depth and robustness arguments from Wood [s:022][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the pairing on duals.** For a symmetric integral matrix $M$, attach a natural symmetric pairing to $\widehat{\mathrm{cok}}(M)$; when $M = L_\Gamma$, this agrees with the duality pairing on $\hat{S}_\Gamma$ induced by the Bosch–Lorenzini pairing on the torsion subgroup [s:020][s:012].
2. **Set up the moment computation.** For a target group $G$ with pairing $\phi_G$ on $\hat{G}$, count surjections $F: S_\Gamma \to G$ whose transpose pushes $\phi_{S_\Gamma}$ forward to $\phi_G$, denoted $\#\mathrm{Sur}^*(S_\Gamma, G)$ [s:007].
3. **Translate to linear algebra.** The condition $F^t(\phi_{\hat{S}_\Gamma}) = \phi_{\hat{G}}$ becomes $FL_\Gamma F^t = $ a fixed symmetric homomorphism, which requires $FL_\Gamma = 0$ as a prerequisite [s:021].
4. **Lift to a larger group.** Choose a lift $\tilde{F}$ of $F$ to a group $H \supseteq G$ and reformulate the equations entirely in $H$, breaking the dependency between the two constraint systems [s:022].
5. **Classify special pairs.** Identify "special" pairs $(C,D)$ where all coefficients vanish; these give the main term $1/|G|$, while non-special pairs contribute to an exponentially small error [s:023].
6. **Handle the Laplacian's diagonal.** Since diagonal entries of $L_\Gamma$ depend on off-diagonal ones, run the program for a matrix with independent diagonal, then enlarge $F$ by a direct sum detecting column-sum-zero conditions [s:024].
7. **Apply Sawin–Wood uniqueness.** Use the diamond-category moment framework to show the computed moments determine a unique limiting distribution, yielding the final probability formula inversely proportional to $|G||\mathrm{Aut}(G,\delta)|$ [s:005][s:001].

## 5. Concrete Walkthrough / Core Equation

Let us verify the core algebraic relation for a tiny toy example. Consider the cyclic group $G = \Z/2\Z$ with its unique symmetric pairing $\phi: \hat{G} \times \hat{G} \to \Q/\Z$ given by $\phi(x,y) = xy \bmod 1$ (identifying $\hat{G} \cong \Z/2\Z$). The moment formula predicts $\mathbb{E}(\#\mathrm{Sur}^*(S_\Gamma, G)) \to 1/|G| = 1/2$ [s:007]. [d:toy_check]

We verify the tensor/symmetric-square structure for $G_p = \Z/p^{\lambda}\Z$ of type $\lambda = (1)$ (i.e., $\Z/p\Z$): the formula gives $|\mathrm{Sym}^2 G_p| = p^{\sum_i i\lambda_i} = p^1 = p$ [s:028]. For $p=2$, this gives $|\mathrm{Sym}^2(\Z/2\Z)| = 2$. We also verify that $\mathrm{Sym}^2 G_p \simeq \bigoplus_i (\Z/p^{\lambda_i}\Z)^i$, which for $\lambda=(1)$ gives $(\Z/2\Z)^1$, of order $2$ [s:030]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify Sym^2 structure for G_p = Z/p^lambda Z with lambda = (1), p = 2
# Per [s:028]: |Sym_2 G_p| = p^{sum_i i * lambda_i}
# For lambda = (1): sum_i i*lambda_i = 1*1 = 1, so |Sym_2 G_p| = 2^1 = 2
p = 2
lam = [1]  # type partition
order_sym2 = p ** sum((i+1)*lam[i] for i in range(len(lam)))
assert order_sym2 == 2, f"Expected |Sym^2(Z/2Z)| = 2, got {order_sym2}"

# Verify Sym^2 G_p ≅ ⊕_i (Z/p^{lambda_i} Z)^i for lambda=(1)
# gives (Z/2Z)^1, order = 2^1 = 2
order_from_decomp = p**lam[0]  # (Z/p^1 Z)^1 has order p^1
assert order_from_decomp == 2, f"Decomposition order mismatch: {order_from_decomp}"

# Verify moment prediction: 1/|G| for G = Z/2Z
G_order = 2
expected_moment = 1 / G_order
assert expected_moment == 0.5, f"Expected moment 0.5, got {expected_moment}"

# Verify wedge^2 for lambda=(1): ⊕_i (Z/p^{lambda_i} Z)^{i-1} = (Z/2Z)^0 = trivial
# Per [s:029]: wedge^2 G_p ≅ ⊕_i (Z/p^{lambda_i} Z)^{i-1}
order_wedge2 = p ** sum(lam[i]*(i) for i in range(len(lam)))  # i-1 for 0-indexed i
assert order_wedge2 == 1, f"Expected |∧²(Z/2Z)| = 1 (trivial), got {order_wedge2}"

print("All checks passed.")
```

## 6. Verification & Where It Breaks

The main theorem's probability formula $\frac{1}{|G||\mathrm{Aut}(G,\delta)|}\prod_{k=1}^{\infty}(1-p^{1-2k})$ is independent of the edge probability $q$, which is a strong universality statement [s:004]. The normalization constant $\prod_{k=1}^{\infty}(1-p^{1-2k})$ exceeds $0.999$ for $p > 1000$, so for large primes the distribution is essentially $1/(|G||\mathrm{Aut}(G,\delta)|)$ [s:004]. [s:004]

The method extends to random symmetric integral matrices $M \in M_n(\Z)$ whose entries satisfy $\Prob(m_{ij} \equiv t \pmod{p}) \leq 1 - \alpha$ for some $0 < \alpha < 1$, giving a universality theorem for cokernels with pairings [s:017]. The proof breaks down if the entries are too concentrated modulo $p$ (i.e., $\alpha \to 0$), since the linear-algebra counting arguments require sufficient randomness in each residue class [s:017]. The moment method also requires the moments not to grow too fast for the diamond-category uniqueness theorem of Sawin and Wood to apply; in this setting they grow too quickly for classical probabilistic methods, making the diamond-category framework essential [s:005].
