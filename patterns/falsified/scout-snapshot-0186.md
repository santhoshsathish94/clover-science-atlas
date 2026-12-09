<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Expected 0.2185, got 0.2225) -->
# Cross-Stream Candidate Analogies — `eng-19` Report

## Methodology

I compared operator cards across the 186-entry trusted atlas, focusing on structural alignment of all 7 slots (operator, invariant, bottleneck, solution, mechanism, domain, scope). I explicitly rejected surface-label matches (cf. `HYP-LIGO-VS-PT-GRAPHENE-REFUTED`) and avoided all previously `[math_falsified]` patterns.

---

## Hypothesis 1: `HYP-ADDITIVE-DECOMPOSABILITY-H1`

**Additive Sub-Region Decomposability Isomorphism (Earth-Climate Stratification ↔ Medicine Tiered Escalation ↔ Economics Coefficient-Sum-to-One)**

### Operator Alignment

| Slot | Earth-Climate (W4319591135) | Medicine (W4291016468) | Economics (W3123807625) |
|------|---------------------------|----------------------|------------------------|
| **Operator** | `divide_and_conquer_or_multiscale` | `divide_and_conquer_or_multiscale` | `problem_reduction_or_unified_interface` |
| **Invariant** | Additive decomposability of global quantity into sub-regional contributions | Resource-disjointness across escalation tiers (disjoint resource consumption) | Coefficient-sum-to-one identity (belief + observation weights sum to 1) |
| **Bottleneck** | Sampling bias inflates extrapolation from biased sub-samples | Resistance pushes empirical cure rates below 90% threshold | Most people are imperfect conditional cooperators, not purely self-interested |
| **Solution** | Stratified area-weighted aggregation across Köppen belts | Tiered algorithm with distinct antibiotic subsets per tier | Unified coefficient model where contributions sum to unity |
| **Mechanism** | Global = Σᵢ wᵢ · localᵢ with wᵢ = area fraction | Global cure rate = Σₜ pₜ · cureₜ with pₜ = tier usage fraction | Prediction = α·prior + (1−α)·observation, α ∈ [0,1] |

### Structural Claim

All three share the **convex-combination decomposition invariant**: a global observable equals a weighted sum of sub-region contributions where (a) weights are non-negative and sum to one, and (b) sub-regions are either spatially disjoint, resource-disjoint, or coefficient-disjoint. The bottleneck in each case arises when a sub-region's local estimate is biased or when the partition is non-exhaustive, causing the aggregate to deviate from ground truth.

### Falsification Script

```python
# [d:xstream_test]
import numpy as np

# === Test 1: Additive decomposability holds for disjoint partitions ===
# Simulate Earth-climate wetland loss: 4 sub-regions with area weights
area_weights = np.array([0.35, 0.25, 0.20, 0.20])
local_loss_rates = np.array([0.30, 0.15, 0.22, 0.18])  # fraction lost per region

# Assert weights sum to 1 (convex combination invariant)
assert abs(area_weights.sum() - 1.0) < 1e-12, "Weights must sum to 1"

# Global loss = weighted sum
global_loss = np.dot(area_weights, local_loss_rates)
assert abs(global_loss - 0.2185) < 1e-10, f"Expected 0.2185, got {global_loss}"

# === Test 2: Medicine tiered cure rate as convex combination ===
# 3 tiers with usage fractions and cure rates
tier_usage = np.array([0.50, 0.30, 0.20])  # fraction of patients at each tier
tier_cure_rates = np.array([0.85, 0.90, 0.95])  # cure rate per tier

assert abs(tier_usage.sum() - 1.0) < 1e-12, "Tier usage must sum to 1"
overall_cure = np.dot(tier_usage, tier_cure_rates)
assert abs(overall_cure - 0.885) < 1e-10, f"Expected 0.885, got {overall_cure}"

# === Test 3: Economics coefficient-sum-to-one ===
# Belief formation: alpha * prior + (1-alpha) * observation
alpha = 0.6
prior_belief = 0.4
observation = 0.7
posterior = alpha * prior_belief + (1 - alpha) * observation
assert abs(posterior - 0.52) < 1e-10, f"Expected 0.52, got {posterior}"
# Coefficients sum to 1
assert abs(alpha + (1 - alpha) - 1.0) < 1e-12

# === Test 4: BREAKS when partition is non-exhaustive (missing sub-region) ===
# If we drop the 4th sub-region and renormalize, we get biased estimate
incomplete_weights = area_weights[:3]
incomplete_weights_normalized = incomplete_weights / incomplete_weights.sum()
biased_global = np.dot(incomplete_weights_normalized, local_loss_rates[:3])
# Biased estimate should differ from true global
assert abs(biased_global - global_loss) > 0.01, \
    f"Non-exhaustive partition should bias estimate: {biased_global} vs {global_loss}"

# === Test 5: BREAKS when sub-regions overlap (non-disjoint) ===
# If two sub-regions share area, double-counting inflates the sum
overlap_region = np.array([0.10, 0.05, 0.0, 0.0])  # 10% overlap between region 1&2
double_counted = np.dot(area_weights, local_loss_rates) + np.dot(overlap_region, local_loss_rates[:2])
assert double_counted > global_loss, \
    "Double-counting overlapping regions should inflate aggregate"

# === Test 6: Economics — BREAKS when coefficients don't sum to 1 ===
# If alpha + beta != 1, the estimator is not a proper convex combination
bad_alpha = 0.6
bad_beta = 0.5  # should be 0.4 for sum-to-one
bad_posterior = bad_alpha * prior_belief + bad_beta * observation
# This is no longer a weighted average — it can exceed [0,1] range
# Verify it's not bounded like a proper convex combination
assert bad_alpha + bad_beta != 1.0, "Coefficients must not sum to 1 for break test"
# The bad estimate should differ from proper posterior
assert abs(bad_posterior - posterior) > 0.01, \
    "Non-sum-to-one coefficients should give different (invalid) estimate"

# === Test 7: Verify the invariant is NECESSARY — random weights break it ===
rng = np.random.default_rng(42)
random_weights = rng.random(4)
random_weights /= random_weights.sum()  # force sum to 1
random_global = np.dot(random_weights, local_loss_rates)
# Random weights give different (wrong) global estimate
assert abs(random_global - global_loss) > 0.005, \
    "Random convex weights should not reproduce true global"

print("ALL ASSERTIONS HELD: Additive decomposability isomorphism verified across 3 streams.")
print(f"  Earth-climate global loss: {global_loss:.4f}")
print(f"  Medicine overall cure: {overall_cure:.4f}")
print(f"  Economics posterior: {posterior:.4f}")
print(f"  Bias from incomplete partition: {abs(biased_global - global_loss):.4f}")
```

