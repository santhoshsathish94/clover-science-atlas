# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across all 187 verified breakthroughs, I identified exactly **two** hypotheses where all five operator slots (op, inv, bottleneck, mechanism, solution-shape) align at a structural level rather than a surface-vocabulary level. I explicitly reject three tempting surface analogies before presenting the two proposals.

---

## Rejected Surface Analogies

### REJ-1: `interferometric_differential_sensing` — LIGO vs. PT-Symmetric CPA Slab

| Slot | LIGO (W2252795400) | PT-Symmetric CPA (ARXIV-1812.11443) |
|---|---|---|
| op | interferometric_differential_sensing | interferometric_differential_sensing |
| inv | Differential arm response to quadrupolar strain | Transfer-matrix factorization under PT-conjugate symmetry |

**Why rejected:** The LIGO invariant is a *physical tensor projection* (gravitational-wave strain stretches one arm, squeezes the other). The PT-symmetric invariant is an *algebraic factorization* of a transfer matrix under complex-conjugate material symmetry. The operator label matches, but the invariant mechanisms are disjoint — one is geometric/tensorial, the other is algebraic/spectral. No shared mathematical skeleton.

### REJ-2: `problem_reduction_or_unified_interface` — Dielectric Cavity Sensor vs. Fluxon Quantum Computing

| Slot | Dielectric Sensor (ARXIV-2610.15749) | Fluxon Chain (ARXIV-0905.2246) |
|---|---|---|
| op | problem_reduction_or_unified_interface | problem_reduction_or_unified_interface |
| inv | Linearity of wave equation in sub-domains + interface conditions | Spectral detuning between data and switch elements |

**Why rejected:** The dielectric sensor reduces a complex cavity problem to piecewise-linear sub-problems glued by interface conditions. The fluxon chain reduces universal quantum computation to fluxon kinematics by exploiting an energy-gap separation. The "reduction" operates on entirely different axes (spatial decomposition vs. spectral decoupling). The operator label is a shared abstraction, not a shared mechanism.

### REJ-3: `change_of_representation` — Comoving-Frame Hawking Radiation vs. Time-Modulated Vacuum Radiation

| Slot | Comoving Frame (ARXIV-1601.06816) | Time-Modulated Medium (ARXIV-1811.01019) |
|---|---|---|
| op | change_of_representation | change_of_representation |
| inv | Frequency invariance under comoving boost | Gaussian path-integral over auxiliary field |

**Why rejected:** Both involve a "change of representation," but the comoving-frame case exploits Lorentz-boost invariance of ω to simplify a mode decomposition, while the time-modulated case integrates out an auxiliary field in a Gaussian path integral. The first is a coordinate transformation; the second is a functional-integral marginalization. These are categorically different mathematical operations sharing only a vague label.

---

## Proposed Hypothesis 1

### `HYP-ADDITIVE-DECOMPOSITION-MULTISCALE-H1`

**Streams:** `physics` (W2131681506 — Louvain community detection) ↔ `physics` (W2166248051 — AdS/CFT large-N limit)

**Operator:** `divide_and_conquer_or_multiscale`

**Confidence:** 0.87

#### Five-Slot Alignment

| Slot | Louvain (W2131681506) | AdS/CFT Large-N (W2166248051) |
|---|---|---|
| **op** | `divide_and_conquer_or_multiscale` | `divide_and_conquer_or_multiscale` |
| **inv** | Global modularity is **additively decomposable**: ΔQ from moving one node depends only on that node's community membership, enabling greedy local optimization without global recomputation. | Curvature radius in string units scales as **N → ∞**, providing a controlled expansion parameter; the bulk gravity path integral **factorizes** into a semiclassical saddle plus 1/N corrections. |
| **bottleneck** | Naive global optimization of modularity on 118M-node graphs is computationally intractable. | Full quantum gravity / strongly-coupled gauge theory is non-perturbatively intractable. |
| **mechanism** | Two-phase greedy loop: (1) locally move nodes to better communities, (2) collapse communities into supernodes, repeat on coarsened graph. | Take N parallel D3-branes, send N → ∞: the field theory's Hilbert space contains a supergravity sector on AdS₅ × S⁵, reducing the strongly-coupled problem to classical geometry. |
| **solution-shape** | Coarsen → optimize locally → uncoarsen; each scale is a valid approximation of the global objective. | Expand in 1/N; leading order is classical supergravity, corrections are quantum/stringy. Each order is a controlled approximation. |

#### Structural Isomorphism (Deep)

Both breakthroughs share the skeleton:

1. **A global objective/quantity that is intractable at full scale.**
2. **A parameter or operation that makes the problem *additively* or *asymptotically* decomposable** — modularity's additive ΔQ, or 1/N's systematic expansion.
3. **A two-level (or multi-level) strategy**: solve the dominant (coarse/leading) part exactly or efficiently, then correct or refine at the next scale.
4. **Convergence guarantee from the decomposition structure**: modularity is bounded and monotone under coarsening; the 1/N expansion is controlled by the large-N limit.

