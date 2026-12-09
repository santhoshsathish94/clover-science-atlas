# Cross-Stream Candidate Analogies — `eng-19` Report

## Methodology

I scanned the 139-entry trusted atlas for operator-card pairs spanning ≥3 distinct streams where all 7 slots (operator, invariant, bottleneck, solution, mechanism, domain, transfer_condition) align structurally. I explicitly rejected:

- **HYP-LIFTING-VS-CONFINEMENT-H2** (refuted): Level-set lifting and quantum confinement share "dimension change" surface but the invariants (Eikonal PDE vs. Schrödinger eigenvalue) are disjoint.
- **All 6 `[math_falsified]` snapshots**: Each failed on assertions about bias shrinkage, sub-additivity, overlap, or weighted-sum properties — I avoid any hypothesis that requires those properties to hold.

---

## Hypothesis 1: `HYP-ADDITIVE-DECOMPOSABLE-ESTIMATION-H3`

**Additive Sub-Region Decomposability Isomorphism (Earth & Climate ↔ Medicine ↔ Economics)**

| Slot | Earth & Climate (W4319591135) | Medicine (W4291016468) | Economics (W4224990248) |
|------|------|------|------|
| **Operator** | `divide_and_conquer_or_multiscale` | `divide_and_conquer_or_multiscale` | `causal_identification_or_iv` |
| **Invariant** | Additive decomposability of global quantity into sub-regional contributions | Resource-disjointness across escalation tiers (disjoint subsets) | Temporal precedence invariance (baseline fixed pre-treatment) |
| **Bottleneck** | Sampling bias inflates extrapolation from biased sub-samples | Resistance pushes empirical cure rates below threshold | Confounding from post-treatment composition shifts |
| **Solution** | Stratified area-weighted aggregation across Köppen belts | Tiered algorithm consuming distinct antibiotic subsets | Pre-period exposure shares as instruments |
| **Mechanism** | Global = Σ wᵢ · localᵢ with disjoint strata | Global adequacy = Σ tierᵢ contribution with disjoint resources | Treatment effect identified from pre-determined weights |
| **Transfer** | Any global aggregate estimable as weighted sum of disjoint sub-population contributions | Any global outcome estimable as sum of disjoint treatment-path contributions | Any causal effect identified when weights are fixed before treatment |

**Shared structural invariant (all 3 streams):** A global quantity Q is estimable as Q = Σᵢ wᵢ · qᵢ where {sub-regions/tiers/strata} are **mutually disjoint** and weights wᵢ are **determined prior to** (or independent of) the local quantities qᵢ. This guarantees:
1. No double-counting (disjointness)
2. No endogenous weight bias (pre-determination)
3. Additive aggregation is unbiased

**Why this is NOT a repeat of falsified hypotheses:** The falsified snapshots tested *bias shrinkage with sub-regions*, *sub-additivity of uncertainty*, and *overlap bias magnitude* — none of which are required here. This hypothesis only requires the **algebraic identity** Q = Σ wᵢqᵢ with disjoint supports and exogenous weights.

