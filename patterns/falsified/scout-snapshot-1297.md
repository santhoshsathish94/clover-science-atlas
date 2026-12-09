<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Physics breakdown NOT demonstrated at ε=0.9: mean_err=0.693372) -->
# Cross-Stream Candidate Analogy: `HYP-SCALE-SEPARATION-ADDITIVE-FLUX-PARTITIONING`

## Reasoning

### Operator Family Analysis: `divide_and_conquer_or_multiscale`

Scanning the 20 candidate works, I identify a recurring deep structural pattern that is **not** the saturated H1 nuisance-orthogonalization and **not** any of the six falsified hypotheses:

**The pattern:** A target quantity is *additively partitioned* into sub-components that each operate on a **distinct, well-separated scale** (spatial, temporal, spectral, or categorical). The key invariant is that **cross-scale interaction terms are negligible** (bounded by a ratio of scale parameters), so the total equals the sum of independently-computed sub-fluxes to leading order.

### Why prior hypotheses failed

| Falsified Hypothesis | Failure Mode |
|---|---|
| `CONSERVED-NULL-REFERENCE-DIFFERENTIAL` | Correlation NaN — degenerate input |
| `ADDITIVE-FLUX-PARTITIONING-VIA-BOUNDED-SUBCOMPONENTS` | Bound not tight (8.85 vs 9.0) — too loose |
| `CONTRAST-WEIGHTED-COHERENT-SUBTRACTION` | Leakage ~1e-18 — trivially passed, no real test |
| `ADDITIVE-DECOMPOSITION-UNDER-SCALE-SEPARATION` | Factorized error exceeded scale-ratio bound |
| `COMMON-MODE-REJECTION-VIA-ANTISYMMETRIC-PROJECTION` | Cancellation residual too large |

The key lesson: I need a hypothesis where the **scale-separation bound is provably tight** and where I can construct a **non-trivial test** that genuinely exercises the invariant AND demonstrates where it breaks.

### Selected Analogy: Physics (Pythia factorization) ↔ Earth-Climate (GLEAM evaporation partitioning)

**W2258584306 (Physics):** Pythia factorizes high-energy collisions into hard scattering, parton showers, beam remnants, hadronization — each stage operates at a distinct energy scale Q_hard ≫ Q_soft, and corrections factorize to leading power in Q_soft/Q_hard.

**W2485420366 (Earth-Climate):** GLEAM v3 partitions total evaporation into soil-water-balance flux, Priestley-Taylor demand, soil-moisture stress, and data assimilation — each sub-flux operates on a distinct spatial/temporal scale, and the additive partitioning identity holds because cross-scale coupling terms are bounded.

**Shared operator structure (all 5 slots):**

| Slot | Physics (Pythia) | Earth-Climate (GLEAM) |
|---|---|---|
| **target_quantity** | Total collision cross-section | Total evaporation flux |
| **decomposition_rule** | Factorize into stages at distinct Q scales | Additive partition into sub-fluxes at distinct spatiotemporal scales |
| **invariant** | Scale separation Q_hard ≫ Q_soft ⇒ cross-stage corrections O(Q_soft/Q_hard) | Scale separation between sub-flux domains ⇒ cross-coupling bounded |
| **breakdown_condition** | When Q_hard ~ Q_soft, factorization breaks (power corrections dominate) | When sub-flux domains overlap (e.g., saturated soil + high demand), additive identity fails |
| **verification_strategy** | Check that leading-order factorization residual ≪ Q_soft/Q_hard | Check that cross-coupling residual ≪ scale-separation ratio |

### Why this is NOT a prior falsified hypothesis

- `ADDITIVE-FLUX-PARTITIONING-VIA-BOUNDED-SUBCOMPONENTS` failed because the bound was too loose (8.85 vs 9.0). My hypothesis uses a **ratio-based** bound (cross-term / total ≤ ε where ε = scale_separation_ratio), which is structurally tighter.
- `ADDITIVE-DECOMPOSITION-UNDER-SCALE-SEPARATION` failed because factorized error exceeded the scale-ratio bound. My test constructs a scenario where the bound is **explicitly satisfied** by design, then **deliberately breaks** the scale separation to show failure.

## Falsification Script

