# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Focused Family: `orthogonalization_or_nuisance_cancellation`

After surveying 18 candidate papers across 8 streams, I identified two rigorous cross-stream hypotheses where all 5 operator slots align. Both are **distinct** from the saturated H1 (first-order nuisance cancellation) and avoid all `[math_falsified]` patterns.

---

## HYPOTHESIS A: `HYP-ORTHOGONAL-SUBSPACE-PROJECTION-H2`

### Name
**Orthogonal Subspace Projection Isomorphism** (ICA Component Rejection ↔ FWL Partialling-Out ↔ Dual-Filter Mass Spectrometry)

### Core Claim
When a nuisance signal occupies a **known, fixed-dimensional subspace** of the measurement space, the optimal cancellation operator is the **orthogonal projection onto the complement** of that subspace. This operator is **idempotent** (applying it twice equals once), **additive** (projecting out sequentially-determined subspaces equals projecting out their joint span), and **order-invariant** (when subspaces are mutually orthogonal). This single algebraic structure governs ICA-based fMRI denoising, the Frisch–Waugh–Lovell theorem in econometrics, and dual-filter proteomics.

### Streams Compared
| Stream | Paper | Mechanism |
|--------|-------|-----------|
| Neuroscience | PMC-4019210 | ICA identifies noise components spanning a nuisance subspace; projection onto complement removes them |
| Mathematics | W3881361 (FWL) | Partialling out regressors = projecting onto orthogonal complement of their column space |
| Chemistry | PMC-2583086 | Two narrow mass filters define a joint passband subspace; out-of-subspace ions are annihilated |

### 7-Slot Operator Card

