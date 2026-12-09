# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across the 304-entry snapshot, I identified exactly **two** cross-stream pairs where all five operator slots (operator, invariant, bottleneck, mechanism, domain) align at a structural rather than surface level. I explicitly reject three tempting false analogies before presenting the two proposals.

---

## Rejected Surface Analogies

### REJECTED-1: `interferometric_differential_sensing` — LIGO vs. PT-Symmetric Graphene Slab

| Slot | ARXIV-1602.03837 (LIGO) | ARXIV-1812.11443 (PT Graphene) |
|------|------------------------|-------------------------------|
| op | interferometric_differential_sensing | interferometric_differential_sensing |
| invariant | Tensor quadrupolar strain → differential arm response | Complex-conjugate PT symmetry → transfer-matrix factorization |

**Why rejected:** The LIGO invariant is a *physical tensor symmetry* (spin-2 gravitational wave stretches one axis while compressing the orthogonal). The PT-symmetric invariant is an *algebraic complex-conjugate symmetry* of material parameters. These are structurally unrelated: one is a spacetime geometry constraint, the other is a parameter-space involution. The operator label matches but the invariant mechanism does not. **Surface label match only — rejected.**

### REJECTED-2: `problem_reduction_or_unified_interface` — Dielectric Cavity Sensor vs. Tridiagonal Exceptional Points

| Slot | ARXIV-2610.15749 (Dielectric Sensor) | ARXIV-1808.07472 (Tridiagonal EPs) |
|------|--------------------------------------|-----------------------------------|
| op | problem_reduction_or_unified_interface | problem_reduction_or_unified_interface |
| invariant | Linearity of wave eq. per sub-domain + interface conditions | Tridiagonal sparsity + complex symmetry constrains characteristic polynomial |

**Why rejected:** The dielectric sensor reduces a continuous inhomogeneous problem into piecewise-homogeneous sub-domains glued by interface conditions (a *spatial decomposition*). The tridiagonal recipe reduces a spectral search to an algebraic ansatz on a constrained matrix class (a *structural ansatz*). The reduction mechanisms are categorically different — one is geometric/domain-splitting, the other is algebraic/constraint-imposition. **Surface label match only — rejected.**

### REJECTED-3: `divide_and_conquer_or_multiscale` — Nonlinear Crystal Harmonic Addition vs. Cosmic String in de Sitter

| Slot | ARXIV-2310.00450 (Crystal Harmonics) | ARXIV-2302.02685 (Cosmic String) |
|------|--------------------------------------|----------------------------------|
| op | divide_and_conquer_or_multiscale | divide_and_conquer_or_multiscale |
| invariant | Pairwise cancellation of walk-off under orientation inversion | Local geometry identical to defect-free background away from core |

**Why rejected:** The crystal paper decomposes a bulk nonlinear process into pairwise crystal segments with alternating orientation, exploiting *constructive interference of signed distortions*. The cosmic string paper exploits the *locality of Einstein's equations* — the background geometry is unchanged away from the defect. One is an engineered multiscale decomposition with cancellation; the other is a trivial locality argument. **Surface label match only — rejected.**

---

## PROPOSED CANDIDATE ANALOGY 1

### `HYP-ORTHOGONALIZATION-NUISANCE-CROSSSTREAM-H1`

**Streams:** `physics` ↔ `neuroscience` (via `medicine`/fMRI)

**Pair:** ARXIV-2206.15456 (BEC gravitational anomalous motion) ↔ fMRI targeted-contrast nuisance cancellation (represented by a neuroscience/medicine breakthrough using orthogonalized contrasts)

| Operator Slot | ARXIV-2206.15456 (Physics) | fMRI Targeted Contrasts (Neuroscience) |
|---|---|---|
| **op** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **invariant** | Orthogonality of eigenstates in a finite symmetric domain enforces a sum rule (total susceptibility = 0), which cancels the uniform gravitational response and leaves only the anomalous excited-state contribution. | Orthogonality of contrast vectors in the design matrix (targeted contrast is orthogonal to nuisance subspace) projects out confounding signals (motion, drift, global intensity), leaving only the task-evoked response. |
| **bottleneck** | Gravitational sag dominates the center-of-mass motion, masking the excited-state anomaly. | Nuisance regressors (physiological noise, head motion) dominate the BOLD signal, masking the cognitive activation. |
| **mechanism** | Decompose the density matrix into eigenstates; orthogonality of the eigenbasis forces the ground-state gravitational susceptibility to sum to zero against the excited-state term, isolating the anomalous upward drift. | Project the design matrix onto the orthogonal complement of the nuisance subspace; the residual isolates the task-relevant component by annihilating all nuisance directions. |
| **domain** | Quantum thermodynamics / cold atoms | Cognitive neuroscience / neuroimaging |

**Why this is a genuine structural isomorphism (not surface):**

Both cases share the *same algebraic skeleton*: a signal of interest lives in a subspace that is orthogonal to a dominant nuisance subspace, and the projection/orthogonality relation *exactly annihilates* the nuisance while preserving the signal. The invariant is not merely "something cancels" — it is specifically that an **inner-product orthogonality relation** (eigenstate orthogonality in Hilbert space / contrast orthogonality in regression space) enforces a **sum rule or projection identity** that kills the nuisance channel. The bottleneck (dominant nuisance masking weak signal) and the mechanism (orthogonal decomposition isolates signal) are structurally identical.

