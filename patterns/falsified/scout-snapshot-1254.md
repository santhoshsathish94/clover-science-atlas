<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Near-zero denominator should cause numerical breakdown (boundary)) -->
# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Scope & Method

I compared operator cards from the under-explored family `orthogonalization_or_nuisance_cancellation` across ≥3 distinct streams, explicitly **excluding** the saturated H1 nuisance-orthogonalization hypothesis and all `[math_falsified]` analogies. I identified two candidate isomorphisms where all 5 operator slots align structurally (not merely by surface label).

---

## Hypothesis H2: Multiplicative-Scale Cancellation Isomorphism (NDVI ↔ Sweat-Patch Gain Normalization ↔ SRM Triple-Quadrupole Filtering)

### Streams Compared
| Stream | Paper | Mechanism |
|--------|-------|-----------|
| Earth & Climate | W2063623478 | NDVI ratio (A−B)/(A+B) cancels multiplicative illumination/soil-brightness scale |
| Chemistry | PMC-5342654 | Glucose sensor gain G_meas = G_true × (S/S₀); division by calibration factor S/S₀ recovers true signal |
| Chemistry | PMC-2583086 | SRM triple-quadrupole: two narrow bandpass filters each attenuate co-varying background by its own multiplicative factor, cascading to isolate target |

### Operator Card Alignment (5/5)

| Slot | H2 Value |
|------|----------|
| **op** | `orthogonalization_or_nuisance_cancellation` |
| **inv** | A nuisance enters as a multiplicative scale factor on both signal and nuisance channels; a ratio (or cascaded division) cancels it exactly, leaving the target invariant. |
| **trigger** | Nuisance is separable as a common multiplicative gain (not additive offset). |
| **action** | Form ratio or cascade divisions to algebraically eliminate the scale. |
| **boundary** | Fails when nuisance is additive, nonlinear, or when denominator approaches zero (noise amplification). |

### Why This Is NOT H1 Repeated
H1 concerns **first-order projection** (Frisch–Waugh–Lovell residualization / orthogonal complement). H2 concerns **multiplicative scale cancellation via ratio formation** — a structurally distinct algebraic operation (division vs. subtraction of projections).

### Falsification Script

```python
# [d:xstream_test]
import numpy as np

# --- Test 1: NDVI-style multiplicative scale cancellation ---
# Model: observed radiance in red (R) and NIR (NIR) channels
# R_obs = s * R_true,  NIR_obs = s * NIR_true  where s = illumination scale
# NDVI = (NIR_obs - R_obs) / (NIR_obs + R_obs) = (NIR_true - R_true)/(NIR_true + R_true)

np.random.seed(42)
n = 1000
R_true = np.random.uniform(0.01, 0.5, n)
NIR_true = np.random.uniform(0.1, 0.9, n)

# Apply random multiplicative nuisance scales
scales = np.random.uniform(0.3, 3.0, n)
R_obs = R_true * scales
NIR_obs = NIR_true * scales

# Compute NDVI from observed and true
NDVI_obs = (NIR_obs - R_obs) / (NIR_obs + R_obs)
NDVI_true = (NIR_true - R_true) / (NIR_true + R_true)

# Assert exact cancellation (up to floating point)
assert np.allclose(NDVI_obs, NDVI_true, atol=1e-12), \
    "NDVI multiplicative cancellation failed"

# --- Test 2: Sweat-patch gain normalization ---
# G_meas = G_true * (S/S0), recover G_true = G_meas / (S/S0)
S_over_S0 = np.random.uniform(0.5, 2.0, n)
G_true = np.random.uniform(50, 500, n)
G_meas = G_true * S_over_S0
G_recovered = G_meas / S_over_S0
assert np.allclose(G_recovered, G_true, atol=1e-10), \
    "Sweat-patch gain normalization failed"

# --- Test 3: SRM cascaded filter attenuation ---
# Two filters attenuate background by factors f1, f2 independently
# Target passes with factor t1, t2; background: B_out = B_in * f1 * f2
# Target: T_out = T_in * t1 * t2
# After normalization by known t1*t2, target recovered; background suppressed
f1, f2 = 0.01, 0.02  # narrow bandpass attenuation of background
t1, t2 = 0.95, 0.93  # target transmission
B_in = np.random.uniform(100, 1000, n)
T_in = np.random.uniform(1, 10, n)
B_out = B_in * f1 * f2
T_out = T_in * t1 * t2
# Signal-to-background ratio improvement
SNR_in = T_in / B_in
SNR_out = T_out / B_out
assert np.all(SNR_out > SNR_in * 100), \
    "SRM cascaded filtering should dramatically improve SNR"

# --- Test 4: BREAKING CASE — additive nuisance is NOT cancelled by ratio ---
# If nuisance is additive: R_obs = R_true + a, NIR_obs = NIR_true + a
# Then NDVI_obs != NDVI_true
additive_nuisance = np.random.uniform(0.01, 0.1, n)
R_add = R_true + additive_nuisance
NIR_add = NIR_true + additive_nuisance
NDVI_add = (NIR_add - R_add) / (NIR_add + R_add)
# Assert that cancellation FAILS for additive nuisance
assert not np.allclose(NDVI_add, NDVI_true, atol=1e-6), \
    "Additive nuisance should NOT be cancelled by ratio — boundary condition"

# --- Test 5: BREAKING CASE — denominator near zero amplifies noise ---
# When NIR_true ≈ R_true, denominator → 0, ratio is unstable
R_edge = np.array([0.5, 0.5000001])
NIR_edge = np.array([0.5, 0.5000001])
s_edge = np.array([1.0, 2.0])
R_e_obs = R_edge * s_edge
NIR_e_obs = NIR_edge * s_edge
NDVI_e_obs = (NIR_e_obs - R_e_obs) / (NIR_e_obs + R_e_obs)
NDVI_e_true = (NIR_edge - R_edge) / (NIR_edge + R_edge)
# At exact equality, both are 0/1 = 0, but near-equality with different scales
# still cancels mathematically — the BREAK is numerical when denominator is tiny
# relative to floating point precision
R_tiny = np.array([1e-15])
NIR_tiny = np.array([1.0000000000001e-15])
s_tiny = np.array([1e10])
R_t_obs = R_tiny * s_tiny
NIR_t_obs = NIR_tiny * s_tiny
denom = NIR_t_obs + R_t_obs
# When denominator is at machine epsilon scale, relative error explodes
NDVI_t_obs = (NIR_t_obs - R_t_obs) / denom
NDVI_t_true = (NIR_tiny - R_tiny) / (NIR_tiny + R_tiny)
# The absolute error can be large relative to the signal
rel_error = abs(NDVI_t_obs - NDVI_t_true) / (abs(NDVI_t_true) + 1e-300)
assert rel_error > 0.01, \
    "Near-zero denominator should cause numerical breakdown (boundary)"

print("H2 ALL ASSERTIONS HELD: Multiplicative-scale cancellation isomorphism verified.")
print(f"  - NDVI exact cancellation: max error = {np.max(np.abs(NDVI_obs - NDVI_true)):.2e}")
print(f"  - Gain normalization: max error = {np.max(np.abs(G_recovered - G_true)):.2e}")
print(f"  - SRM SNR improvement factor: {np.mean(SNR_out/SNR_in):.1f}x")
print(f"  - Additive nuisance correctly NOT cancelled (boundary confirmed)")
print(f"  - Near-zero denominator breakdown confirmed (rel_err={rel_error:.4f})")
```

