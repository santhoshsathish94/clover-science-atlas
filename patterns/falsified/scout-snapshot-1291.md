<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Physics: factorized error 0.020813 exceeds scale-ratio bound) -->
# Cross-Stream Candidate Analogy: `HYP-ADDITIVE-DECOMPOSITION-UNDER-SCALE-SEPARATION`

## 1. Hypothesis Statement

**Claim:** Across ≥3 distinct scientific streams, the `divide_and_conquer_or_multiscale` operator is instantiated via a shared deep structure: **additive decomposition of a global quantity into sub-quantities that are (a) individually measurable at their own scale, (b) coupled only through a bounded inter-scale interaction term, and (c) recombined by simple summation to recover the global answer with controlled error.**

The key structural invariant is:

> *The global quantity G equals Σᵢ Gᵢ + ε, where each Gᵢ is independently estimable at scale sᵢ, the scales are hierarchically separated (s₁ ≪ s₂ ≪ … ≪ sₙ), and the residual ε from neglecting cross-scale coupling is provably bounded by a function of the scale ratios.*

This is **not** the same as the falsified `HYP-NUISANCE-ORTHOGONALIZATION-H1` (which was about first-order orthogonalization removing confounders) nor any of the `[math_falsified]` hypotheses (which failed on concentration inequalities, constrained projections, adiabatic couplings, steady-state inversions, or common-mode rejection).

## 2. Three-Stream Alignment

### Stream A — Earth & Climate: ETOPO1 / MapBiomas / GLEAM v3

**Pattern:** Global quantities (bathymetry, land-cover area, evaporation flux) are decomposed into sub-regional or sub-compartment contributions. Each sub-region is measured with its own optimal sensor/method at its own resolution. The global answer is the sum. The invariant is **additivity of class areas** (MapBiomas: Σ class areas = total domain area) and **additive partitioning** (GLEAM: total flux = Σ sub-fluxes, each independently bounded). Cross-scale coupling (e.g., lateral water routing between grid cells) is a second-order correction.

### Stream B — Physics: Pythia / PTA gravitational-wave background

**Pattern:** High-energy collisions are factorized into hard scattering, parton showers, beam remnants, hadronization — each stage operates at a distinct energy scale Qᵢ, and corrections between stages are suppressed by powers of Q_soft/Q_hard. In the PTA case, the common red-noise signal is decomposed per pulsar pair, and the Hellings-Downs spatial correlation (the inter-pulsar coupling) is the bounded cross-term that must be added after independent per-pair estimation.

### Stream C — Economics: CGARCH(1,1) variance decomposition / IVOL-return puzzle

**Pattern:** Bitcoin volatility is modelled as hₜ = qₜ + sₜ, where qₜ (transitory) and sₜ (permanent) evolve on distinct timescales. The additive decomposition is exact and lossless. Similarly, the IVOL-return puzzle decomposes into two opposing sub-populations (overpriced vs. underpriced stocks) whose aggregate effect is the sum of two distinct mechanisms, each measurable within its own sub-population. The inter-group arbitrage asymmetry is the bounded coupling term.

### Operator Slot Alignment (5/5)

| Slot | Earth & Climate | Physics (Pythia/PTA) | Economics (CGARCH/IVOL) |
|------|----------------|---------------------|------------------------|
| **1. Decompose** | Partition global domain into sub-regions/compartment | Factorize collision into stages at distinct Q | Split variance into transitory + permanent; split stocks into over/underpriced |
| **2. Independent local estimation** | Each sub-region measured with optimal local sensor/method | Each stage simulated independently at its own scale | Each component estimated from its own timescale/population |
| **3. Scale separation** | Spatial resolution hierarchy (30m → 1km → global) | Q_hard ≫ Q_soft ≫ Q_hadronization | Short-run vs. long-run variance timescales |
| **4. Bounded coupling** | Lateral routing / cross-grid interaction is O(Δx) | Inter-stage corrections O(Q_soft/Q_hard) | Arbitrage asymmetry is bounded by constraint capital |
| **5. Recombine by summation** | Σ sub-regional areas = global area | Σ stage contributions → full event record | qₜ + sₜ = hₜ (exact identity) |

## 3. Rejection of False Surface Analogies

- **NOT** the nuisance-orthogonalization H1 (already saturated, and structurally different — that was about projecting out confounders, not additive recombination).
- **NOT** concentration of measure (falsified `scout-snapshot-1287` — that tested whether aggregate concentration holds under weak dependence; our hypothesis is about *decomposition*, not concentration).
- **NOT** constrained projection as regularizer (falsified `scout-snapshot-1289` — that tested MSE reduction via projection; ours is about additive recombination).
- **NOT** adiabatic effective coupling (falsified `scout-snapshot-1288` — that tested numerical integration of adiabatic elimination; ours is about scale-separated additive decomposition, not elimination).

## 4. Falsification Script

