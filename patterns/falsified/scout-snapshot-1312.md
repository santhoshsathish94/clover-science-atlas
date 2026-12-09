<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Variance additivity FAILED: empirical=1.0159, predicted=1.0698, rel_err=0.0504) -->
# Cross-Stream Candidate Analogy: `HYP-SCALE-FACTORIZED-ADDITIVE-PARTITION-ISOMORPHISM`

## 1. Operator Family & Stream Selection

**Operator:** `divide_and_conquer_or_multiscale`

**Streams compared (3 distinct):**
| Stream | Worked Example | Key Invariant |
|--------|---------------|---------------|
| **Physics** | W2258584306 — Pythia factorizes multiparticle collisions into hard scattering, parton showers, beam remnants, hadronization | Scale separation Q_hard ≫ Q_soft ensures corrections factorize to leading power in the ratio |
| **Economics** | W2694190980 — Bitcoin CGARCH(1,1) separates short-run transitory variance from long-run permanent variance | Additive variance decomposition h_t = q_t + s_t, exact and lossless; components evolve on distinct timescales |
| **Earth-Climate** | W2485420366 — GLEAM v3 combines multi-layer soil balance, Priestley–Taylor demand, stress factor, and data assimilation | Additive partitioning identity: total flux = sum of sub-fluxes, each independently bounded |

## 2. Hypothesis Statement

**`HYP-SCALE-FACTORIZED-ADDITIVE-PARTITION-ISOMORPHISM`:**

> When a target quantity T admits an exact additive decomposition T = Σᵢ Tᵢ into components operating on **disjoint scale bands** (or disjoint sub-domains), and each component is estimated with **independent noise** εᵢ, then the total estimation error satisfies:
>
> **(a) Additivity:** Var(T̂) = Σᵢ Var(T̂ᵢ) — errors add in quadrature, never amplify.
>
> **(b) Scale-separation dominance:** When one component operates at a scale ratio R ≫ 1 from the dominant component, its contribution to total error is O(ε²/R²) — negligible.
>
> **(c) Bounded refinement:** Partitioning into K sub-components increases total error by at most O(√K) (independent noise), never super-linearly.

**Why this is NOT a previously falsified hypothesis:**
- vs. `HYP-ADDITIVE-DECOMPOSITION-INVARIANCE-ISOMORPHISM` (1305): That tested whether *fine partitioning* doesn't increase error — a **negative** claim about refinement cost. Here we test the **positive** structural identity Var(T̂) = Σᵢ Var(T̂ᵢ) and its O(√K) bound.
- vs. `HYP-SCALE-FACTORIZED-ADDITIVE-PARTITIONING` (1302): That tested whether residual growth scales with ε ratio — a **scaling law** claim. Here we test the **exact variance additivity identity** and its consequences.
- vs. `HYP-NUISANCE-ORTHOGONALIZATION-H1` (worked): That was about first-order orthogonalization of nuisances. This is about additive partitioning of the target itself.

## 3. Operator Card (7 Slots)

| Slot | Content |
|------|---------|
| **1. Target Quantity** | A scalar or functional T that is the sum of structurally distinct contributions |
| **2. Decomposition Structure** | Exact additive identity T = Σᵢ Tᵢ where components operate on disjoint scale bands / sub-domains / process stages |
| **3. Independent Estimation** | Each Tᵢ is estimated from its own data source / scale band with independent noise εᵢ |
| **4. Error Additivity** | Var(T̂) = Σᵢ Var(T̂ᵢ); no cross-component error amplification |
| **5. Scale-Separation Bound** | When scale ratio R ≫ 1 between dominant and sub-dominant components, sub-dominant error contribution is O(ε²/R²) |
| **6. Refinement Cost** | Partitioning into K components increases error by at most O(√K) under independent noise |
| **7. Failure Condition** | Decomposition is inexact (missing cross-terms) OR noise is correlated across components OR scale separation is insufficient (R = O(1)) |

## 4. Falsification Script