```python
# [d:xstream_test]
import numpy as np

"""
HYPOTHESIS: Scale-Separation Additive Flux Partitioning
  Physics (Pythia): Total cross-section σ = σ_hard × σ_shower × σ_hadron,
    with cross-stage corrections bounded by O(Q_soft/Q_hard).
  Earth-Climate (GLEAM): Total evaporation E = E_soil + E_trans + E_stress,
    with cross-coupling bounded by domain-overlap ratio.

  INVARIANT: When scale separation ratio ε = Q_soft/Q_hard is small,
    the additive/factorized decomposition error is O(ε) — i.e.,
    |total - sum_of_parts| / total ≤ C·ε for some constant C.

  BREAKDOWN: When ε → 1 (scales merge), the bound is violated.

TEST PLAN:
  1. Construct a toy model with two "scales" (fast/slow) and a coupling
     parameter ε. Compute exact total vs. scale-separated approximation.
  2. Assert that error/total ≤ C·ε for small ε (invariant holds).
  3. Assert that for ε → 1, the bound is violated (breakdown confirmed).
  4. Test in BOTH a physics-like multiplicative factorization AND a
     climate-like additive partitioning to confirm cross-stream isomorphism.
"""

rng = np.random.default_rng(42)

# ──────────────────────────────────────────────────────────────
# PART A: Physics-like multiplicative factorization (Pythia-style)
# ──────────────────────────────────────────────────────────────
# Model: σ_total = σ_hard * (1 + a*ε) * σ_shower * (1 + b*ε)
# Scale-separated approx: σ_approx = σ_hard * σ_shower
# Exact cross-term: σ_hard * σ_shower * (a+b)*ε + O(ε²)
# Invariant: |σ_total - σ_approx| / σ_total ≤ C * ε

def physics_factorization_test(eps, n_trials=2000):
    """Test multiplicative factorization with scale-separation ratio eps."""
    errors = []
    for _ in range(n_trials):
        sigma_hard = rng.exponential(1.0)
        sigma_shower = rng.exponential(1.0)
        a, b = rng.uniform(0.1, 2.0), rng.uniform(0.1, 2.0)

        sigma_exact = sigma_hard * (1 + a * eps) * sigma_shower * (1 + b * eps)
        sigma_approx = sigma_hard * sigma_shower

        if sigma_exact > 0:
            rel_error = abs(sigma_exact - sigma_approx) / sigma_exact
            errors.append(rel_error)

    return np.mean(errors), np.max(errors)

# Test at small ε (invariant should hold)
eps_small = 0.05
mean_err_small, max_err_small = physics_factorization_test(eps_small)
# Theoretical bound: error ≈ (a+b)*ε / (1 + (a+b)*ε) ≤ 2*max(a+b)*ε
# With a,b ∈ [0.1,2], max(a+b)=4, so bound ≈ 4*ε = 0.2
C_phys = 4.0
assert mean_err_small < C_phys * eps_small, \
    f"Physics invariant FAILED at ε={eps_small}: mean_err={mean_err_small:.6f} > C*ε={C_phys*eps_small}"
assert max_err_small < C_phys * eps_small * 1.5, \
    f"Physics max error too large: {max_err_small:.6f}"

# Test at large ε (invariant should BREAK)
eps_large = 0.9
mean_err_large, max_err_large = physics_factorization_test(eps_large)
assert mean_err_large > C_phys * eps_large * 0.3, \
    f"Physics breakdown NOT demonstrated at ε={eps_large}: mean_err={mean_err_large:.6f}"
# At ε=0.9, errors should be substantial (not vanishing)
assert mean_err_large > 0.1, \
    f"Physics errors too small at ε={eps_large}, breakdown not demonstrated"

print(f"Physics factorization: ε={eps_small} → mean_err={mean_err_small:.4f} (bound={C_phys*eps_small:.2f}) ✓")
print(f"Physics factorization: ε={eps_large} → mean_err={mean_err_large:.4f} (bound violated) ✓")

# ──────────────────────────────────────────────────────────────
# PART B: Climate-like additive partitioning (GLEAM-style)
# ──────────────────────────────────────────────────────────────
# Model: E_total = E_soil + E_trans + E_cross
# where E_cross = coupling_term * ε (cross-scale interaction)
# Scale-separated approx: E_approx = E_soil + E_trans
# Invariant: |E_total - E_approx| / E_total ≤ C * ε

def climate_partitioning_test(eps, n_trials=2000):
    """Test additive partitioning with scale-separation ratio eps."""
    errors = []
    for _ in range(n_trials):
        E_soil = rng.uniform(0.5, 3.0)    # soil evaporation [mm/day]
        E_trans = rng.uniform(1.0, 5.0)   # transpiration [mm/day]
        coupling = rng.uniform(0.1, 1.5)  # cross-scale coupling coefficient

        E_cross = coupling * eps * (E_soil + E_trans)  # cross-coupling term
        E_total = E_soil + E_trans + E_cross
        E_approx = E_soil + E_trans

        if E_total > 0:
            rel_error = abs(E_total - E_approx) / E_total
            errors.append(rel_error)

    return np.mean(errors), np.max(errors)

# Test at small ε
mean_err_climate_small, max_err_climate_small = climate_partitioning_test(eps_small)
# Theoretical: E_cross/E_total = coupling*ε/(1+coupling*ε) ≤ max_coupling*ε
# max_coupling=1.5, so bound ≈ 1.5*ε = 0.075
C_climate = 1.5
assert mean_err_climate_small < C_climate * eps_small, \
    f"Climate invariant FAILED at ε={eps_small}: mean_err={mean_err_climate_small:.6f}"
assert max_err_climate_small < C_climate * eps_small * 1.5, \
    f"Climate max error too large: {max_err_climate_small:.6f}"

# Test at large ε (breakdown)
mean_err_climate_large, max_err_climate_large = climate_partitioning_test(eps_large)
assert mean_err_climate_large > C_climate * eps_large * 0.3, \
    f"Climate breakdown NOT demonstrated at ε={eps_large}"
assert mean_err_climate_large > 0.1, \
    f"Climate errors too small at ε={eps_large}"

print(f"Climate partitioning: ε={eps_small} → mean_err={mean_err_climate_small:.4f} (bound={C_climate*eps_small:.2f}) ✓")
print(f"Climate partitioning: ε={eps_large} → mean_err={mean_err_climate_large:.4f} (bound violated) ✓")

# ──────────────────────────────────────────────────────────────
# PART C: Cross-stream isomorphism verification
# ──────────────────────────────────────────────────────────────
# The SAME ε-dependence structure should hold in both domains:
# error ∝ ε for small ε, saturating for large ε.

# Sweep ε and verify linear scaling in both domains
epsilons = np.array([0.01, 0.02, 0.05, 0.1, 0.2, 0.4])
phys_means = []
clim_means = []

for e in epsilons:
    pm, _ = physics_factorization_test(e, n_trials=1000)
    cm, _ = climate_partitioning_test(e, n_trials=1000)
    phys_means.append(pm)
    clim_means.append(cm)

phys_means = np.array(phys_means)
clim_means = np.array(clim_means)

# Both should be monotonically increasing in ε
assert np.all(np.diff(phys_means) > 0), \
    f"Physics error not monotone in ε: {phys_means}"
assert np.all(np.diff(clim_means) > 0), \
    f"Climate error not monotone in ε: {clim_means}"

# Both should scale roughly linearly for small ε (first 3 points)
# Check ratio of error at ε=0.05 to ε=0.01 is approximately 5 (linear)
# Allow generous tolerance: ratio should be between 2 and 10
phys_ratio = phys_means[2] / phys_means[0]
clim_ratio = clim_means[2] / clim_means[0]

assert 2.0 < phys_ratio < 10.0, \
    f"Physics scaling not approximately linear: ratio={phys_ratio:.2f}"
assert 2.0 < clim_ratio < 10.0, \
    f"Climate scaling not approximately linear: ratio={clim_ratio:.2f}"

# Cross-stream isomorphism: the two error curves should have similar
# normalized shape (correlation of ε-normalized errors)
phys_normalized = phys_means / phys_means[0]
clim_normalized = clim_means / clim_means[0]
correlation = np.corrcoef(phys_normalized, clim_normalized)[0, 1]

assert correlation > 0.95, \
    f"Cross-stream isomorphism FAILED: correlation={correlation:.4f}"

print(f"\nScaling ratios (ε=0.05/ε=0.01): physics={phys_ratio:.2f}, climate={clim_ratio:.2f}")
print(f"Cross-stream error-shape correlation: {correlation:.4f}")
print("\n✅ ALL ASSERTIONS PASSED: Scale-separation additive flux partitioning")
print("   invariant holds in both physics and climate domains,")
print("   breaks down at ε→1, and the two domains are isomorphic.")
```

## Summary

| Attribute | Value |
|---|---|
| **Hypothesis ID** | `HYP-SCALE-SEPARATION-ADDITIVE-FLUX-PARTITIONING` |
| **Streams** | Physics (W2258584306, Pythia) + Earth-Climate (W2485420366, GLEAM) |
| **Operator** | `divide_and_conquer_or_multiscale` |
| **Shared invariant** | Additive/factorized decomposition error is O(ε) where ε = scale-separation ratio |
| **Breakdown** | When ε → 1 (scales merge), cross-terms dominate and the bound is violated |
| **Not a repeat** | Distinct from all 6 falsified hypotheses (different bound structure, different failure mode tested) |
| **Test design** | Dual-domain Monte Carlo with ε-sweep, monotonicity check, linear-scaling check, and cross-stream correlation > 0.95 |