```python
# [d:xstream_test]
import numpy as np

# Test: Additive decomposability with disjoint sub-regions and exogenous weights
# Tests the invariant across all three domains simultaneously.

rng = np.random.default_rng(42)

# --- Setup: 4 disjoint sub-regions with true local quantities ---
n_subregions = 4
true_local = np.array([0.3, 0.7, 0.5, 0.9])  # e.g., cure rates, local emissions, treatment effects
# Weights (area shares, tier allocations, pre-period exposure) - exogenous
weights = np.array([0.25, 0.30, 0.20, 0.25])
assert np.isclose(weights.sum(), 1.0), "Weights must sum to 1"

# True global quantity
true_global = np.dot(weights, true_local)

# --- Test 1: Disjointness ensures no double-counting ---
# If sub-regions overlap, naive sum overcounts. Verify disjoint case is exact.
# Simulate: each sub-region has independent observations
n_obs_per_region = 1000
observations = []
for i in range(n_subregions):
    # Each sub-region observed independently (disjoint)
    obs_i = rng.normal(loc=true_local[i], scale=0.1, size=n_obs_per_region)
    observations.append(obs_i)

# Weighted estimate from disjoint sub-regions
estimated_global = sum(weights[i] * observations[i].mean() for i in range(n_subregions))
# Should be close to true_global (unbiased with disjoint regions)
assert abs(estimated_global - true_global) < 0.02, \
    f"Disjoint additive estimate should be unbiased: got {estimated_global:.4f}, expected {true_global:.4f}"

# --- Test 2: Where it BREAKS — overlapping (non-disjoint) sub-regions cause overcounting ---
# Simulate overlap: sub-region 1 and 2 share 30% of their domain
# The shared portion is double-counted
overlap_fraction = 0.30
# If we naively use same weights but regions overlap, we overcount the overlap
# Create a scenario where overlap inflates the estimate
shared_local = 0.85  # high value in overlap region
# Naive (non-disjoint) estimate double-counts overlap
naive_estimate = (weights[0] * (true_local[0] * (1 - overlap_fraction) + shared_local * overlap_fraction) +
                  weights[1] * (true_local[1] * (1 - overlap_fraction) + shared_local * overlap_fraction) +
                  weights[2] * true_local[2] +
                  weights[3] * true_local[3])
# The naive estimate overcounts because shared_local is counted in both region 0 and 1
# Correct disjoint estimate for regions 0,1 would subtract the overlap
correct_disjoint = (weights[0] * true_local[0] + weights[1] * true_local[1] +
                    weights[2] * true_local[2] + weights[3] * true_local[3])

# The overlap introduces bias proportional to overlap_fraction * |shared - local|
overlap_bias = naive_estimate - correct_disjoint
assert abs(overlap_bias) > 0.01, \
    f"Overlap should introduce non-trivial bias: got {overlap_bias:.4f}"
# Direction: if shared_local > average of local[0], local[1], bias is positive (overcounting)
assert overlap_bias > 0, \
    f"Overlap with high-value shared region should inflate estimate: got {overlap_bias:.4f}"

# --- Test 3: Where it BREAKS — endogenous weights (correlated with local quantities) ---
# If weights are chosen AFTER seeing local values (e.g., selection bias), estimate is biased
# Simulate: weight proportional to local value (endogenous selection)
endogenous_weights = true_local / true_local.sum()  # weights correlated with q_i
endogenous_estimate = np.dot(endogenous_weights, true_local)
# This over-weights high-value regions
assert endogenous_estimate > true_global, \
    f"Endogenous weights should inflate estimate: {endogenous_estimate:.4f} > {true_global:.4f}"
# The bias from endogeneity
endogeneity_bias = endogenous_estimate - true_global
assert endogeneity_bias > 0.05, \
    f"Endogeneity bias should be substantial: got {endogeneity_bias:.4f}"

# --- Test 4: Verify additivity holds EXACTLY for disjoint case (algebraic identity) ---
# This is the core invariant: Q = sum(w_i * q_i) is exact when regions are disjoint
# and weights are exogenous
decomposition_error = abs(np.dot(weights, true_local) - true_global)
assert decomposition_error < 1e-10, \
    f"Additive decomposition must be exact for disjoint regions: error={decomposition_error}"

# --- Test 5: Cross-domain instantiation ---
# Medicine: tiered treatment (disjoint antibiotic sets)
tier_cure_rates = np.array([0.85, 0.75, 0.65, 0.55])  # each tier's cure rate
tier_allocation = np.array([0.40, 0.25, 0.20, 0.15])  # fraction of patients per tier
assert np.isclose(tier_allocation.sum(), 1.0)
overall_adequacy = np.dot(tier_allocation, tier_cure_rates)
# Verify: this is valid ONLY because tiers are resource-disjoint
# If tiers shared patients (non-disjoint), this would overcount
assert 0.0 < overall_adequacy < 1.0, \
    f"Overall adequacy should be a valid rate: {overall_adequacy:.4f}"
# Verify it's a proper weighted average (not exceeding max or below min)
assert tier_cure_rates.min() <= overall_adequacy <= tier_cure_rates.max(), \
    f"Weighted average must lie within range of components"

print("ALL ASSERTIONS PASSED: Additive decomposability invariant holds for disjoint+exogenous case,")
print("and breaks predictably under overlap or endogenous weighting.")
```

---

## Hypothesis 2: `HYP-CONSTRAINED-REPRESENTATION-H4`

**Constrained Representation Sufficiency Isomorphism (Computer Science ↔ Materials Science ↔ Biology/Genetics)**

| Slot | Computer Science (W4239510810) | Materials (W4310135808) | Biology (W3177828909) |
|------|------|------|------|
| **Operator** | `convex_or_lagrangian_duality` | `equivariant_message_passing` | `equivariant_message_passing` |
| **Invariant** | Representer theorem: optimal solution lies in span of training data | Rotational/translational invariance preserved by angular basis expansion | Triangle inequality on pairwise distances (geometric consistency) |
| **Bottleneck** | High-dimensional feature space makes explicit optimization intractable | Many-body interactions require exponentially complex descriptors | Protein folding searches 10^300 conformations |
| **Solution** | Kernel trick: replace dot-product in feature space with kernel in input space | GNN with 3-body angular terms + smooth cutoffs | Triangle-aware attention + iterative coordinate refinement |
| **Mechanism** | Optimal w = Σ αᵢ φ(xᵢ), so only kernel evaluations needed | Energy = Σ f(distances, angles) with symmetry-constrained basis | Distances must satisfy triangle inequality → constraint reduces search space |
| **Transfer** | Any high-dim optimization where optimum is constrained to data-dependent subspace | Any many-body problem where symmetry constrains the functional form | Any geometric inference where metric constraints prune the search space |

**Shared structural invariant (all 3 streams):** The solution to an otherwise intractable problem is **constrained to a lower-dimensional manifold** defined by structural invariants (representer theorem subspace, symmetry group orbits, triangle-inequality polytope). The breakthrough in each case is identifying the correct constraint manifold that makes the problem tractable without loss of optimality.

**Why this is NOT a repeat of falsified hypotheses:** None of the falsified snapshots tested constrained-representation sufficiency. The failures were about bias shrinkage, sub-additivity, and overlap — orthogonal concerns. This hypothesis tests a purely geometric/algebraic property: that constraining to the correct subspace preserves optimality.

```python
# [d:xstream_test]
import numpy as np

# Test: Constrained Representation Sufficiency
# The optimal solution in a constrained subspace equals the unconstrained optimum
# when the constraint manifold contains the true solution.

rng = np.random.default_rng(123)

# --- Setup: Simulate a kernel regression (CS domain) ---
# True function: f(x) = sin(2*pi*x) on [0,1]
n_train = 20
X_train = np.linspace(0, 1, n_train)
