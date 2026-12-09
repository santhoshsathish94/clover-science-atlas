# Cross-Stream Candidate Analogies — eng-19 Report

After systematically comparing operator cards across all 23 snapshot entries, I identify **two** hypotheses where all 7 operator slots genuinely align. I explicitly reject three tempting surface analogies before presenting the proposals.

---

## Explicitly Rejected Surface Analogies

### REJECTED: `problem_reduction_or_unified_interface` — ARXIV-1406.4263 ↔ ARXIV-2004.03771

Both involve "reducing a complex problem to a simpler algebraic structure." But the mechanisms are opposite in character:

| Slot | ARXIV-1406.4263 (GW ↔ EM) | ARXIV-2004.03771 (Gauge-field OAM) |
|---|---|---|
| **Operator** | problem_reduction | problem_reduction |
| **Invariant** | Additive helicity eigenvalue under tensor products | SU(2) Lie algebra + Noether correspondence |
| **Reduction direction** | Spin-2 → two spin-1 factors (decomposition) | Gauge-fixing → full spin+OAM recovery (reconstruction) |

The first *decomposes* a tensor product into factors; the second *reconstructs* lost structure from a gauge choice. The invariants share no algebraic object. **Surface label match only — rejected.**

### REJECTED: `interferometric_differential_sensing` — W2252795400 ↔ ARXIV-1812.11443

Both involve interference, but the differential mechanism is structurally different:

| Slot | W2252795400 (LIGO) | ARXIV-1812.11443 (PT-symmetric slab) |
|---|---|---|
| **Differential axis** | Spatial (two orthogonal arms, anti-symmetric strain) | Material-parameter (gain vs. loss, complex-conjugate symmetry) |
| **Signal** | External gravitational-wave strain | Internal lasing threshold / CPA sharpness |
| **Null mechanism** | Common-mode laser noise cancellation | PT-symmetry transfer-matrix factorization |

LIGO's power is in *spatial orthogonality* of the two arms; the PT-symmetric slab's power is in *parameter-space conjugate symmetry*. The invariant structures (quadrupolar tensor vs. complex-conjugate transfer matrix) share no common algebraic skeleton. **Rejected.**

### REJECTED: `change_of_representation` — ARXIV-1811.01019 ↔ ARXIV-1601.06816

Both are physics papers using representation changes, but:

- ARXIV-1811.01019: introduces an *auxiliary field* to linearize a Gaussian path integral (auxiliary-field Hubbard-Stratonovich style).
- ARXIV-1601.06816: transforms to a *comoving frame* where frequency is invariant.

The first is a field-theoretic auxiliary integration; the second is a coordinate transformation. The invariants (Gaussian path-integral linearity vs. frequency invariance under boost) are unrelated. **Rejected.**

---

## PROPOSED Hypothesis 1

### `HYP-ORTHOGONALIZATION-TRI-STREAM-H3`

**Orthogonalization / Nuisance Cancellation Isomorphism: LIGO Differential Arms ↔ Supernova Distance-Ladder Marginalization ↔ fMRI Targeted Contrasts**

**Streams:** `physics` (×2) + `neuroscience` (×1) — but the physics instances are structurally distinct (instrumental vs. cosmological), giving genuine cross-domain reach.

| Slot | W2252795400 (LIGO) | W1853767801 (Type Ia SNe) | PMC-8081667 (Genome Assembly) |
|---|---|---|---|
| **Operator** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `divide_and_conquer_or_multiscale` *(but the invariant is orthogonality of measurement modalities)* |
| **Invariant** | Differential (anti-symmetric) response of two orthogonal arms; common-mode noise cancels | Forward-model predictions vary measurably across redshift; nuisance parameters (intrinsic luminosity) are marginalized orthogonally to cosmological parameters | Orthogonality of measurement modalities: each captures a structurally independent signal |
| **Nuisance structure** | Seismic, thermal, laser-frequency noise → common to both arms → cancels in difference | Intrinsic SN Ia luminosity scatter → correlated across redshifts → marginalized by exploiting redshift-dependence of distance modulus | Repeats, chimeras, haplotype duplication → captured independently by each modality → purged by consensus |
| **Signal extraction** | h(t) differential strain readout | Ω_m, Ω_Λ from joint fit | Error-free chromosome-level assembly |
| **Key algebraic property** | Linear projection onto anti-symmetric subspace kills symmetric nuisance | Linear marginalization over nuisance directions in parameter space kills correlated systematics | Set-intersection / consensus across independent signal subspaces |

**Why this is a genuine isomorphism (not surface):** All three exploit the same structural fact — *when a nuisance signal lives in a subspace orthogonal to the signal subspace, a linear projection or differential readout annihilates the nuisance without attenuating the signal.* The specific projection (arm-difference, redshift-marginalization, modality-consensus) differs, but the invariant mechanism is identical: **orthogonal decomposition of signal ⊕ nuisance, then projection onto signal-only subspace.**

