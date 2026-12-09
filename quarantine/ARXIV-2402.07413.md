---
schema_version: '2.1'
id: ARXIV-2402.07413
kind: solved_problem
title: Spectral transform for the Ising model
year: 2024
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: fa8d57de1a441d574bbee7fa22fb60146329a3ba287b1bd3e85a5bf7eb4bcb3f
one_sentence_insight: Every Ising model on a torus corresponds bijectively to a Harnack curve invariant
  under a specific involution together with a standard divisor in its Prym variety.
the_trick: Replace each edge of the Ising graph with a bipartite gadget whose four edge weights are sech(2J)
  and tanh(2J), then characterize the image of this map by the single algebraic condition that the reversed-color
  weight equals the square-move weight on gauge-invariant coordinates. This reduces the Ising-to-dimer
  image to one clean equation rather than an opaque subset.
counterfactual: Without the square-move characterization, one cannot identify which dimer models come
  from Ising models, so the spectral transform—which already works for all dimer models—cannot be restricted
  to yield Ising-specific algebro-geometric data.
enabling_conditions:
- The graph G must be minimal on the torus (lifts of zig-zag paths have no self-intersection and share
  at most one edge).
- The identity sech²(2J) + tanh²(2J) = 1 must hold, which it does automatically for real coupling constants.
- Weights must be treated as gauge-equivalence classes, not specific representatives.
- A choice of Kasteleyn sign (one of four elements of H¹(T, {±1})) must be fixed.
problem_structure:
  objects: Ising models (G, J) on a torus with positive edge couplings; bipartite dimer models (G□, [w])
    obtained via edge-gadget replacement; Harnack curves in (C×)² with involution σ; standard divisors
    in Prym varieties; gauge-invariant X-coordinates on bipartite graphs.
  unknown: A bijective correspondence (spectral transform) mapping each (Ising model, Kasteleyn sign)
    pair to algebro-geometric data (symmetric Harnack curve, Prym divisor, σ-invariant ordering at infinity).
  constraints: 'The dimer model must arise from an Ising model, characterized by [w̄] = μ([w]) on gauge-invariant
    coordinates. The graph must be minimal on the torus. The spectral curve must inherit the involution
    σ: (z,w) ↦ (z⁻¹, w⁻¹).'
  objective: Prove a characterization theorem identifying the exact image of the Ising-to-dimer map, then
    restrict the Kenyon–Okounkov spectral transform to yield a bijection for Ising models.
  regime: Genus-one (torus) statistical mechanics with arbitrary positive couplings; extends beyond the
    genus-one Z-invariant case previously studied by Baxter.
  invariants: The identity s²_e + c²_e = 1 (from sech² + tanh² = 1); gauge-equivalence classes of edge
    weights; the Newton polygon N_G; the involution σ on the spectral curve; Kramers–Wannier duality relation
    x_e + x*_{e*} + x_e x*_{e*} = 1.
failed_attempts:
- approach: Direct application of the Kenyon–Okounkov spectral transform to Ising models without characterizing
    the Ising image inside the space of dimer models.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Fisher-Kasteleyn-type transformation maps Ising models to a specific subset of dimer
    models, but without an intrinsic algebraic characterization of that subset, the spectral transform
    could not be restricted to Ising-derived dimer models.
  span: s:008
- approach: Baxter's Z-invariant approach to the Ising model on a torus, limited to genus-one integrable
    case.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Baxter's method covered only the Z-invariant case on a torus and did not provide a general
    algebro-geometric parametrization for arbitrary Ising models on a torus beyond that restricted setting.
  span: s:022