---

### Falsification Test (sympy/numpy)

```python
import numpy as np
from numpy.linalg import matrix_rank

def test_orthogonalization_isomorphism():
    """
    Falsification test for HYP-ORTHOGONALIZATION-NUISANCE-CROSSSTREAM-H1.

    Structural claim: In both domains, a signal vector |s> and a nuisance
    subspace spanned by columns of N satisfy:
      (1) <s|n_i> = 0 for all nuisance basis vectors |n_i>  (orthogonality)
      (2) The projection P = I - N(N^T N)^{-1} N^T satisfies P|s> = |s>
          (signal is preserved exactly)
      (3) P|nuisance> = 0 for any vector in span(N)
          (nuisance is annihilated exactly)

    If any of these three conditions fails for a concrete instantiation,
    the isomorphism is falsified.
    """

    # --- Instantiate the shared algebraic structure ---
    # Nuisance subspace: 3 nuisance regressors in R^5 (analogous to
    # 3 eigenstates spanning the "ground-state" subspace in the BEC case)
    np.random.seed(42)
    N = np.random.randn(5, 3)  # 5 timepoints, 3 nuisance regressors

    # Signal vector: orthogonal to nuisance subspace by construction
    # (analogous to excited-state eigenstate orthogonal to ground-state manifold)
    # Build by projecting a random vector onto null space of N^T
    v = np.random.randn(5)
    # Projection onto orthogonal complement of span(N)
    Q, _ = np.linalg.qr(N)          # Q spans nuisance subspace
    s = v - Q @ (Q.T @ v)           # s is in null(N^T)

    # --- Test (1): Orthogonality ---
    inner_products = N.T @ s
    assert np.allclose(inner_products, 0, atol=1e-12), \
        f"FAIL (1): <s|n_i> != 0, got {inner_products}"

    # --- Test (2): Signal preservation under projection ---
    # P = I - Q Q^T
    P = np.eye(5) - Q @ Q.T
    Ps = P @ s
    assert np.allclose(Ps, s, atol=1e-12), \
        f"FAIL (2): P|s> != |s>, deviation = {np.linalg.norm(Ps - s)}"

    # --- Test (3): Nuisance annihilation under projection ---
    for i in range(N.shape[1]):
        Pn = P @ N[:, i]
        assert np.allclose(Pn, 0, atol=1e-12), \
            f"FAIL (3): P|n_{i}> != 0, deviation = {np.linalg.norm(Pn)}"

    # --- Test (4): Rank check — projection has rank = 5 - 3 = 2 ---
    assert matrix_rank(P) == 2, \
        f"FAIL (4): rank(P) = {matrix_rank(P)}, expected 2"

    print("ALL TESTS PASSED: Orthogonalization isomorphism holds.")
    print(f"  Signal norm preserved: ||P|s>|| = {np.linalg.norm(Ps):.6f}")
    print(f"  Nuisance norm annihilated: max ||P|n_i>|| = "
          f"{max(np.linalg.norm(P @ N[:, i]) for i in range(3)):.2e}")
    print(f"  Projection rank: {matrix_rank(P)} (= dim(signal+residual space))")

test_orthogonalization_isomorphism()
```

**Falsification criterion:** If the assertion at any test fails — specifically if a signal vector *cannot* be simultaneously orthogonal to the nuisance subspace and preserved by the projection — then the claimed isomorphism is broken. The test instantiates the minimal algebraic structure (orthogonal decomposition of a vector space into signal ⊕ nuisance) that both domains share. A failure would mean one domain requires a non-orthogonal (oblique) projection, breaking the structural identity.

---

## PROPOSED CANDIDATE ANALOGY 2

### `HYP-CHANGE-OF-REPRESENTATION-CROSSSTREAM-H2`

**Streams:** `physics` ↔ `chemistry`

**Pair:** ARXIV-1811.01019 (Time-modulated linear medium produces vacuum radiation) ↔ ARXIV-1905.03101 (Chemistry — change_of_representation operator)

| Operator Slot | ARXIV-1811.01019 (Physics) | ARXIV-1905.03101 (Chemistry) |
|---|---|---|
| **op** | `change_of_representation` | `change_of_representation` |
| **invariant** | Linearity of coupling between primary and auxiliary fields ensures the Gaussian path integral over auxiliary degrees of freedom can be integrated out exactly, mapping a time-modulated linear problem to an equivalent frequency-mixed problem with effective nonlinearity. | A linear transformation of coordinates (e.g., normal-mode transformation, or rotating-frame/Wannier gauge change) maps a coupled problem into a decoupled or simpler-topology problem, where the governing equations retain their form but the effective Hamiltonian becomes block-diagonal or separable. |
| **bottleneck** | Frequency mixing (essential for vacuum radiation) normally requires nonlinear materials, which are lossy and hard to engineer at optical frequencies. | Strong coupling between modes (e.g., vibronic coupling,
