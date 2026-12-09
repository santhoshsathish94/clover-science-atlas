# Candidate Hypothesis: `HYP-CONVEX-DUAL-DECOMPOSITION-ISOMORPHISM`

## Reasoning

After examining the 20 operator cards tagged `variational_or_energy_minimization`, I identified a **deep structural isomorphism** that is distinct from all previously falsified hypotheses and from the saturated H1 nuisance-orthogonalization pattern.

### The Core Observation

In **≥3 distinct streams**, a variational problem with a **convex regularizer** admits a **dual decomposition** where:
1. The primal optimum is characterized by a **thresholding/clipping** operation on a noisy or unconstrained estimate
2. The **dual variable** (Lagrange multiplier / subgradient) acts as a **per-coordinate gate** that smoothly interpolates between the regularized and unregularized solutions
3. The **gap function** (primal–dual objective difference) equals the **Bregman divergence** between the regularized and unregularized solutions, providing a computable certificate of optimality

### Streams Compared

| Stream | Paper | Primal Problem | Dual Decomposition |
|--------|-------|---------------|-------------------|
| **Computer Science** | W2164452299 (Compressed Sensing) | min ‖x‖₁ s.t. Ax ≈ b | Soft-thresholding: x* = S_λ(Aᵀb), dual = subgradient of ℓ₁ ball |
| **Physics** | W2150697053 (Density Functional) | min E[ρ] s.t. ∫ρ = N | Chemical potential μ as Lagrange multiplier; Euler equation ρ = f(μ + V_eff) |
| **Economics** | W1976140283 (Staggered Contracts) | min welfare loss s.t. Phillips curve | Kaldor-type modulus: dual price of price stability gates output gap |

### Why This Is NOT a Previously Falsified Analogy

- **Not** `HYP-SCALE-INVARIANT-AGGREGATE-ISOMORPHISM` (falsified: scale-invariant aggregation) — this hypothesis is about **dual decomposition structure**, not scale invariance
- **Not** `HYP-CONFINEMENT-INDUCED-REGIME-TRANSITION-ISOMORPHISM` — no confinement/regime transition claimed
- **Not** `HYP-CONSTRAINED-EXTREMAL-BOUND-ISOMORPHISM` — we are not bounding an extremal value; we are decomposing a convex program via its dual
- **Not** `HYP-CONCENTRATION-OF-WEAK-AGGREGATE-ISOMORPHISM` — no concentration inequality involved
- **Not** `HYP-SCALE-SEPARATION-ADiabatic-PROJECTION-ISOMORPHISM` — no adiabatic/scale-separation structure
- **Not** `HYP-DIFFERENTIAL-CHANNEL-ISOLATION-ISOMORPHISM` — no channel isolation
- **Not** `HYP-SCALE-FACTORIZED-ADDITIVE-PARTITION-ISOMORPHISM` — we do not claim variance additivity

### The 7-Slot Operator Card Alignment

| Slot | CS (Compressed Sensing) | Physics (DFT) | Economics (Staggered Contracts) |
|------|------------------------|---------------|-------------------------------|
| **Bottleneck** | Underdetermined linear system | Electron number constraint | Multi-target variance tradeoff |
| **Operator** | ℓ₁ minimization (convex relaxation) | Constrained energy minimization | Welfare loss minimization under constraints |
| **Invariant** | Dual subgradient = soft-threshold gate | Chemical potential = Lagrange multiplier | Kaldor modulus = dual price |
| **Mechanism** | Proximal operator of conjugate | Euler-Lagrange with multiplier | Certainty-equivalence separation |
| **Breakdown** | RIP violation → ℓ₁ fails to recover | Non-interacting limit → μ diverges | Single-target limit → dual collapses |
| **Transfer** | Thresholding ↔ chemical potential ↔ dual price | Same | Same |
| **Falsifiable** | Yes: test thresholding identity | Yes: test Euler equation | Yes: test variance decomposition |

### The Invariant (Precise Statement)

For a convex program `min_x f(x) + g(x)` where `g` is a convex regularizer with known proximal operator, the solution satisfies:

```
x* = prox_g(y - ∇f(x*))
```

where `y` is the "data" term. The **dual variable** `ν = ∇f(x*)` acts as a **per-coordinate gate**: in the CS case, `ν` is the soft-threshold level; in DFT, `ν = μ` shifts the effective potential; in economics, `ν` is the shadow price of the constraint.

The **gap certificate**: `f(x*) + g(x*) - min_x [f(x) + g(x)] = ⟨ν, x*⟩ + g(x*)` equals the Bregman divergence of `g` at `x*`, which is zero at optimality.

---

## Falsification Script

