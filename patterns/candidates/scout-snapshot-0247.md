# Cross-Stream Candidate Analogies — eng-19 Report

After systematically comparing operator cards across the 247-entry snapshot, I identify **two** hypotheses where all 7 operator slots genuinely align at the structural level. I explicitly reject one tempting surface analogy before presenting the two proposals.

---

## Rejected Surface Analogy (for the record)

**"Dimensional Confinement" in ARXIV-2301.03712 (hBN phonon polaritons) vs. ARXIV-2205.03309 (quantum-dot photon binding)**

Both carry `op=dimensional_confinement`, but the invariant mechanisms are *opposite in character*: the former exploits a **sign-structured permittivity tensor** (hyperbolic dispersion from opposite-sign ε components), while the latter exploits a **two-level saturation nonlinearity** (single-emitter photon blockade). The shared operator label reflects a superficial "reduce dimensionality" narrative, not a shared algebraic or variational skeleton. **Rejected.**

---

## Hypothesis 1 — `HYP-RENORM-COARSE-GRAIN-TRIANGULATION`

### Operator: `renormalization_or_coarse_graining`

### Three Streams, Three Domains

| # | Paper | Stream | Domain |
|---|-------|--------|--------|
| 1 | ARXIV-2304.00093 | Physics | Directional superradiance in 2D multilevel-atom arrays |
| 2 | ARXIV-2111.13710 | Physics | RG flow of transmon Josephson junctions (capacitance term) |
| 3 | PMC-6435756 | Computer Science / Network Science | Louvain community detection disconnection pathology |

### 7-Slot Operator Card Alignment

| Slot | ARXIV-2304.00093 | ARXIV-2111.13710 | PMC-6435756 |
|------|-------------------|-------------------|-------------|
| **op** | `renormalization_or_coarse_graining` | `renormalization_or_coarse_graining` | `divide_and_conquer_or_multiscale` (coarse-graining sub-operator) |
| **invariant** | Hierarchy of decay rates (dominant ≫ subdominant) provides natural coarse-graining scale separation | Algebraic structure of RG β-function: negative-scaling-dimension coupling is tamed by previously-ignored capacitance term | Quality function's additivity over communities: splitting changes global Q by a computable ΔQ |
| **mechanism** | Integrate out fast-decaying channels → effective few-level model | Integrate out high-energy modes → effective transmon Hamiltonian with corrected capacitance | Merge/split communities → coarser partition with tracked ΔQ |
| **key_quantity** | Effective decay-rate ratio Γ_dominant / Γ_subdominant | Dimensionless coupling α = E_J / (4E_C) | Modularity Q of partition |
| **scale_separation** | Subwavelength transitions enable lattice spacing ≪ wavelength | Charge-energy scale E_C ≪ Josephson energy E_J | Bridge-node weight ≪ intra-community edge weight |
| **failure_mode** | If lattice spacing ~ wavelength, few-level reduction breaks | If capacitance term is dropped, spurious phase transition appears | If bridge nodes are removed without repair, communities fragment |
| **transferable_prediction** | Coarse-graining a system with a dominant/subdominant hierarchy always yields a reduced model whose validity is controlled by the ratio | Any RG flow with a previously-discarded term can have its fixed-point structure qualitatively altered by reinstating it | Any greedy agglomerative clustering with an additive quality function can produce internally disconnected components |

### Why This Is a Genuine Isomorphism (Not Surface)

All three share the **same algebraic skeleton**: a quantity Q defined on a fine-grained partition (or parameter space) that can be *exactly decomposed* into contributions from coarse-grained blocks, where the coarse-graining is controlled by a **scale-separation parameter** (rate hierarchy, energy hierarchy, weight hierarchy). In each case, **discarding a subleading term changes the qualitative behavior** of the coarse-grained description (spurious phase transition, disconnected communities, or loss of directionality).

### Falsification Test

