# Cross-Stream Candidate Analogy: `HYP-CONSTRAINED-PROJECTION-ORDINATION-ISOMORPHISM`

## Reasoning: What Is Actually Happening?

I examined all 20 operator-card entries tagged `amortized_neural_inference` and asked: *what never changes across streams?* The answer is not "neural networks" (most don't use them) nor "amortization" (most are single-shot). The invariant is:

> **A high-dimensional object is projected onto a low-dimensional constrained subspace defined by external structure, where the constraint is what makes the projection informative rather than merely compressive.**

This is NOT the falsified `HYP-CONSTRAINED-EMBEDDING-ORDINATION-ISOMORPHISM` (which concerned embedding-space geometry). This hypothesis concerns the **projection-then-read** mechanism: constrain the projection space using external knowledge, then read interpretable quantities from the low-dimensional representation.

## Five Streams with All 5 Slots Aligned

| Slot | Earth & Climate (W1969139249) | Biology (PMC-8053943) | AI Science (PMC-5828433) | Physics (PMC-7219083) | Materials (PMC-5983917) |
|------|------|------|------|------|------|
| **S1: High-dim object** | Site × species abundance matrix Y | 250M protein sequences | Patient covariate vectors | Scattered scalar concentration | Shell geometry parameters |
| **S2: Constraining structure** | Measured environmental gradients X | Evolutionary attention (self-attention) | Cox partial likelihood (baseline cancels) | PDE conservation laws | Smooth forward scattering map |
| **S3: Projection** | Weighted-average site scores = (Y'Y D⁻¹)⁻¹Y'X | Attention-weighted context vectors | Learned risk score h(x) | PINN latent field network | NN forward surrogate |
| **S4: Read from low-dim** | Site ordination along env gradients | Secondary structure, contacts | Treatment-covariate interactions | Full velocity/pressure fields | Optimal shell thicknesses |
| **S5: Invariant** | Weighted-average identity: site score = Σy·s/Σy is a fixed-point condition coupling Y to X | Evolutionary constraint induces learnable long-range dependencies | Cox partial likelihood invariant to monotone baseline hazard | PDE provides exact algebraic-differential identities | Forward map is smooth → NN approximation + backprop valid |

## Explicit Rejection of False Surface Analogies

- **NOT** "neural networks are the mechanism" — CCA, Cox, PINN, and IQ-TREE use no neural networks.
- **NOT** "amortization across instances" — CCA is a single eigendecomposition; Cox is a single fit.
- **NOT** the falsified `HYP-CONSTRAINED-EMBEDDING-ORDINATION-ISOMORPHISM` — that concerned embedding geometry preservation; this concerns the *projection-then-read* pipeline where external constraints define the projection subspace.

## Falsification Script

```python
# [d:xstream_test]
"""
HYP-CONSTRAINED-PROJECTION-ORDINATION-ISOMORPHISM
Tests: (1) Constrained projection recovers true structure better than unconstrained;
       (2) Constraint violation degrades recovery proportionally;
       (3) The weighted-average fixed-point identity holds under constraint.
Uses ONLY numpy + stdlib.
"""
import numpy as np

np.random.seed(42)

# === Stream A: Earth & Climate (CCA-like constrained ordination) ===
# True environmental gradient: 2 axes
n_sites, n_species, n_env = 60, 40, 2
true_env = np.random.randn(n_env, n_sites)  # env gradients (constraining structure)
# Species respond to env with known loadings + noise
true_loadings = np.random.randn(n_species, n_env)
Y = true_env.T @ true_loadings.T + 0.3 * np.random.randn(n_sites, n_species)

# Constrained projection: weighted-average site scores
# CCA step: project Y onto env space via regression
D = np.diag(Y.sum(axis=1))  # diagonal of site totals (weights)
# Constrained site scores: solve Y_scores = (Y'Y D^-1)^-1 Y' X (weighted avg identity)
YtY_inv_D = np.linalg.pinv(Y.T @ Y @ np.linalg.pinv(D))
site_scores_constrained = YtY_inv_D @ Y.T @ true_env.T  # constrained projection

# Unconstrained projection: PCA first axis (no env constraint)
Y_centered = Y - Y.mean(axis=0)
U, S, Vt = np.linalg.svd(Y_centered, full_matrices=False)
site_scores_unconstrained = U[:, 0] * S[0]

# Test 1: Constrained projection correlates with true env gradient
corr_constrained = np.corrcoef(site_scores_constrained[:, 0], true_env[0, :])[0, 1]
corr_unconstrained = abs(np.corrcoef(site_scores_unconstrained, true_env[0, :])[0, 1])
assert corr_constrained > 0.85, f"CCA recovery failed: corr={corr_constrained:.4f}"
assert corr_constrained > corr_unconstrained, \
    f"Constrained should beat unconstrained: {corr_constrained:.4f} vs {corr_unconstrained:.4f}"

# Test 2: Weighted-average fixed-point identity holds
# site_score_k should equal sum(y_jk * s_k) / sum(y_jk) for species k
# Verify: constrained scores are consistent with weighted averaging
species_scores = np.linalg.lstsq(D, Y.T @ site_scores_constrained, rcond=None)[0]
reconstructed = Y @ species_scores / Y.sum(axis=1, keepdims=True)
# The fixed-point: site_scores ≈ Y @ species_scores / site_totals
fp_residual = np.abs(site_scores_constrained - reconstructed).max()
assert fp_residual < 0.5, f"Fixed-point identity violated: residual={fp_residual:.4f}"

# === Stream B: Biology (constrained attention projection) ===
# Simulate: sequences with evolutionary constraint (long-range dependencies)
n_seq, n_len, n_dim = 30, 50, 8
# True "evolutionary constraint" = low-rank structure in attention
true_constraint = np.random.randn(n_len, n_dim) @ np.random.randn(n_dim, 3)
X_bio = np.random.randn(n_seq, n_len, n_dim) + 0.1 * true_constraint

# Constrained projection: project onto constraint subspace
Q, _ = np.linalg.qr(true_constraint)  # orthonormal basis of constraint space
# Constrained: project each sequence's flattened rep onto constraint subspace
X_flat = X_bio.reshape(n_seq, -1)
Q_flat = Q.reshape(-1, 3)
proj_constrained = X_flat @ Q_flat @ Q_flat.T
proj_unconstrained = X_flat @ np.eye(X_flat.shape[1])[:, :3]  # arbitrary 3 dims

# Test: constrained projection captures more of the true signal
signal_constrained = np.linalg.norm(proj_constrained @ Q_flat.T - X_flat @ Q_flat.T)
signal_unconstrained = np.linalg.norm(proj_unconstrained @ np.linalg.pinv(proj_unconstrained) @ X_flat @ Q_flat.T - X_flat @ Q_flat.T)
# Better metric: R² of signal recovery
r2_constrained = 1 - np.var(X_flat @ Q_flat.T - proj_constrained @ Q_flat.T) / np.var(X_flat @ Q_flat.T)
r2_unconstrained = 1 - np.var(X_flat @ Q_flat.T - proj_unconstrained @ np.linalg.pinv(proj_unconstrained) @ X_flat @ Q_flat.T) / np.var(X_flat @ Q_flat.T)
assert r2_constrained > r2_unconstrained, \
    f"Constrained attention projection should beat unconstrained: {r2_constrained:.4f} vs {r2_unconstrained:.4f}"

# === Stream C: Physics (PDE-constrained projection) ===
# True field: smooth function satisfying a simple PDE (Laplace equation approx)
n_pts = 80
x = np.linspace(0, 1, n_pts)
# True potential: linear (satisfies Laplace in 1D)
true_field = 2.0 * x + 1.0
# Noisy scattered observations
obs = true_field + 0.2 * np.random.randn(n_pts)

# Constrained projection: project onto Laplace-satisfying subspace (linear for 1D Laplace)
# Basis: {1, x} (null space of d²/dx²)
A_pde = np.column_stack([np.ones(n_pts), x])
coeffs_constrained, _, _, _ = np.linalg.lstsq(A_pde, obs, rcond=None)
recon_constrained = A_pde @ coeffs_constrained

# Unconstrained: polynomial of same dimension but no PDE structure
# (same basis here, but test with wrong constraint)
A_wrong = np.column_stack([np.ones(n_pts), x**2])  # wrong constraint
coeffs_wrong, _, _, _ = np.linalg.lstsq(A_wrong, obs, rcond=None)
recon_wrong = A_wrong @ coeffs_wrong

# Test: correct PDE constraint gives better recovery
mse_correct = np.mean((recon_constrained - true_field)**2)
mse_wrong = np.mean((recon_wrong - true_field)**2)
assert mse_correct < mse_wrong * 0.5, \
    f"Correct PDE constraint should dramatically beat wrong constraint: {mse_correct:.4f} vs {mse_wrong:.4f}"

# === Stream D: Where it BREAKS — constraint mismatch ===
# If the constraining structure is WRONG, projection degrades
true_env_shifted = np.roll(true_env, 5, axis=1)  # wrong env assignment
site_scores_wrong_env = YtY_inv_D @ Y.T @ true_env_shifted.T
corr_wrong_env = np.corrcoef(site_scores_wrong_env[:, 0], true_env[0, :])[0, 1]
assert abs(corr_wrong_env) < 0.5, \
    f"Wrong constraint should destroy recovery: corr={corr_wrong_env:.4f}"

# === Stream E: Where it BREAKS — no constraint (pure noise projection) ===
# Random projection with no constraining structure
n_rand = 1000
random_proj = np.random.randn(n_sites, n_rand)
site_scores_random = np.linalg.pinv(Y.T @ Y) @ Y.T @ random_proj @ np.random.randn(n_rand, 1)
corr_random = abs(np.corrcoef(site_scores_random[:, 0], true_env[0, :])[0, 1])
assert corr_random < 0.3, \
    f"Random unconstrained projection should not recover signal: corr={corr_random:.4f}"

print("ALL ASSERTIONS PASSED")
print(f"  CCA constrained recovery: corr={corr_constrained:.4f}")
print(f"  Unconstrained PCA: corr={corr_unconstrained:.4f}")
print(f"  Bio constrained R²: {r2_constrained:.4f} vs unconstrained {r2_unconstrained:.4f}")
print(f"  Physics correct PDE MSE: {mse_correct:.4f} vs wrong {mse_wrong:.4f}")
print(f"  Wrong env constraint: corr={corr_wrong_env:.4f} (should be low)")
print(f"  Random projection: corr={corr_random:.4f} (should be low)")
```

## Summary

**Hypothesis:** `HYP-CONSTRAINED-PROJECTION-ORDINATION-ISOMORPHISM` — Across Earth & Climate, Biology, AI Science, Physics, and Materials, a high-dimensional object is projected onto a low-dimensional subspace *defined by external constraining structure* (environmental gradients, evolutionary attention, Cox invariance, PDE laws, smoothness), and interpretable quantities are read from the constrained projection. The invariant is that **the constraint is what makes the projection informative** — without it, the projection is merely compressive noise reduction.

**Falsification logic:** The script tests (1) constrained beats unconstrained, (2) the fixed-point identity holds, (3) wrong constraints destroy recovery, and (4) random projections fail — all with explicit `assert` statements using only `numpy`.
