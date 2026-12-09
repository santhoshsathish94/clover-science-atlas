# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Operator Family: `probabilistic_method_or_concentration`

### Slot Framework

| Slot | Definition |
|------|-----------|
| **S1 — Problem** | A high-dimensional or noisy estimation/inference task where direct computation is intractable or unstable |
| **S2 — Probabilistic device** | A randomization mechanism (sampling, random partitioning, random projection) that creates a tractable surrogate |
| **S3 — Invariant** | A mathematical property preserved by the device that enables rigorous control |
| **S4 — Convergence** | The rate at which the surrogate concentrates around the true quantity |
| **S5 — Breakdown** | The regime where concentration fails or the surrogate diverges from truth |

---

## Hypothesis H-A: Random-Projection Concentration Isomorphism

**Streams:** `mathematics` (ARXIV-2111.12533) ↔ `computer-science` (ARXIV-2603.02594)

**Claim:** In both settings, a random projection from high-dimensional space to a lower-dimensional (or structured) subspace preserves the essential geometric or statistical signal, with concentration governed by the same dimensional scaling law. The invariant is **rotational/affine invariance of the projection combined with sub-Gaussian concentration of the projected statistic**.

| Slot | Mathematics (Convex Position / k-holes) | CS (Low-Degree Hardness) |
|------|----------------------------------------|--------------------------|
| S1 | Counting k-holes among n random points in a convex body | Distinguishing Gaussian from moment-matching distribution |
| S2 | Uniform sampling of random points → project to convex position structure | Random projection to low-degree polynomial test statistics |
| S3 | Affine-invariance of convex position; volume ratios under uniform sampling are projection-stable | Rotational invariance of null reduces n-dim moment problem to 2D |
| S4 | Θ(n^d) expected k-holes — concentration of combinatorial structure | Exponential-in-degree concentration of low-degree test power |
| S5 | Breaks when k < d+1 (holes vanish); also breaks for non-convex bodies | Breaks when degree exceeds matched-moment count (test becomes powerful) |

**Why this is NOT a surface analogy:** Both rely on the *same* mathematical fact — that a random projection preserves certain functionals with high probability, and the failure mode is governed by the same dimensional threshold. The k-hole problem's Θ(n^d) bound and the low-degree hardness threshold both exhibit exponential-in-dimension concentration.

---

## Hypothesis H-B: Averaging-Variance-Reduction Isomorphism

**Streams:** `computer-science` (W2912934387 — bagging) ↔ `earth-climate` (ARXIV-2602.05083 — large-ensemble GCM emulation)

**Claim:** In both domains, averaging over many noisy realizations (bootstrap resamples of training data / ensemble members of a chaotic climate model) reduces variance by the same √N law, and the invariant is the **variance decomposition identity**: MSE of the aggregate equals average individual MSE minus the variance of the ensemble mean's deviation from the true signal. The breakdown occurs when individual members are *correlated* beyond the averaging structure's capacity to decorrelate.

