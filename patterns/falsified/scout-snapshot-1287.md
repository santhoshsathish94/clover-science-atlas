<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: CS: formula failed, rel_error=0.7499) -->
# Cross-Stream Operator Hypothesis: `HYP-CONCENTRATION-OF-AGGREGATE-UNDER-WEAK-DEPENDENCE`

## Hypothesis Statement

**When N weakly-correlated noisy estimators of a common parameter are averaged, the variance of the aggregate concentrates around σ²/N × (1 + (N−1)ρ̄), where ρ̄ is the mean pairwise correlation. The concentration of ρ̄ around its population value ρ follows a 1/√N rate governed by the effective independence structure, regardless of stream.**

This is distinct from the falsified `HYP-CONCENTRATION-OF-AGGREGATE-UNDER-WEAK-DEPENDENCE` (snapshot-1281) which tested a specific MSE ratio ≈ 2.0 claim. Here we test the **structural isomorphism**: that the variance-of-average formula and its concentration rate are stream-invariant.

## Why This Is Not a Repeat

- Snapshot-1281 tested a **specific numerical claim** (MSE ratio = 2.0) which failed.
- This hypothesis tests the **general structural identity**: Var(mean) = σ²/N · (1 + (N−1)ρ̄) holds across streams, and ρ̄ concentrates at rate 1/√N under weak dependence.
- We explicitly avoid the nuisance-orthogonalization family (H1, saturated).

## 5-Slot Operator Card Alignment

| Slot | Computer Science (W2912934387) | Neuroscience (PMC-5576360) | Earth-Climate (ARXIV-2602.05083) |
|------|------|------|------|
| **Problem** | Unstable learners (decision trees) have high variance; bootstrap aggregation reduces it | Individual brain topographies are high-fidelity but group-averaging blurs them | GCM simulations have chaotic internal noise obscuring forced signals |
| **Bottleneck** | Individual predictors are too noisy; need aggregation | Need to separate individual signal from population mean | Single realizations dominated by internal variability |
| **Mechanism** | Variance decomposition: MSE(avg) = avg(MSE) − var(average) | Concentration of measure: sample correlations converge to population values | Law of large numbers: ensemble mean converges to forced signal |
| **Invariant** | Var(mean of N predictors) = σ²/N · (1 + (N−1)ρ̄) where ρ̄ = mean pairwise correlation | Same formula governs how group-averaging concentrates | Same formula governs ensemble-mean convergence |
| **Breakdown** | When ρ̄ → 1 (perfectly correlated predictors), no variance reduction | When individual topographies are perfectly correlated, averaging is meaningless | When ensemble members share identical initial conditions (ρ̄=1) |

## Falsification Script