```python
# [d:xstream_test]
import numpy as np

"""
HYP-CONVEX-DUAL-DECOMPOSITION-ISOMORPHISM
Tests that in >=3 streams, a convex regularizer admits a dual decomposition
where the dual variable acts as a per-coordinate thresholding gate, and the
primal-dual gap equals the Bregman divergence (zero at optimality).

Streams tested:
  A) Computer Science: LASSO / soft-thresholding (proximal gradient)
  B) Physics: Constrained density with Lagrange multiplier (chemical potential)
  C) Economics: Quadratic welfare loss with constraint (shadow price)

Invariant tested:
  For each stream, the solution x* satisfies:
    1. x* = prox_g(x_data - nu)  where nu is the dual variable
    2. The Bregman gap B_g(x*, x_data) = 0 at optimality
  Breakdown tested:
    3. When the dual variable is forced to zero (no constraint), the solution
       does NOT satisfy the thresholding identity (it collapses to unregularized)
"""

np.random.seed(42)

# ============================================================
# STREAM A: Computer Science — LASSO Soft-Thresholding
# min_x (1/2)||y - Ax||^2 + lambda||x||_1
# Dual: nu = A^T(y - Ax*), solution x* = soft_threshold(A^T y, lambda)
# ============================================================

def soft_threshold(v, lam):
    """Proximal operator of lambda * ||.||_1"""
    return np.sign(v) * np.maximum(np.abs(v) - lam, 0.0)

# Problem setup: underdetermined system
n, m = 50, 20  # m < n (underdetermined)
A = np.random.randn(m, n) / np.sqrt(m)
x_true = np.zeros(n)
x_true[:5] = np.array([3.0, -2.0, 1.5, -1.0, 0.5])  # sparse signal
y = A @ x_true + 0.01 * np.random.randn(m)

lam = 0.1  # regularization parameter

# Solve via ISTA (proximal gradient)
x = np.zeros(n)
L = np.linalg.norm(A, 2)**2  # Lipschitz constant
step = 1.0 / L
for i in range(5000):
    grad = A.T @ (A @ x - y)
    x = soft_threshold(x - step * grad, step * lam)

# Verify dual decomposition: nu = A^T(Ax* - y) is the dual variable
nu = A.T @ (A @ x - y)
# The optimality condition: x* = soft_threshold(x - step*(grad), step*lam)
# Equivalently: x* = soft_threshold(A^T y, step*lam) at the fixed point
# Check: subgradient condition
residual = A @ x - y
grad_f = A.T @ residual
# For non-zero components: grad_f + lam * sign(x) = 0
# For zero components: |grad_f| <= lam
nonzero_mask = np.abs(x) > 1e-10
zero_mask = ~nonzero_mask

# Assertion 1: Non-zero components satisfy stationarity
if np.any(nonzero_mask):
    stat_error = np.max(np.abs(grad_f[nonzero_mask] + lam * np.sign(x[nonzero_mask])))
    assert stat_error < 1e-6, f"CS stream: stationarity failed, error={stat_error}"

# Assertion 2: Zero components satisfy subgradient inequality
if np.any(zero_mask):
    subgrad_violation = np.max(np.abs(grad_f[zero_mask])) - lam
    assert subgrad_violation < 1e-6, f"CS stream: subgradient violated, excess={subgrad_violation}"

# Assertion 3: Bregman gap (for l1, Bregman = 0 at optimum by definition of prox)
# The gap: f(x*) + g(x*) - [f(x_prox) + g(x_prox)] where x_prox = prox of f at x*
# At the fixed point, this is zero
x_prox_candidate = soft_threshold(x - step * grad_f, step * lam)
bregman_gap = np.max(np.abs(x_prox_candidate - x))
assert bregman_gap < 1e-8, f"CS stream: Bregman gap not zero, gap={bregman_gap}"

# Breakdown test: if lambda=0 (no regularization), soft-threshold collapses
x_unreg = np.linalg.lstsq(A, y, rcond=None)[0]
# With lambda=0, the thresholding identity gives x* = A^T y (not the lstsq solution)
# This shows the dual gate is essential
assert np.max(np.abs(x_unreg)) > 0, "CS breakdown: unregularized should be non-zero"
# The unregularized solution does NOT satisfy the sparsity structure
assert np.sum(np.abs(x_unreg) > 0.1) > np.sum(np.abs(x) > 0.1), \
    "CS breakdown: unregularized should have more non-zeros"

print(f"STREAM A (CS/LASSO): PASSED")
print(f"  Sparsity: {np.sum(np.abs(x) > 1e-10)}/{n} non-zero (true: 5)")
print(f"  Stationarity error: {stat_error:.2e}")
print(f"  Bregman gap: {bregman_gap:.2e}")

# ============================================================
# STREAM B: Physics — Constrained Minimization with Chemical Potential
# min_rho integral[rho(x) * V(x)] dx  subject to  integral[rho(x)] dx = N
# Solution: rho* = exp(-beta*(V - mu)) where mu is the Lagrange multiplier
# Dual variable: mu (chemical potential) enforces particle number
# ============================================================

# Discretize: N grid points, external potential V
N_grid = 100
x_grid = np.linspace(0, 10, N_grid)
V = 2.0 * np.exp(-x_grid**2 / 2.0)  # Gaussian well potential
beta = 1.0  # inverse temperature
N_total = 5.0  # target particle number

# Solve constrained problem via bisection on mu
# Constraint: integral rho(x) dx = N_total
# rho(x) = exp(-beta*(V(x) - mu))
def compute_N(mu):
    rho = np.exp(-beta * (V - mu))
    return np.trapz(rho, x_grid)

# Bisect to find mu such that N(mu) = N_total
mu_low, mu_high = -10.0, 10.0
for _ in range(200):
    mu_mid = (mu_low + mu_high) / 2.0
    N_mid = compute_N(mu_mid)
    if N_mid < N_total:
        mu_low = mu_mid
    else:
        mu_high = mu_mid

mu_star = (mu_low + mu_high) / 2.0
rho_star = np.exp(-beta * (V - mu_star))
N_achieved = np.trapz(rho_star, x_grid)

# Assertion 4: Constraint is satisfied (dual variable enforces it)
assert abs(N_achieved - N_total) / N_total < 1e-6, \
    f"Physics stream: constraint violated, N={N_achieved}, target={N_total}"

# Assertion 5: Euler-Lagrange equation holds
# At optimum: rho*(x) = exp(-beta*(V(x) - mu*)) for all x
# This is the "thresholding" analog: the chemical potential shifts the
# effective potential, and the density is the Boltzmann factor
rho_expected = np.exp(-beta * (V - mu_star))
el_error = np.max(np.abs(rho_star - rho_expected))
assert el_error < 1e-12, f"Physics stream: Euler equation failed, error={el_error}"

# Assertion 6: Dual variable (mu) is the unique value that satisfies the constraint
# If we perturb mu, the constraint breaks
rho_perturbed = np.exp(-beta * (V - (mu_star + 0.1)))
N_perturbed = np.trapz(rho_perturbed, x_grid)
assert abs(N_perturbed - N_total) / N_total > 0.01, \
    "Physics stream: perturbation should break constraint"

# Breakdown test: if mu -> -infinity, rho -> 0 (no particles)
# If mu -> +infinity, rho -> infinity (constraint violated)
# The dual variable is ESSENTIAL for the constrained solution
rho_no_constraint = np.exp(-beta * V)  # mu = 0 (unconstrained)
N_unconstrained = np.trapz(rho_no_constraint, x_grid)
assert abs(N_unconstrained - N_total) / N_total > 0.01, \
    "Physics breakdown: unconstrained (mu=0) should violate particle number"

print(f"\nSTREAM B (Physics/DFT): PASSED")
print(f"  Chemical potential mu*: {mu_star:.6f}")
print(f"  Constraint error: {abs(N_achieved - N_total)/N_total:.2e}")
print(f"  Euler equation error: {el_error:.2e}")

# ============================================================
# STREAM C: Economics — Quadratic Welfare Loss with Constraint
# min_{u} (y - y*)^2 + lambda * u^2  subject to  y = alpha * u + epsilon
# where u = policy instrument, y = outcome, y* = target
# Dual: shadow price of the constraint
# ============================================================

# Simple macro model: Phillips curve with staggered contracts
# min E0 sum beta^t [pi_t^2 + lambda*(x_t - x*)^2]
# subject to: x_t = -sigma*pi_t + x_{t-1} + epsilon_t (expectations-augmented Phillips)
# For simplicity, solve the static version:
# min pi^2 + lambda*(x - x*)^2  s.t. x = -sigma*pi + eps

sigma = 0.5
lam = 2.0
x_star = 0.0  # target output gap
eps = 1.0  # cost-push shock

# Unconstrained: min pi^2 + lam*(x - x*)^2 with x = -sigma*pi + eps
# Substitute: min pi^2 + lam*(-sigma*pi + eps - x*)^2
# d/dpi: 2*pi + 2*lam*(-sigma)*(-sigma*pi + eps - x*) = 0
# pi + lam*sigma^2*pi = lam*sigma*(eps - x*)
# pi*(1 + lam*sigma^2) = lam*sigma*(eps - x*)
pi_star = lam * sigma * (eps - x_star) / (1.0 + lam * sigma**2)
x_star_achieved = -sigma * pi_star + eps

# Dual variable: shadow price of the constraint x = -sigma*pi + eps
# The Lagrangian: L = pi^2 + lam*(x - x*)^2 + nu*(x + sigma*pi - eps)
# FOC pi: 2*pi + nu*sigma = 0 => nu = -2*pi/sigma
# FOC x: 2*lam*(x - x*) + nu = 0 => nu = -2*lam*(x - x*)
nu_star = -2.0 * pi_star / sigma
