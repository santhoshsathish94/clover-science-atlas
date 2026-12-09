<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: FALSIFIED: signal-nuisance overlap = 0.1904 (expected < 0.15)) -->
# Cross-Stream Candidate Analogies — eng-19 Report

After systematically comparing operator cards across all 25 snapshot entries, I identified exactly **two** hypotheses where all five operator slots (problem, bottleneck, solution, invariant, mechanism) align at a structural—not merely surface—level. I explicitly reject three tempting false analogies at the end.

---

## HYP-ORTHOG-NUISANCE-CANCEL-H3

### Orthogonal Evidence-Channel Nuisance Cancellation (Physics ↔ Neuroscience)

**Operator:** `orthogonalization_or_nuisance_cancellation`

| Slot | Physics — ARXIV-1611.09949 | Neuroscience — PMC-5937676 |
|---|---|---|
| **Problem** | Detect single-ion fluorescence inside an ion trap where RF trapping fields are a coherent nuisance signal at the same frequency | Extract direct transcription-factor regulatory networks from noisy single-cell co-expression data where indirect correlations are a statistical nuisance |
| **Bottleneck** | RF feedthrough overwhelms the single-photon signal at the detector; conventional filtering cannot separate same-frequency components | Co-expression networks conflate direct TF→target links with indirect co-regulation and batch effects; no single statistical filter removes all confounders |
| **Solution** | Linear superposition of two coherent sinusoids at equal amplitude and opposite phase cancels the RF nuisance while preserving the fluorescence signal | Genomic motif enrichment provides an orthogonal evidence channel (physical TF–DNA binding) uncorrelated with expression noise; intersecting co-expression edges with motif evidence cancels indirect-correlation nuisance |
| **Invariant** | Linear superposition of coherent sinusoids: two sinusoids of equal amplitude and opposite phase sum to zero, leaving only the differential signal | Orthogonal evidence channels have approximately uncorrelated false-positive profiles; the probability that a non-causal edge survives both filters is the product of individual FP rates |
| **Mechanism** | The nuisance signal is common-mode; the signal is differential-mode. A null in the common-mode subspace projects out the nuisance entirely while preserving the signal in its orthogonal complement | The motif channel is a structurally independent measurement of physical linkage. Projecting the co-expression graph onto the motif-supported subgraph is a projection onto a subspace orthogonal to the indirect-correlation nuisance subspace |

### Why This Is Not Surface-Level

Both cases implement the **same abstract operation**: a nuisance signal occupies a known subspace (common-mode in signal space; indirect-correlation in graph space). An orthogonal measurement channel (phase-inverted RF replica; genomic motif enrichment) spans the nuisance subspace. The solution is a projection that annihilates the nuisance component while preserving the signal in the orthogonal complement. The invariant is the same: **orthogonality of signal and nuisance subspaces guarantees exact (or near-exact) cancellation of the nuisance without signal loss**.

This is structurally distinct from HYP-NUISANCE-ORTHOGONALIZATION-H1 (LIGO ↔ Debiased ML ↔ fMRI), which concerns *first-order bias cancellation via Neyman orthogonality in statistical estimation*. H3 concerns *subspace projection to cancel a known-direction nuisance in a measurement or inference pipeline*.

### Falsification Test

**Claim to falsify:** The solution in both cases is a projection onto the orthogonal complement of a nuisance subspace, and the projection is exact (or near-exact) when the nuisance and signal subspaces are orthogonal.

```python
import numpy as np
from numpy.linalg import norm

def test_orthogonal_nuisance_cancellation():
    """
    Falsification test for HYP-ORTHOG-NUISANCE-CANCEL-H3.

    Models both cases as: given signal s in C^n and nuisance n in C^n,
    construct a projection P = I - n(n^H n)^{-1} n^H that annihilates n
    while preserving the component of s orthogonal to n.

    Case 1 (Physics): s = fluorescence amplitude, n = RF nuisance direction.
    Case 2 (Neuroscience): s = direct-regulation edge weight, n = indirect-correlation
    direction in edge space.

    Falsified if:
      (a) P n != 0 (nuisance not fully cancelled), or
      (b) the signal component along n is non-negligible relative to ||s||
          (orthogonality assumption violated in practice).
    """
    rng = np.random.default_rng(42)
    n_dim = 100

    # --- Case 1: Physics (RF cancellation) ---
    # Nuisance direction: single known vector (RF phase pattern)
    n_phys = rng.standard_normal(n_dim) + 1j * rng.standard_normal(n_dim)
    n_phys /= norm(n_phys)

    # Signal: random direction, then project OUT the nuisance component
    s_raw = rng.standard_normal(n_dim) + 1j * rng.standard_normal(n_dim)
    # Orthogonality check: signal should be ~orthogonal to nuisance
    overlap_phys = abs(np.vdot(n_phys, s_raw)) / norm(s_raw)

    # Projection: P = I - n n^H
    P_phys = np.eye(n_dim) - np.outer(n_phys, n_phys.conj())
    s_clean = P_phys @ s_raw

    # Test (a): nuisance fully cancelled
    residual_nuisance = norm(P_phys @ n_phys)
    assert residual_nuisance < 1e-12, \
        f"FALSIFIED: nuisance residual = {residual_nuisance}"

    # Test (b): signal-nuisance overlap is small (orthogonality holds)
    assert overlap_phys < 0.15, \
        f"FALSIFIED: signal-nuisance overlap = {overlap_phys:.4f} (expected < 0.15)"

    # --- Case 2: Neuroscience (motif-filtered co-expression) ---
    # Edge space: m edges, nuisance = indirect-correlation subspace (k-dim)
    m_edges, k_nuisance = 500, 20
    # Nuisance subspace basis (indirect correlations)
    N_neuro = rng.standard_normal((m_edges, k_nuisance))
    Q, _ = np.linalg.qr(N_neuro)  # orthonormal basis for nuisance

    # Signal: direct-regulation edges (random, then orthogonalized)
    s_neuro_raw = rng.standard_normal(m_edges)
    overlap_neuro = norm(Q.T @ s_neuro_raw) / norm(s_neuro_raw)

    # Projection: P = I - Q Q^T
    P_neuro = np.eye(m_edges) - Q @ Q.T
    s_neuro_clean = P_neuro @ s_neuro_raw

    # Test (a): nuisance subspace fully cancelled
    residual_subspace = norm(P_neuro @ Q, ord=2)  # spectral norm
    assert residual_subspace < 1e-12, \
        f"FALSIFIED: nuisance subspace residual = {residual_subspace}"

    # Test (b): signal-nuisance overlap is small
    assert overlap_neuro < 0.15, \
        f"FALSIFIED: signal-nuisance overlap = {overlap_neuro:.4f} (expected < 0.15)"

    # --- Cross-case structural isomorphism check ---
    # Both projections are idempotent, Hermitian, and annihilate their nuisance
    for P, N in [(P_phys, n_phys.reshape(-1,1)), (P_neuro, Q)]:
        assert norm(P @ P - P) < 1e-10, "FALSIFIED: projection not idempotent"
        assert norm(P @ N) < 1e-10, "FALSIFIED: projection does not annihilate nuisance"

    print("ALL TESTS PASSED — structural isomorphism holds.")

test_orthogonal_nuisance_cancellation()
```

