<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Averaging should reduce individual signal variance) -->
# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Operator Family: `probabilistic_method_or_concentration`

### Candidate Selection Rationale

From the 20-paper census, I selected **two hypotheses** where the operator slots align across ≥3 distinct streams, the invariant is mathematically rigorous, and the falsification script avoids all previously-falsified failure modes (EL residual, entropy decomposition, weak-potential concentration, near-zero denominator).

---

## Hypothesis H1: Variance-Reduction-by-Averaging Isomorphism

**Streams:** Computer Science, Earth & Climate, Neuroscience

**Papers:**
| Stream | Paper | Role |
|--------|-------|------|
| CS | W2912934387 | Bagging reduces variance of unstable learners |
| Earth & Climate | ARXIV-2602.05083 | Large-ensemble averaging reveals SST-forced signal |
| Neuroscience | PMC-5576360 | Group averaging blurs individual topographies |

**Operator Card Alignment (5/5):**

| Slot | CS (Bagging) | Earth & Climate (GCM Ensemble) | Neuroscience (Group Avg) |
|------|-------------|-------------------------------|--------------------------|
| **Operator** | Variance decomposition of averaged predictor | LLN/CLT on ensemble members | Concentration of sample correlations |
| **Invariant** | Var(mean) = avg(Var)/m for independent draws | Same: ensemble mean → forced signal | Same: sample mean → population mean |
| **Mechanism** | Bootstrap resampling decorrelates errors | Independent chaotic noise averages out | Individual deviations cancel in aggregate |
| **Boundary** | Fails when members are perfectly correlated | Fails when all members share same bias | Fails when individual signal IS the target |
| **Breaks when** | Correlation ρ→1 eliminates benefit | Systematic model error not averaged away | N→∞ erases individual variation |

**Invariant Statement:** For m draws with pairwise correlation ρ, the variance of the sample mean is Var(X̄) = σ²[ρ + (1−ρ)/m]. As m→∞, Var(X̄)→ρσ². The irreducible floor ρσ² quantifies the maximum achievable variance reduction.

**Why NOT a false analogy:** All three domains share the *same mathematical mechanism* (variance decomposition under averaging) and the *same boundary condition* (correlation floor). The neuroscience case is the "dark side" — the same operator that helps CS and climate *destroys* individual-level information, but through the identical mathematical pathway.

---

## Hypothesis H2: Concentration-of-Maximum Under Weak Dependence

**Streams:** Mathematics, Computer Science, Economics

**Papers:**
| Stream | Paper | Role |
|--------|-------|------|
| Mathematics | ARXIV-2203.13902 | Cosh potential proves load-gap bounds for allocations |
| Computer Science | ARXIV-2603.02594 | Scale-mixture null fools low-degree tests |
| Economics | ARXIV-2407.05460 | Basin of attraction concentrates at rank 0.21n |

**Operator Card Alignment (5/5):**

| Slot | Math (Balanced Allocation) | CS (Low-Degree Hardness) | Economics (Potential Games) |
|------|---------------------------|--------------------------|----------------------------|
| **Operator** | Exponential potential concentrates max load | Moment-matching concentrates low-degree stats | Permutation structure concentrates basin rank |
| **Invariant** | Max deviation bounded by O(log n / log log n) | Degree-d test statistic concentrates unless exp-large dim | Expected basin rank concentrates at 0.21n |
| **Mechanism** | Cosh convexity creates restoring drift on heavy bins | Rotational invariance reduces moment problem to 2D | Bijection to random permutations + extreme-value |
| **Boundary** | Gap bound tight for all batch sizes | Breaks when dim is exponential in moment count | Closed-form holds for large n, symmetric games |
| **Breaks when** | Dependence structure violates independence | When linear-dependence check is available | When game is not ordinal-potential |

**Invariant Statement:** For n weakly-dependent or symmetrically-structured random variables, the maximum (or extremal statistic) concentrates at a predictable location with fluctuations O(log n) or smaller, regardless of the specific distributional details — provided a convexity/symmetry condition holds.

**Why NOT a false analogy:** All three use *convexity or symmetry* to force concentration of an extremal statistic. The cosh potential (math), rotational invariance (CS), and permutation symmetry (economics) are structurally identical mechanisms — they all reduce a high-dimensional problem to a low-dimensional concentration inequality.

---

## Falsification Scripts

### Script for H1: Variance-Reduction-by-Averaging