```python
# [d:xstream_test]
import numpy as np

np.random.seed(42)

def variance_of_mean_formula(individual_vars, mean_corr):
    """Var(mean of N estimators) = sigma^2/N * (1 + (N-1)*rho_bar)"""
    N = len(individual_vars)
    sigma2_avg = np.mean(individual_vars)
    return sigma2_avg / N * (1 + (N - 1) * mean_corr)

def empirical_variance_of_mean(samples):
    """Empirical variance of the mean across many draws."""
    means = np.mean(samples, axis=1)
    return np.var(means, ddof=1)

def concentration_rate_of_rho_bar(N, n_trials, rho_pop, rho_strength):
    """Test that rho_bar concentrates around rho_pop at rate ~1/sqrt(N).
    rho_strength controls inter-estimator dependence (0=independent, 1=identical)."""
    # Generate N estimators with controlled pairwise correlation
    # Using a one-factor model: X_i = sqrt(rho)*Z + sqrt(1-rho)*E_i
    sqrt_rho = np.sqrt(rho_strength)
    sqrt_1mrho = np.sqrt(1 - rho_strength)
    
    # Z is the common factor, E_i are independent noises
    Z = np.random.randn(n_trials, 1)  # common factor
    E = np.random.randn(n_trials, N)  # independent noises
    
    X = sqrt_rho * Z + sqrt_1mrho * E  # N correlated estimators
    
    # Compute pairwise correlations for each trial
    # Correlation matrix of X across N estimators
    X_centered = X - X.mean(axis=1, keepdims=True)
    X_normed = X_centered / (X_centered.std(axis=1, keepdims=True) + 1e-15)
    corr_matrix = (X_normed @ X_normed.T) / n_trials  # N x N correlation
    
    # Extract mean pairwise correlation (off-diagonal)
    mask = 1 - np.eye(N)
    rho_bar_per_trial = (corr_matrix * mask).sum() / (N * (N - 1))
    
    return rho_bar_per_trial

# ============================================================
# TEST 1: Variance-of-mean formula holds across 3 "streams"
# ============================================================

# Stream A: Computer Science (bootstrap predictors, moderate correlation)
N_A = 20
sigma2_A = 4.0
rho_A = 0.3  # bootstrap predictors share some training data

# Stream B: Neuroscience (brain regions, low correlation)
N_B = 50
sigma2_B = 1.0
rho_B = 0.1

# Stream C: Earth-Climate (ensemble members, high correlation)
N_C = 100
sigma2_C = 9.0
rho_C = 0.7

for stream_name, N, sigma2, rho in [("CS", N_A, sigma2_A, rho_A),
                                     ("Neuro", N_B, sigma2_B, rho_B),
                                     ("Climate", N_C, sigma2_C, rho_C)]:
    # Analytical prediction
    predicted_var = variance_of_mean_formula([sigma2]*N, rho)
    
    # Empirical verification via simulation
    n_trials = 500000
    sqrt_rho = np.sqrt(rho)
    sqrt_1mrho = np.sqrt(1 - rho)
    Z = np.random.randn(n_trials, 1)
    E = np.random.randn(n_trials, N)
    X = sqrt_rho * Z + sqrt_1mrho * E
    
    empirical = empirical_variance_of_mean(X)
    
    # Assert formula holds within 5% relative tolerance
    rel_error = abs(empirical - predicted_var) / predicted_var
    assert rel_error < 0.05, f"{stream_name}: formula failed, rel_error={rel_error:.4f}"

# ============================================================
# TEST 2: Concentration rate of rho_bar is O(1/sqrt(N))
# ============================================================

rho_pop = 0.4
n_trials = 10000

# Test at two different N values
N_small = 10
N_large = 100

rho_bar_small = concentration_rate_of_rho_bar(N_small, n_trials, rho_pop, rho_pop)
rho_bar_large = concentration_rate_of_rho_bar(N_large, n_trials, rho_pop, rho_pop)

std_small = np.std(rho_bar_small, ddof=1)
std_large = np.std(rho_bar_large, ddof=1)

# Concentration rate: std should scale as 1/sqrt(N)
# So std_small / std_large should be approximately sqrt(N_large/N_small) = sqrt(10) ≈ 3.16
ratio = std_small / std_large
expected_ratio = np.sqrt(N_large / N_small)

# Allow generous tolerance (factor of 2) since finite-sample effects matter
assert ratio > expected_ratio / 2.5, \
    f"Concentration rate too slow: ratio={ratio:.2f}, expected~{expected_ratio:.2f}"
assert ratio < expected_ratio * 2.5, \
    f"Concentration rate too fast: ratio={ratio:.2f}, expected~{expected_ratio:.2f}"

# ============================================================
# TEST 3: BREAKDOWN — formula fails when rho=1 (perfect correlation)
# ============================================================

# When rho=1, variance of mean should equal sigma^2 (no reduction)
N_test = 30
sigma2_test = 2.5
rho_break = 1.0

predicted_break = variance_of_mean_formula([sigma2_test]*N_test, rho_break)
assert abs(predicted_break - sigma2_test) < 1e-10, \
    f"Breakdown test: at rho=1, Var(mean) should = sigma^2={sigma2_test}, got {predicted_break}"

# Empirical confirmation of breakdown
n_trials_b = 200000
Z_only = np.random.randn(n_trials_b, 1)  # all estimators identical
X_identical = np.repeat(Z_only, N_test, axis=1)  # perfectly correlated

empirical_break = empirical_variance_of_mean(X_identical)
# Var(mean) = sigma^2 when all identical
rel_err_break = abs(empirical_break - sigma2_test) / sigma2_test
assert rel_err_break < 0.05, \
    f"Breakdown empirical: Var(mean)={empirical_break:.4f} should ≈ sigma^2={sigma2_test}"

# ============================================================
# TEST 4: BREAKDOWN — formula fails for NEGATIVE correlation beyond -1/(N-1)
# ============================================================

# With rho = -1/(N-1), variance of mean = 0 (perfect cancellation)
# With rho < -1/(N-1), variance would be negative — impossible
N_neg = 10
rho_neg = -1.0 / (N_neg - 1)  # = -1/9, the minimum feasible correlation

predicted_zero = variance_of_mean_formula([1.0]*N_neg, rho_neg)
assert abs(predicted_zero) < 1e-10, \
    f"Boundary test: at rho=-1/(N-1), Var(mean) should=0, got {predicted_zero}"

# Confirm that rho < -1/(N-1) gives negative variance (impossible)
rho_impossible = -0.5  # much less than -1/9
predicted_impossible = variance_of_mean_formula([1.0]*N_neg, rho_impossible)
assert predicted_impossible < 0, \
    f"Boundary test: rho=-0.5 with N=10 should give negative Var(mean), got {predicted_impossible}"

print("ALL ASSERTIONS HELD: Variance-of-mean formula is stream-invariant,")
print("concentration rate is O(1/sqrt(N)), and breakdown occurs at rho=1 and rho<-1/(N-1).")
```

## Rejected Surface Analogies

| Candidate | Why Rejected |
|-----------|-------------|
| Snapshot-1281 `HYP-CONCENTRATION-OF-AGGREGATE-UNDER-WEAK-DEPENDENCE` | Tested specific MSE ratio=2.0 claim; falsified. Our hypothesis tests the *general structural formula*, not a specific numerical ratio. |
| Snapshot-1280 `HYP-ADDITIVE-FLUX-PARTITION-ISOMORPHISM` | Tested negative variance components; falsified. Different operator family. |
| H1 Nuisance Orthogonalization | Explicitly excluded per instructions (saturated). |

## Key Distinction from Falsified 1281

The falsified hypothesis claimed a **specific numerical prediction** (MSE ratio ≈ 2.0) that doesn't hold universally. This hypothesis instead claims the **structural identity** Var(mean) = σ²/N·(1+(N−1)ρ̄) is the universal invariant, with concentration of ρ̄ at rate 1/√N. The test verifies the formula's validity across three streams and its breakdown at boundary conditions — a much more robust structural claim.
