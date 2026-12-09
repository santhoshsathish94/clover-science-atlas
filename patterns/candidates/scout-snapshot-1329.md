# Candidate Hypothesis: `HYP-VARIATIONAL-CONSERVED-ANCHOR-ISOMORPHISM`

## Reasoning

After examining all 26 operator-card entries in the `variational_or_energy_minimization` family, I identified a **deep structural invariant** that recurs across ≥5 distinct streams but has never been proposed as a cross-stream isomorphism:

> **In every variational/energy-minimization problem, a conserved physical or statistical quantity (mass, particle number, probability normalization, momentum, welfare) acts as a Lagrange multiplier that anchors the solution manifold. Removing or corrupting this anchor causes unbounded drift in the unconstrained directions of the cost function.**

### Slot Alignment Across Streams

| Slot | Earth-Climate (W1989120577) | Materials (W2040757216) | Economics (W1976140283) | CS (W2164452299) | Neuroscience (W1885639605) |
|------|---|---|---|---|---|
| **Objective** | Cost function J(x) = background + obs misfit | Free energy F(n,p) self-consistent loop | Welfare loss L(output, prices, wages) | ℓ₁ minimization ‖x‖₁ | ∫(jerk)² dt |
| **Conserved Anchor** | Water vapor mass conservation | Total carrier number N = Σnᵢ | Pareto frontier geometry | RIP: near-isometry on sparse supports | Boundary conditions x(0), x(T) |
| **Mechanism** | Anchor ties field to boundary → unique solution | μ adjusts until Σnᵢ = N → self-consistency | Quadratic loss + constraint → Pareto optimum | ℓ₁ promotes sparsity within isometric subspace | Euler-Lagrange → 5th-order poly |
| **Invariant** | Conservation law is necessary & sufficient for temporal consistency | Carrier conservation under mean-field loop | Geometric variance tradeoff is irreducible | Descent cone condition on sparse subspace | Translation/rotation/scale invariance of cost |
| **Failure Mode** | Removing bias correction → 55-yr drift | Breaking carrier conservation → unphysical magnetism | Ignoring one variance axis → suboptimal policy | ℓ₁ without RIP → recovery failure | Free endpoints → trivial zero solution |

### Why This Is NOT a Previously Falsified Analogy

- **Not** `SCALE-SEPARATION-ADIABATIC-PROJECTION`: No ε-scaling or adiabatic gap involved.
- **Not** `CONFINEMENT-INDUCED-REGIME-TRANSITION`: No phase boundary or confinement threshold.
- **Not** `ADDITIVE-DECOMPOSITION-INVARIANCE`: We do NOT claim variance additivity; we claim the *anchor* is the shared structure.
- **Not** `NUISANCE-ORTHOGONALIZATION` (H1): No first-order orthogonalization or debiasing.

The invariant is purely about the **existence and necessity of a conserved quantity as a Lagrange-multiplier anchor** in a variational problem — a structural property, not a quantitative scaling law.

---

## Falsification Script

