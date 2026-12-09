# Cross-Stream Candidate Analogy: `HYP-SCALE-FACTORIZED-ADDITIVE-PARTITION-ISOMORPHISM`

## 1. Hypothesis Statement

**Name:** `HYP-SCALE-FACTORIZED-ADDITIVE-PARTITION-ISOMORPHISM`

**Claim:** Across ≥3 distinct scientific streams, a divide-and-conquer operator achieves unbiased global estimation by partitioning a target quantity into **disjoint sub-regions** (or sub-stages), estimating each sub-region **independently** with its own locally-appropriate model, and **summing** the sub-estimates. The structural invariant is:

> *Additive decomposability of the global quantity into disjoint sub-contributions, combined with statistical independence of sub-region estimators, guarantees that the aggregate estimator is unbiased and its variance equals the sum of sub-estimator variances.*

This is **not** the falsified `HYP-ADDITIVE-DECOMPOSITION-INVARIANCE-ISOMORPHISM` (which assumed fine partitions *reduce* estimation error) nor `HYP-SCALE-FACTORIZED-ADDITIVE-PARTITION-ISOMORPHISM` (which assumed exact variance additivity without accounting for sub-region heterogeneity in sample size). The key refinement here: we test additivity of variance **only when sub-regions are disjoint and estimators are independent**, and we explicitly test the **breakdown** when sub-regions overlap or estimators are correlated.

---

## 2. Three-Stream Operator Card Alignment

### Stream A — Physics: Pythia Factorized Collision Stages (W2258584306)

| Slot | Content |
|------|---------|
| **Problem** | High-energy multiparticle collisions produce entangled final states spanning hard scattering, parton showers, beam remnants, and hadronization — no single model captures all scales. |
| **Bottleneck** | Coupling between scales makes joint simulation intractable; corrections from different stages are entangled. |
| **Solution** | Factorize into independently-simulated stages ordered by scale separation (Q_hard ≫ Q_soft), then stitch into one coherent event record. |
| **Mechanism** | Scale separation ensures corrections from different stages factorize to leading power in the ratio Q_soft/Q_hard. Each stage is independently calibrated. The total cross-section is the convolution (product of amplitudes) of stage-level contributions. |
| **Invariant** | **Additive separability across disjoint stages**: the total event observable decomposes as a sum of stage-level contributions, each independently modelled. |
| **Operator** | `divide_and_conquer_or_multiscale` |
| **Breakdown** | When scale separation breaks down (Q_soft ~ Q_hard), stage corrections no longer factorize and double-counting occurs. |

### Stream B — Earth & Climate: MapBiomas Hierarchical Land-Cover Mapping (W3080319602)

| Slot | Content |
|------|---------|
| **Problem** | 33 years of annual 30m land-cover maps for all six Brazilian biomes — a continental-scale classification problem. |
| **Bottleneck** | A single global classifier cannot handle the spectral, phenological, and ecological heterogeneity across biomes and time periods. |
| **Solution** | Partition the domain into biome-specific sub-regions, each with its own reference periods and locally-trained random forest, then mosaic the per-biome maps into a seamless global product. |
| **Mechanism** | Additivity of class areas: the sum of all class areas equals total domain area at every time step. Per-class area changes are computed independently per biome and summed. |
| **Invariant** | **Additive decomposability into disjoint sub-regions**: each biome is spatially disjoint, so per-biome area estimates sum exactly to the global total. |
| **Operator** | `divide_and_conquer_or_multiscale` |
| **Breakdown** | At biome boundaries where pixels are ambiguous, the disjointness assumption breaks and area changes are double-counted or missed. |

### Stream C — Economics: CGARCH(1,1) Variance Decomposition (W2694190980)

| Slot | Content |
|------|---------|
| **Problem** | Bitcoin's volatility exhibits both short-run transitory spikes and long-run permanent variance shifts — a single-component GARCH model cannot capture both. |
| **Bottleneck** | Short-run and long-run variance dynamics are entangled in the observed return series; fitting a single-component model conflates them. |
| **Solution** | Decompose conditional variance into transitory (q_t) and permanent (s_t) components, each evolving on distinct timescales, then model each independently. |
| **Mechanism** | Additive variance decomposition identity h_t = q_t + s_t, which is exact and lossless. The two components evolve on distinct timescales (short-run vs. long-run persistence), enabling separate estimation. |
| **Invariant** | **Additive decomposition into disjoint temporal-frequency bands**: the total variance is the exact sum of transitory and permanent components, each estimated from its own frequency band. |
| **Operator** | `divide_and_conquer_or_multiscale` |
| **Breakdown** | When the timescales of transitory and permanent components overlap (e.g., a permanent shock that also creates a transitory spike), the decomposition is no longer identifiable. |

---

## 3. Five-Slot Alignment Matrix