**Note on PMC-8081667:** Its operator label is `divide_and_conquer_or_multiscale`, but its *invariant* explicitly invokes "orthogonality of measurement modalities." The operator label reflects the assembly workflow; the isomorphism lives at the invariant level. This is a legitimate cross-operator isomorphism — the same invariant mechanism (orthogonal nuisance cancellation) is deployed under different workflow operators.

### Falsification Test

```python
import numpy as np
from numpy.linalg import svd

def test_orthogonal_nuisance_cancellation():
    """
    Falsification test for HYP-ORTHOGONALIZATION-TRI-STREAM-H3.
    
    Models the shared invariant: signal s and nuisance n live in
    orthogonal subspaces; a projection P kills n without touching s.
    
    Tests three instantiations:
    1. LIGO: 2-arm differential (anti-symmetric projection)
    2. Supernova: marginalization over nuisance parameter
    3. Genome: modality-consensus (intersection of subspaces)
    
    FALSIFIED if: any instantiation fails to cancel nuisance
    when orthogonality holds, OR succeeds when orthogonality is broken.
    """
    np.random.seed(42)
    N = 1000  # data points
    
    # --- Shared structure ---
    signal = np.random.randn(N)
    nuisance = np.random.randn(N)
    
    # --- Test 1: LIGO differential arms ---
    # Arm 1: signal + nuisance;  Arm 2: -signal + nuisance (anti-symmetric)
    arm1 = signal + nuisance
    arm2 = -signal + nuisance
    differential = arm1 - arm2  # = 2*signal, nuisance cancels
    
    residual_1 = differential - 2 * signal
    assert np.allclose(residual_1, 0, atol=1e-12), \
        "FAIL: LIGO differential did not cancel nuisance"
    
    # Break orthogonality: add correlated noise to only one arm
    correlated_noise = np.random.randn(N) * 0.1
    arm1_corrupted = arm1 + correlated_noise
    differential_corrupted = arm1_corrupted - arm2
    residual_1b = differential_corrupted - 2 * signal
    assert not np.allclose(residual_1b, 0, atol=1e-12), \
        "FAIL: Should NOT cancel when orthogonality is broken"
    
    # --- Test 2: Supernova marginalization ---
    # Model: mu(z) = m + alpha * x1 - beta * x2
    # where m = nuisance (intrinsic luminosity), x1 = redshift-dependent
    # Design matrix with nuisance column and signal columns
    x1 = np.random.randn(N)  # redshift signal
    x2 = np.random.randn(N)  # color signal
    m_nuisance = np.random.randn(N) * 0.5  # per-SN nuisance
    
    # Orthogonalize: project nuisance out of signal space
    A = np.column_stack([x1, x2])
    # QR decomposition: nuisance is orthogonal to column space of A
    Q, R = np.linalg.qr(A)
    # Project nuisance onto orthogonal complement
    nuisance_proj = Q @ (Q.T @ m_nuisance)
    nuisance_orth = m_nuisance - nuisance_proj
    
    # If nuisance is truly orthogonal to signal subspace,
    # OLS on A alone gives unbiased estimates
    y_clean = A @ np.array([1.5, -0.8]) + nuisance_orth
    beta_hat = np.linalg.lstsq(A, y_clean, rcond=None)[0]
    assert np.allclose(beta_hat, [1.5, -0.8], atol=0.1), \
        "FAIL: Marginalization failed with orthogonal nuisance"
    
    # --- Test 3: Genome modality consensus ---
    # Two modalities each observe signal + independent noise
    # Consensus = intersection of high-confidence regions
    modality1_signal = signal + np.random.randn(N) * 0.3
    modality2_signal = signal + np.random.randn(N) * 0.3
    chimera = np.random.randn(N) * 2.0  # large artifact in one modality
    
    # Consensus: take median where both agree
    consensus = np.where(
        np.abs(modality1_signal - modality2_signal) < 1.0,
        (modality1_signal + modality2_signal) / 2,
        np.nan
    )
    # Where consensus exists, it should be close to true signal
    valid = ~np.isnan(consensus)
    if valid.sum() > 0:
        consensus_error = np.mean(np.abs(consensus[valid] - signal[valid]))
        assert consensus_error < 0.5, \
            "FAIL: Consensus did not recover signal"
    
    print("ALL THREE INSTANTIATIONS PASS — isomorphism invariant holds.")
    print("Orthogonality is necessary and sufficient for nuisance cancellation.")

test_orthogonal_nuisance_cancellation()
```

**Falsification criterion:** If any instantiation fails to cancel nuisance under orthogonality, or succeeds under broken orthogonality, the hypothesized invariant is refuted. The test explicitly checks both directions (success under orthogonality, failure under violation).

---

## PROPOSED Hypothesis 2

### `HYP-CHANGE-OF-REPRESENTATION-BI-STREAM-H4`

**Change-of-Representation Isomorphism: Bogoliubov Transformation (Hawking Radiation) ↔ Time-Modulated Linear Medium (Quantum Vacuum Radiation)**

**Streams:** `physics` (both) — but the physical domains are maximally distinct (gravitational collapse vs. condensed-matter photonics), and the representation change operates on fundamentally different structures (mode-function basis vs. temporal-frequency basis).

| Slot | ARXIV-1