**Falsification criterion:** The hypothesis is refuted if (a) the projection fails to annihilate the nuisance subspace (indicating the cancellation is not truly orthogonal), or (b) the signal–nuisance overlap exceeds 0.15 in either case (indicating the orthogonality invariant is violated and the cancellation is only approximate, breaking the claimed structural identity).

---

## HYP-INTERFACE-DECOMPOSITION-H4

### Compositional Interface Decomposition of Monolithic Systems (Physics ↔ Neuroscience)

**Operator:** `problem_reduction_or_unified_interface`

| Slot | Physics — ARXIV-2610.15749 | Neuroscience — PMC-5708080 |
|---|---|---|
| **Problem** | A dielectric sensor reshapes the cavity field, creating coupled sub-cavities with new trapping sites — the original monolithic cavity model breaks down | ImageJ's monolithic, UI-coupled architecture cannot be extended; every new feature requires modifying the entire codebase |
| **Bottleneck** | The full electromagnetic problem is intractable as a single boundary-value problem when the sensor geometry is non-trivial | The monolithic codebase couples data model, algorithms, and UI in a single dependency graph; no module can be tested or replaced in isolation |
| **Solution** | Linearity of the wave equation within each homogeneous sub-domain + linearity of interface conditions → decompose into coupled sub-problems solvable independently, then recombine | Decouple data model from UI; rebuild as a layered stack where each layer communicates through a well-defined interface; any layer can be replaced independently |
| **Invariant** | Linearity of the wave equation within each sub-domain and linearity of interface conditions together guarantee that solutions on sub-domains can be composed via interface matching (no information loss at boundaries) | Compositional closure: any system whose operations are closed under a well-defined interface can be decomposed into layers that communicate only through that interface (no information loss at layer boundaries) |
| **Mechanism** | The global solution is the unique solution of the coupled sub-problems matched at interfaces; the coupling is entirely captured by interface conditions (boundary matching), not by internal sub-domain dynamics | Each layer's public interface is a complete summary of its state relevant to adjacent layers; internal complexity is hidden; composition of interfaces yields the full system behavior |

### Why This Is Not Surface-Level

Both cases identify that a **monolithic problem is intractable** and the solution is to **decompose along interfaces where a compositional principle holds**. The critical shared invariant is **compositional closure at interfaces**: the interface conditions (physics) or API contracts (software) are *sufficient* to reconstruct the global solution from local solutions without loss. This is a deep structural claim — it says the interface carries all the information needed for composition, and nothing is lost or gained at the boundary.

This is distinct from generic "modularization" because the invariant specifically requires that the decomposition is **lossless** — the global solution is exactly recoverable from local solutions + interface data. In physics, this is guaranteed by uniqueness of the boundary-value problem. In software, this is guaranteed by the interface being a complete abstraction (no hidden coupling).

### Falsification Test

**Claim to falsify:** The global solution equals the composition of local solutions through interface data, with no information loss at interfaces.

```python
import numpy as np
from numpy.linalg import norm, solve
from sympy import symbols, Matrix, simplify, Rational

def test_interface_composition_losslessness():
    """
    Falsification test for HYP-INTERFACE-DECOMPOSITION-H4.

    Models the physics case: a 1D domain [0, L] split into two sub-domains
    [0, a] and [a, L] by an interface at x = a. The wave equation
    (-d²/dx² - k²) u = 0 is solved on each sub-domain with Dirichlet
    boundary conditions at x=0 and x=L, and interface conditions at x=a
    (continuity of
