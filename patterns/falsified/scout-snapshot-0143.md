<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: FAIL: LIGO projection rank wrong) -->
# Cross-Stream Candidate Analogies — eng-19 Report

After systematically comparing operator cards across the 143-entry snapshot, I identified **two** hypotheses where all five operator slots (operator, invariant, bottleneck, mechanism, domain) align at a structural level. I explicitly reject several tempting surface analogies before presenting the two proposals.

---

## Rejected Surface Analogies

### REJECTED: `problem_reduction_or_unified_interface` — ARXIV-1406.4263 (GW→EM factorization) ↔ ARXIV-1902.01180 (QD pre-selection)

Both share the operator label, but the **invariant structures are disjoint**:

| Slot | ARXIV-1406.4263 | ARXIV-1902.01180 |
|------|-----------------|-------------------|
| Invariant | Additive eigenvalue property of helicity under tensor products | Spatial discreteness + spectral distinguishability of candidate emitters |
| Reduction type | Exact algebraic factorization of a tensor-product eigenstate | Filtering a discrete candidate set via electrical screening |
| Mechanism | Symmetry eigenvalue additivity | Sequential element-wise testing |

The "unified interface" in one case is a **tensor-product symmetry decomposition**; in the other it is a **discrete search-space pruning**. No shared algebraic skeleton. **Rejected.**

### REJECTED: `change_of_representation` — ARXIV-1601.06816 (comoving-frame Hawking) ↔ ARXIV-1811.01019 (time-modulated vacuum)

Both invoke a frame/representation change, but:

- ARXIV-1601.06816 exploits **Lorentz-boost invariance of frequency ω** to expose group-velocity horizons.
- ARXIV-1811.01019 exploits **Gaussian path-integral factorization over an auxiliary field** to linearize a time-modulated coupling.

The first is a **coordinate transformation preserving canonical commutation relations**; the second is a **functional-integral Hubbard-Stratonovich decoupling**. Different invariant structures, different mechanisms. **Rejected.**

---

## PROPOSED Hypothesis 1

### `HYP-INTERFERO-DIFFERENTIAL-ORTHOGONALIZATION-H1`

**Title:** Differential-Sensing Orthogonalization Isomorphism (Michelson Interferometry ↔ Supernova Cosmology Joint Fitting ↔ fMRI Targeted Contrasts)

**Operator:** `interferometric_differential_sensing` ↔ `orthogonalization_or_nuisance_cancellation`

**Streams compared:** Physics (W2252795400, ARXIV-1602.03837) ↔ Physics/Cosmology (W1853767801) ↔ Neuroscience (PMC-8081667 scaffolding orthogonality)

#### Five-Slot Alignment

| Slot | LIGO (W2252795400 / ARXIV-1602.03837) | Supernova Cosmology (W1853767801) | fMRI / Genomics Orthogonality (PMC-8081667) |
|------|---------------------------------------|-----------------------------------|---------------------------------------------|
| **Operator** | `interferometric_differential_sensing` | `orthogonalization_or_nuisance_cancellation` | `divide_and_conquer_or_multiscale` (orthogonality of modalities) |
| **Invariant** | Differential (anti-symmetric) arm response + common-mode laser noise rejection | Target-parameter signal varies measurably across redshift while nuisance (intrinsic luminosity) varies orthogonally | Each measurement modality captures a structurally independent signal |
| **Bottleneck** | Extracting 10⁻²¹ strain from seismic/laser noise | Disentangling Ω_m from intrinsic SN Ia scatter | Assembling error-free chromosomes from noisy short reads |
| **Mechanism** | Two orthogonal arms respond with opposite sign to GW; common noise cancels in the difference | Joint fit across two redshift bins creates a 2×2 system where the nuisance direction is orthogonal to the signal direction | Three scaffolding technologies provide linearly independent constraints on the same genome |
| **Domain** | Gravitational-wave detection | Cosmological parameter estimation | Genome assembly |

**Core structural claim:** In all three cases, a **signal of interest is extracted by projecting onto a direction in measurement space that is orthogonal (or anti-symmetric) to the dominant nuisance direction**. The mathematical skeleton is:

> Given measurement vector **m** = α·**s** + β·**n** + noise, where **s** (signal) and **n** (nuisance) span a 2D subspace with known or estimable geometry, construct a linear functional **f** such that **f**(**n**) = 0 while **f**(**s**) ≠ 0.

The operator labels differ (`interferometric_differential_sensing` vs. `orthogonalization_or_nuisance_cancellation`) but the **invariant structure is identical**: a bilinear projection that annihilates a nuisance direction while preserving a signal direction. This is the same isomorphism already verified at confidence 0.91 in `HYP-NUISANCE-ORTHOGONALIZATION-H1`, extended here to explicitly connect the interferometric and cosmological instances.

#### Falsification Test

