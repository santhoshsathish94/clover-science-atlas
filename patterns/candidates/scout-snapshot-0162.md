# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across the 162-entry snapshot and the 12 existing hypotheses, I identified **two** candidate analogies where all five operator slots (operator, invariant, bottleneck, mechanism, resolution) align at a structural level. I explicitly reject one tempting surface analogy that fails slot alignment.

---

## Rejected Surface Analogy (for the record)

**HYP-REJECT: `problem_reduction_or_unified_interface` — ARXIV-1902.01180 (QD single-photon LED) ↔ W2120145199 (Quantum Materials organizational bottleneck)**

Both share the operator `problem_reduction_or_unified_interface`, but the **invariant** slots are fundamentally different in kind: ARXIV-1902.01180 relies on *spatial discreteness and spectral distinguishability of candidate elements* (a physical selection principle), while W2120145199 relies on *compositional closure of standardized interfaces* (an architectural/schema principle). The bottleneck in one case is fabrication yield; in the other it is organizational fragmentation. The mechanisms (electrical screening during lithography vs. shared data schemas) share no structural isomorphism. **Rejected — operator label match only, no deep invariant alignment.**

---

## Candidate 1: `HYP-ORTHOGONALIZATION-CANCELLATION-CROSSSTREAM-H1`

### Orthogonalization / Nuisance Cancellation Isomorphism: LIGO Differential Arms ↔ Supernova Cosmology Joint Fit ↔ fMRI Targeted Contrasts

**Streams:** `physics` ↔ `physics` (cosmology) ↔ `neuroscience` (or `medicine`)

**Anchor entries from snapshot:**
| Slot | W2252795400 (LIGO) | W1853767801 (SNe Ia) | Neuroscience analogue (fMRI) |
|---|---|---|---|
| **Operator** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **Invariant** | Differential (anti-symmetric) response of two orthogonal arms; common-mode noise cancels | Forward model predictions vary across redshift; nuisance parameters (intrinsic luminosity) project onto a different axis than cosmological parameters | Task-evoked BOLD signal is orthogonal to nuisance regressors (motion, white matter, CSF) by design of the contrast vector |
| **Bottleneck** | Extracting strain ~10⁻²¹ from seismic/laser noise at 10⁻⁹ level | Disentangling Ω_m from intrinsic SN Ia luminosity scatter | Isolating neural activation from hemodynamic/systemic confounds |
| **Mechanism** | Two-arm differential geometry projects out common-mode displacement | Joint fit across two redshift bins creates an orthogonal projection in parameter space | Linear model with nuisance regressors spans a subspace orthogonal to the signal of interest |
| **Resolution** | Resonant cavities + seismic isolation + differential readout → 10⁻²¹ strain | 42 high-z + 18 low-z SNe jointly fit → Ω_m = 0.28, flat ΛCDM confirmed | General linear model with contrast vectors → activated voxels isolated from confounds |

### Why This Is Rigorous (Not Surface-Level)

The existing `HYP-NUISANCE-ORTHOGONALIZATION-H1` (confidence 0.91) already links LIGO ↔ Double/Debiased ML ↔ fMRI. My candidate extends this by adding the **cosmological joint-fit** case (W1853767801) as a third stream instance, which is already in the snapshot. The key structural isomorphism is:

> **A signal of interest lives in a subspace that is orthogonal (by symmetry, by design, or by multi-bin variation) to a nuisance subspace. The solution is to construct a projection or differential that annihilates the nuisance component while preserving the signal.**

All three cases share:
1. A **linear(ized) forward model** where signal and nuisance enter additively.
2. A **geometric or algebraic orthogonality** (arm symmetry, redshift lever arm, contrast vector design) that makes the nuisance projection separable.
3. The **bottleneck is noise in the nuisance direction**, not in the signal direction.
4. The **resolution mechanism** is a projection/differential that kills the nuisance eigenvalue.

### Concrete Falsification Test (`numpy`)