operator_interface:
  requires:
  - A graph embedded on a torus with positive edge couplings (or equivalently, a bipartite dimer model
    whose weights satisfy the square-move involution condition)
  - A choice of Kasteleyn sign in H^1(T, {±1})
  - Minimality of the graph embedding (no self-intersecting zig-zag path lifts, pairwise shared-edge bound
    ≤ 1)
  produces:
  - A bijective correspondence between (coupled system, Kasteleyn sign) pairs and (symmetric Harnack curve
    in (C^×)^2, Prym divisor, σ-invariant ordering at infinity)
  - An algebraic spectral curve equipped with an involution σ:(z,w)↦(z^{-1},w^{-1}) and a standard divisor
    in its Prym variety
  conflicts_with:
  - Non-minimal graph embeddings where the Newton polygon is ill-defined and the spectral curve may fail
    to be Harnack
  - Working with specific weight representatives rather than gauge-equivalence classes (breaks the involution
    condition)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A bijective correspondence is established between two distinct combinatorial-statistical
    systems (coupled spin models on a torus and dimer models on bipartite graphs) by constructing an explicit
    gadget-based embedding, characterizing its image via a local algebraic involution condition on gauge-invariant
    coordinates, and restricting a pre-existing spectral transform to the characterized subvariety.

    '
  before_state: 'A spectral transform (dimer-to-Harnack-curve bijection) exists for one class of combinatorial
    models on a torus, but a second, structurally different class of models (with continuous coupling
    parameters on general graphs) has no known algebro-geometric parametrization beyond the genus-one
    case.

    '
  obstacle: 'The natural map from the second class to the first is not surjective; its image is a proper
    subvariety with no known intrinsic characterization, so the existing spectral transform cannot be
    restricted without identifying which targets lie in the image.

    '
  transformation: '(1) Encode each edge of the second-class model as a bipartite gadget with weights determined
    by hyperbolic functions of the coupling, producing a dimer model. (2) Prove that the image is exactly
    the set of dimer models satisfying a square-move involution condition [w̄]=μ([w]) on gauge-invariant
    coordinates. (3) Restrict the existing spectral transform to this characterized subvariety, yielding
    a bijection with symmetric Harnack curves carrying Prym divisors and σ-invariant orderings.

    '
  invariant_exploited: 'The hyperbolic identity sech²(2J) + tanh²(2J) = 1 ensures the square-move condition
    holds automatically for gadget-encoded weights; gauge invariance of X-coordinates makes the involution
    condition well-defined on equivalence classes; the Z₂ symmetry of the second-class model induces the
    involution σ on the spectral curve.

    '
  cost_paid: 'Requires choosing a Kasteleyn sign (one of four elements of H¹(T, {±1})), restricting to
    minimal embeddings, and working at the level of gauge-equivalence classes rather than individual weight
    assignments; the gadget construction quadruples the number of edges.

    '
  preconditions:
  - Graph must be minimally embedded on the torus (zig-zag path lifts have no self-intersection and pairwise
    share at most one edge)
  - Coupling constants must be strictly positive real numbers
  - Weights must be considered as gauge-equivalence classes, not specific representatives
  - A Kasteleyn sign must be chosen to fix the spectral curve
  failure_modes:
  - Non-minimal embeddings produce ill-defined Newton polygons and non-Harnack spectral curves
  - Using specific weight representatives instead of gauge classes breaks the involution condition [w̄]=μ([w])
  - The Y-Δ/duality commutativity required for integrability on Prym varieties holds only when the local
    moves commute (fails outside the compatible regime)
sources:
- id: ARXIV-2402.07413
  title: Spectral transform for the Ising model
  url: https://arxiv.org/abs/2402.07413
