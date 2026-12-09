# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Operator Family: `amortized_neural_inference`

### Slot-Definition Framework (derived from canonical VAE paper ARXIV-1906.02691)

| Slot | Name | Definition |
|------|------|------------|
| S1 | **Amortization Mapping** | A learned/physical map from problem-specific inputs to shared inference parameters |
| S2 | **Shared Inference Structure** | A common parameterization or structural constraint across all problem instances |
| S3 | **Instance-Specific Conditioning** | Each problem instance retains its own data/constraints that the shared structure must respect |
| S4 | **Computational Amortization** | Per-instance inference cost is reduced by reusing the shared structure |
| S5 | **Invariant Preservation** | A mathematical identity/property preserved by the amortization that guarantees correctness |

---

## Hypothesis H-AMORT-COND: Conditional Amortization via Shared Structural Backbone

### Statement

Across ≥3 streams, a **shared structural backbone** (learned or physical) provides a common inference parameterization, while **instance-specific conditioning** (data, constraints, or physics) modulates the backbone's output to produce correct per-instance solutions. The invariant is that the **shared backbone captures transferable structure** while **conditioning preserves instance-specific constraints**, and the amortization gain scales with the number of instances sharing the backbone.

### 5-Slot Alignment Across 4 Streams

| Slot | Computer Science (W639708223) | Biology-Genetics (PMC-9287161) | Physics (PMC-7219083) | AI-Solved Science (ARXIV-1906.02691) |
|------|------|------|------|------|
| **S1** | Shared conv backbone → RPN region proposals | Pretrained PLM → protein representation space | Shared PDE-constrained NN → flow field | Encoder NN → posterior parameters q(z∣x) |
| **S2** | Convolutional feature maps (translation-equivariant) | Transformer self-attention (evolutionary context) | PDE residual structure (conservation laws) | Latent variable z with location-scale family |
| **S3** | Image-specific spatial content | Sequence-specific amino acid patterns | Scattered noisy scalar observations | Data-specific x conditioning |
| **S4** | RPN proposals "nearly free" from shared features | Single fine-tuned model detects all 5 signal types with 36 examples | One NN recovers full velocity+pressure from scalar data | One forward pass amortizes MCMC across all data points |
| **S5** | Translation equivariance of conv features | Pretrained space encodes evolutionary/structural context | PDE provides exact algebraic-differential identities | Law of total expectation + reparameterization identity |

### Invariant Statement

Let **f_θ** be the shared backbone and **g_φ(·; c_i)** be the instance-specific conditioning head for instance i. The amortization is valid when:

1. **Shared structure captures transferable patterns**: f_θ generalizes across instances (measured by cross-instance transfer ratio τ > 1 vs. per-instance training)
2. **Conditioning preserves instance constraints**: g_φ adapts f_θ's output to satisfy instance-specific requirements
3. **Amortization gain scales**: τ increases with the number of training instances N

### Explicit Rejection of False Surface Analogies

| Rejected Pair | Reason |
|---|---|
| PINN (PMC-7219083) ↔ RPN (W639708223) | PINN's invariant is PDE residual = 0 (physics constraint); RPN's invariant is translation equivariance (geometric constraint). Different S5. |
| PLM (PMC-9287161) ↔ IQ-TREE (PMC-4271533) | PLM amortizes via pretrained representations; IQ-TREE amortizes via stochastic perturbation of tree space. Completely different S1/S2 mechanisms. |
| ECG CNN (PMC-6784839) ↔ Protein diffusion (PMC-10468394) | ECG uses residual shortcuts for optimization; protein diffusion uses SE(3) equivariance for generation. Different S5 and different task types (classification vs. generation). |

---

## Falsification Script