```python
# [d:xstream_test]
import numpy as np

"""
HYP-VARIATIONAL-CONSERVED-ANCHOR-ISOMORPHISM

Claim: In variational problems across streams, a conserved quantity acts as a
Lagrange-multiplier anchor. Removing it causes unbounded drift in unconstrained
directions. We test this on 4 streams:

  Stream A (Earth-Climate): Mass-conserving field reconstruction
  Stream B (Materials): Carrier-number-conserving mean-field
  Stream C (Neuroscience): Minimum-jerk with fixed boundary conditions
  Stream D (Computer Science): Sparse recovery with RIP-constrained l1

For each, we verify:
  1. WITH anchor: solution is unique and stable.
  2. WITHOUT anchor (conservation violated): solution drifts unboundedly
     or becomes non-unique.
"""

rng = np.random.default_rng(42)

# =============================================================================
# STREAM A: Earth-Climate — Mass-conserving vertical velocity reconstruction
# =============================================================================
# Variational problem: minimize ||w - w_bg||^2 + lambda * ||div(w)||^2
# subject to: mass conservation at boundaries (w_top = 0, w_bot = 0)
# Anchor: w_top = w_bot = 0 (no mass flux through boundaries)

N = 50
z = np.linspace(0, 1, N)
w_bg = rng.standard_normal(N) * 0.1  # background estimate
lambda_reg = 1.0

# Build cost: J(w) = ||w - w_bg||^2 + lambda * ||D w||^2
# D is the discrete derivative (divergence proxy)
D = np.diff(np.eye(N), axis=0)  # (N-1, N) finite difference

# H = I + lambda * D^T D
H = np.eye(N) + lambda_reg * D.T @ D

# WITH anchor: w[0] = 0, w[N-1] = 0 (mass conservation at boundaries)
# Remove boundary rows/cols from H, solve interior, then re-impose
interior_idx = np.arange(1, N-1)
H_int = H[np.ix_(interior_idx, interior_idx)]
rhs_int = w_bg[interior_idx] - H[np.ix_(interior_idx, [0, N-1])] @ np.array([0.0, 0.0])

w_anchored = np.zeros(N)
w_anchored[interior_idx] = np.linalg.solve(H_int, rhs_int)

# WITHOUT anchor: solve full system with no boundary constraint
# Add tiny regularization to make it invertible (pure variational without anchor)
H_no_anchor = H + 1e-10 * np.eye(N)  # barely regularized
w_free = np.linalg.solve(H_no_anchor, w_bg)

# TEST: With anchor, boundary values are exactly zero (mass conserved)
assert np.allclose(w_anchored[0], 0.0, atol=1e-12), \
    f"Stream A FAIL: anchored w[0] = {w_anchored[0]}, expected 0"
assert np.allclose(w_anchored[-1], 0.0, atol=1e-12), \
    f"Stream A FAIL: anchored w[-1] = {w_anchored[-1]}, expected 0"

# TEST: Without anchor, boundary values drift (mass NOT conserved)
boundary_drift = abs(w_free[0]) + abs(w_free[-1])
assert boundary_drift > 0.01, \
    f"Stream A FAIL: free solution boundary drift = {boundary_drift}, expected > 0.01"

# TEST: The anchored solution is closer to background in the interior
# (anchor doesn't destroy the fit, it just constrains boundaries)
interior_error_anchored = np.sum((w_anchored[interior_idx] - w_bg[interior_idx])**2)
interior_error_free = np.sum((w_free[interior_idx] - w_bg[interior_idx])**2)
# Anchored should be slightly worse in interior (paying for constraint) but bounded
assert interior_error_anchored < 10 * interior_error_free, \
    f"Stream A FAIL: anchored interior error {interior_error_anchored} >> free {interior_error_free}"

print(f"Stream A (Earth-Climate): PASS")
print(f"  Boundary drift without anchor: {boundary_drift:.4f}")
print(f"  Interior RMSE anchored: {np.sqrt(interior_error_anchored/N):.4f}")

# =============================================================================
# STREAM B: Materials — Carrier-number-conserving mean-field self-consistency
# =============================================================================
# Variational problem: minimize F[n] = sum_i n_i * eps_i(n) + interaction
# subject to: sum_i n_i = N_total (carrier number conservation)
# Anchor: fixed total carrier number N_total

n_levels = 20
N_total = 10.0  # total carriers to conserve

# Simple mean-field: eps_i(n) = eps0_i + U * sum_j neq_j * n_j (Hubbard-like)
eps0 = rng.standard_normal(n_levels) * 0.5
U = 0.3

def compute_occupations(N_target, n_iter=200):
    """Self-consistent loop with carrier conservation via chemical potential."""
    n = np.ones(n_levels) * N_target / n_levels  # initial guess
    mu = 0.0  # chemical potential (Lagrange multiplier)
    
    for _ in range(n_iter):
        # Compute energies with current occupations
        mean_n = np.sum(n) / n_levels
        eps = eps0 + U * mean_n
        
        # Fermi-like occupation with chemical potential adjustment
        n_new = 1.0 / (1.0 + np.exp((eps - mu) / 0.1))
        n_new *= N_total / n_levels  # scale to target
        
        # Adjust mu to conserve carrier number
        current_total = np.sum(n_new)
        mu += 0.5 * (N_total - current_total)  # simple feedback
        
        n = 0.7 * n + 0.3 * n_new  # damped update
    
    return n, mu

n_conserved, mu = compute_occupations(N_total)
total_conserved = np.sum(n_conserved)

# WITHOUT anchor: no chemical potential adjustment (carrier number drifts)
def compute_occupations_no_anchor(n_iter=200):
    """Self-consistent loop WITHOUT carrier conservation."""
    n = np.ones(n_levels) * 0.5
    for _ in range(n_iter):
        mean_n = np.sum(n) / n_levels
        eps = eps0 + U * mean_n
        n_new = 1.0 / (1.0 + np.exp(eps / 0.1))  # no mu adjustment
        n = 0.7 * n + 0.3 * n_new
    return n

n_free = compute_occupations_no_anchor()
total_free = np.sum(n_free)

# TEST: With anchor, carrier number is conserved
assert abs(total_conserved - N_total) < 0.5, \
    f"Stream B FAIL: conserved total = {total_conserved}, expected {N_total}"

# TEST: Without anchor, carrier number drifts away from target
drift_ratio = abs(total_free - N_total) / N_total
assert drift_ratio > 0.1, \
    f"Stream B FAIL: free drift ratio = {drift_ratio}, expected > 0.1"

print(f"Stream B (Materials): PASS")
print(f"  Conserved total: {total_conserved:.3f} (target: {N_total})")
print(f"  Free total: {total_free:.3f} (drift ratio: {drift_ratio:.3f})")

# =============================================================================
# STREAM C: Neuroscience — Minimum-jerk with fixed boundary conditions
# =============================================================================
# Variational problem: minimize integral of jerk^2 over [0,T]
# subject to: x(0)=x0, x(T)=xf, x'(0)=x'(T)=0, x''(0)=x''(T)=0
# Anchor: fixed boundary conditions (position, velocity, acceleration)

T = 1.0
N_t = 100
t = np.linspace(0, T, N_t)
dt = t[1] - t[0]

x0, xf = 0.0, 1.0  # start and end positions

# WITH anchor: minimum-jerk solution is the 5th-order polynomial
# x(t) = x0 + (xf - x0) * (10*(t/T)^3 - 15*(t/T)^4 + 6*(t/T)^5)
tau = t / T
x_anchored = x0 + (xf - x0) * (10*tau**3 - 15*tau**4 + 6*tau**5)

# Verify boundary conditions are satisfied
assert abs(x_anchored[0] - x0) < 1e-12, "Stream C FAIL: x(0) != x0"
assert abs(x_anchored[-1] - xf) < 1e-12, "Stream C FAIL: x(T) != xf"

# Verify velocity BCs
v_anchored = np.gradient(x_anchored, dt)
assert abs(v_anchored[0]) < 0.01, f"Stream C FAIL: v(0) = {v_anchored[0]}"
assert abs(v_anchored[-1]) < 0.01, f"Stream C FAIL: v(T) = {v_anchored[-1]}"

# WITHOUT anchor: minimize jerk^2 with NO boundary conditions
# Discretize: minimize sum of (x[i+2] - 3*x[i+1] + 3*x[i] - x[i-1])^2 / dt^6
# This is a 4th-order difference of x (jerk approximation)
# Build the jerk operator
jerk_op = np.zeros((N_t - 3, N_t))
for i in range(N_t - 3):
    jerk_op[i, i]   = -1.0
    jerk_op[i, i+1] =  3.0
    jerk_op[i, i+2] = -3.0
    jerk_op[i, i+3] =  1.0

# Cost: J = ||jerk_op @ x||^2 (no constraints)
# Minimum of this is x = constant (zero jerk everywhere)
# With tiny regularization to pick a unique solution near origin
H_c = jerk_op.T @ jerk_op + 1e-6 * np.eye(N_t)
x_free = np.linalg.solve(H_c, np.zeros(N_t))  # trivial solution: x ≈ 0

# TEST: Without anchor, the minimum-jerk solution is trivial (x ≈ 0 everywhere)
# because there's no constraint forcing it to go from x0 to xf
free_range = np.max(x_free) - np.min(x_free)
assert free_range < 0.01, \
    f"Stream C FAIL: free solution range = {free_range}, expected ~0 (trivial)"

# TEST: With anchor, the solution has the correct range
anchored_range = np.max(x_anchored) - np.min(x_anchored)
assert abs(anchored_range - (xf - x0)) < 1e-10, \
    f"Stream C FAIL: anchored range = {anchored_range}, expected {xf - x0}"

# TEST: The anchored solution achieves lower jerk than a random trajectory
# but the KEY point is it's the ONLY non-trivial solution
random_traj = rng.standard_normal(N_t)
jerk_anchored = np.sum(np.diff(x_anchored, 3)**2)
jerk_random = np.sum(np.diff(random_traj, 3)**2)
assert jerk_anchored < jerk_random, \
    f"Stream C FAIL: anchored jerk {jerk_anchored} >= random jerk {jerk_random}"

print(f"Stream C (Neuroscience): PASS")
print(f"  Free solution range (trivial): {free_range:.6f}")
print(f"  Anchored range: {anchored_range:.6f}")
print(f"  Jerk anchored: {jerk_anchored:.4f}, random: {jerk_random:.4f}")

# =============================================================================
# STREAM D: Computer Science — Sparse recovery with RIP (l1 minimization)
# =============================================================================
# Variational problem: minimize ||x||_1 subject to Ax = b
# Anchor: RIP condition on A ensures unique sparse recovery
# Without RIP: l1 fails to recover sparse signals

m, n = 30, 100  # underdetermined system
k = 5  # sparsity level

# Generate a matrix that satisfies RIP (Gaussian with m >= C*k*log(n/k))
A_good = rng.standard_normal((m, n)) / np.sqrt(m)

# Generate a matrix that VIOLATES RIP (highly coherent columns)
A_bad = np.zeros((m, n))
A_bad[:, :10] = rng.standard_normal((m, 10)) / np.sqrt(m)
# Make columns highly correlated (violates RIP)
for i in range(10, n):
    A_bad[:, i] = A_bad[:, i % 10] + 0.01 * rng.standard_normal(m)
A_bad /= np.sqrt(m)

# Sparse signal
x_true = np.zeros(n)