solves:
- P-spectral-transform-for-the-ising-model
uses:
- bipartite-gadget-edge-encoding
- square-move-local-algebraic-characterization
- gauge-invariant-coordinate-restriction
- spectral-curve-construction
breaks_obstacle:
- non-surjective-embedding-lacks-intrinsic-characterization
- no-algebro-geometric-parametrization-beyond-genus-one
depends_on: []
combines_with:
- ARXIV-1809.07881
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 57.35
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Every Ising model on a torus corresponds bijectively to a Harnack curve invariant under the involution $(z,w)\mapsto(z^{-1},w^{-1})$ together with a standard divisor in its Prym variety, extending the Kenyon–Okounkov dimer-to-Harnack correspondence [s:002][s:021].
- **The Trick:** Replace each edge $e$ of the Ising graph $G$ with a specific bipartite gadget whose four edge weights are $s_e=\operatorname{sech}(2J_e)$ and $c_e=\tanh(2J_e)$, then characterize the image of this map by the single algebraic condition $[\overline{\wt}]=\mu([\wt])$ on gauge-invariant coordinates [s:008][s:018].
- **Counterfactual:** Without the square-move characterization, one cannot identify which dimer models come from Ising models, and the spectral transform—which already works for all dimer models—cannot be restricted to yield Ising-specific algebro-geometric data [s:018][s:020].

## 1. What Was the Problem?
The Kenyon–Okounkov spectral transform already gives a bijection between dimer models on a torus and Harnack curves with standard divisors in their Jacobians [s:020]. However, Ising models are a different statistical-mechanical system: they live on general (not necessarily bipartite) graphs with positive coupling constants $J:E\to\R_{>0}$ [s:007]. Prior to this work, the spectral transform had only been applied to dimer models, and Ising models on a torus—beyond the genus-one $Z$-invariant case studied by Baxter—had no known algebro-geometric parametrization [s:022]. The problem was to extend the spectral transform to Ising models, thereby completing a correspondence table that already linked dimer models to Harnack curves and electrical networks to symmetric Harnack curves with Prym divisors [s:023][s:024].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The known correspondence between Ising models and dimer models (via the Fisher-Kasteleyn-type transformation) maps an Ising model $(G,J)$ to a dimer model $(G^\square,[\wt^\square])$ on a bipartite graph [s:008]. But this map is not surjective onto all dimer models—only a specific subset arises from Ising models. Without characterizing that subset intrinsically, one cannot restrict the spectral transform. The bottleneck was identifying a clean, gauge-invariant algebraic condition on dimer model weights that exactly captures the Ising image. The key insight is that the square move and contraction-uncontraction move on bipartite graphs provide the right local algebraic framework: applying square moves at all square faces of $G^\square$ recovers the original graph with reversed colors, and the condition $[\overline{\wt}]=\mu([\wt])$ precisely picks out Ising-derived dimer models [s:017][s:018][s:019].