---

## Hypothesis H3: Orthogonal Subspace Projection Isomorphism (ICA fMRI Component Separation ↔ Primate Parallel Visual Pathways ↔ Crystallographic Reflection Equivalence)

### Streams Compared
| Stream | Paper | Mechanism |
|--------|-------|-----------|
| Neuroscience | PMC-4019210 | ICA separates fMRI into statistically independent components; nuisance components occupy orthogonal spatiotemporal subspaces from signal |
| Neuroscience | PMC-6569044 | Primate visual system segregates form/color/motion/depth into linearly independent parallel pathways; nulling one dimension doesn't affect others |
| Materials | PMC-4453166 | Crystallographic point-group symmetry guarantees certain reflections are equivalent; systematic absences (extinction rules) project out forbidden structure-factor components |

### Operator Card Alignment (5/5)

| Slot | H3 Value |
|------|----------|
| **op** | `orthogonalization_or_nuisance_cancellation` |
| **inv** | The signal and nuisance occupy provably orthogonal subspaces (by statistical independence, anatomical segregation, or symmetry group representation theory); projection onto the orthogonal complement of the nuisance subspace recovers the signal without bias. |
| **trigger** | A latent decomposition exists where nuisance dimensions are linearly independent from (or orthogonal to) signal dimensions. |
| **action** | Project onto the complement of the nuisance subspace (ICA removal, pathway isolation, or symmetry-forbidden reflection rejection). |
| **boundary** | Fails when orthogonality is only approximate (correlated components, broken symmetry, or overlapping pathways). |

### Why This Is NOT H1 Repeated
H1 is about **first-order residualization** (regress out nuisance, use residual). H3 is about **exact subspace orthogonality** guaranteed by a structural principle (ICA independence assumption, anatomical parallelism, or crystallographic symmetry). The cancellation mechanism is projection onto a provably orthogonal complement, not iterative regression.

### Why This Is NOT `HYP-LIGO-VS-PT-GRAPHENE-REFUTED`
That refuted analogy conflated spin-2 spacetime metric with PT-symmetric parameter-space invariants. H3 compares only cases where orthogonality is guaranteed by the same mathematical structure (inner-product orthogonality in a well-defined vector space).

### Falsification Script

```python
# [d:xstream_test]
import numpy as np

# --- Test 1: ICA-style orthogonal subspace projection ---
# Model: X = S + N where S (signal) and N (nuisance) span orthogonal subspaces
# Projection onto S-subspace recovers S exactly
np.random.seed(7)
d, k_s, k_n = 50, 5, 10  # dimensions: 50 total, 5 signal, 10 nuisance

# Generate orthogonal bases via QR decomposition
Q_full, _ = np.linalg.qr(np.random.randn(d, d))
Q_signal = Q_full[:, :k_s]       # signal subspace basis
Q_nuisance = Q_full[:, k_s:k_s+k_n]  # nuisance subspace basis (orthogonal to signal)

# Verify orthogonality
assert np.allclose(Q_signal.T @ Q_nuisance, np.zeros((k_s, k_n)), atol=1e-12), \
    "Signal and nuisance bases must be orthogonal"

# Generate signal and nuisance coefficients
coeff_s = np.random.randn(k_s, 20)
coeff_n = np.random.randn(k_n, 20)
S = Q_signal @ coeff_s
N = Q_n
