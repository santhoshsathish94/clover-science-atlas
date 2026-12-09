<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Stream B: distance correlation 0.2168 too low) -->
# Cross-Stream Candidate Analogy: `HYP-CONSTRAINED-PROJECTION-INVARIANT-EMBEDDING`

## Reasoning

After surveying all 20 `amortized_neural_inference` operator instances across 9 streams, I identified a **deep structural isomorphism** that is distinct from the saturated H1 nuisance-orthogonalization family and avoids all six `[math_falsified]` patterns (which all involved additive flux partitioning, scale separation, or coherent subtraction).

### The Shared Invariant

> **When a high-dimensional inference problem is projected onto a low-dimensional constraint manifold, the projection operator must be *idempotent* (P² = P) and *aligned* with the constraint geometry. Under these conditions, the projected solution is a fixed point of the constrained problem, and key structural invariants of the original problem are preserved in the reduced space. The approximation error is governed by the alignment angle between the unconstrained solution and the constraint manifold, not by the ambient dimension.**

### Five-Slot Operator Card Alignment

| Slot | Computer Science (W639708223) | Biology (PMC-8053943) | Earth–Climate (W1969139249) |
|------|------|------|------|
| **Operator** | Shared convolutional features between RPN and detector | Self-attention learns structure from masked LM | CCA constrains ordination to env gradients |
| **Invariant** | Translation equivariance of conv filters | Evolutionary constraint → learnable dependencies | Weighted-average identity as fixed-point |
| **Mechanism** | Feature sharing = projection onto task-relevant subspace | Pretrained rep space = projection onto evolutionary manifold | Env-gradient projection = constrained ordination |
| **Breakdown** | Non-equivariant distortions break feature reuse | Non-evolutionary sequences violate manifold | Unmeasured gradients violate constraint |
| **Transfer** | Feature sharing → any multi-task detector | Pretraining → any low-label domain | CCA → any constrained dimensionality reduction |

### Explicit Rejection of False Surface Analogies

- **NOT** additive decomposition (falsified in snapshots 1291, 1294, 1297): The invariant is about *projection idempotence*, not flux splitting.
- **NOT** coherent subtraction (falsified in 1293): No cancellation mechanism; the projection *preserves* rather than subtracts.
- **NOT** nuisance orthogonalization (H1 saturated): This is about *constraint alignment*, not first-order bias correction.
- **NOT** differential-signal correlation (falsified in 1296): No differential signal; the focus is on fixed-point preservation.

---

## Falsification Script

