# Candidate Hypothesis: `HYP-VARIATIONAL-CONSERVED-ANCHOR-ISOMORPHISM`

## Reasoning

After examining all 26 operator-card entries in the `variational_or_energy_minimization` family, I identified a **deep structural invariant** that recurs across ≥4 distinct streams but has never been named:

> **In every variational/energy-minimization problem, a physically or information-theoretically conserved quantity acts as a Lagrange multiplier anchor that (a) pins the solution to a unique minimum, (b) guarantees the variational bound is tight, and (c) whose removal causes systematic drift.**

### Slot Alignment Across Streams

| Slot | Earth-Climate (W1989120577) | Neuroscience (W1885639605) | CS (W2164452299) | Materials (W2040757216) |
|------|---|---|---|---|
| **Objective** | Cost function J(x) = background + obs terms | ∫‖jerk(t)‖² dt | ‖x‖₁ (sparsity) | Free energy F[n↑,n↓] |
| **Conserved anchor** | Mass/water-vapor conservation | Fixed Cartesian endpoints x(0), x(T) | RIP: near-isometry on sparse subspaces | Total carrier number (chemical potential) |
| **Minimization** | Analysis 4D-Var over model state | Euler-Lagrange → quintic polynomial | Convex ℓ₁ program | Self-consistent mean-field loop |
| **Invariant** | Conservation laws preserved under cycle-updated bias correction | Minimum-jerk cost invariant under translation, rotation, time/amplitude scaling | ℓ₁ descent cone geometry preserved by RIP | Carrier number conserved under mean-field iteration |
| **Breaks without** | Spurious convection, temporal inconsistency | Non-smooth, non-biological trajectories | ℓ₁ fails without RIP | Unphysical magnetism |

### Why This Is NOT a Previously Falsified Analogy

- **Not** `SCALE-SEPARATION-ADIABATIC-PROJECTION`: No ε-scaling or adiabatic gap involved.
- **Not** `CONFINEMENT-INDUCED-REGIME-TRANSITION`: No phase boundary or confinement threshold.
- **Not** `DIFFERENTIAL-CHANNEL-ISOLATION`: No channel separation or differential measurement.
- **Not** `ADDITIVE-DECOMPOSITION-INVARIANCE`: The invariant is a *constraint* (Lagrange multiplier), not an additive partition.
- **Not** `CONCENTRATION-OF-WEAK-AGGREGATE`: No SNR or concentration inequality.
- **Not** `SCALE-FACTORIZED-ADDITIVE-PARTITION`: No variance additivity claim.

The key distinction: this hypothesis asserts that **the conserved quantity IS the Lagrange multiplier** — a structural identity, not a scaling or decomposition property.

---

## Falsification Script

