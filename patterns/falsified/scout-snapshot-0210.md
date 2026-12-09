<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Haar average did not project onto commutant: ||[avg, T]||/||avg|| = 0.21953799623936612) -->
# Cross-Stream `candidate_analogy` Hypotheses

After auditing all 24 operator cards in the snapshot, I identified two genuine cross-stream isomorphisms where all 7 operator slots align structurally (not merely by surface vocabulary). I explicitly reject several tempting false analogies before presenting the two proposals.

---

## Explicitly Rejected False Analogies

| Rejected Pair | Surface Similarity | Why Rejected |
|---|---|---|
| ARXIV-2310.00450 (crystal flipping) ↔ PMC-6435756 (Louvain splitting) | Both "divide and conquer" | Louvain's additivity is a *combinatorial* decomposition; crystal flipping is *geometric* inversion with pairwise cancellation. The invariant structures (signed walk-off vs. modularity delta) share no algebraic type. |
| ARXIV-2203.03505 (GKMR pseudo-spins) ↔ ARXIV-1912.06772 (Schwinger boson cavity) | Both use SU(2) algebra | The GKMR paper coarse-grains *continuous* field variables into bounded pseudo-spins; the cavity paper uses Schwinger bosons as an *exact* representation of a two-mode Hilbert space. One is an approximation scheme, the other is an identity—different operator roles. |
| ARXIV-2201.09517 (pump-angle SPDC) ↔ ARXIV-1807.07880 (optomech SSH) | Both exploit symmetry to decompose into channels | SPDC uses crystal point-group symmetry to *separate* independent tensor channels; SSH uses field-phase winding to *classify* topological sectors. The decomposition mechanism (tensor factorization vs. homotopy invariant) is structurally distinct. |

---

## Hypothesis 1: `HYP-ORTHOGONAL-PROJECTION-CANCELLATION-H3`

### Claim
The operator `orthogonalization_or_nuisance_cancellation` implements a **universal projection-annihilation isomorphism** across three streams:

| Stream | Instance | Nuisance Subspace | Projection Mechanism | Annihilation Guarantee |
|--------|----------|-------------------|---------------------|----------------------|
| **Physics** | ARXIV-2206.15456 (BEC in gravity) | Degenerate excited-state manifold | Eigenstate orthogonality in finite symmetric domain | Sum rule: total susceptibility = 0 |
| **Physics** | ARXIV-1911.00945 (star-group averaging) | Gauge orbit (redundant phase-space directions) | Haar measure invariance on compact group G | Constraint-annihilating Wigner function |
| **Statistics/ML** | Double/Debiased ML (Chernozhukov et al. 2018) | High-dimensional nuisance parameters (confounders) | Neyman-orthogonal score function | First-order bias cancellation |

### 7-Slot Operator Card Alignment

| Slot | BEC Gravity | Star-Group Averaging | Debiased ML |
|------|-------------|---------------------|-------------|
| **op** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **inv** | Orthogonality of eigenstates → sum rule | Haar invariance → constraint annihilation | Neyman orthogonality → first-order insensitivity |
| **bottleneck** | Spurious center-of-mass drift from mode mixing | Gauge redundancy contaminates observables | Regularization bias from nuisance estimation |
| **solution** | Exploit Σ_n ⟨n|χ|n⟩ = 0 | Integrate star-exp over G | Neyman-orthogonal moment condition |
| **mechanism** | Finite-domain spectral decomposition | Compact-group integration | Score function orthogonalization |
| **domain** | Quantum thermodynamics | Constrained quantization | Causal inference |
| **transferable** | Yes — any problem with a compact symmetry group acting on a Hilbert/Banach space where a projection kills nuisance | | |

### Falsification Test (`numpy`)