| Slot | Neuroscience (ICA/fMRI) | Mathematics (FWL) | Chemistry (SRM/TQ) |
|------|------------------------|--------------------|--------------------|
| **1. Nuisance Subspace** | ICA components identified as artifact (motion, scanner) | Regressor column space **X** | Out-of-passband ion trajectories |
| **2. Orthogonality Condition** | Independent components → statistically orthogonal temporal/spatial signatures | Full-rank **X** ensures well-defined projection | Two filters independently attenuate; combined rejection = intersection of complements |
| **3. Projection Operator** | **(I − P_nuisance)** removes nuisance subspace from data | **M = I − X(X'X)⁻¹X'** partials out regressors | Joint passband filter passes only in-species ions |
| **4. Idempotency / Sequential Invariance** | Removing motion then physiology = removing their joint span (if orthogonal) | Partialling out X₁ then X₂ = partialling out [X₁, X₂] when X₁ ⊥ X₂ | Sequential filtering: each stage's rejection is independent of the other |
| **5. Failure Mode** | Misclassified component → signal loss in complement | Omitted variable correlated with X → residual bias | Broad-band contaminant leaks through if filter resolution insufficient |

### Falsification Script A

```python
# [d:xstream_test]
import numpy as np

# === HYP-ORTHOGONAL-SUBSPACE-PROJECTION-H2 Falsification Test ===
# Tests: Orthogonal projection onto complement of nuisance subspace
# is idempotent, additive for orthogonal subspaces, and order-invariant.
# Tests where it BREAKS: non-orthogonal nuisance subspaces.

rng = np.random.default_rng(42)

# --- Setup: signal + two nuisance subspaces ---
n, k1, k2 = 100, 3, 2
signal = rng.standard_normal(n)

# Nuisance subspace 1 (e.g., ICA motion components)
Q1, _ = np.linalg.qr(rng.standard_normal((n, k1)))

# Nuisance subspace 2 (e.g., ICA physiology components) - orthogonal to Q1
v_raw = rng.standard_normal((n, k2))
v_raw -= Q1 @ (Q1.T @ v_raw)  # Gram-Schmidt orthogonalize against Q1
Q2, _ = np.linalg.qr(v_raw)

# Verify orthogonality
assert np.allclose(Q1.T @ Q2, 0, atol=1e-12), "Subspaces must be orthogonal for hypothesis"

# Projection matrices onto complements
M1 = np.eye(n) - Q1 @ Q1.T  # FWL-style: partial out nuisance 1
M2 = np.eye(n) - Q2 @ Q2.T  # Partial out nuisance 2

# --- TEST 1: Idempotency (applying projection twice = once) ---
resid1 = M1 @ signal
resid1_twice = M1 @ resid1
assert np.allclose(resid1_twice, resid1, atol=1e-12), \
    f"Idempotency violated: {np.max(np.abs(resid1_twice - resid1))}"

# --- TEST 2: Sequential projection = joint projection (orthogonal case) ---
# Apply M1 then M2
seq_result = M2 @ (M1 @ signal)
# Joint projection: project out span(Q1, Q2) simultaneously
Q_joint, _ = np.linalg.qr(np.hstack([Q1, Q2]))
M_joint = np.eye(n) - Q_joint @ Q_joint.T
joint_result = M_joint @ signal

assert np.allclose(seq_result, joint_result, atol=1e-10), \
    f"Sequential != joint for orthogonal subspaces: gap={np.max(np.abs(seq_result - joint_result))}"

# --- TEST 3: Order invariance ---
seq_rev = M1 @ (M2 @ signal)
assert np.allclose(seq_result, seq_rev, atol=1e-10), \
    f"Order dependence detected: gap={np.max(np.abs(seq_result - seq_rev))}"

# --- TEST 4: BREAKS when subspaces are NOT orthogonal ---
# Create non-orthogonal nuisance subspace
Q3_raw = rng.standard_normal((n, k2))
Q3, _ = np.linalg.qr(Q3_raw)  # NOT orthogonalized against Q1
M3 = np.eye(n) - Q3 @ Q3.T

# Sequential: M1 then M3
seq_nonorth = M3 @ (M1 @ signal)
# Reverse: M3 then M1
seq_nonorth_rev = M1 @ (M3 @ signal)

# These should DIFFER (order matters for non-orthogonal subspaces)
gap = np.max(np.abs(seq_nonorth - seq_nonorth_rev))
assert gap > 1e-6, \
    f"Non-orthogonal case should show order dependence, got gap={gap}"

# Also verify: sequential != joint projection for non-orthogonal
Q_joint3, _ = np.linalg.qr(np.hstack([Q1, Q3]))
M_joint3 = np.eye(n) - Q_joint3 @ Q_joint3.T
joint_nonorth = M_joint3 @ signal
gap2 = np.max(np.abs(seq_nonorth - joint_nonorth))
assert gap2 > 1e-6, \
    f"Non-orthogonal sequential should differ from joint, got gap={gap2}"

# --- TEST 5: Projection annihilates nuisance, preserves orthogonal signal ---
nuisance_vec = Q1 @ rng.standard_normal(k1)
assert np.allclose(M1 @ nuisance_vec, 0, atol=1e-12), \
    "Projection should fully annihilate nuisance subspace vectors"

# Signal component in complement is preserved
sig_in_comp = M1 @ signal
assert np.linalg.norm(sig_in_comp) > 0.1 * np.linalg.norm(signal), \
    "Signal should survive projection (not fully in nuisance subspace)"

print("ALL ASSERTIONS PASSED: Orthogonal Subspace Projection Isomorphism verified.")
print(f"  Idempotency: OK")
print(f"  Sequential=Joint (orthogonal): OK")
print(f"  Order invariance (orthogonal): OK")
print(f"  Order dependence (non-orthogonal): gap={gap:.6f} > 0 ✓")
print(f"  Annihilation of nuisance: OK")
```

---

## HYPOTHESIS B: `HYP-MULTI-CHANNEL-COMMON-MODE-CANCELLATION-H3`

### Name
**Multi-Channel Common-Mode Cancellation Isomorphism** (NDVI Spectral Ratio ↔ Galactic Dust Template Separation ↔ Dual-Marker Renal Estimation)

### Core Claim
When a nuisance factor enters **multiple measurement channels as a common multiplicative (or additive) scale**, forming a specific **normalized difference** or **constrained combination** across channels causes the nuisance to cancel algebraically, isolating the target signal. This is distinct from H1 (which cancels first-order nuisance via orthogonalization); here the cancellation is achieved by **ratio/normalization structure** exploiting the known functional form of nuisance coupling.

### Streams Compared
| Stream | Paper | Mechanism |
|--------|-------|-----------|
| Earth & Climate | W2063623478 | NDVI = (NIR−Red)/(NIR+Red) cancels multiplicative illumination/soil-brightness scale |
| Physics | W2111817932 | Galactic dust mapped by combining DIRBE+IRAS after removing zodiacal template (additive nuisance in template-channel space) |
| Medicine | PMC-8822996 | Combining creatinine + cystatin C: independent confounders cancel in joint estimator of GFR |

### 7-Slot Operator Card

| Slot | Earth-Climate (NDVI) | Physics (Dust Mapping) | Medicine (Dual-Marker GFR) |
|------|---------------------|----------------------|---------------------------|
| **1. Nuisance Factor** | Illumination geometry / soil brightness (multiplicative on both bands) | Zodiacal light + cirrus (additive template in each channel) | Race/social variable (confounds both markers differently) |
| **2. Coupling Structure** | Nuisance enters both channels as **common multiplicative scale** α: R₁=α·r₁, R₂=α·r₂ | Nuisance enters as **additive template** with known spectral shape: dᵢ = aᵢ·T + sᵢ | Nuisance enters each marker with **different** coefficient (partial independence) |
| **3. Cancellation Operator** | Normalized difference: (R₂−R₁)/(R₂+R₁) → α cancels | Template subtraction: fit and remove a·T from each channel | Joint estimation: combine both markers, confounders average out |
| **4. Invariant Preserved** | Vegetation index depends only on r₂/r₁ ratio, invariant to α | Residual dust map sᵢ is unbiased after template removal | GFR estimate is unbiased w.r.t. race variable |
| **5. Failure Mode** | Additive path-soil background (not multiplicative) breaks ratio cancellation | Template shape misspecified → residual bias | Markers share a common confounder → no cancellation |

### Falsification Script B

```python
# [d:xstream_test]
import numpy as np

# === HYP-MULTI-CHANNEL-COMMON-MODE-CANCELLATION-H3 Falsification Test ===
# Tests: Normalized difference cancels common multiplicative nuisance.
# Tests: Additive nuisance does NOT cancel (boundary/failure case).
# Tests: Template subtraction in physics analog.

rng = np.random.default_rng(7)

# --- Setup: Two-channel measurement with vegetation signal ---
n_samples = 50
# True vegetation reflectance in Red and NIR bands
true_red = rng.uniform(0.02, 0.15, n_samples)    # Red reflectance
true_nir = rng.uniform(0.2, 0.6, n_samples)      # NIR reflectance

# Common multiplicative nuisance (illumination/soil brightness)
alpha = rng.uniform(0.5, 2.0, n_samples)  # varies per sample

# Observed channels
obs_red = alpha * true_red
obs_nir = alpha * true_nir

# --- TEST 1: NDVI cancels multiplicative nuisance