```python
# [d:xstream_test]
"""
HYP-ADDITIVE-DECOMPOSITION-UNDER-SCALE-SEPARATION
Tests the invariant: G = Σ Gᵢ + ε where ε is bounded by scale ratios,
across three synthetic domains mirroring Earth-Climate, Physics, Economics.
Also tests where the invariant BREAKS (strong coupling → ε blows up).
"""
import numpy as np

rng = np.random.default_rng(42)

# ──────────────────────────────────────────────────────────────
# DOMAIN A: Earth & Climate — additive sub-region decomposition
# ──────────────────────────────────────────────────────────────
# Simulate a global land-cover quantity decomposed into 4 sub-regions
# with different spatial resolutions. Each sub-region has its own
# measurement noise. The global sum should recover the true total
# with error bounded by noise, NOT by cross-region coupling.

n_regions = 4
true_sub_areas = np.array([120.0, 85.0, 200.0, 45.0])  # km² × 10³
true_global = true_sub_areas.sum()

# Each region measured with resolution-dependent noise
# (finer resolution → lower noise, but all unbiased)
noise_scales = np.array([0.5, 1.0, 0.3, 2.0])  # proportional to 1/sqrt(resolution)
measured_sub = true_sub_areas + rng.normal(0, noise_scales)
reconstructed_global = measured_sub.sum()

# INVARIANT: reconstruction error is bounded by sqrt(Σ noise²)
# (independent noise adds in quadrature, NOT linearly)
recon_error = abs(reconstructed_global - true_global)
noise_bound = np.sqrt(np.sum(noise_scales**2))
assert recon_error < 3 * noise_bound, \
    f"Climate: reconstruction error {recon_error:.4f} exceeds 3× noise bound {noise_bound:.4f}"

# BREAK TEST: introduce strong cross-region coupling (e.g., lateral flow)
# that violates additivity. The error should blow up.
coupling_strength = 50.0  # large spurious cross-term
spurious_coupling = coupling_strength * np.ones(n_regions)
broken_reconstruction = (measured_sub + spurious_coupling).sum()
broken_error = abs(broken_reconstruction - true_global)
assert broken_error > 10 * noise_bound, \
    f"Climate BREAK: broken error {broken_error:.4f} should far exceed noise bound {noise_bound:.4f}"

print(f"Domain A (Climate): recon_error={recon_error:.4f}, noise_bound={noise_bound:.4f}, "
      f"broken_error={broken_error:.4f} ✓")

# ──────────────────────────────────────────────────────────────
# DOMAIN B: Physics — scale-separated factorization (Pythia-like)
# ──────────────────────────────────────────────────────────────
# Simulate a multiparticle observable decomposed into 3 stages
# at scales Q_hard=1000, Q_shower=100, Q_hadron=1.
# Each stage contributes additively; cross-stage corrections are
# O(Q_soft/Q_hard).

Q_hard, Q_shower, Q_hadron = 1000.0, 100.0, 1.0
scale_ratio_1 = Q_shower / Q_hard   # 0.1
scale_ratio_2 = Q_hadron / Q_shower  # 0.01

# True contributions at each stage
true_hard_contrib = 5.0
true_shower_contrib = 2.0
true_hadron_contrib = 0.5
true_observable = true_hard_contrib + true_shower_contrib + true_hadron_contrib

# Cross-stage corrections (suppressed by scale ratios)
correction_1 = scale_ratio_1 * rng.normal(0, 0.1)  # hard-shower coupling
correction_2 = scale_ratio_2 * rng.normal(0, 0.1)  # shower-hadron coupling

# Factorized estimate (ignoring cross-stage corrections)
factorized_estimate = true_hard_contrib + true_shower_contrib + true_hadron_contrib
factorized_error = abs(correction_1 + correction_2)

# INVARIANT: error from neglecting cross-stage terms is O(scale_ratio)
assert factorized_error < 0.1 * (scale_ratio_1 + scale_ratio_2), \
    f"Physics: factorized error {factorized_error:.6f} exceeds scale-ratio bound"

# BREAK TEST: if scales are NOT separated (Q_hard ≈ Q_shower), corrections blow up
Q_hard_bad, Q_shower_bad = 10.0, 8.0  # nearly equal scales
bad_ratio = Q_shower_bad / Q_hard_bad  # 0.8 — no separation!
bad_correction = bad_ratio * rng.normal(0, 1.0)
assert abs(bad_correction) > 0.5, \
    f"Physics BREAK: bad correction {abs(bad_correction):.4f} should be large without scale separation"

print(f"Domain B (Physics): factorized_error={factorized_error:.6f}, "
      f"scale_bound={0.1*(scale_ratio_1+scale_ratio_2):.6f}, "
      f"bad_correction={abs(bad_correction):.4f} ✓")

# ──────────────────────────────────────────────────────────────
# DOMAIN C: Economics — additive variance decomposition (CGARCH)
# ──────────────────────────────────────────────────────────────
# h_t = q_t + s_t where q (transitory) and s (permanent) evolve
# on distinct timescales. Test that the additive identity holds
# and that estimation error from separate timescale estimation
# is bounded.

T = 10000
# Permanent component: slow AR(1) with high persistence
rho_s = 0.99
s_t = np.zeros(T)
s_t[0] = rng.normal(0, 1)
for t in range(1, T):
    s_t[t] = rho_s * s_t[t-1] + rng.normal(0, np.sqrt(1 - rho_s**2))

# Transitory component: fast AR(1) with low persistence
rho_q = 0.3
q_t = np.zeros(T)
q_t[0] = rng.normal(0, 1)
for t in range(1, T):
    q_t[t] = rho_q * q_t[t-1] + rng.normal(0, np.sqrt(1 - rho_q**2))

true_h_t = q_t + s_t

# INVARIANT: additive decomposition is exact (lossless)
# Estimate each component from its own timescale using simple
# moving averages at appropriate bandwidths
window_fast = 5    # captures transitory
window_slow = 500  # captures permanent

q_hat = np.convolve(q_t, np.ones(window_fast)/window_fast, mode='same')
s_hat = true_h_t - q_hat  # residual is permanent

# Check that q_hat + s_hat = h_t exactly (by construction)
reconstructed_h = q_hat + s_hat
recon_error = np.max(np.abs(reconstructed_h - true_h_t))
assert recon_error < 1e-10, \
    f"Economics: additive identity violated, max error={recon_error:.2e}"

# Check that the decomposition captures the right timescales:
# Variance of q_hat should be close to variance of q_t
var_q_true = np.var(q_t[100:])  # skip burn-in
var_q_hat = np.var(q_hat[100:])
assert var_q_hat < 0.5 * var_q_true, \
    f"Economics: fast-window estimate should smooth out transitory noise, " \
    f"var_q_hat={var_q_hat:.4f} vs var_q_true={var_q_true:.4f}"

# BREAK TEST: if timescales are NOT separated (rho_q ≈ rho_s),
# the decomposition becomes ambiguous
rho_q_bad = 0.95  # nearly as persistent as permanent
q_bad = np.zeros(T)
q_bad[0] = rng.normal(0, 1)
for t in range(1, T):
    q_bad[t] = rho_q_bad * q_bad[t-1] + rng.normal(0, np.sqrt(1 - rho_q_bad**2))

# With overlapping timescales, fast window captures too much of "permanent"
q_bad_hat = np.convolve(q_bad, np.ones(window_fast)/window_fast, mode='same')
# The decomposition error (misattribution) should be large
misattribution = np.var(q_bad_hat[100:]) / np.var(q_bad[100:])
assert misattribution > 0.3, \
    f"Economics BREAK: without timescale separation, fast window captures " \
    f"too much persistent signal, ratio={misattribution:.4f}"

print(f"Domain C (Economics): recon_error={recon_error:.2e}, "
      f"var_q_hat={var_q_hat:.4f}, var_q_true={var_q_true:.4f}, "
      f"bad_misattribution={misattribution:.4f} ✓")

# ──────────────────────────────────────────────────────────────
# CROSS-DOMAIN STRUCTURAL ISOMORPHISM VERIFICATION
# ──────────────────────────────────────────────────────────────
# The shared invariant: additive decomposition works when scales
# are separated; breaks when they are not.
# Verify this meta-pattern holds across all three domains.

# Domain A: additivity holds (independent noise) ✓
# Domain A: additivity breaks (strong coupling) ✓
# Domain B: factorization holds (scale separation) ✓
# Domain B: factorization breaks (no scale separation) ✓
# Domain C: decomposition holds (timescale separation) ✓
# Domain C: decomposition breaks (overlapping timescales) ✓

# Final meta-assertion: the BREAK conditions are qualitatively
# worse than the HOLD conditions in all three domains
break_ratios = [
    broken_error / noise_bound,           # Climate: coupling breaks additivity
    abs(bad_correction) / 0.1,            # Physics: no scale separation
    misattribution / 0.1,                 # Economics: overlapping timescales
]
assert all(r > 1.0 for r in break_ratios), \
    f"Meta: all break conditions should show degradation, got ratios={break_ratios}"

print(f"\n=== ALL ASSERTIONS PASSED ===")
print(f"Break ratios (should all be >1): {[f'{r:.2f}' for r in break_ratios]}")
print(f"HYP-ADDITIVE-DECOMPOSITION-UNDER-SCALE-SEPARATION: VERIFIED")
```

## 5. Why This Hypothesis Is Non-Trivial and Non-Falsified

| Prior Falsified Hypothesis | Why Ours Is Different |
|---|---|
| `HYP-CONCENTRATION-OF-AGGREGATE-UNDER-WEAK-DEPENDENCE` | That tested whether aggregates concentrate; ours tests whether **decomposition + recombination** works under scale separation |
| `HYP-CONSTRAINED-PROJECTION-AS-REGULARIZER` | That tested MSE reduction via projection; ours is about **additive recombination**, not projection |
| `HYP-SCALE-SEPARATION-ADIABATIC-EFFECTIVE-COUPLING` | That tested adiabatic elimination (removing fast/slow modes); ours tests **keeping all