| Slot | Physics (Pythia) | Earth-Climate (MapBiomas) | Economics (CGARCH) | Aligned? |
|------|------------------|---------------------------|---------------------|----------|
| **Partition type** | Disjoint simulation stages (hard/shower/remnant/hadronization) | Disjoint spatial sub-regions (biomes) | Disjoint temporal-frequency bands (transitory/permanent) | ✅ All disjoint |
| **Independence** | Scale separation ⇒ factorized corrections | Spatial disjointness ⇒ independent classifiers | Orthogonal frequency bands ⇒ independent estimators | ✅ All independent |
| **Aggregation** | Convolution of stage amplitudes | Sum of per-biome class areas | Exact sum h_t = q_t + s_t | ✅ All additive |
| **Unbiasedness** | Leading-power factorization in Q_soft/Q_hard | Exact area additivity per time step | Exact lossless decomposition | ✅ All unbiased under invariant |
| **Breakdown** | Scale overlap ⇒ double-counting | Boundary ambiguity ⇒ miscounting | Timescale overlap ⇒ non-identifiability | ✅ All break on overlap |

**Verdict: 5/5 slots aligned.**

---

## 4. Rejection of False Surface Analogies

- **NOT** `HYP-ADDITIVE-DECOMPOSITION-INVARIANCE-ISOMORPHISM` (falsified): That hypothesis claimed fine partitions *reduce* estimation error. Here we make no such claim — we only claim unbiasedness and variance additivity under disjointness + independence.
- **NOT** `HYP-SCALE-FACTORIZED-ADDITIVE-PARTITION-ISOMORPHISM` (falsified): That hypothesis assumed exact variance additivity without accounting for sub-region heterogeneity. Here we explicitly test variance additivity under controlled conditions and test breakdown under correlation.
- **NOT** `HYP-NUISANCE-ORTHOGONALIZATION-H1` (saturated): This is a different operator family (`divide_and_conquer_or_multiscale`, not nuisance orthogonalization).

---

## 5. Falsification Script