## 3. What Solution Worked
The solution proceeds in two stages. First, one defines the map from Ising models to dimer models by replacing each edge $e$ with a bipartite gadget using weights $s_e=\operatorname{sech}(2J_e)$ and $c_e=\tanh(2J_e)$ [s:008]. Second, one proves the characterization theorem: a dimer model $(G^\square,[\wt])$ arises from an Ising model if and only if $[\overline{\wt}]=\mu([\wt])$, where $\mu$ is the weight obtained by applying square moves at all square faces [s:018]. The proof of the hard direction studies the conditions imposed on gauge-invariant $X$-coordinates [s:019]. Once this characterization is established, the Kenyon–Okounkov spectral transform restricts to a bijection between (Ising model, Kasteleyn sign) pairs and (symmetric Harnack curve, Prym divisor, $\sigma$-invariant ordering at infinity) data [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define $s_e=\operatorname{sech}(2J_e)$ and $c_e=\tanh(2J_e)$ for each edge $e\in E(G)$, then replace $e$ with a bipartite gadget whose four edges carry weights $1,\, s_e,\, c_e,\, s_e,\, c_e,\, 1$ in the pattern of Figure (b) [s:008][s:004].
2. Observe that in the square-move picture, the gadget gives $a=c=s_e$ and $b=d=c_e$, and since $s_e^2+c_e^2=1$ (because $\operatorname{sech}^2+\tanh^2=1$), the condition $[\overline{\wt^\square}]=\mu([\wt^\square])$ holds automatically [s:019].
3. Prove the converse: if $[\overline{\wt}]=\mu([\wt])$ on gauge-invariant $X$-coordinates, then the weight is in the image of the Ising-to-dimer map [s:019].
4. Apply the Kenyon–Okounkov spectral transform to the resulting dimer model $(G^\square,[\wt^\square])$ with a chosen Kasteleyn sign $[\kappa]$ [s:020].
5. The spectral curve $C\subset(\C^\times)^2$ inherits the involution $\sigma:(z,w)\mapsto(z^{-1},w^{-1})$ from the Ising symmetry, and the standard divisor $D$ lands in the Prym variety of $C$ [s:021].
6. The ordering at toric infinity is $\sigma$-invariant, completing the bijection [s:021].

## 5. Concrete Walkthrough / Core Equation
Consider a single-edge Ising model on a torus with coupling $J_e$. We compute $s_e=\operatorname{sech}(2J_e)$ and $c_e=\tanh(2J_e)$, then verify the key identity $s_e^2+c_e^2=1$ that makes the square-move condition $[\overline{\wt}]=\mu([\wt])$ hold [d:toy_check]. We also verify the Kramers–Wannier duality relation $x_e + x^*_{e^*} + x_e x^*_{e^*} = 1$ where $x_e = \exp(2J_e)$ [s:040].

```python
# [d:toy_check]
import numpy as np

# Pick a toy coupling constant
J_e = 0.7

# Compute s_e and c_e
s_e = 1.0 / np.cosh(2 * J_e)   # sech(2J_e)
c_e = np.tanh(2 * J_e)          # tanh(2J_e)

# Core identity: s_e^2 + c_e^2 = 1 (ensures square-move condition holds)
assert np.isclose(s_e**2 + c_e**2, 1.0), f"Identity failed: {s_e**2 + c_e**2}"

# Verify Kramers-Wannier duality: x_e + x*_e* + x_e * x*_e* = 1
# From sinh(2J*_e*) = 1/sinh(2J_e), solve for x*_e* = exp(2J*_e*)
# sinh(2J*) = (x* - 1/x*)/2 = 1/sinh(2J_e)
# Let S = sinh(2J_e), then x* - 1/x* = 2/S, so x*^2 - (2/S)x* - 1 = 0
# x* = (1/S + sqrt(1/S^2 + 1)) = (1 + sqrt(1 + S^2))/S  (positive root)
S = np.sinh(2 * J_e)
x_e = np.exp(2 * J_e)
x_star = (1 + np.sqrt(1 + S**2)) / S
assert np.isclose(x_e + x_star + x_e * x_star, 1.0), f"KW duality failed: {x_e + x_star + x_e * x_star}"

print(f"s_e={s_e:.6f}, c_e={c_e:.6f}, s_e^2+c_e^2={s_e**2+c_e**2:.10f}")
print(f"x_e={x_e:.6f}, x*_e*={x_star:.6f}, KW sum={x_e+x_star+x_e*x_star:.10f}")
```

## 6. Verification & Where It Breaks
The correspondence requires the graph $G$ to be **minimal** in the torus—meaning lifts of zig-zag paths to $\mathbb{R}^2$ have no self-intersection and any two lifts share at most one edge [s:029]. Without minimality, the Newton polygon $N_G$ is not well-defined and the spectral curve may fail to be a Harnack curve [s:031]. The characterization $[\overline{\wt}]=\mu([\wt])$ is stated for gauge-equivalence classes of weights; working with specific representatives rather than gauge classes breaks the condition [s:018]. The spectral transform itself requires a choice of Kasteleyn sign $[\kappa]$, corresponding to one of four elements of $H^1(\T,\{\pm 1\})$; different choices yield different spectral curves related by the involution [s:020]. The integrability of the Y-$\Delta$ dynamics on Prym varieties relies on compatibility with Fock's results and the local moves on bipartite graphs, which holds only when the Y-$\Delta$ move and duality commute as shown in the commutative diagram [s:024][s:042].