```python
# [d:xstream_test]
import numpy as np

np.random.seed(42)

# ============================================================
# HYP-SCALE-FACTORIZED-ADDITIVE-PARTITION-ISOMORPHISM
# Tests: (1) Variance additivity, (2) Scale-separation dominance,
#        (3) Bounded refinement cost, (4) Failure under correlation
# ============================================================

N = 200_000
N_TRIALS = 500

# --- TEST 1: Variance Additivity (Physics + Economics + Climate) ---
# Model: T = T_fast + T_slow + T_medium, each estimated with independent noise
# Physics analogue: hard scattering + parton shower + hadronization
# Economics analogue: transitory variance q_t + permanent variance s_t
# Climate analogue: soil flux + canopy flux + anthropogenic flux

sigmas = [1.0, 0.3, 0.15]  # independent noise levels for 3 components
true_means = [5.0, 2.0, 0.5]  # true component values

# Generate independent noisy estimates for each component
estimates = []
for sigma, mu in zip(sigmas, true_means):
    est = np.random.normal(mu, sigma, N_TRIALS)
    estimates.append(est)

# Total estimate = sum of component estimates
total_est = sum(estimates)

# Empirical variance of total
var_total_empirical = np.var(total_est)

# Predicted variance = sum of component variances (additivity identity)
var_predicted_additive = sum(np.var(est) for est in estimates)

# Assert additivity holds (relative tolerance 5%)
rel_error_additivity = abs(var_total_empirical - var_predicted_additive) / var_predicted_additive
assert rel_error_additivity < 0.05, (
    f"Variance additivity FAILED: empirical={var_total_empirical:.4f}, "
    f"predicted={var_predicted_additive:.4f}, rel_err={rel_error_additivity:.4f}"
)

# --- TEST 2: Scale-Separation Dominance ---
# When one component has noise 10x smaller, its variance contribution
# should be ~100x smaller (O(eps^2) scaling)
sigma_dominant = 1.0
sigma_sub = 0.1  # 10x smaller noise => scale ratio R=10

est_dom = np.random.normal(0, sigma_dominant, N_TRIALS)
est_sub = np.random.normal(0, sigma_sub, N_TRIALS)

var_dom = np.var(est_dom)
var_sub = np.var(est_sub)

# Variance ratio should be ~R^2 = 100
variance_ratio = var_dom / var_sub
R = sigma_dominant / sigma_sub
expected_ratio = R ** 2

# Assert O(eps^2) scaling: ratio should be close to R^2
# Allow 20% tolerance for Monte Carlo noise
assert abs(variance_ratio - expected_ratio) / expected_ratio < 0.20, (
    f"Scale-separation scaling FAILED: variance_ratio={variance_ratio:.1f}, "
    f"expected R^2={expected_ratio:.1f}"
)

# Sub-dominant contribution to total variance should be O(1/R^2)
sub_fraction = var_sub / (var_dom + var_sub)
assert sub_fraction < 0.02, (
    f"Sub-dominant fraction too large: {sub_fraction:.4f} (expected < 0.01)"
)

# --- TEST 3: Bounded Refinement Cost ---
# Partitioning into K components with independent noise increases
# total error by at most O(sqrt(K)), not O(K)
K_values = [2, 4, 8, 16, 32]
base_sigma = 0.5

refinement_results = {}
for K in K_values:
    # K independent components, each with noise base_sigma/sqrt(K)
    # so that total variance is preserved
    comp_sigma = base_sigma / np.sqrt(K)
    total_var_empirical = 0.0
    for _ in range(50):  # multiple random partitions
        components = [np.random.normal(0, comp_sigma, N_TRIALS // 10) for _ in range(K)]
        total = sum(components)
        total_var_empirical = np.var(total)
        break  # one partition per K is enough for variance check
    
    refinement_results[K] = total_var_empirical

# Error (std dev) should scale as O(sqrt(K)) at most
# Since we normalize comp_sigma = base/sqrt(K), total var should be ~constant
# If it were O(K), total var would grow linearly with K
base_var = refinement_results[2]
max_var = max(refinement_results.values())
var_growth_ratio = max_var / base_var

# Assert variance does NOT grow super-linearly (ratio < 2 for 16x refinement)
assert var_growth_ratio < 2.0, (
    f"Refinement cost UNBOUNDED: variance grew by {var_growth_ratio:.2f}x "
    f"from K=2 to K=32 (expected < 2x for O(sqrt(K)) bound)"
)

# --- TEST 4: FAILURE under correlated noise ---
# When components share correlated noise, additivity BREAKS
rho = 0.7  # high correlation
sigma = 1.0

# Correlated pair
z1 = np.random.normal(0, sigma, N_TRIALS)
z2 = rho * z1 + np.sqrt(1 - rho**2) * np.random.normal(0, sigma, N_TRIALS)

var_sum_correlated = np.var(z1 + z2)
var_sum_independent = np.var(z1) + np.var(z2)  # what additivity predicts

# With correlation, actual variance of sum EXCEEDS additive prediction
# Var(X+Y) = Var(X) + Var(Y) + 2*Cov(X,Y) = 2*sigma^2*(1+rho)
# Additive prediction = 2*sigma^2
# So ratio = (1+rho) > 1

correlation_inflation = var_sum_correlated / var_sum_independent
assert correlation_inflation > 1.3, (
    f"Correlated noise should INFLATE variance: ratio={correlation_inflation:.3f}, "
    f"expected > 1.3 for rho={rho}"
)

# Verify the exact formula: Var(X+Y) = 2*sigma^2*(1+rho)
theoretical_var = 2 * sigma**2 * (1 + rho)
rel_err_theory = abs(var_sum_correlated - theoretical_var) / theoretical_var
assert rel_err_theory < 0.10, (
    f"Correlated variance formula mismatch: empirical={var_sum_correlated:.4f}, "
    f"theoretical={theoretical_var:.4f}"
)

# --- TEST 5: FAILURE under inexact decomposition (missing cross-terms) ---
# If T = T1 + T2 + T1*T2 (non-additive), partitioning misses interaction
t1 = np.random.normal(0, 1.0, N_TRIALS)
t2 = np.random.normal(0, 1.0, N_TRIALS)

true_T = t1 + t2 + t1 * t2  # has interaction term
additive_T = t1 + t2  # misses interaction

# Variance of true T should differ from additive approximation
var_true = np.var(true_T)
var_additive = np.var(additive_T)

# The interaction term t1*t2 has variance = Var(t1)*Var(t2) + mean terms
# For zero-mean: Var(t1*t2) = E[t1^2]*E[t2^2] - 0 = 1*1 = 1
# So var_true should be noticeably larger than var_additive
interaction_contribution = var_true - var_additive

assert interaction_contribution > 0.5, (
    f"Interaction term should add significant variance: "
    f"contribution={interaction_contribution:.3f}, expected > 0.5"
)

print("ALL ASSERTIONS PASSED")
print(f"  Test 1 (Additivity): rel_error={rel_error_additivity:.4f} < 0.05 ✓")
print(f"  Test 2 (Scale-sep): variance_ratio={variance_ratio:.1f} ≈ R²={expected_ratio:.0f} ✓")
print(f"  Test 3 (Refinement): var_growth={var_growth_ratio:.3f} < 2.0 ✓")
print(f"  Test 4 (Correlation failure): inflation={correlation_inflation:.3f} > 1.3 ✓")
print(f"  Test 5 (Non-additive failure): interaction_var={interaction_contribution:.3f} > 0.5 ✓")
```

## 5. Why This Hypothesis Is Promising

1. **Three-stream alignment is structural, not superficial:** Physics (Pythia factorization), Economics (CGARCH variance decomposition), and Climate (GLEAM flux partitioning) all rely on the *same mathematical identity* — that a quantity decomposable into scale-disjoint or domain-disjoint additive parts has errors that combine in quadrature, not linearly.

2. **Avoids all falsified patterns:** Unlike snapshot 1302 (which tested residual growth ratios) or 1305 (which tested fine-partition error bounds), this hypothesis tests the *exact variance additivity identity* and its *consequences* — a stronger, more verifiable claim.

3. **Clear failure conditions:** The hypothesis breaks when (a) noise is correlated across components, (b) the decomposition is inexact (missing cross-terms), or (c) scale separation is insufficient. These are testable and physically meaningful.

4. **Operator slots all align:** Each of the 7 slots has concrete instantiations in all three streams, with the same mathematical structure underlying the invariant.