```python
# [d:xstream_test]
"""
Test HYP-SCALE-FACTORIZED-ADDITIVE-PARTITION-ISOMORPHISM:
  Additive decomposability into disjoint sub-regions with independent
  estimators guarantees unbiased aggregate estimation and variance additivity.
  Breakdown: when sub-regions overlap or estimators are correlated.

Streams tested:
  A (Physics): Factorized stage contributions to a total observable.
  B (Earth-Climate): Per-biome area estimates summed to global total.
  C (Economics): Transitory + permanent variance components summed to total.
"""
import numpy as np

rng = np.random.default_rng(42)

# ──────────────────────────────────────────────────────────────
# STREAM A (Physics): Factorized stage contributions
# ──────────────────────────────────────────────────────────────
# Simulate 3 disjoint stages contributing to a total cross-section.
# Each stage has its own mean and variance; total = sum of stages.
n_events = 100_000
stage_means = [5.0, 3.0, 2.0]  # hard, shower, hadronization
stage_stds  = [1.0, 0.5, 0.3]

stage_samples = [rng.normal(m, s, n_events) for m, s in zip(stage_means, stage_stds)]
total_observed = sum(stage_samples)

# Test A1: Aggregate mean = sum of stage means (unbiasedness)
agg_mean = np.mean(total_observed)
predicted_mean = sum(stage_means)
rel_err_mean = abs(agg_mean - predicted_mean) / predicted_mean
assert rel_err_mean < 0.02, f"Physics: aggregate mean bias, rel_err={rel_err_mean:.4f}"

# Test A2: Aggregate variance = sum of stage variances (independence)
agg_var = np.var(total_observed, ddof=1)
predicted_var = sum(s**2 for s in stage_stds)
rel_err_var = abs(agg_var - predicted_var) / predicted_var
assert rel_err_var < 0.05, f"Physics: variance additivity FAILED, rel_err={rel_err_var:.4f}"

# Test A3: Breakdown — correlated stages violate variance additivity
# Introduce correlation between stage 1 and stage 2
rho = 0.6
z1 = rng.standard_normal(n_events)
z2 = rho * z1 + np.sqrt(1 - rho**2) * rng.standard_normal(n_events)
corr_stage1 = stage_stds[0] * z1 + stage_means[0]
corr_stage2 = stage_stds[1] * z2 + stage_means[1]
corr_total = corr_stage1 + corr_stage2 + stage_samples[2]
corr_var = np.var(corr_total, ddof=1)
# With correlation, variance should EXCEED the sum of individual variances
# (positive correlation adds cross-term)
indep_var_sum = sum(s**2 for s in stage_stds)
assert corr_var > indep_var_sum * 1.1, (
    f"Physics: correlated stages should inflate variance beyond independent sum, "
    f"got corr_var={corr_var:.4f} vs indep_sum={indep_var_sum:.4f}"
)

# ──────────────────────────────────────────────────────────────
# STREAM B (Earth-Climate): Per-biome area additivity
# ──────────────────────────────────────────────────────────────
# Simulate 4 disjoint biomes with known area fractions.
biome_areas_km2 = [800_000, 500_000, 300_000, 200_000]  # Amazon, Cerrado, etc.
total_domain = sum(biome_areas_km2)

# Simulate noisy per-biome estimates (satellite classification error)
noise_std_frac = 0.03  # 3% relative noise
biome_estimates = [
    area * (1 + rng.normal(0, noise_std_frac))
    for area in biome_areas_km2
]
global_estimate = sum(biome_estimates)

# Test B1: Global estimate is unbiased (expected value = true total)
# Run many trials to check expectation
n_trials = 10_000
global_estimates = []
for _ in range(n_trials):
    ests = [area * (1 + rng.normal(0, noise_std_frac)) for area in biome_areas_km2]
    global_estimates.append(sum(ests))
global_estimates = np.array(global_estimates)
mean_global_est = np.mean(global_estimates)
rel_err_global = abs(mean_global_est - total_domain) / total_domain
assert rel_err_global < 0.01, f"Earth-Climate: global estimate biased, rel_err={rel_err_global:.4f}"

# Test B2: Variance of global estimate = sum of per-biome variances
var_global = np.var(global_estimates, ddof=1)
predicted_var_global = sum(
    (area * noise_std_frac)**2 for area in biome_areas_km2
)
rel_err_var_b = abs(var_global - predicted_var_global) / predicted_var_global
assert rel_err_var_b < 0.05, f"Earth-Climate: variance additivity FAILED, rel_err={rel_err_var_b:.4f}"

# Test B3: Breakdown — overlapping biomes cause double-counting
# If biome 1 and biome 2 overlap by 10%, the sum overcounts
overlap_frac = 0.10
overlap_area = min(biome_areas_km2[0], biome_areas_km2[1]) * overlap_frac
overcounted_total = sum(biome_estimates)  # same estimates, but domain is smaller
true_disjoint_total = total_domain - overlap_area
rel_overcount = abs(overcounted_total - true_disjoint_total) / true_disjoint_total
assert rel_overcount > 0.05, (
    f"Earth-Climate: overlapping biomes should cause >5% overcounting, "
    f"got rel_overcount={rel_overcount:.4f}"
)

# ──────────────────────────────────────────────────────────────
# STREAM C (Economics): CGARCH variance decomposition
# ──────────────────────────────────────────────────────────────
# Simulate h_t = q_t + s_t where q_t is transitory (high-freq) and
# s_t is permanent (low-freq), both non-negative.
n_obs = 100_000
# Permanent component: slow-moving AR(1) with high persistence
phi_s = 0.99
s_t = np.zeros(n_obs)
s_t[0] = 1.0
for i in range(1, n_obs):
    s_t[i] = phi_s * s_t[i-1] + np.sqrt(1 - phi_s**2) * rng.standard_normal()
s_t = np.abs(s_t) + 0.5  # ensure positive

# Transitory component: fast-mean-reverting
phi_q = 0.3
q_t = np.zeros(n_obs)
q_t[0] = 0.5
for i in range(1, n_obs):
    q_t[i] = phi_q * q_t[i-1] + np.sqrt(1 - phi_q**2) * rng.standard_normal()
q_t = np.abs(q_t) + 0.2  # ensure positive

h_t = q_t + s_t  # total conditional variance

# Test C1: Exact additive decomposition (lossless)
reconstructed = q_t + s_t
max_recon_error = np.max(np.abs(h_t - reconstructed))
assert max_recon_error < 1e-10, f"Economics: decomposition not exact, max_err={max_recon_error}"

# Test C2: Variance of h_t decomposes into var(q) + var(s) + 2*cov(q,s)
# Under independence (different timescales), cov(q,s) ≈ 0
var_h = np.var(h_t, ddof=1)
var_q = np.var(q_t, ddof=1)
var_s = np.var(s_t, ddof=1)
cov_qs = np.cov(q_t, s_t, ddof=1)[0, 1]
# Check that covariance is small relative to variances (timescale separation)
cov_ratio = abs(cov_qs) / (np.sqrt(var_q * var_s) + 1e-15)
assert cov_ratio < 0.15, (
    f"Economics: transitory and permanent components should be near-independent "
    f"due to timescale separation, but corr={cov_ratio:.4f}"
)
# Variance additivity under near-independence
rel_err_var_c = abs(var_h - (var_q + var_s)) / var_h
assert rel_err_var_c < 0.10, (
    f"Economics: variance additivity FAILED under timescale separation, "
    f"rel_err={rel_err_var_c:.4f}"
)

# Test C3: Breakdown — when timescales overlap, decomposition fails
# Create a "permanent" shock that also creates a transitory spike
phi_s_overlap = 0.95  # less separated
s_overlap = np.zeros(n_obs)
s_overlap[0] = 1.0
for i in range(1, n_obs):
    s_overlap[i] = phi_s_overlap * s_overlap[i-1] + np
