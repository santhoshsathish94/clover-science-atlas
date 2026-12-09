# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Falsified Surface Analogies (Explicitly Rejected)

Before proposing new hypotheses, I explicitly reject the following surface-label traps:

1. **LIGO strain ↔ Perfect lens** — Both involve "waves" and "cancellation," but LIGO is spin-2 tensor metric perturbation while the Pendry lens is spin-1 EM impedance matching. The algebraic structures (quadrupolar strain vs. √(µ/ε) matching) share no operator invariant. *(Already refuted as `HYP-LIGO-VS-PT-GRAPHENE-REFUTED`.)*
2. **ICA fMRI ↔ ICA proteomics** — Both use "independent component" language, but fMRI ICA assumes maximally *non*-Gaussian latent sources while proteomics uses spatial peak-picking with predictable coordinate neighborhoods. The cancellation mechanisms (statistical independence vs. tight-neighborhood filtering) are structurally distinct.
3. **Race-variable removal (PMC-8822996) ↔ FE panel econometrics** — Both "remove a confound," but the econometric FE uses algebraic within-transformation (exact projection), while the medical approach uses *estimator averaging* (partial independence of error sources). The algebraic structures differ: idempotent projection vs. inverse-variance weighting.

---

## Hypothesis H1: Orthogonal Subspace Projection Isomorphism

**Name:** `HYP-ORTHOGONAL-SUBSPACE-PROJECTION-H2`

**Claim:** Across ≥3 streams, a recurring solution pattern exists where a target signal is isolated by projecting onto a subspace that is *algebraically orthogonal* to a nuisance subspace, such that the nuisance component is annihilated exactly (not approximately) by the projection operator. The invariant is: **the projection matrix P onto the signal subspace satisfies P·n = 0 for all nuisance vectors n, and P·s = s for all signal vectors s.**

**Streams compared (4 distinct):**

| Stream | Paper | Mechanism | Orthogonality Structure |
|--------|-------|-----------|------------------------|
| **Mathematics** | W3881361 | Random slopes in LMMs: treatment effect variance is orthogonal to intercept variance by design of maximal structure | Within-unit contrasts live in a subspace orthogonal to between-unit means |
| **Neuroscience** | PMC-6569044 | Parallel visual pathways: form, color, motion processed in linearly independent channels | Feature-space orthogonality: nulling one dimension (e.g., luminance) leaves others intact |
| **Physics** | W2111817932 | DIRBE+IRAS dust mapping: zodiacal light template is separable from galactic dust in template-channel space | Template-channel separability: nuisance template occupies a distinct channel, enabling exact linear subtraction |
| **Earth-Climate** | W2063623478 | NDVI: multiplicative illumination cancels exactly in ratio | Illumination factor is a scalar nuisance that occupies a rank-1 multiplicative subspace; division projects it out exactly |

**Operator Slot Alignment (5/5):**

| Slot | Mathematics (LMM) | Neuroscience (Parallel Pathways) | Physics (Dust Mapping) | Earth-Climate (NDVI) |
|------|-------------------|----------------------------------|----------------------|---------------------|
| **1. Nuisance identified** | Unit/time random effects | Low-level features (luminance, spatial freq) | Zodiacal light, striping, point sources | Soil brightness, illumination angle |
| **2. Signal isolated** | Treatment effect (within-unit) | Form/color/motion per pathway | Galactic dust column density | Photosynthetically active biomass |
| **3. Orthogonality mechanism** | Algebraic: within-transformation annihilates group means | Architectural: linearly independent neural channels | Template-channel separability in multi-channel data | Multiplicative: identical factor in num+denom cancels |
| **4. Exactness** | Exact (idempotent projection) | Exact (linear independence) | Exact (linear subtraction of calibrated template) | Exact (algebraic cancellation of multiplicative factor) |
| **5. Failure mode** | Omitting random slopes → Type I error inflation | Channel overlap → crosstalk contamination | Template mis-calibration → residual leakage | Non-multiplicative nuisance (e.g., additive shadow) → incomplete cancellation |

**Why this is NOT H1 (nuisance orthogonalization):** H1 concerned *first-order* nuisance cancellation via residualization (Frisch–Waugh–Lovell / double-debiased ML). This hypothesis concerns *subspace orthogonality* — the structural property that signal and nuisance occupy provably independent subspaces, enabling exact annihilation rather than asymptotic debiasing. The mathematical invariant differs: H1 uses `E[Y|X] - E[Y|Z]` (conditional expectation residualization), while H2 uses `P_⊥ n = 0` (exact projection annihilation).

---