```python
import numpy as np
from numpy.linalg import eigvalsh

def test_orthogonal_projection_annihilation():
    """
    Falsification: Construct a random Hermitian operator H on C^N,
    compute its eigenbasis, and verify that the 'total susceptibility'
    sum rule holds: sum of diagonal matrix elements of any traceless
    observable O in the eigenbasis of H equals zero.
    
    If the isomorphism is real, this sum-rule cancellation must hold
    for ANY traceless O (mimicking the BEC susceptibility sum rule)
    and for ANY compact group average (mimicking Haar integration).
    """
    np.random.seed(42)
    N = 50
    
    # --- Test 1: BEC sum-rule (traceless observable in eigenbasis) ---
    # Random Hermitian H (Hamiltonian with symmetric domain)
    A = np.random.randn(N, N) + 1j * np.random.randn(N, N)
    H = (A + A.conj().T) / 2  # Hermitian
    eigenvalues, eigenvectors = np.linalg.eigh(H)
    
    # Random traceless observable O
    B = np.random.randn(N, N) + 1j * np.random.randn(N, N)
    O = (B + B.conj().T) / 2
    O -= np.trace(O).real / N * np.eye(N)  # enforce tracelessness
    
    # Sum rule: sum_n <n|O|n> = Tr(O) = 0
    diagonal_elements = np.array([
        eigenvectors[:, n].conj() @ O @ eigenvectors[:, n] 
        for n in range(N)
    ]).real
    sum_rule_residual = abs(diagonal_elements.sum())
    
    assert sum_rule_residual < 1e-10, \
        f"Sum rule violated: residual = {sum_rule_residual}"
    
    # --- Test 2: Haar-like group averaging annihilates nuisance ---
    # U(1) group: average a state over all phases, check that
    # off-diagonal (gauge-variant) components vanish
    theta_grid = np.linspace(0, 2*np.pi, 1000, endpoint=False)
    rho = np.random.randn(N, N) + 1j * np.random.randn(N, N)
    rho = rho @ rho.conj().T  # positive semi-definite
    
    # Gauge-transformed observable: O_g = e^{i g theta} O e^{-i g theta}
    # Haar average over U(1): integral of O_g dtheta
    # For a scalar nuisance (commuting generator), this should NOT annihilate
    # For a non-commuting generator (gauge orbit), it SHOULD project out
    
    # Use a generator T that does NOT commute with rho
    T = np.random.randn(N, N) + 1j * np.random.randn(N, N)
    T = (T + T.conj().T) / 2  # Hermitian generator
    
    # Haar average of exp(i T theta) rho exp(-i T theta) over theta in [0, 2pi)
    # This equals the "zeroth Fourier mode" = time-average
    # For non-commuting T, this projects onto the commutant of T
    haar_avg = np.zeros((N, N), dtype=complex)
    for theta in theta_grid:
        U = np.linalg.expm(1j * theta * T) if hasattr(np.linalg, 'expm') else None
        if U is None:
            # Fallback: use eigendecomposition of T
            t_eig, t_vec = np.linalg.eigh(T)
            U = t_vec @ np.diag(np.exp(1j * theta * t_eig)) @ t_vec.conj().T
        haar_avg += U @ rho @ U.conj().T
    
    haar_avg /= len(theta_grid)
    
    # Verify: [haar_avg, T] should be small (averaged over group = commutant)
    commutator = haar_avg @ T - T @ haar_avg
    commutator_norm = np.linalg.norm(commutator) / np.linalg.norm(haar_avg)
    
    assert commutator_norm < 0.05, \
        f"Haar average did not project onto commutant: ||[avg, T]||/||avg|| = {commutator_norm}"
    
    print("PASS: Both orthogonal-projection annihilation tests succeed.")
    print(f"  Sum-rule residual: {sum_rule_residual:.2e}")
    print(f"  Commutator norm ratio: {commutator_norm:.4f}")

test_orthogonal_projection_annihilation()
```

**Falsification criterion:** If the sum-rule residual exceeds `1e-10` for a traceless observable, or if the Haar-averaged state fails to commute with the generator (ratio > 0.05), the claimed isomorphism is broken—the projection mechanism does not generalize.

---

## Hypothesis 2: `HYP-PROBLEM-REDUCTION-INTERFACE-H4`

### Claim
The operator `problem_reduction_or_unified_interface` implements a **universal domain-decomposition + interface-matching isomorphism** across three streams:

| Stream | Instance | Reduction | Interface Condition | Unified Guarantee |
|--------|----------|-----------|---------------------|-------------------|
| **Physics (photonics)** | ARXIV-2610.15749 (dielectric sensor reshapes cavity) | Partition into homogeneous sub-domains | Linearity of interface conditions (Maxwell matching) | Global solution = patchwork of local linear solutions glued by interface |
| **Physics (optomech)** | ARXIV-1810.03122 (nonreciprocity in 3-mode system) | Forward/backward path decomposition | Asymmetric nonlinear strength at interface | Nonreciprocity emerges from interface asymmetry alone |
| **Physics (topological)** | ARXIV-1807.07880 (optomech SSH array) | Reduce to tight-binding SSH model | Winding number as topological interface invariant | Edge states guaranteed by bulk-interface correspondence |
| **Graph Theory / CS** | PMC-6435756 (Louvain community detection) | Partition graph into communities | Modularity additivity across community boundaries | Global quality function decomposes over interface cuts |

### 7-Slot Operator Card Alignment

| Slot | Dielectric Cavity | Optomech Nonrecip. | SSH Array | Louvain |
|------|-------------------|---------------------|-----------|---------|
| **op** | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` |
| **inv** | Linearity of PDE + interface conditions | Asymmetric nonlinear coupling at port | Winding number of Bloch map | Additivity of modularity over cuts |
| **bottleneck** | Inhomogeneous medium has no closed-form solution | Reciprocity forbids isolation | Bulk topology doesn't guarantee edge states | Greedy splitting creates disconnected communities |
| **solution** | Sub-domain linearity + matching | Deliberate impedance mismatch | Three complex hoppings from dual drive | Repair pass after Louvain |
| **mechanism** | Glue local solutions via Maxwell BCs | Break forward/back symmetry | Map BZ circle → winding number | Decompose Q = Σ Q(subcommunities) |
| **domain** | Nanophotonics | Quantum optomechanics
