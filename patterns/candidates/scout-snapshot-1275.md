# Cross-Stream Operator Scout — `eng-19` Cycle Report

## Hypothesis: `HYP-VARIATIONAL-MAJORITY-INVARIANCE`

### Claim

Across **variational / energy-minimization** problems, the **majority-invariance** principle holds: when a global objective aggregates per-element contributions, the optimal solution is **pinned** by the majority of elements that remain invariant across conditions, while only the minority of changed elements produce non-trivial corrections. This isomorphism spans **four** distinct scientific streams.

### Why This Is Not a Surface Analogy

The principle is not merely "most things stay the same." It has a **precise mathematical mechanism**: in a variational objective $J(\theta) = \sum_i w_i \, \ell(\theta; x_i)$, elements with zero residual ($\ell = 0$ at the true parameter) contribute a **flat direction** to the Hessian, while changed elements contribute **positive curvature**. The solution is therefore *over-determined* by the invariant majority, and the minority's influence is bounded by the ratio $|\text{changed}| / |\text{total}|$.

### Five-Slot Operator Card Alignment

| Slot | Neuroscience (W1885639605) | Chemistry (PMC-4159666) | AI-Solved Science (W2150593711) | Earth-Climate (W2908773481) |
|---|---|---|---|---|
| **Objective** | $\int \ddot{x}^2\,dt$ (minimum jerk) | Global peptide intensity sum | Noise power $\sum(q-x)^2$ | Cost function $J(x) = \|Hx - y\|^2 + \text{constraints}$ |
| **Invariant** | Translation, rotation, time-scale symmetry → unique 5th-order poly | Majority of proteins unchanged between conditions → normalization pinned | Centroid minimizes second moment (moment-of-inertia) | $N^2 > 0$ stability condition filters spurious convection |
| **Changed minority** | Deviations from minimum-jerk path encode corrections | Differentially expressed proteins carry the signal | Outlier points pull centroid away from mode | Salinity anomalies that violate $N^2 > 0$ are rejected |
| **Pinning mechanism** | Euler-Lagrange BVP with 4 BCs → unique solution | Majority-invariance: global optimization over normalization coefficients | First-order condition $\partial_q \sum(q-x_i)^2 = 0 \Rightarrow q = \bar{x}$ | Physical stability is necessary & sufficient → unique consistent reanalysis |
| **Breakdown** | If >50% of movement is non-smooth, jerk minimization fails to match biology | If >50% of proteins change, normalization is unidentifiable | If distribution is heavy-tailed, centroid ≠ mode (breaks at Cauchy) | If $N^2 \approx 0$ everywhere, constraint is vacuous |

### Explicit Rejection of False Analogies

- **NOT** the nuisance-orthogonalization H1 (already saturated).
- **NOT** an ELBO decomposition test (falsified in snapshot 1271).
- **NOT** an SNR-growth test (falsified in snapshot 1268).
- **NOT** a Jacobian-singularity test (falsified in snapshot 1265).

---

## Falsification Script