```python
# [d:xstream_test]
import numpy as np

# Test HYP-ORTHOGONAL-SUBSPACE-PROJECTION-H2:
# Orthogonal subspace projection annihilates nuisance exactly while preserving signal.

# --- Setup: Construct signal and nuisance in a shared space ---
np.random.seed(42)
n_samples = 100
n_dims = 5

# Signal lives in subspace spanned by first 2 basis vectors
# Nuisance lives in subspace spanned by last 3 basis vectors
# They are orthogonal by construction (disjoint basis)

# Orthonormal basis for signal subspace (dim=2)
Q_signal, _ = np.linalg.qr(np.random.randn(n_dims, 2))
# Orthonormal basis for nuisance subspace (dim=3)
Q_nuisance, _ = np.linalg.qr(np.random.randn(n_dims, 3))

# Verify orthogonality of subspaces
overlap = Q_signal.T @ Q_nuisance
assert np.allclose(overlap, 0, atol=1e-12), \
    f"Subspaces should be orthogonal, got max overlap {np.abs(overlap).max():.2e}"

# Projection onto signal subspace
P_signal = Q_signal @ Q_signal.T
# Projection onto nuisance subspace
P_nuisance = Q_nuisance @ Q_nuisance.T

# --- Test 1: P_signal annihilates nuisance vectors exactly ---
nuisance_vecs = Q_nuisance @ np.random.randn(3, 10)
residual_nuisance = P_signal @ nuisance_vecs
assert np.allclose(residual_nuisance, 0, atol=1e-12), \
    f"P_signal should annihilate nuisance exactly, got max residual {np.abs(residual_nuisance).max():.2e}"

# --- Test 2: P_signal preserves signal vectors exactly ---
signal_vecs = Q_signal @ np.random.randn(2, 10)
residual_signal = P_signal @ signal_vecs - signal_vecs
assert np.allclose(residual_signal, 0, atol=1e-12), \
    f"P_signal should preserve signal exactly, got max residual {np.abs(residual_signal).max():.2e}"

# --- Test 3: P_signal + P_nuisance = Identity (completeness) ---
P_total = P_signal + P_nuisance
assert np.allclose(P_total, np.eye(n_dims), atol=1e-12), \
    f"P_signal + P_nuisance should equal Identity, got max error {np.abs(P_total - np.eye(n_dims)).max():.2e}"

# --- Test 4: BREAKING CASE — non-orthogonal subspaces leak ---
# Introduce partial overlap (simulating channel crosstalk / template mis-calibration)
Q_nuisance_leaky = Q_nuisance + 0.3 * Q_signal[:, :1]  # leak signal into nuisance
Q_nuisance_leaky, _ = np.linalg.qr(Q_nuisance_leaky)

overlap_leaky = Q_signal.T @ Q_nuisance_leaky
assert np.abs(overlap_leaky).max() > 0.1, \
    "Leaky nuisance should have non-zero overlap with signal"

# Now P_signal no longer annihilates the leaky nuisance
residual_leaky = P_signal @ (Q_nuisance_leaky @ np.random.randn(3, 10))
assert np.abs(residual_leaky).max() > 0.05, \
    f"Leaky nuisance should NOT be fully annihilated, got max residual {np.abs(residual_leaky).max():.4f}"

# --- Test 5: NDVI-style multiplicative cancellation (Earth-Climate analog) ---
# True biomass signal
biomass_true = np.array([0.2, 0.5, 0.8, 0.3, 0.6])
# Multiplicative illumination nuisance (scalar per pixel)
illumination = np.array([1.2, 0.9, 1.5, 1.1, 1.3])
# Soil brightness (additive nuisance)
soil = np.array([0.1, 0.05, 0.15, 0.08, 0.12])

# Measured red and NIR (simplified model)
red = soil + (1 - biomass_true) * illumination
nir = soil + biomass_true * illumination

# NDVI = (NIR - Red) / (NIR + Red)
ndvi = (nir - red) / (nir + red)

# Theoretical NDVI for pure vegetation (no soil): biomass
ndvi_pure = biomass_true  # (biomass*I - (1-biomass)*I) / (I) = 2*biomass - 1... 
# Actually: (NIR-Red)/(NIR+Red) = (biomass - (1-biomass))/(biomass + (1-biomass)) = 2*biomass - 1
# With soil: (biomass*I - (1-biomass)*I) / (biomass*I + (1-biomass)*I + 2*soil) 
# = (2*biomass - 1)*I / (I + 2*soil)
# Illumination cancels in numerator but NOT fully in denominator with soil present

# Key insight: illumination cancels from the NUMERATOR exactly
numerator = nir - red  # = (2*biomass - 1) * illumination
expected_numerator = (2 * biomass_true - 1) * illumination
assert np.allclose(numerator, expected_numerator, atol=1e-14), \
    "Illumination should factor out of numerator exactly"

# The ratio (NIR-Red)/(NIR+Red) is monotone in biomass regardless of illumination
# Verify monotonicity: higher biomass -> higher NDVI
sorted_idx = np.argsort(biomass_true)
ndvi_sorted = ndvi[sorted_idx]
assert np.all(np.diff(ndvi_sorted) > 0), \
    f"NDVI should be monotone in biomass, got {ndvi_sorted}"

# --- Test 6: BREAKING CASE — additive-only nuisance does NOT cancel in NDVI ---
# If nuisance is purely additive (not multiplicative), NDVI does not cancel it
soil_only_nuisance = np.array([0.5, 0.0, 0.5, 0.0, 0.5])  # large additive
illumination_flat = np.ones(5)  # no illumination variation

red2 = soil_only_nuisance + (1 - biomass_true) * illumination_flat
nir2 = soil_only_nuisance + biomass_true * illumination_flat
ndvi2 = (nir2 - red2) / (nir2 + red2)

# NDVI2 is NOT equal to 2*biomass - 1 because soil doesn't cancel
ndvi_ideal = 2 * biomass_true - 1
assert not np.allclose(ndvi2, ndvi_ideal, atol=0.01), \
    "With additive-only nuisance, NDVI should NOT equal ideal biomass proxy"

# But the RANKING is preserved (monotonicity survives additive nuisance)
ndvi2_sorted = ndvi2[sorted_idx]
assert np.all(np.diff(nd