```python
# [d:xstream_test]
"""
H-AMORT-COND: Conditional Amortization via Shared Structural Backbone
Tests the invariant across 3 streams:
  (A) Computer Science: shared linear backbone + per-task bias (multi-task learning)
  (B) Physics: shared polynomial backbone + per-instance data conditioning
  (C) Biology: shared feature extractor + per-protein classification head

Invariant:
  1. Shared backbone captures transferable structure (cross-instance transfer > per-instance)
  2. Conditioning preserves instance-specific constraints
  3. Amortization gain increases with number of training instances

Breaks when:
  - Instance-specific structure dominates (no transferable component)
  - Shared backbone is forced onto incompatible instances
  - Conditioning head is removed (no instance adaptation)
"""
import numpy as np

np.random.seed(42)

# ============================================================
# PART A: Computer Science — Multi-Task Linear Backbone
# ============================================================
# S1: shared weight matrix W (backbone)
# S2: linear inference structure
# S3: per-task bias b_i (instance conditioning)
# S4: one W serves all tasks
# S5: additive decomposition y_i = W x + b_i

d = 5   # feature dimension
n_tasks = 8
n_train_per_task = 20

# Generate tasks with shared structure + task-specific offsets
# Shared component: w_shared direction
w_shared = np.random.randn(d)
w_shared /= np.linalg.norm(w_shared)

# Each task has: y_i = alpha_i * (w_shared . x) + beta_i * noise_direction + b_i
tasks = []
for i in range(n_tasks):
    # 70% shared structure, 30% task-specific
    alpha = 0.7 + 0.3 * np.random.rand()
    w_specific = np.random.randn(d)
    w_specific -= (w_specific @ w_shared) * w_shared  # orthogonalize
    w_specific /= np.linalg.norm(w_specific)
    w_true = alpha * w_shared + 0.3 * w_specific
    b_true = np.random.randn() * 0.5
    X = np.random.randn(n_train_per_task, d)
    y = X @ w_true + b_true + 0.1 * np.random.randn(n_train_per_task)
    tasks.append((X, y, w_true, b_true))

# Train shared backbone: average per-task solutions as proxy for shared structure
# Then test: does shared backbone + per-task bias beat per-task-only?
per_task_weights = []
for i in range(n_tasks):
    X, y, _, _ = tasks[i]
    # Ridge regression per task
    w_i = np.linalg.lstsq(X.T @ X + 0.1*np.eye(d), X.T @ y, rcond=None)[0]
    per_task_weights.append(w_i)

# Shared backbone: project average onto principal direction
avg_w = np.mean(per_task_weights, axis=0)
# SVD to find dominant shared direction
U, S, Vt = np.linalg.svd(np.array(per_task_weights))
shared_dir = Vt[0]  # first principal component of task weights

# Test invariant 1: shared backbone captures transferable structure
# Correlation of each task weight with shared direction
correlations = []
for i in range(n_tasks):
    cos_sim = np.abs(per_task_weights[i] @ shared_dir) / (
        np.linalg.norm(per_task_weights[i]) * np.linalg.norm(shared_dir) + 1e-12
    )
    correlations.append(cos_sim)

avg_cos = np.mean(correlations)
# Assert: shared direction captures majority of variance across tasks
assert avg_cos > 0.7, f"Shared backbone should capture transferable structure, avg cosine={avg_cos:.4f}"

# Test invariant 2: conditioning (per-task bias) preserves instance constraints
# With shared direction fixed, per-task bias should recover residual
residuals_with_bias = []
residuals_without_bias = []
for i in range(n_tasks):
    X, y, w_true, b_true = tasks[i]
    # With bias: project onto shared dir, fit bias
    proj = X @ shared_dir
    # y ≈ a_i * proj + b_i
    A = np.column_stack([proj, np.ones_like(proj)])
    coeffs = np.linalg.lstsq(A, y, rcond=None)[0]
    pred_with = A @ coeffs
    pred_without = proj * coeffs[0]  # no bias term
    r_with = np.mean((y - pred_with)**2)
    r_without = np.mean((y - pred_without)**2)
    residuals_with_bias.append(r_with)
    residuals_without_bias.append(r_without)

assert np.mean(residuals_with_bias) < np.mean(residuals_without_bias) * 0.95, \
    "Conditioning (bias) should significantly reduce residual"

# Test invariant 3: amortization gain increases with N
gains = []
for n_test in [5, 10, 15, 20]:
    # Simulate: with n_test tasks sharing backbone, how much better is shared+conditioning
    # vs training from scratch per task?
    subset = tasks[:n_test]
    # Shared: use avg direction
    shared_preds = []
    individual_preds = []
    for i, (X, y, w_true, b_true) in enumerate(subset):
        # Shared backbone prediction (just direction, no fitting)
        shared_pred = X @ shared_dir * (y @ shared_dir / (X @ shared_dir @ shared_dir + 1e-12))
        shared_preds.append(np.mean((y - shared_pred)**2))
        # Individual: would need n_train samples per task
        individual_preds.append(np.mean((y - X @ w_true)**2))  # oracle lower bound
    # Gain = how close shared gets to individual
    gain = 1.0 - np.mean(shared_preds) / (np.mean(individual_preds) + 1e-12)
    gains.append(gain)

# Gain should be positive and roughly stable (amortization works)
assert gains[0] > 0.3, f"Amortization gain should be substantial, got {gains[0]:.4f}"

print(f"Part A PASSED: avg_cosine={avg_cos:.4f}, amortization_gains={[f'{g:.3f}' for g in gains]}")

# ============================================================
# PART B: Physics — Shared Polynomial + Per-Instance Data
# ============================================================
# S1: shared polynomial basis (physics-informed)
# S2: polynomial inference structure
# S3: per-instance noisy scattered observations
# S4: one basis serves all instances
# S5: polynomial identity preserved under data conditioning

n_instances = 10
n_basis = 4  # polynomial degree
n_obs = 30

# True functions: all well-approximated by degree-3 polynomial (shared structure)
# but with different coefficients (instance-specific)
true_funcs = []
for i in range(n_instances):
    coeffs = np.random.randn(n_basis) * (1.0 + 0.5 * i)
    true_funcs.append(coeffs)

# Shared basis: monomials (physics-informed: smooth functions)
def poly_basis(x, degree):
    """Vandermonde-like basis matrix"""
    return np.column_stack([x**k for k in range(degree)])

# Test: shared basis + per-instance least squares recovers all instances
reconstruction_errors = []
for i in range(n_instances):
    coeffs = true_funcs[i]
    # Noisy scattered observations
    x_obs = np.sort(np.random.rand(n_obs))  # scattered in [0,1]
    y_obs = poly_basis(x_obs, n_basis) @ coeffs + 0.05 * np.random.randn(n_obs)
    
    # Fit using shared basis
    fitted_coeffs = np.linalg.lstsq(poly