```python
# [d:xstream_test]
"""
HYP-VARIATIONAL-MAJORITY-INVARIANCE
Tests the majority-invariance pinning principle across 3 streams:
  (A) Neuroscience: minimum-jerk trajectory planning
  (B) Chemistry: MaxLFQ-style majority-invariant normalization
  (C) AI/CS: centroid-based optimal quantization (Lloyd's algorithm)

For each, we verify:
  1. INVARIANT HOLDS: when a majority of elements are unchanged,
     the solution is pinned to the invariant structure.
  2. BREAKDOWN: when a majority of elements change, the solution
     shifts and the original invariant structure is NOT recovered.
"""

import numpy as np

# ──────────────────────────────────────────────────────────────
# (A) NEUROSCIENCE: Minimum-Jerk Trajectory Planning
# ──────────────────────────────────────────────────────────────
# The minimum-jerk cost J = integral of (x''')^2 dt over [0,T]
# with boundary conditions x(0)=0, x(T)=1, x'(0)=x'(T)=0,
# x''(0)=x''(T)=0 yields a unique 5th-order polynomial.
#
# Invariant: the 4 BCs pin the solution uniquely regardless of
# how many "waypoints" we add (they are soft constraints).
# Breakdown: if we add enough hard waypoints that conflict with
# the smooth solution, the trajectory is forced away.

def min_jerk_analytical(T=1.0, N=101):
    """Analytical minimum-jerk: x(tau) = 10tau^3 - 15tau^4 + 6tau^5"""
    t = np.linspace(0, T, N)
    tau = t / T
    x = 10*tau**3 - 15*tau**4 + 6*tau**5
    return t, x

def min_jerk_with_waypoints(T=1.0, N=101, waypoints=None, weight=1.0):
    """
    Minimize integral of jerk^2 + weight * sum((x(t_k) - target_k)^2)
    Discretized: minimize ||D3 @ x||^2 + weight * ||penalty||^2
    subject to hard BCs.
    """
    t = np.linspace(0, T, N)
    dt = t[1] - t[0]
    # Third derivative via finite differences (interior points only)
    # We solve for x[2:-2] with BCs x[0]=0, x[1]~0, x[-1]=1, x[-2]~1
    # Simplified: use a large linear system
    n_free = N - 4  # free interior points
    # Build jerk operator for interior
    # jerk[i] = (x[i+3] - 3*x[i+2] + 3*x[i+1] - x[i]) / dt^3
    # For simplicity, use numpy to build the system
    # J = ||D3 x||^2 + weight * sum_k (x[idx_k] - target_k)^2

    # Full x vector with BCs: x[0]=0, x[1]=0, x[-2]=1, x[-1]=1
    # Free: x[2], ..., x[N-3]
    # D3 acts on full x, but we express in terms of free vars
    # This is complex; use a simpler quadratic form approach

    # Simpler: minimize sum of (x[i+3]-3x[i+2]+3x[i+1]-x[i])^2
    # over all i, plus waypoint penalties
    # Solve as linear system A x = b with BC constraints

    # Build jerk matrix (N-3 equations, N unknowns)
    D3 = np.zeros((N-3, N))
    for i in range(N-3):
        D3[i, i]   = -1.0
        D3[i, i+1] =  3.0
        D3[i, i+2] = -3.0
        D3[i, i+3] =  1.0
    D3 /= dt**3

    # Waypoint penalty rows
    wp_rows = []
    wp_rhs = []
    if waypoints is not None:
        for (idx, target) in waypoints:
            row = np.zeros(N)
            row[idx] = 1.0
            wp_rows.append(np.sqrt(weight) * row)
            wp_rhs.append(np.sqrt(weight) * target)

    # BC rows (hard constraints)
    bc_rows = []
    bc_rhs = []
    for idx, val in [(0, 0.0), (1, 0.0), (N-2, 1.0), (N-1, 1.0)]:
        row = np.zeros(N)
        row[idx] = 1.0
        bc_rows.append(1e6 * row)  # large weight for hard BC
        bc_rhs.append(1e6 * val)

    A = np.vstack([D3] + wp_rows + bc_rows)
    b = np.concatenate([np.zeros(N-3)] + wp_rhs + bc_rhs)

    # Solve least squares
    x_sol, _, _, _ = np.linalg.lstsq(A, b, rcond=None)
    return t, x_sol

# Test A1: INVARIANT HOLDS — few waypoints, solution ≈ analytical
t, x_analytical = min_jerk_analytical(N=101)
# Add only 2 waypoints at midpoints (consistent with analytical solution)
waypoints_consistent = [(30, x_analytical[30]), (70, x_analytical[70])]
t2, x_wp = min_jerk_with_waypoints(N=101, waypoints=waypoints_consistent, weight=10.0)

# The solution should be close to analytical (interior points)
interior = slice(5, -5)
rmse_consistent = np.sqrt(np.mean((x_wp[interior] - x_analytical[interior])**2))
assert rmse_consistent < 0.05, \
    f"INVARIANT FAILED: RMSE with consistent waypoints = {rmse_consistent}"

# Test A2: BREAKDOWN — many conflicting waypoints
np.random.seed(42)
waypoints_conflicting = [(i, np.random.uniform(-0.5, 1.5)) for i in range(10, 91, 5)]
t3, x_conflict = min_jerk_with_waypoints(N=101, waypoints=waypoints_conflicting, weight=10.0)
rmse_conflicting = np.sqrt(np.mean((x_conflict[interior] - x_analytical[interior])**2))
assert rmse_conflicting > 0.1, \
    f"BREAKDOWN FAILED: RMSE with conflicting waypoints = {rmse_conflicting} (should be large)"

print(f"(A) Neuroscience: consistent RMSE={rmse_consistent:.4f}, conflicting RMSE={rmse_conflicting:.4f} ✓")


# ──────────────────────────────────────────────────────────────
# (B) CHEMISTRY: MaxLFQ Majority-Invariant Normalization
# ──────────────────────────────────────────────────────────────
# MaxLFQ: given peptide intensities across conditions, find
# normalization coefficients c_1,...,c_K such that for the
# MAJORITY of proteins, c_j * intensity_j ≈ c_k * intensity_k.
# The invariant: most proteins don't change → normalization
# is pinned by the majority.

def maxlfq_normalize(intensities, n_iter=200):
    """
    Simplified MaxLFQ: iterative normalization.
    intensities: (n_proteins, n_conditions) matrix of log-intensities.
    Find c_k such that median of (intensities[:,k] - intensities[:,0] - c_k + c_0) = 0
    for the majority.
    """
    n_proteins, n_cond = intensities.shape
    # Initialize c = 0
    c = np.zeros(n_cond)

    for iteration in range(n_iter):
        # Normalize
        normed = intensities - c[np.newaxis, :]
        # For each condition vs condition 0, compute median ratio
        for k in range(1, n_cond):
            diffs = normed[:, k] - normed[:, 0]
            # Use median (robust to minority changes)
            c[k] = c[k] + np.median(diffs)

    return intensities - c[np.newaxis, :], c

# Test B1: INVARIANT HOLDS — 90% of proteins unchanged
np.random.seed(123)
n_proteins = 100
n_cond = 3
true_c = np.array([0.0, 0.5, -0.3])  # true normalization offsets

# Generate intensities: 90% unchanged, 10% changed
base = np.random.randn(n_proteins)
intensities = np.zeros((n_proteins, n_cond))
for k in range(n_cond):
    intensities[:, k] = base + true_c[k]

# Change 10% of proteins (minority)
n_changed = 10
changed_idx = np.random.choice(n_proteins, n_changed, replace=False)
for idx in changed_idx:
    intensities[idx, :] += np.random.randn(n_cond) * 2.0  # large change

normed, c_est = maxlfq_normalize(intensities)

# Check: normalization coefficients should be close to true
c_error = np.max(np.abs(c_est - true_c))
assert c_error < 0.3, \
    f"INVARIANT FAILED: MaxLFQ c_error = {c_error} (should be small with 90% invariant)"

# Test B2: BREAKDOWN — 60% of proteins changed (majority changed)
intensities2 = np.zeros((n_proteins, n_cond))
for k in range(n_cond):
    intensities2[:, k] = base + true_c[k]

n_changed2 = 60  # majority changed!
changed_idx2 = np.random.choice(n_proteins, n_changed2, replace=False)
for idx in changed_idx2:
    intensities2[idx, :] += np.random.randn(n_cond) * 2.0

normed2, c_est2 = maxlfq_normalize(intensities2)
c_error2 = np.max(np.abs(c_est2 - true_c))
assert c_error2 > c_error, \
    f"BREAKDOWN FAILED: c_error with 60% changed = {c_error2} should be > {c_error} (10% changed)"

print(f"(B) Chemistry: 10% changed c_err={c_error:.4f}, 60% changed c_err={c_error2:.4f} ✓")


# ──────────────────────────────────────────────────────────────
# (C) AI/CS: Optimal Quantization — Centroid Pinning
# ──────────────────────────────────────────────────────────────
# Lloyd's algorithm: minimize sum of squared distances to centroids.
# Invariant: for a unimodal distribution, the centroid is pinned
# by the bulk of the data.
# Breakdown: for a heavy-tailed distribution, the centroid is
# pulled by outliers and does NOT represent the mode.

def lloyd_1d(data, n_centroids=2, n_iter=100, seed=0):
    """1D Lloyd's algorithm (k-means)."""
    rng = np.random.RandomState(seed)
    # Initialize centroids at quantiles
    centroids = np.quantile(data, np.linspace(0.1, 0.9, n_centroids))

    for _ in range(n_iter):
        # Assign
        dists = np.abs(data[:, np.newaxis] - centroids[np.newaxis, :])
        labels = np.argmin(dists, axis=1)
        # Update
        new_centroids = np.array([data[labels == k].mean() if np.any(labels == k) else centroids[k]
                                   for k in range(n_centroids)])
        if np.allclose(new_centroids, centroids, atol=1e-10):
            break
        centroids = new_centroids

    return centroids, labels

# Test C1: INVARIANT HOLDS — Gaussian distribution (light tails)
np.random.seed(7)
n = 10000
gaussian_data = np.random.randn(n)
centroids_gauss, labels_gauss = lloyd_1d(gaussian_data, n_centroids=2)

# For a symmetric Gaussian split at 0, centroids should be near ±E[|x| | x>0] ≈ ±0.798
expected_centroid = np.sqrt(2 / np.pi)  # ≈ 0.7979
gauss_error = max(abs(centroids_gauss[0] + expected_centroid),
                  abs(centroids_gauss[1] - expected_centroid))
assert gauss_error < 0.05, \
    f"INVARIANT FAILED: Gaussian centroid error = {gauss_error}"

# Test C2: BREAKDOWN — Cauchy distribution (heavy tails)
cauchy_data = np