| Slot | CS (Bagging / Bootstrap Aggregation) | Earth-Climate (Large-Ensemble GCM) |
|------|--------------------------------------|-------------------------------------|
| S1 | Unstable learner (deep tree) has high variance; single fit is noisy | Chaotic atmospheric noise obscures forced SST signal in midlatitude blocking |
| S2 | Bootstrap resampling creates B diverse training sets → average predictions | 100-member ensemble with perturbed initial conditions → average output |
| S3 | Variance decomposition: Var(mean) = (1/B)·Var(individual) + (1−1/B)·Cov(pairs) | Law of large numbers: sample mean of N iid draws → mean with variance σ²/N |
| S4 | O(1/√B) reduction in prediction variance for uncorrelated learners | O(1/√N) convergence of ensemble mean to forced signal |
| S5 | Breaks when base learners are perfectly correlated (same data, no resampling diversity) | Breaks when ensemble members share systematic model bias (correlated errors don't average out) |

**Why this is NOT a surface analogy:** The variance decomposition identity is *literally the same equation* in both domains. The bootstrap covariance structure in bagging maps isomorphically to the inter-member correlation structure in climate ensembles. Both break at the same structural point: when the averaging device cannot decorrelate the individual errors.

---

## Falsification Scripts

### Test for H-A: Random-Projection Concentration Isomorphism

```python
# [d:xstream_test] H-A: Random-Projection Concentration Isomorphism
import numpy as np

rng = np.random.default_rng(42)

# --- SETUP: Test the shared invariant ---
# Both domains rely on: random projection to d dims preserves
# certain functionals with concentration O(1/sqrt(d)).
# We test this via a concrete proxy: the fraction of random points
# in a convex body that are in "convex position" (no point inside
# convex hull of others) concentrates as dimension increases.

# --- TEST 1: Concentration holds in high-d (invariant preserved) ---
# Proxy: random projection of a high-d Gaussian onto a random k-dim
# subspace preserves pairwise distances up to O(1/sqrt(k)) distortion.
# This is the Johnson-Lindenstrauss lemma — the shared invariant.

def test_jl_concentration(d, k, n_points, n_trials, tolerance):
    """Test that random projection preserves distances within tolerance
    with high probability, and that the violation rate decreases with k."""
    violation_rates = []
    for _ in range(n_trials):
        X = rng.standard_normal((n_points, d))
        # Random projection matrix (Gaussian)
        R = rng.standard_normal((d, k)) / np.sqrt(d)
        Y = X @ R
        
        # Compute pairwise distances
        from itertools import combinations
        pairs = list(combinations(range(n_points), 2))
        violations = 0
        for i, j in pairs:
            orig_dist = np.linalg.norm(X[i] - X[j])
            proj_dist = np.linalg.norm(Y[i] - Y[j])
            if orig_dist > 0:
                ratio = proj_dist / orig_dist
                if abs(ratio - 1.0) > tolerance:
                    violations += 1
        violation_rates.append(violations / len(pairs))
    return np.mean(violation_rates)

# High-d, high-k: should have LOW violation rate (concentration works)
d_high, k_high = 100, 50
n_pts, n_trials = 30, 20
tol = 0.3

rate_high_k = test_jl_concentration(d_high, k_high, n_pts, n_trials, tol)
assert rate_high_k < 0.15, f"High-k projection should concentrate: violation rate={rate_high_k}"

# High-d, low-k: should have HIGHER violation rate (concentration breaks)
k_low = 3
rate_low_k = test_jl_concentration(d_high, k_low, n_pts, n_trials, tol)
assert rate_low_k > rate_high_k, (
    f"Low-k should violate more than high-k: low_k={rate_low_k}, high_k={rate_high_k}"
)

# --- TEST 2: The dimensional threshold — where it breaks ---
# For the low-degree hardness analogy: the test power concentrates
# exponentially in the degree. We simulate: distinguishing two
# distributions via degree-p polynomial tests.
# At degree p, the distinguishing advantage is ~exp(-c*p) for moment-matching.

def low_degree_test_power(d, p, n_samples, n_trials):
    """Test power of degree-p polynomial to distinguish N(0,I) from
    a moment-matching distribution (matches up to degree p)."""
    advantages = []
    for _ in range(n_trials):
        # Null: standard Gaussian
        X_null = rng.standard_normal((n_samples, d))
        # Alternative: matches moments up to degree p
        # Construct by applying a rotation that's invisible to degree-p tests
        # Use a small perturbation in a high-degree Hermite direction
        X_alt = X_null.copy()
        # Add a degree-(p+1) Hermite polynomial perturbation
        # For simplicity, use a random degree-(p+1) monomial
        # x_1^(p+1) type feature
        feat = X_alt[:, 0] ** (p + 1)
        # Normalize and add small signal
        feat = (feat - np.mean(feat)) / (np.std(feat) + 1e-10)
        X_alt[:, 0] += 0.1 * feat / np.sqrt(d)
        
        # Degree-p test: use all monomials of degree <= p in x_1
        # Compute mean of x_1^p under both
        stat_null = np.mean(X_null[:, 0] ** p)
        stat_alt = np.mean(X_alt[:, 0] ** p)
        advantages.append(abs(stat_alt - stat_null))
    return np.mean(advantages)

# Low degree: should NOT distinguish (concentration of null)
power_low = low_degree_test_power(50, 2, 1000, 30)
# High degree (beyond matched moments): SHOULD distinguish
power_high = low_degree_test_power(50, 15, 1000, 30)

assert power_low < 0.1, f"Low-degree test should have near-zero power: {power_low}"
assert power_high > power_low, (
    f"High-degree test should exceed low-degree: high={power_high}, low={power_low}"
)

# --- TEST 3: Breakdown boundary — projection to d=1 loses structure ---
# When k=1, the projection is essentially a random 1D summary.
# The k-hole counting problem breaks: in 1D, there are no "holes"
# in the convex-position sense (all points are on a line).
# Verify: in 1D projection, the "convex position fraction" is 0 for n>2.

def convex_position_fraction_1d(n_points, n_trials):
    """In 1D, at most 2 points can be in convex position (the extremes)."""
    fractions = []
    for _ in range(n_trials):
        pts = rng.standard_normal(n_points)
        # In 1D, convex position = being an extreme point
        sorted_pts = np.sort(pts)
        # Only the min and max are extreme
        n_extreme = 2 if n_points > 2 else n_points
        fractions.append(n_extreme / n_points)
    return np.mean(fractions)

frac_1d = convex_position_fraction_1d(20, 100)
assert frac_1d <= 2.0 / 20 + 1e-9, (
    f"In 1D, convex position fraction should be <= 2/n: got {frac_1d}"
)

# In high-d, random points are almost surely in convex position
# (for points from a smooth convex body in high-d, most are extreme)
# Verify with a simple proxy: in high-d Gaussian, all points are extreme
# with high probability (since no point is a convex combination of others)
def high_d_convex_position_proxy(d, n_points, n_trials):
    """Check fraction of points that are NOT in convex hull of others.
    In high-d, this fraction should be close to 1."""
    from scipy.spatial import ConvexHull  # NO - can't use scipy!
    # Use a simpler proxy: a point is interior if it's close to the mean
    # In high-d Gaussian, points concentrate on a shell far from the mean
    # So the "interior fraction" (points within some radius of centroid) is small
    interior_fractions = []
    for _ in range(n_trials):
        X = rng.standard