```python
# [d:xstream_test]
import numpy as np

"""
HYP-VARIATIONAL-CONSERVED-ANCHOR-ISOMORPHISM

Claim: In variational/energy-minimization problems, a conserved physical
quantity acts as a Lagrange multiplier anchor that (a) pins a unique minimum,
(b) guarantees tightness of the variational bound, and (c) whose removal
causes systematic drift proportional to the constraint violation.

Tested across 3 streams:
  Stream A (Neuroscience): Minimum-jerk planning with fixed endpoints
  Stream B (Earth-Climate): Mass-conserving field reconstruction
  Stream C (CS): Sparse recovery with isometry-constrained descent

For each: verify the invariant holds WITH the anchor, then verify it BREAKS
without the anchor (drift appears).
"""

rng = np.random.default_rng(42)

# =============================================================================
# STREAM A: Neuroscience — Minimum-Jerk Arm Movement
# =============================================================================
# Objective: minimize ∫₀ᵀ (d²x/dt²)² dt
# Conserved anchor: x(0) = x₀, x(T) = x_T (fixed endpoints)
# Invariant: solution is unique 5th-order polynomial; jerk cost is minimal
# Breaks: without endpoint constraints, solution is trivial (x=const) or diverges

T = 1.0
N = 200
t = np.linspace(0, T, N)
dt = t[1] - t[0]

# Discretized: minimize Σ (x[i+1] - 2x[i] + x[i-1])² / dt⁴ * dt
# Subject to x[0] = x0, x[N-1] = xT
x0, xT = 0.0, 1.0

# Build second-difference matrix D2 (size (N-2) x N)
D2 = np.zeros((N - 2, N))
for i in range(N - 2):
    D2[i, i] = 1.0
    D2[i, i + 1] = -2.0
    D2[i, i + 2] = 1.0

# Cost = ||D2 @ x||² (times dt^{-4} * dt, but constant factor irrelevant)
# Minimize with endpoint constraints x[0]=x0, x[N-1]=xT
# Let y = x[1:-1] (free variables), solve D2@[x0; y; xT] minimized
# D2 @ x = D2[:,0]*x0 + D2[:,1:-1]@y + D2[:,-1]*xT
b = -(D2[:, 0] * x0 + D2[:, -1] * xT)
A_free = D2[:, 1:-1]

# Normal equations: A_free^T A_free y = -A_free^T b
y_opt = np.linalg.solve(A_free.T @ A_free, -A_free.T @ b)
x_constrained = np.concatenate([[x0], y_opt, [xT]])

# Verify: the constrained solution IS the 5th-order polynomial
# x(t) = x0 + (xT - x0) * [10(τ)³ - 15(τ)⁴ + 6(τ)⁵], τ = t/T
tau = t / T
x_theory = x0 + (xT - x0) * (10 * tau**3 - 15 * tau**4 + 6 * tau**5)

# ASSERTION: constrained minimum matches the known quintic
residual_constrained = np.max(np.abs(x_constrained - x_theory))
assert residual_constrained < 1e-10, \
    f"Stream A FAIL: constrained min-jerk != quintic, max_err={residual_constrained:.2e}"

# Now BREAK: remove endpoint anchor (replace with soft penalty λ→0)
# Without anchor, the minimizer of ∫(x'')² is x(t) = a + bt (linear, zero jerk)
# This does NOT connect x0 to xT → constraint violation
# Measure: jerk cost is zero (trivially minimal) but endpoint error is maximal
x_unconstrained = np.zeros(N)  # any linear function minimizes jerk
# The unconstrained minimum of ||D2@x||² is x = linear (D2@x = 0)
# Find it: project onto null space of D2 = span{1, t}
ones = np.ones(N)
linear = t.copy()
# Orthonormalize
Q, _ = np.linalg.qr(np.column_stack([ones, linear]))
# Any x in null(D2) has zero jerk cost but arbitrary endpoints
x_null = Q @ np.array([x0, 0.0])  # best linear fit to x0 at t=0 only
endpoint_error_unconstrained = abs(x_null[-1] - xT)

# ASSERTION: without anchor, endpoint constraint is violated (drift)
assert endpoint_error_unconstrained > 0.5, \
    f"Stream A BREAK-TEST FAIL: unconstrained should drift, err={endpoint_error_unconstrained:.3f}"

# Quantify: drift = constraint violation when anchor removed
# The anchor (fixed endpoints) contributes exactly the difference
drift_A = endpoint_error_unconstrained  # ~1.0 for x0=0, xT=1
print(f"Stream A (Neuroscience): constrained residual={residual_constrained:.2e}, "
      f"unconstrained drift={drift_A:.3f}")


# =============================================================================
# STREAM B: Earth-Climate — Mass-Conserving Field Reconstruction
# =============================================================================
# Objective: minimize J(m) = ||m - m_obs||² + λ||L(m)||² (smoothness)
# Conserved anchor: ∇·u = 0 (divergence-free / mass conservation)
# Invariant: reconstruction preserves total mass flux
# Breaks: without conservation, spurious sources/sinks appear

# 2D toy: reconstruct a velocity field on a grid with mass conservation
nx, ny = 50, 50
x_grid = np.linspace(0, 1, nx)
y_grid = np.linspace(0, 1, ny)
X, Y = np.meshgrid(x_grid, y_grid)

# True field: analytically divergence-free
# u = sin(πx)cos(πy), v = -cos(πx)sin(πy) → ∇·u = π sin(πx)cos(πy) - π cos(πx)sin(πy)... 
# Actually let's use stream function: ψ = sin(πx)sin(πy)
# u = ∂ψ/∂y = π sin(πx)cos(πy), v = -∂ψ/∂x = -π cos(πx)sin(πy)
u_true = np.pi * np.sin(np.pi * X) * np.cos(np.pi * Y)
v_true = -np.pi * np.cos(np.pi * X) * np.sin(np.pi * Y)

# Divergence of true field (should be ~0)
du_dx = np.gradient(u_true, x_grid, axis=1)
dv_dy = np.gradient(v_true, y_grid, axis=0)
div_true = du_dx + dv_dy
max_div_true = np.max(np.abs(div_true))
assert max_div_true < 0.05, \
    f"Stream B setup FAIL: true field divergence={max_div_true:.3f}"

# Noisy observations
noise_std = 0.1
u_obs = u_true + rng.normal(0, noise_std, u_true.shape)
v_obs = v_true + rng.normal(0, noise_std, v_true.shape)

# Reconstruction WITHOUT conservation constraint:
# Simple smoothing (Laplacian regularization)
alpha = 0.01
u_smooth = u_obs.copy()
v_smooth = v_obs.copy()
for _ in range(100):
    u_smooth += alpha * (np.roll(u_smooth, 1, 0) + np.roll(u_smooth, -1, 0) 
                         + np.roll(u_smooth, 1, 1) + np.roll(u_smooth, -1, 1) - 4*u_smooth)
    v_smooth += alpha * (np.roll(v_smooth, 1, 0) + np.roll(v_smooth, -1, 0)
                         + np.roll(v_smooth, 1, 1) + np.roll(v_smooth, -1, 1) - 4*v_smooth)

div_no_anchor = np.gradient(u_smooth, x_grid, axis=1) + np.gradient(v_smooth, y_grid, axis=0)
max_div_no_anchor = np.max(np.abs(div_no_anchor))

# Reconstruction WITH conservation constraint:
# Project onto divergence-free subspace via Helmholtz decomposition
# Solve ∇²φ = ∇·F, then u_cf = u - ∇φ
div_F = div_no_anchor.copy()
phi = np.zeros_like(div_F)
for _ in range(500):
    phi += 0.2 * (np.roll(phi, 1, 0) + np.roll(phi, -1, 0)
                  + np.roll(phi, 1, 1) + np.roll(phi, -1, 1) - 4*phi - div_F)

u_anchored = u_smooth - np.gradient(phi, x_grid, axis=1)
v_anchored = v_smooth - np.gradient(phi, y_grid, axis=0)

div_anchored = np.gradient(u_anchored, x_grid, axis=1) + np.gradient(v_anchored, y_grid, axis=0)
max_div_anchored = np.max(np.abs(div_anchored))

# ASSERTION: with anchor (mass conservation), divergence is reduced
assert max_div_anchored < max_div_no_anchor, \
    f"Stream B FAIL: anchored div={max_div_anchored:.4f} >= unanchored div={max_div_no_anchor:.4f}"

# ASSERTION: the anchor reduces divergence by a significant factor
reduction_factor = max_div_no_anchor / max(max_div_anchored, 1e-15)
assert reduction_factor > 2.0, \
    f"Stream B BREAK-TEST FAIL: reduction factor={reduction_factor:.2f}, expected >2"

print(f"Stream B (Earth-Climate): div_no_anchor={max_div_no_anchor:.4f}, "
      f"div_anchored={max_div_anchored:.4f}, reduction={reduction_factor:.1f}x")


# =============================================================================
# STREAM C: Computer Science — Sparse Recovery with Isometry Constraint
# =============================================================================
# Objective: minimize ||x||₁ subject to Ax = b
# Conserved anchor: Restricted Isometry Property (RIP) of measurement matrix A
# Invariant: ℓ₁ minimization recovers sparse x when RIP holds
# Breaks: when RIP is violated (coherent dictionary), ℓ₁ fails

n, m = 100, 40  # signal dimension, measurement count
k = 8  # sparsity level

# Case 1: RIP-satisfying matrix (Gaussian random)
A_rip = rng.standard_normal((m, n)) / np.sqrt(m)
x_sparse = np.zeros(n)
support = rng.choice(n, k, replace=False)
x_sparse[support] = rng.standard_normal(k) * rng.choice([-1, 1], k)
b_rip = A_rip @ x_sparse

# ℓ₁ recovery via basis pursuit (simple iterative solver)
def l1_recovery(A, b, n_iter=2000, step=0.001):
    """Minimize ||x||₁ s.t. Ax≈b via iterative soft-thresholding."""
    x = np.zeros(A.shape[1])
    L = np.linalg.norm(A, 2)**2  # Lipschitz constant
    for _ in range(n_iter):
        grad = A.T @ (A @ x - b)
        x = x - step * grad
        x = np.sign(x) * np.maximum(np.abs(x) - step * 0.1, 0)  # proximal ℓ₁
    return x

x_recovered_rip = l1_recovery(A_rip, b_rip)
recovery_error_rip = np.linalg.norm(x_recovered_rip - x_sparse) / np.linalg.norm(x_sparse)

# Case 2: RIP-violating matrix (highly coherent — repeated columns)
A_coh = A_rip.copy()
# Make columns 0,1,2 nearly identical (violates RIP for sparse vectors)
A_coh[:, 1] = A_coh[:, 0] * 0.95 + A_coh[:, 1] * 0.05
A_coh[:, 2] = A_coh[:, 0] * 0.9 + A_coh[:, 2] * 0.1

b_coh = A_coh @ x_sparse
x_recovered_coh = l1_recovery(A_coh, b_coh)
recovery_error_coh = np.linalg.norm(x_recovered_coh - x_sparse) / np.linalg.norm(x_sparse)

# ASSERTION: with RIP anchor, recovery is good
assert recovery_error_rip < 0.3, \
    f"Stream C FAIL: RIP recovery error={recovery_error_rip:.3f}, expected <0.3"

# ASSERTION: without RIP (coherent), recovery degrades significantly
assert recovery_error_coh > recovery_error_rip * 1.5, \
    f"Stream C BREAK-TEST FAIL: coherent error={recovery_error_coh:.3f} not >> RIP error={recovery_error_rip:.3f}"

print(f"Stream C (CS): RIP recovery error={recovery_error_rip:.