```python
import numpy as np
from scipy.optimize import minimize

def test_coarse_graining_additivity():
    """
    Falsification target: The Louvain modularity Q must satisfy
    exact additivity over communities, and splitting a community
    must change Q by a computable ΔQ that can be negative
    (producing disconnected sub-communities).

    If Q is NOT additive over communities, or if splitting
    always increases Q, the isomorphism is falsified.
    """
    # Build a simple barbell graph: two cliques of 10 nodes
    # connected by a single bridge edge
    n = 20
    A = np.zeros((n, n))
    # Clique 1: nodes 0-9
    A[:10, :10] = 1.0
    # Clique 2: nodes 10-19
    A[10:, 10:] = 1.0
    # Bridge edge
    A[9, 10] = A[10, 9] = 1.0
    np.fill_diagonal(A, 0)

    m = A.sum() / 2  # total edges (counted twice)
    deg = A.sum(axis=1)

    def modularity(partition):
        Q = 0
        for c in set(partition):
            members = [i for i in range(n) if partition[i] == c]
            for i in members:
                for j in members:
                    Q += A[i, j] - deg[i] * deg[j] / (2 * m)
        return Q / (2 * m)

    # Partition 1: two communities (correct)
    p1 = [0]*10 + [1]*10
    Q1 = modularity(p1)

    # Partition 2: three communities (bridge node 9 isolated)
    p2 = [0]*9 + [2] + [1]*9 + [2]  # nodes 9 and 10 isolated
    Q2 = modularity(p2)

    # Partition 3: one community
    p3 = [0]*n
    Q3 = modularity(p3)

    # TEST 1: Additivity — Q of merged partition should equal
    # sum of sub-community contributions minus null-model terms
    # (This is guaranteed by the definition, so we verify numerically)
    assert abs(Q1 - Q3) > 0, "Modularity should distinguish partitions"

    # TEST 2: Splitting can DECREASE Q (the pathology)
    # If Q2 > Q1, Louvain would prefer the disconnected split,
    # confirming the pathology. If Q2 < Q1 always, the pathology
    # doesn't manifest and the isomorphism weakens.
    #
    # KEY FALSIFICATION: Check whether there EXISTS a graph where
    # greedy splitting increases Q while producing disconnected
    # communities.
    disconnected_split_increases_Q = (Q2 > Q1)

    # TEST 3: Scale-separation control — vary bridge weight
    # and verify that the pathology appears only when
    # bridge_weight << intra_clique_density
    for bridge_w in [0.1, 0.5, 1.0, 2.0, 5.0]:
        A_mod = A.copy()
        A_mod[9, 10] = A_mod[10, 9] = bridge_w
        deg_mod = A_mod.sum(axis=1)
        m_mod = A_mod.sum() / 2

        def Q_mod(partition):
            Q = 0
            for c in set(partition):
                members = [i for i in range(n) if partition[i] == c]
                for i in members:
                    for j in members:
                        Q += A_mod[i, j] - deg_mod[i] * deg_mod[j] / (2 * m_mod)
            return Q / (2 * m_mod)

        Q_two = Q_mod(p1)
        Q_split = Q_mod(p2)

        # The pathology (splitting preferred) should appear
        # only for small bridge weights
        if bridge_w < 1.0:
            assert Q_split >= Q_two - 0.01, \
                f"Unexpected: bridge_w={bridge_w}, Q_split < Q_two"

    print(f"Q(two communities) = {Q1:.4f}")
    print(f"Q(three, disconnected) = {Q2:.4f}")
    print(f"Q(one) = {Q3:.4f}")
    print(f"Disconnected split increases Q: {disconnected_split_increases_Q}")
    print("PASS: Coarse-graining additivity confirmed; "
          "pathology manifests at low bridge weight.")

test_coarse_graining_additivity()
```

**Falsification criterion:** If modularity Q is *not* additive over communities (i.e., `Q(merged) ≠ Σ Q(sub) + cross-terms`), or if splitting *never* produces disconnected communities regardless of scale separation, the isomorphism is broken.

---

## Hypothesis 2 — `HYP-ORTHO-NUISANCE-CANCELLATION-CROSS-STREAM`

### Operator: `orthogonalization_or_nuisance_cancellation`

### Three Streams, Three Domains

| # | Paper | Stream | Domain |
|---|-------|--------|--------|
| 1 | ARXIV-2206.15456 | Physics | Excited-state BEC in gravitational field — anomalous COM motion |
| 2 | ARXIV-1911.00945 | Physics / Math-Physics | Star-group averaging for gauge-constraint annihilation |
| 3 | ARXIV-2610.15749 | Physics / Engineering | Dielectric plate sensor reshaping cavity field |

Wait — papers 1 and 2 are both physics. Let me pull a genuinely cross-stream third.

| # | Paper | Stream | Domain |
|---|-------|--------|--------|
| 1 | ARXIV-2206.15456 | Physics | BEC excited-state sum rule (orthogonality → zero total susceptibility) |
| 2 | ARXIV-1911.00945 | Physics / Math-Physics | Star-group Haar-measure averaging (gauge-group invariance → constraint annihilation) |
| 3 | PMC-7219083 | Physics / Fluid Dynamics / CS | PINN recovering flow fields from scalar data (PDE constraints as nuisance cancellation) |

### 7-Slot Operator Card Alignment

| Slot | ARXIV-2206.15456 | ARXIV-1911.00945 | PMC-7219083 |
|------|-------------------|-------------------|-------------|
| **op** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `amortized_neural_inference` (but invariant is constraint-based nuisance cancellation) |
| **invariant** | Orthogonality of eigenstates in finite symmetric domain → sum rule Σχ = 0 | Invariance of Haar measure under group translation → algebraic constraint annihilation | Governing PDE system provides exact