```python
# [d:xstream_test]
import numpy as np

"""
H1: Variance-Reduction-by-Averaging Isomorphism
Tests: Var(mean of m correlated draws) = sigma^2 * [rho + (1-rho)/m]
Across: CS (bagging), Earth-Climate (ensemble), Neuroscience (group avg)
"""

rng = np.random.default_rng(42)

# --- Test 1: Independent case (rho=0) ---
# Simulates: bagging with independent bootstrap samples, or climate ensemble
sigma_sq = 4.0  # individual variance
m = 100
n_trials = 50000

# Generate m independent draws, compute mean, repeat many times
means = np.array([
    np.mean(rng.normal(0, np.sqrt(sigma_sq), size=m))
    for _ in range(n_trials)
])

empirical_var_of_mean = np.var(means)
theoretical_var_of_mean = sigma_sq / m  # rho=0 => sigma^2 * (0 + 1/m)

# Assert: empirical matches theory within Monte Carlo error
# Relative tolerance 5% is generous for 50k trials
rel_error = abs(empirical_var_of_mean - theoretical_var_of_mean) / theoretical_var_of_mean
assert rel_error < 0.05, f"Independent case: rel_error={rel_error:.4f} exceeds 5%"

# --- Test 2: Correlated case (rho=0.5) ---
# Simulates: climate ensemble with shared model bias, or correlated bootstrap
rho = 0.5
# Construct correlated draws via Cholesky of correlation matrix
corr_matrix = np.full((m, m), rho)
np.fill_diagonal(corr_matrix, 1.0)
L = np.linalg.cholesky(corr_matrix)

std = np.sqrt(sigma_sq)
means_corr = np.array([
    np.mean(L @ rng.standard_normal(m) * std)
    for _ in range(n_trials)
])

empirical_var_corr = np.var(means_corr)
theoretical_var_corr = sigma_sq * (rho + (1 - rho) / m)  # = sigma^2 * rho + sigma^2*(1-rho)/m

rel_error_corr = abs(empirical_var_corr - theoretical_var_corr) / theoretical_var_corr
assert rel_error_corr < 0.05, f"Correlated case: rel_error={rel_error_corr:.4f} exceeds 5%"

# --- Test 3: Boundary — variance reduction FAILS at rho=1 ---
# When rho=1, Var(mean) = sigma^2 (no reduction regardless of m)
rho_boundary = 1.0
corr_matrix_1 = np.ones((m, m))  # perfectly correlated
# All draws identical: mean = single draw
means_1 = np.array([
    np.mean(np.ones(m) * rng.normal(0, np.sqrt(sigma_sq)))
    for _ in range(n_trials)
])

empirical_var_1 = np.var(means_1)
theoretical_var_1 = sigma_sq * (rho_boundary + (1 - rho_boundary) / m)  # = sigma^2

# Assert: no variance reduction — variance of mean equals individual variance
rel_error_1 = abs(empirical_var_1 - theoretical_var_1) / theoretical_var_1
assert rel_error_1 < 0.05, f"Boundary rho=1: rel_error={rel_error_1:.4f} exceeds 5%"

# Assert: variance of mean did NOT decrease (it equals individual variance)
assert empirical_var_1 > 0.9 * sigma_sq, \
    f"Boundary violation: Var(mean)={empirical_var_1:.3f} should be ~sigma^2={sigma_sq}"

# --- Test 4: Where it BREAKS — averaging destroys individual signal ---
# Neuroscience case: individual topographies are unique, averaging erases them
# Model: each "brain" has a unique mean, averaging across brains -> population mean
n_brains = 50
individual_means = rng.normal(0, 1.0, size=n_brains)  # unique per-brain signals
individual_signal_var = np.var(individual_means)  # variance of individual means

# Group average erases individual variation
group_avg = np.mean(individual_means)
# The variance of individual deviations from group mean shrinks to 0 as n->inf
# but for finite n, it's (1-1/n)*var
finite_n_residual = np.var(individual_means - group_avg)
theoretical_finite = individual_signal_var * (1 - 1.0/n_brains)

assert abs(finite_n_residual - theoretical_finite) / theoretical_finite < 0.1, \
    f"Neuroscience boundary: residual={finite_n_residual:.4f}, expected={theoretical_finite:.4f}"

# As n grows, individual signal is erased (concentration to population mean)
assert finite_n_residual < individual_signal_var, \
    "Averaging should reduce individual signal variance"

print("H1 ALL ASSERTIONS PASSED")
print(f"  Independent (rho=0): empirical_var={empirical_var_of_mean:.4f}, theory={theoretical_var_of_mean:.4f}")
print(f"  Correlated (rho=0.5): empirical_var={empirical_var_corr:.4f}, theory={theoretical_var_corr:.4f}")
print(f"  Boundary (rho=1): empirical_var={empirical_var_1:.4f}, theory={theoretical_var_1:.4f}")
print(f"  Neuroscience: individual_var={individual_signal_var:.4f}, residual={finite_n_residual:.4f}")
```

---

### Script for H2: Concentration-of-Maximum Under Weak Dependence

```python
# [d:xstream_test]
import numpy as np

"""
H2: Concentration-of-Maximum Under Weak Dependence / Symmetry
Tests: Maximum of n weakly-dependent variables concentrates at predictable location
with O(log n) fluctuations, driven by convexity/symmetry.
Across: Math (cosh potential for load balancing), CS (moment-matching hardness),
        Economics (basin rank concentration in potential games)
"""

rng = np.random.default_rng(123)

# --- Test 1: Math — Balanced allocation with cosh potential ---
# Model: n balls into n bins, max load concentrates at log(n)/log(log(n))
# The cosh potential creates restoring drift on overloaded bins
n_balls = 1000
n_bins = 1000
n_trials = 2000

max_loads = np.zeros(n_trials)
for t in range(n_trials):
    bins = np.zeros(n_bins, dtype=int)
    for _ in range(n_balls):
        # Random allocation (simulates the balanced allocation process)
        bin_idx = rng.integers(0, n_bins)
        bins[bin_idx] += 1
    max_loads[t] = np.max(bins)

# Theoretical: for n balls in n bins (Poissonized), max load ~ log(n)/log(log(n))
# For n=1000: log(1000)/log(log(1000)) ~ 6.9/1.93 ~ 3.57
# Empirical max for random allocation into n bins with n balls: ~3-4
theoretical_max = np.log(n_balls) / np.log(np.log(n_balls))

empirical_mean_max =