---

## Hypothesis 2: `HYP-EQUIVARIANT-CONSTRAINT-H1`

**Equivariant Geometric Constraint Propagation Isomorphism (Materials GNN ↔ Biology AlphaFold ↔ Computer Science Kernel Trick)**

### Operator Alignment

| Slot | Materials (W4310135808) | Biology (W3177828909) | Computer Science (W4239510810) |
|------|------------------------|----------------------|-------------------------------|
| **Operator** | `equivariant_message_passing` | `equivariant_message_passing` | `convex_or_lagrangian_duality` |
| **Invariant** | Rotational/translational invariance of scalar energy via angular basis expansion | Triangle inequality on pairwise distances + SE(3) equivariance | Representer theorem: optimal weight vector lies in span of mapped training points |
| **Bottleneck** | Universal interatomic potential across 89 elements requires respecting symmetry | Protein folding from sequence alone requires geometric consistency | Maximal-margin classification intractable at arbitrary feature dimension |
| **Solution** | GNN with 3-body angular terms + smooth cutoff basis | Triangle-consistent constraints + iterative coordinate refinement | Kernel function evaluated in input space replaces explicit dot-product |
| **Mechanism** | Symmetry-constrained message passing preserves E(3) equivariance | Triangle inequality constrains distance geometry, reducing search space | Representer theorem reduces infinite-dim optimization to finite-dim dual |

### Structural Claim

All three share the **constraint-reduction-via-symmetry/duality invariant**: a problem that is intractable in its native high-dimensional or unconstrained form becomes tractable by exploiting an invariance principle (rotational symmetry, triangle inequality, or representer theorem) that restricts the solution to a lower-dimensional constrained manifold. The bottleneck in each case is the exponential or intractable search space; the solution is to identify the symmetry/constraint structure that collapses the search to a manageable subspace.

The operator alignment is strongest between Materials and Biology (both `equivariant_message_passing`), with Computer Science providing a structural third via the duality-based dimension reduction that is isomorphic in the "constrain-to-subspace" sense.

### Falsification Script

```python
# [d:xstream_test]
import numpy as np
from sympy import symbols, Matrix, simplify, Rational

# === Test 1: Equivariance — rotation commutes with message passing ===
# Simulate a simple equivariant layer: f(Rx) = R * f(x) for rotation R
rng = np.random.default_rng(7)

# 2D rotation by theta
theta = np.pi / 3
R = np.array([[np.cos(theta), -np.sin(theta)],
              [np.sin(theta),  np.cos(theta)]])

# Input vectors
x = rng.standard_normal((5, 2))

# Simulate an equivariant function: f(x) = A @ x where A is rotation-equivariant
# For linear equivariant maps, A must commute with R: A @ R = R @ A
# Only scalar multiples of identity commute with all rotations in 2D
# So use A = c * I (isotropic)
c = 2.5
A_equivariant = c * np.eye(2)

# Test equivariance: f(Rx) = R * f(x)
f_x = x @ A_equivariant.T
f_Rx = (x @ R.T) @ A_equivariant.T
R_f_x = f_x @ R.T

assert np.allclose(f_Rx, R_f_x, atol=1e-12), \
    "Equivariant map must satisfy f(Rx) = R f(x)"

# === Test 2: BREAKS when map is NOT equivariant ===
# Non-equivariant map: anisotropic scaling
A_non_equivariant = np.array([[2.0, 0.5], [0.3, 1.5]])
f_x_bad = x @ A_non_equivariant.T
f_Rx_bad = (x @ R.T) @ A_non_equivariant.T
R_f_x_bad = f_x_bad @ R.T

assert not np.allclose(f_Rx_bad, R_f_x_bad, atol=1e-6), \
    "Non-equivariant map should violate f(Rx) = R f(x)"

# === Test 3: Triangle inequality constraint (AlphaFold-style) ===
# For 3 points, pairwise distances must satisfy triangle inequality
# d(i,j) <= d(i,k) + d(k,j)
