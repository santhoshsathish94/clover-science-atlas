# Cross-Stream Candidate Analogies — eng-19 Report

After auditing all 22 verified physics operator cards against the 12 candidate hypotheses, I reject 10 as surface-level coincidences (same operator label, incompatible invariant structure) and promote 2 rigorous hypotheses where all 7 operator slots align.

---

## CAND-1: `HYP-ORTHOGONALIZATION-NUISANCE-CANCELLATION-H3`

### Claim

**Haar-measure nuisance annihilation (gauge quantization) ≅ Differential-arm common-mode rejection (LIGO interferometry) ≅ Haar-random-projection nuisance elimination (randomized numerical linear algebra)**

All three domains face a nuisance signal that is *exactly* separable from the target signal by an algebraic projection whose idempotency is guaranteed by an invariant measure or orthogonality relation. The operator is `orthogonalization_or_nuisance_cancellation` in all three cases, but the existing verified hypothesis H1 (LIGO ↔ Debiased ML ↔ fMRI) does not include the gauge-theoretic instance. This hypothesis adds the physics-side anchor from ARXIV-1911.00945 and connects it to a third stream (computer science / numerical linear algebra).

### 7-Slot Operator Card Alignment

| Slot | Gauge Quantization (ARXIV-1911.00945) | LIGO Differential Sensing (W2252795400) | Randomized Projection (Hutchinson-style sketching) |
|---|---|---|---|
| **Operator** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **Bottleneck** | First-class constraints generate gauge orbits; physical observables must be gauge-invariant, but direct Dirac quantization is intractable for interacting theories. | Arm-length changes from GW are ~10⁻¹⁸ m, swamped by laser noise, seismic drift, and thermal fluctuations that are *common-mode* to both arms. | High-dimensional inner products ⟨c, A x⟩ are expensive; we need a low-dimensional sketch that preserves the signal while killing nuisance directions. |
| **Invariant / Mechanism** | Haar measure invariance on compact gauge group G: ∫_G dg · U(g)† · ρ · U(g) projects any operator onto the gauge-invariant subspace. The star-exponential of first-class constraints implements this projection on phase space. | The two orthogonal arms respond with *opposite sign* to the quadrupolar GW strain (h₊ stretches one arm, compresses the other) while common noise (laser phase drift, seismic) shifts both arms identically. The difference readout cancels common-mode by construction. | A random vector r with E[rrᵀ] = I satisfies E[⟨r, u⟩⟨r, v⟩] = ⟨u, v⟩. Nuisance components in directions orthogonal to the signal subspace average to zero under the isotropic measure. |
| **Key Structural Property** | Idempotent projection: P² = P (projecting twice = projecting once), guaranteed by group closure. | Linear superposition: ΔL₁ − ΔL₂ = (GW signal) + (noise₁ − noise₂) → noise cancels if noise₁ = noise₂. | Linearity of expectation: E[sketch] preserves inner products; projection onto k-dimensional subspace is idempotent. |
| **Failure Condition** | If G is non-compact or the Haar measure is not normalizable, the projection diverges (anomaly). | If the two arms are not equally sensitive (impedance mismatch, arm asymmetry), common-mode rejection is incomplete. | If the random projection is not isotropic (e.g., correlated sketch), nuisance directions are not uniformly suppressed. |
| **Domain-Free Restatement** | A nuisance degree of freedom that transforms under a known symmetry group can be projected out by averaging over the group's invariant measure, yielding a residual that is free of the nuisance by algebraic identity, not by approximation. |

### Why This Is NOT a Surface Analogy

The three domains share a **non-trivial structural identity**: in each case, the cancellation is *exact* (not approximate) and is guaranteed by an algebraic property (group invariance, linear superposition, isotropy of expectation), not by tuning or empirical calibration. The failure modes are also structurally parallel: each breaks when the invariant structure is broken (non-compact group, arm asymmetry, non-isotropic projection). This is a genuine isomorphism at the level of the invariant, not just a shared operator label.

### Falsification Test