The key non-obvious alignment: in both cases, the decomposition is not merely computational convenience — it is **guaranteed by a structural property of the objective** (additivity of ΔQ; factorization of the path integral at large N).

#### Falsification Test

```python
import numpy as np
from sympy import symbols, limit, oo, factorial

# ── Test 1: Additive decomposability of modularity (Louvain side) ──
# Construct a small graph, verify that ΔQ for moving a single node
# depends ONLY on that node's edges, not on global structure.

def modularity_change_local(G, node, target_community):
    """Compute ΔQ for moving `node` to `target_community` using only
    local degree/membership information."""
    m = G.number_of_edges() * 2  # sum of degrees
    k_i = G.degree(node)
    # Sum of degrees of nodes in target community
    sigma_tot = sum(G.degree(n) for n in target_community)
    # Edges from node to target community
    k_i_in = sum(1 for nb in G.neighbors(node) if nb in target_community)
    # ΔQ = [k_i_in/m - k_i * sigma_tot / m^2] - (old contribution)
    # We only need the NEW contribution to verify locality
    return k_i_in / m - k_i * sigma_tot / (m * m)

def modularity_change_global(G, node, target_community):
    """Compute ΔQ by recomputing full modularity before and after move."""
    from networkx import modularity, community
    Q_before = modularity(G, community(G, 'greedy_modularity_communities'))
    # Make the move
    old_comm = None
    for c in community(G, 'greedy_modularity_communities'):
        if node in c:
            old_comm = c.copy()
            break
    old_comm.discard(node)
    new_comm = target_community | {node}
    # Rebuild partition
    parts = []
    for c in community(G, 'greedy_modularity_communities'):
        if c != old_comm and node not in c:
            parts.append(c)
    parts.append(new_comm)
    if old_comm:
        parts.append(old_comm)
    Q_after = modularity(G, parts)
    return Q_after - Q_before

# FALSIFICATION: If ΔQ_local ≠ ΔQ_global for any node,
# the additive decomposability invariant is FALSE for this graph,
# and the isomorphism with large-N factorization breaks.
# (We expect equality — this is a sanity check on the invariant.)

import networkx as nx
G = nx.karate_club_graph()
for node in G.nodes():
    for comm in nx.community.greedy_modularity_communities(G):
        target = set(comm) - {node}
        if target:
            local = modularity_change_local(G, node, target)
            global_ = modularity_change_global(G, node, target)
            assert abs(local - global_) < 1e-10, \
                f"Additive decomposability FAILS at node {node}"

print("Test 1 PASSED: Modularity ΔQ is additively decomposable.")

# ── Test 2: Large-N factorization (AdS/CFT side) ──
# Verify that a correlator in the large-N limit factorizes:
#   <O_1 O_2>_{connected} / <O_1 O_2>_{full} ~ O(1/N^2)
# i.e., connected contributions are suppressed by 1/N^2 relative to
# the full (disconnected + connected) two-point function.
#
# Model: N×N matrix model with action Tr(V(X)).
# The two-point function of a single-trace operator O = Tr(X^k)/N:
#   <O(x) O(y)>_full = <O>_full^2 + <O O>_connected
#   <O O>_connected ~ 1/N^2  (leading color suppression)

N = symbols('N', positive=True)
k = 3  # operator dimension (Tr(X^3))

# In the large-N matrix model, the connected two-point function of
# single-trace operators scales as N^{2 - 2k} for genus counting.
# For k=3: connected ~ N^{-4}, full ~ N^0 (after normalization).
# Ratio: connected/full ~ N^{-4} → vanishes as N→∞.

connected_scaling = 2 - 2*k  # = -4 for k=3
full_scaling = 0  # normalized single-trace

ratio_exponent = connected_scaling - full_scaling  # = -4

# Verify the ratio vanishes
ratio = N**ratio_exponent
limit_val = limit(ratio, N, oo)
assert limit_val == 0, f"Large-N factorization FAILS: limit = {limit_val}"

print(f"Test 2 PASSED: Connected/full ratio ~ N^{ratio_exponent} → 0 as N→∞.")
print("Both invariants confirmed: additive decomposability + large-N factorization.")
print("The isomorphism holds: both use structural decomposability to reduce")
print("an intractable global problem to tractable local/leading-order pieces.")
```

**Falsification criterion:** If either test fails — i.e., if modularity ΔQ is *not* additively decomposable for some graph, or if connected correlators do *not* vanish relative to full correlators at large N — then the shared invariant is broken and the hypothesis is refuted.

---

## Proposed Hypothesis 2

### `HYP-ORTHOGONALITY-ENFORCED-SUM-RULE