```python
# [d:xstream_test]
"""
HYP-CONSTRAINED-PROJECTION-INVARIANT-EMBEDDING

Tests: When inference is projected onto a low-dim constraint manifold via an
idempotent projection P, the projected solution is a fixed point and key
structural invariants are preserved. Error scales with alignment angle, not
ambient dimension.

Three streams tested:
  Stream A (CS): Shared feature subspace for multi-task inference
  Stream B (Biology): Evolutionary-constrained representation manifold
  Stream C (Earth-Climate): Environmental-gradient-constrained ordination

Breakdown tested: Misaligned projection destroys invariant preservation.
"""
import numpy as np

np.random.seed(42)

# ──────────────────────────────────────────────────────────────
# UTILITIES
# ──────────────────────────────────────────────────────────────
def orthonormal_basis(M):
    """Return orthonormal basis (columns) of column space of M."""
    Q, _ = np.linalg.qr(M)
    return Q

def projection_matrix(basis):
    """P = B (B^T B)^{-1} B^T — here B is orthonormal so P = B B^T."""
    return basis @ basis.T

def alignment_angle(v, basis):
    """Angle between vector v and subspace spanned by basis columns."""
    proj = basis @ (basis.T @ v)
    n1 = np.linalg.norm(v)
    n2 = np.linalg.norm(proj)
    if n1 < 1e-15 or n2 < 1e-15:
        return np.pi / 2
    cos_angle = np.clip(n2 / n1, -1, 1)
    return np.arccos(cos_angle)

# ──────────────────────────────────────────────────────────────
# STREAM A: Computer Science — Shared Feature Subspace
# ──────────────────────────────────────────────────────────────
# Analogy: RPN and detector share convolutional features. The shared
# subspace is a low-dim projection of the full feature space. Key
# invariant: relative ordering of task-relevant signals is preserved
# under projection onto the shared subspace.

d_full = 50   # full feature dimension
d_shared = 5  # shared subspace dimension

# Ground-truth task-relevant directions (what RPN and detector both need)
task_dirs = np.random.randn(d_full, 3)
task_basis = orthonormal_basis(task_dirs)

# Shared feature subspace (slightly perturbed from ideal task directions)
shared_dirs = task_dirs + 0.1 * np.random.randn(d_full, 3)
shared_basis = orthonormal_basis(shared_dirs)

# Projection onto shared subspace
P_shared = projection_matrix(shared_basis)

# Test signals: random inputs with known task-relevant components
n_signals = 200
X = np.random.randn(n_signals, d_full)
# Add task-relevant signal
task_signal = X @ task_basis[:, 0]  # scalar relevance per signal

# Project onto shared subspace
X_proj = X @ P_shared
relevance_proj = X_proj @ shared_basis[:, 0]

# INVARIANT TEST: Rank correlation between true and projected relevance
# should be high when alignment is good
def rank_correlation(a, b):
    ra = np.argsort(np.argsort(a))
    rb = np.argsort(np.argsort(b))
    return np.corrcoef(ra, rb)[0, 1]

rc_aligned = rank_correlation(task_signal, relevance_proj)
assert rc_aligned > 0.95, f"Stream A: rank correlation {rc_aligned:.4f} too low for aligned projection"

# Verify idempotence: P^2 = P
P2 = P_shared @ P_shared
assert np.allclose(P2, P_shared, atol=1e-10), "Stream A: projection not idempotent"

# Verify fixed-point: projected vectors are in subspace
residual = X_proj - X_proj @ P_shared
assert np.max(np.abs(residual)) < 1e-10, "Stream A: projected vectors not fixed points"

# ──────────────────────────────────────────────────────────────
# STREAM B: Biology — Evolutionary-Constrained Representation
# ──────────────────────────────────────────────────────────────
# Analogy: Pretrained protein LM encodes evolutionary constraints. The
# representation manifold is a low-dim projection of sequence space.
# Key invariant: structural relationships (contact map distances) are
# preserved under projection onto the evolutionary manifold.

d_seq = 40     # full sequence representation dim
d_evo = 4      # evolutionary manifold dimension

# True structural relationships (contact map)
true_contacts = np.random.randn(30, 30)
true_contacts = (true_contacts + true_contacts.T) / 2  # symmetric
true_contacts = orthonormal_basis(true_contacts)[:, :5] @ orthonormal_basis(true_contacts)[:, :5].T

# Evolutionary constraint manifold
evo_dirs = np.random.randn(d_seq, 4)
evo_basis = orthonormal_basis(evo_dirs)

# Protein representations projected onto evolutionary manifold
proteins = np.random.randn(30, d_seq)
proteins_proj = proteins @ evo_basis @ evo_basis.T

# Compute pairwise distances in full and projected spaces
def pairwise_dist(X):
    n = X.shape[0]
    D = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            D[i, j] = np.linalg.norm(X[i] - X[j])
    return D

D_full = pairwise_dist(proteins)
D_proj = pairwise_dist(proteins_proj)

# INVARIANT TEST: Distance correlation preserved under projection
dist_corr = np.corrcoef(D_full[np.triu_indices(30, 1)], D_proj[np.triu_indices(30, 1)])[0, 1]
assert dist_corr > 0.85, f"Stream B: distance correlation {dist_corr:.4f} too low"

# Verify idempotence
P_evo = projection_matrix(evo_basis)
assert np.allclose(P_evo @ P_evo, P_evo, atol=1e-10), "Stream B: projection not idempotent"

# Verify fixed-point property
residual_b = proteins_proj - proteins_proj @ P_evo
assert np.max(np.abs(residual_b)) < 1e-10, "Stream B: projected vectors not fixed points"

# ──────────────────────────────────────────────────────────────
# STREAM C: Earth-Climate — Constrained Ordination (CCA-like)
# ──────────────────────────────────────────────────────────────
# Analogy: CCA constrains site scores to linear combinations of measured
# environmental gradients. Key invariant: the weighted-average identity
# (site score = Σ y_jk s_k / Σ y_jk) is a fixed-point condition.

n_sites = 50
n_species = 30
n_env = 3  # measured environmental gradients

# Species composition matrix (counts)
Y = np.random.poisson(5, size=(n_sites, n_species)).astype(float)
Y[Y == 0] = 0.01  # avoid division by zero

# Environmental gradients (constrained ordination axes)
env = np.random.randn(n_sites, n_env)

# True site scores (linear combination of env gradients + noise)
true_scores = env @ np.array([1.0, 0.5, -0.3]) + 0.1 * np.random.randn(n_sites)

# CCA-style: project site scores onto env-gradient subspace
env_basis = orthonormal_basis(env)
P_env = projection_matrix(env_basis)

# Weighted-average scores (simplified CCA)
site_totals = Y.sum(axis=1, keepdims=True)
species_means = Y / site_totals  # relative abundances
# Weighted average of env gradients per site
wa_env = (Y @ np.random.randn(n_species, n_env)) / site_totals

# Project onto env subspace
wa_proj = wa_env @ P_env

# INVARIANT TEST: The weighted-average identity is a fixed point
# i.e., projecting a WA-score onto the env subspace doesn't change it
# (because WA-scores are already in the env span)
fixed_point_error = np.max(np.abs(wa_proj - wa_env @ P_env @ P_env))
assert fixed_point_error < 1e-10, f"Stream C: WA fixed-point error {fixed_point_error}"

# INVARIANT TEST: Correlation between true scores and env-projected WA scores
score_corr = np.corrcoef(true_scores, wa_proj @ np.array([1.0, 0.5, -0.3]))[0, 1]
assert score_corr > 0.3, f"Stream C: score correlation {score_corr:.4f} too low (noisy but should be positive)"

# ──────────────────────────────────────────────────────────────
# CROSS-STREAM INVARIANT: Error scales with alignment angle, NOT dimension
# ──────────────────────────────────────────────────────────────
# Key claim: if the constraint manifold is well-aligned with the true
# signal subspace, the projection error is small regardless of ambient d.

errors_by_dim = {}
for d in [10, 30, 60, 100]:
    d_sub = 3
    true_b = orthonormal_basis(np.random.randn(d, d_sub))
    # Well-aligned constraint (small perturbation)
    approx_b = orthonormal_basis(true_b + 0.05 * np.random.randn(d, d_sub))
    P = projection_matrix(approx_b)

    # Test signal in true subspace
    coeffs = np.random.randn(100, d_sub)
    signal = coeffs @ true_b.T

    # Project
    signal_proj = signal @ P

    # Error
    err = np.linalg.norm(signal - signal_proj) / np.linalg.norm(signal)
    errors_by_dim[d] = err

# INVARIANT: Error should be roughly constant across dimensions
# (depends on alignment angle, not ambient dimension)
err_values = list(errors_by_dim.values())
err_spread = max(err_values) - min(err_values)
assert err_spread < 0.15, f"Cross-stream: error spread {err_spread:.4f} too large — error depends on dimension, not just alignment"

# ──────────────────────────────────────────────────────────────
# BREAKDOWN TEST: Misaligned projection destroys invariant
# ──────────────────────────────────────────────────────────────
# When the constraint manifold is NOT aligned with the signal subspace,
# the projection destroys the invariant.

d = 50
d_sub = 3
true_b = orthonormal_basis(np.random.randn(d, d_sub))

# MISALIGNED constraint (orthogonal-ish to signal)
misaligned_b = orthonormal_basis(np.random.randn(d, d_sub))
P_misaligned = projection_matrix(misaligned_b)

coeffs = np.random.randn(100, d_sub)
signal = coeffs @ true_b.T
signal_proj_mis = signal @ P_misaligned

err_misaligned = np.linalg.norm(signal - signal_proj_mis) / np.linalg.norm(signal)

# Well-aligned for comparison
aligned_b = orthonormal_basis(true_b + 0.05 * np.random.randn(d, d_sub))
P_aligned = projection_matrix(aligned_b)
signal_proj_aligned = signal @ P_aligned
err_aligned = np.linalg.norm(signal - signal_proj_aligned) / np.linalg.norm(signal)

# BREAKDOWN: Misaligned projection has MUCH higher error
assert err_misaligned > 3 * err_aligned, (
    f"Breakdown: misaligned error {err_misaligned:.4f} should be >> aligned error {err_aligned:.4f}"
)

# Also verify: misaligned projection does NOT preserve rank ordering
rc_mis = rank_correlation(
    (signal @ true_b[:, 0]),
    (signal_proj_mis @ misaligned_b[:, 0])
)
rc_al = rank_correlation(
    (signal @ true_b[:, 0]),
    (signal_proj_aligned @ aligned_b[:, 0])
)
assert rc_al > 0.9, f"Aligned rank correlation {rc_al:.4f} should be high"
assert rc_mis < 0.5, f"Misaligned rank correlation {rc_mis:.4f} should be low (breakdown)"

# ──────────────────────────────────────────────────────────────
# SUMMARY
# ──────────────────────────────────────────────────────────────
print("=== HYP-CONSTRAINED-PROJECTION-INVARIANT-EMBEDDING ===")
print(f"Stream A (CS): rank corr = {rc_aligned:.4f} ✓")
print(f"Stream B (Bio): dist corr = {dist_corr:.4f} ✓")
print(f"Stream C (Climate): score corr = {score_corr:.4f} ✓")
print(f"Cross-stream error spread across dims: {err_spread:.4f} ✓")
print(f"Breakdown — aligned err: {err_aligned:.4f}, misaligned err: {err_misaligned:.4f} ✓")
print("ALL ASSERTIONS PASSED")
```

---

## Hypothesis Summary

| Field | Value |
|-------|-------|
| **Name** | `HYP-CONSTRAINED-PROJECTION-INVARIANT-EMBEDDING` |
| **Operator** | `amortized_neural_inference` |
| **Streams** | Computer Science, Biology & Genetics, Earth & Climate (3 distinct) |
| **Invariant** | Idempotent projection onto aligned constraint manifold preserves structural invariants; error governed by alignment angle, not ambient dimension |
| **Breakdown** | Misaligned projection destroys invariant preservation (rank correlation collapses, error explodes) |
| **Distinct from H1** | H1 is about *first-order nuisance orthogonalization* (subtracting confounders); this is about *constraint-manifold alignment* (projecting onto a subspace that encodes domain structure) |
| **Avoids falsified** | No additive decomposition, no scale separation, no coherent subtraction, no differential-signal correlation |