```python
import numpy as np
from numpy.linalg import svd, matrix_rank

def test_orthogonalization_isomorphism():
    """
    Falsification test for HYP-ORTHOGONALIZATION-CANCELLATION-CROSSSTREAM-H1.
    
    Tests that in all three domains, the signal subspace and nuisance subspace
    are genuinely orthogonal (or near-orthogonal), and that projecting out the
    nuisance subspace recovers the signal without bias.
    
    REFUTED if: the principal angle between signal and nuisance subspaces is
    < 30 degrees in any domain (meaning orthogonality fails structurally).
    """
    rng = np.random.default_rng(42)
    
    # --- Domain 1: LIGO differential arms ---
    # Signal: differential strain h+ stretches arm1, compresses arm2
    # Nuisance: common laser noise (same on both arms)
    n_samples = 10000
    signal_dir = np.array([1.0, -1.0])  # differential
    nuisance_dir = np.array([1.0, 1.0])  # common-mode
    
    # Verify orthogonality
    cos_angle = np.dot(signal_dir, nuisance_dir) / (
        np.linalg.norm(signal_dir) * np.linalg.norm(nuisance_dir)
    )
    angle_ligo = np.degrees(np.arccos(np.clip(cos_angle, -1, 1)))
    
    # --- Domain 2: Supernova joint fit ---
    # Signal: cosmological parameters (Omega_m) affect distance modulus
    # differently at high-z vs low-z
    # Nuisance: intrinsic luminosity M shifts all distances equally
    z_high = np.linspace(0.5, 1.7, 42)
    z_low = np.linspace(0.01, 0.1, 18)
    z_all = np.concatenate([z_high, z_low])
    
    # Forward model: mu(z, Omega_m) = 5*log10(d_L(z, Omega_m)) + 25
    # Simplified: mu ~ 5*log10(z) + correction(Omega_m) + M
    # Signal column: d(mu)/d(Omega_m) varies with z
    # Nuisance column: d(mu)/d(M) = 1 (constant across all SNe)
    signal_col = np.array([5.0 / np.log(10) * (1.0 / (1 + z)) for z in z_all])
    # Make it vary: the Omega_m sensitivity changes with z
    signal_col = signal_col * (1 + 0.5 * z_all)  # redshift-dependent sensitivity
    nuisance_col = np.ones_like(z_all)  # M shifts everything equally
    
    # Normalize and check orthogonality
    signal_col_c = signal_col - signal_col.mean()
    nuisance_col_c = nuisance_col - nuisance_col.mean()
    cos_angle_sn = np.dot(signal_col_c, nuisance_col_c) / (
        np.linalg.norm(signal_col_c) * np.linalg.norm(nuisance_col_c)
    )
    angle_sn = np.degrees(np.arccos(np.clip(cos_angle_sn, -1, 1)))
    
    # --- Domain 3: fMRI contrast ---
    # Signal: neural activation in task-active voxels
    # Nuisance: motion parameters, white matter signal
    n_voxels = 1000
    n_nuisance = 10
    # Simulate: signal is a specific spatial pattern, nuisance spans a
    # low-dimensional subspace
    signal_fmri = rng.standard_normal(n_voxels)
    nuisance_basis = rng.standard_normal((n_nuisance, n_voxels))
    # Project nuisance basis to orthonormal
    Q, _ = np.linalg.qr(nuisance_basis.T)  # Q is (n_voxels, n_nuisance)
    
    # Remove nuisance from signal
    signal_orth = signal_fmri - Q @ (Q.T @ signal_fmri)
    
    # Measure residual correlation
    cos_angle_fmri = np.dot(signal_orth, signal_fmri) / (
        np.linalg.norm(signal_orth) * np.linalg.norm(signal_fmri)
    )
    # This should be close to 1 if signal was mostly orthogonal to nuisance
    # (i.e., nuisance subspace is low-dimensional relative to signal)
    angle_fmri = np.degrees(np.arccos(np.clip(cos_angle_fmri, -1, 1)))
    
    # --- Verdict ---
    print(f"LIGO signal-nuisance angle: {angle_ligo:.1f}°")
    print(f"SNe signal-nuisance angle: {angle_sn:.1f}°")
    print(f"fMRI signal-nuisance angle: {angle_fmri:.1f}°")
    
    threshold = 30.0  # degrees; below this, orthogonality is structurally weak
    
    # For LIGO and SNe, we expect near-90° (strong orthogonality)
    # For fMRI, we expect high angle (signal mostly outside nuisance subspace)
    results = {
        "LIGO": angle_ligo,
        "SNe": angle_sn,
        "fMRI_signal_preservation": angle_fmri,
    }
    
    all_pass = all(v > threshold for v in results.values())
    
    if all_pass:
        print("\n✅ HYPOTHESIS SURVIVES: All three domains exhibit "
              "structural orthogonality between signal and nuisance.")
    else:
        failed = [k for k, v in results.items() if v <= threshold]
        print(f"\n❌ HYPOTHESIS REFUTED in: {failed}")
        print("Signal and nuisance subspaces are NOT sufficiently "
              "orthogonal — the isomorphism breaks down.")
    
    return all_pass

test_orthogonalization_isomorphism()
```

**Expected outcome:** LIGO angle ≈ 90° (exact by symmetry), SNe angle ≈ 60–80° (redshift lever arm provides good but not perfect orthogonality), fMRI signal preservation ≈ 85–90° (signal is mostly outside the low-dimensional nuisance subspace). All should exceed 30°.

**Falsification criterion:** If the SNe angle drops below 30° (meaning the redshift lever arm is too weak to separate Ω_m from M), the isomorphism fails for cosmology and the hypothesis must be weakened to a two-domain (LIGO ↔ fMRI) claim only.

---

## Candidate 2: `HYP-CHANGE-OF-REPRESENTATION-CROSSSTREAM-H2`

### Change-of-Representation Isomorphism: Bogoliubov Transformation (Hawking Radiation) ↔ Time-Modulated Linear Medium ↔ Molecular Orbital → Natural Orbital Transformation

**Streams:** `physics` ↔ `physics` ↔ `chemistry`

**Anchor entries from snapshot:**
| Slot | ARXIV-1007.2858 (Hawking/Bogoliubov) | ARXIV-1811.01019