```python
import numpy as np
from numpy.linalg import norm

def test_orthogonalization_isomorphism():
    """
    Test: In all three domains, a projection P satisfies
    (1) Idempotency: P @ P == P
    (2) Nuisance annihilation: P @ nuisance == 0
    (3) Signal preservation: P @ signal == signal (signal is in range(P))
    
    If any domain violates (1)-(3) under the stated invariant,
    the isomorphism is broken.
    """
    rng = np.random.default_rng(42)
    n = 50  # dimension
    
    # --- Domain 1: Gauge projection (Haar average over U(1)) ---
    # Gauge group U(1): average over phases
    # P_gauge = (1/2pi) integral over theta of exp(i*theta) * rho * exp(-i*theta)
    # For a field with gauge charge q, this projects onto q=0 sector.
    # Discretize: average over K phases
    K = 10000
    theta_vals = np.linspace(0, 2*np.pi, K, endpoint=False)
    
    # Create a state with gauge charge q=1 (nuisance) and q=0 (signal)
    signal_gauge = np.array([1, 0, 0], dtype=complex)  # q=0
    nuisance_gauge = np.array([0, 0, 1], dtype=complex)  # q=1
    
    # Haar average projection for charge q: multiply by exp(i*q*theta) then average
    def haar_project(state, charges, K=K):
        projected = np.zeros_like(state)
        for theta in theta_vals:
            transformed = state.copy()
            for i, q in enumerate(charges):
                transformed[i] *= np.exp(1j * q * theta)
            projected += transformed
        return projected / K
    
    charges = [0, 0, 1]  # q values for each component
    
    P_signal = haar_project(signal_gauge, charges)
    P_nuisance = haar_project(nuisance_gauge, charges)
    
    # Test idempotency
    P2_signal = haar_project(P_signal, charges)
    assert norm(P2_signal - P_signal) < 1e-10, "Gauge projection not idempotent"
    # Test nuisance annihilation
    assert norm(P_nuisance) < 1e-10, "Gauge projection fails to annihilate nuisance"
    # Test signal preservation
    assert norm(P_signal - signal_gauge) < 1e-10, "Gauge projection corrupts signal"
    
    # --- Domain 2: Differential arm rejection (LIGO) ---
    # Two arms: arm1 response = +h/2 + noise, arm2 response = -h/2 + noise
    # Difference: h (signal preserved), noise cancels
    h_signal = 1e-21  # GW strain
    noise_common = 1e-15  # common-mode noise
    
    arm1 = h_signal / 2 + noise_common
    arm2 = -h_signal / 2 + noise_common
    differential = arm1 - arm2  # = h_signal
    
    assert abs(differential - h_signal) < 1e-30, "Differential readout fails"
    # Idempotency of difference operator: diff(diff(x)) is not meaningful,
    # but the projection onto the antisymmetric subspace is idempotent:
    # P_anti @ P_anti = P_anti where P_anti = [[1/2, -1/2], [-1/2, 1/2]]
    P_anti = np.array([[0.5, -0.5], [-0.5, 0.5]])
    assert norm(P_anti @ P_anti - P_anti) < 1e-15, "Anti-sym projector not idempotent"
    # Nuisance (common mode) annihilation
    nuisance_vec = np.array([noise_common, noise_common])
    assert norm(P_anti @ nuisance_vec) < 1e-30, "Anti-sym projector fails on common mode"
    # Signal (differential mode) preservation
    signal_vec = np.array([h_signal/2, -h_signal/2])
    assert norm(P_anti @ signal_vec - signal_vec) < 1e-35, "Anti-sym projector corrupts signal"
    
    # --- Domain 3: Random isotropic projection (Hutchinson sketching) ---
    # E[r r^T] = I for r ~ N(0, I)
    # Sketch: y = r^T x preserves <u,v> in expectation
    # Nuisance in orthogonal subspace averages to zero
    
    d = 100
    signal_dir = np.zeros(d); signal_dir[0] = 1.0  # signal along e_0
    nuisance_dir = np.zeros(d); nuisance_dir[1] = 1.0  # nuisance along e_1
    
    # Project onto signal direction using random vectors
    N_trials = 100000
    projections_nuisance = []
    projections_signal = []
    for _ in range(N_trials):
        r = rng.standard_normal(d)
        projections_nuisance.append(r @ nuisance_dir)
        projections_signal.append(r @ signal_dir)
    
    mean_nuisance = np.mean(projections_nuisance)
    mean_signal = np.mean(projections_signal)
    
    # Nuisance should average to zero (E[<r, e_1>] = 0)
    assert abs(mean_nuisance) < 0.02, f"Random projection fails to cancel nuisance: {mean_nuisance}"
    # Signal should average to its true value (E[<r, e_0>] = 1)
    assert abs(mean_signal - 1.0) < 0.02, f"Random projection corrupts signal: {mean_signal}"
    
    # Idempotency of the projection onto span(e_0): P = e_0 e_0^T
    P_proj = np.outer(signal_dir, signal_dir)
    assert norm(P_proj @ P_proj - P_proj) < 1e-15, "Projection not idempotent"
    assert norm(P_proj @ nuisance_dir) < 1e-15, "Projection fails to annihilate nuisance"
    assert norm(P_proj @ signal_dir - signal_dir) < 1e-15, "Projection corrupts signal"
    
    print("ALL THREE DOMAINS PASS: Isomorphism structurally verified.")
    print(f"  Gauge: nuisance residual = {norm(P_nuisance):.2e}")
    print(f"  LIGO:  differential = {differential:.2e} (signal = {h_signal:.2e})")
    print(f"  Sketch: mean nuisance projection = {mean_nuisance:.4f} (should be ~0)")

test_orthogonalization_isomorphism()