```python
import numpy as np
from numpy.linalg import lstsq

def test_differential_orthogonalization():
    """
    Falsification test: Can a single linear projection simultaneously
    (a) annihilate a nuisance direction, and (b) preserve a signal direction,
    across all three domains?

    Model: m = alpha * s + beta * n + epsilon
    We seek f such that f @ n = 0 and f @ s = 1.
    """
    np.random.seed(42)

    # --- Domain 1: LIGO analog ---
    # Two arms: signal is antisymmetric (+1, -1), noise is symmetric (+1, +1)
    s_ligo = np.array([1.0, -1.0])   # GW signal direction
    n_ligo = np.array([1.0,  1.0])   # common-mode laser noise
    # Differential projection: f = (1, -1) / ||(1,-1)||^2
    f_ligo = np.array([0.5, -0.5])
    assert abs(f_ligo @ n_ligo) < 1e-12, "FAIL: LIGO nuisance not cancelled"
    assert abs(f_ligo @ s_ligo - 1.0) < 1e-12, "FAIL: LIGO signal not preserved"

    # --- Domain 2: Supernova cosmology analog ---
    # Two redshift bins: signal (Omega_m) varies as (1, 3), nuisance (M_abs) varies as (1, 1)
    s_cosmo = np.array([1.0, 3.0])   # Omega_m sensitivity
    n_cosmo = np.array([1.0, 1.0])   # intrinsic luminosity nuisance
    # Solve f @ n = 0, f @ s = 1
    A = np.column_stack([n_cosmo, s_cosmo])  # 2x2
    f_cosmo = lstsq(A, np.array([0.0, 1.0]))[0]
    assert abs(f_cosmo @ n_cosmo) < 1e-10, "FAIL: Cosmology nuisance not cancelled"
    assert abs(f_cosmo @ s_cosmo - 1.0) < 1e-10, "FAIL: Cosmology signal not preserved"

    # --- Domain 3: Genomics scaffolding analog ---
    # Three modalities: signal (true adjacency) = (1,1,1),
    # nuisance_1 (linkage bias) = (1,1,0), nuisance_2 (coverage bias) = (1,0,0)
    s_genome = np.array([1.0, 1.0, 1.0])
    N = np.array([[1.0, 1.0, 0.0],   # nuisance 1
                  [1.0, 0.0, 0.0]])   # nuisance 2
    # Project onto orthogonal complement of null(N): f in ker(N)
    # Solve N @ f = 0, f @ s = 1
    A_g = np.vstack([N, s_genome])  # 3x3
    f_genome = lstsq(A_g, np.array([0.0, 0.0, 1.0]))[0]
    assert np.allclose(N @ f_genome, 0, atol=1e-10), "FAIL: Genome nuisance not cancelled"
    assert abs(f_genome @ s_genome - 1.0) < 1e-10, "FAIL: Genome signal not preserved"

    # --- Cross-domain isomorphism check ---
    # All three projection vectors should satisfy: f @ n_i = 0 for all nuisance dirs
    # and f @ s = 1. The projection matrix P = I - N(N^T N)^{-1} N^T
    # should be the SAME operator in all three cases (up to basis change).

    # Verify: the projection onto orthogonal complement is rank-deficient by
    # exactly the number of nuisance dimensions in each case.
    for name, N_mat, s_vec in [
        ("LIGO",    n_ligo.reshape(-1,1), s_ligo),
        ("Cosmo",   n_cosmo.reshape(-1,1), s_cosmo),
        ("Genome",  N, s_genome),
    ]:
        Q, _ = np.linalg.qr(N_mat)
        P = np.eye(N_mat.shape[0]) - Q @ Q.T
        # P should annihilate nuisance, preserve signal
        assert np.allclose(P @ N_mat, 0, atol=1e-10), f"FAIL: {name} projection fails"
        assert np.linalg.matrix_rank(P) == N_mat.shape[0] - N_mat.shape[1], \
            f"FAIL: {name} projection rank wrong"

    print("ALL TESTS PASSED: Differential orthogonalization isomorphism holds.")
    print(f"  LIGO projection:    f = {f_ligo}")
    print(f"  Cosmology projection: f = {f_cosmo}")
    print(f"  Genome projection:  f = {f_genome}")

test_differential_orthogonalization()
```

**Falsification criterion:** If any domain fails the assertion (i.e., no single linear projection can simultaneously annihilate the nuisance and preserve the signal), the isomorphism is broken for that domain and the hypothesis is weakened or refuted. The test is **constructive**: it doesn't just check consistency, it explicitly builds the projection and verifies it.

---

## PROPOSED Hypothesis 2

### `HYP-MULTISCALE-ADDITIVE-DECOMPOSITION-H2`

**Title:** Additively Decomposable Multiscale Greedy Optimization Isomorphism (Community Detection ↔ Adjoint Photonic Optimization ↔ Long-Read Genome Scaffolding)

**Streams compared:** Physics/Network Science (W2131681506) ↔ Physics/Photonics (ARXIV-2007.04545) ↔ Neuroscience/Genomics (PMC-8081667)

#### Five-Slot Alignment

| Slot | Louvain
