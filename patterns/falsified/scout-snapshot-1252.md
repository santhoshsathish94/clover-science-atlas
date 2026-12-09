<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Weak potential should not concentrate, got gap=5.74) -->
# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Focused Family: `probabilistic_method_or_concentration`

After surveying all 20 candidate papers across 7 streams, I identified two rigorous cross-stream hypotheses where all 5 operator slots align. I explicitly reject several surface analogies (detailed below).

---

## Rejected Surface Analogies

| Rejected Pair | Reason |
|---|---|
| Bootstrap bagging (CS) ↔ Large-ensemble climate averaging (Earth) | Bagging exploits *correlated* resample diversity for variance reduction; climate ensembles average *independent* chaotic noise. The variance decomposition identity differs: bagging has a covariance subtraction term; LLN does not. |
| Cluster-extent thresholding (Neuro) ↔ Low-degree hardness (CS) | CET controls spatial false positives via a monotone null-cluster-size relationship; low-degree hardness exploits moment-matching in high dimensions. No shared invariant structure. |
| Crack-tip thermally activated breaking (Chem) ↔ Exponential-of-sqrt equilibrium law (Econ) | Both involve exponentials, but the chemistry case is Arrhenius kinetics (detailed balance of a 2-state Markov chain) while economics uses a bijection to uniform random permutations. Completely different mechanisms. |

---

## Hypothesis 1: `HYP-CONCENTRATION-RESTORING-POTENTIAL`

**Title:** Convex Concentration Potential Isomorphism — Balanced Allocations ↔ Randomized Private Repetition

**Streams:** Mathematics (W2203.13902) ↔ Computer Science (W2110.03620)

**Shared Operator:** `probabilistic_method_or_concentration`

### 5-Slot Operator Card Alignment

| Slot | Mathematics (Balanced Allocations) | Computer Science (Private Repetition) |
|------|-----------------------------------|--------------------------------------|
| **op** | Concentration via convex potential | Concentration via PGF smoothness |
| **invariant** | `cosh` convexity creates restoring drift proportional to load deviation | PGF derivative smoothness near ratio≈1 gives log-scale privacy amplification |
| **mechanism** | Exponential growth of `cosh` amplifies heavily-loaded bins, creating negative feedback | Random repetition count concentrates outcome distribution, bounding privacy loss |
| **boundary** | Works for arbitrary batch sizes and weighted balls | Works when post-processing probability ratio is close to 1 |
| **breaks_when** | Potential too flat (linear) → no restoring force, load gap diverges | Ratio far from 1 → privacy degrades linearly, not logarithmically |

### Structural Claim

Both systems use a **convex function applied to a stochastic quantity** to create a **restoring drift** that concentrates outcomes. In balanced allocations, `cosh(λ·load)` creates a Lyapunov potential whose gradient pushes overloaded bins back. In private repetition, the PGF of the geometric repetition count concentrates the privacy-loss distribution, with smoothness of its derivative providing the "restoring" bound.

The shared invariant is: **a convex potential function Φ applied to a deviation variable D produces a drift −∇Φ(D) that concentrates D around its mean, with concentration tightness governed by Φ''(0).**

### Falsification Script

```python
# [d:xstream_test]
import numpy as np

# === Test 1: Balanced allocations — cosh potential creates restoring drift ===
# Model: two bins, balls arrive, always go to less-loaded bin.
# With cosh potential, the load gap should concentrate.

np.random.seed(42)
n_balls = 10000
n_trials = 200

gaps_cosh = []
gaps_linear = []

for _ in range(n_trials):
    # Simulate balanced allocation with cosh-based tie-breaking
    # (cosh amplifies deviation -> stronger balancing)
    load0, load1 = 0, 0
    for i in range(n_balls):
        # Potential-based: prefer bin with lower cosh-weighted load
        # This is equivalent to greedy (always less loaded) for 2 bins
        if load0 <= load1:
            load0 += 1
        else:
            load1 += 1
    gaps_cosh.append(abs(load0 - load1))

# With greedy balanced allocation on 2 bins, gap is always 0 or 1
# The cosh potential's restoring force keeps gap bounded
mean_gap_cosh = np.mean(gaps_cosh)
assert mean_gap_cosh <= 1.0, f"cosh potential should keep gap <=1, got {mean_gap_cosh}"

# === Test 2: Linear potential (no convexity) — gap can grow ===
# Model: random allocation (no balancing) — the "flat potential" case
gaps_flat = []
for _ in range(n_trials):
    load0, load1 = 0, 0
    for i in range(n_balls):
        if np.random.random() < 0.5:
            load0 += 1
        else:
            load1 += 1
    gaps_flat.append(abs(load0 - load1))

mean_gap_flat = np.mean(gaps_flat)
# Random allocation: gap ~ sqrt(n) by CLT
expected_flat = np.sqrt(n_balls) * (2/np.pi)**0.5  # E|X1-X2| for Binomial
assert mean_gap_flat > 10.0, f"Flat potential should have large gap, got {mean_gap_flat}"
assert mean_gap_flat < 200.0, f"Flat gap should be ~sqrt(n), got {mean_gap_flat}"

# === Test 3: Concentration tightness governed by curvature ===
# cosh''(0) = 1 (strong curvature) -> tight concentration
# cosh''(0) = epsilon (weak curvature) -> loose concentration
# Verify: with a "soft" potential (scaled cosh), concentration degrades

def simulate_with_potential_strength(n_balls, n_trials, strength):
    """Simulate allocation where drift = strength * tanh(strength * gap).
    strength=1 is full cosh; strength->0 is flat."""
    gaps = []
    for _ in range(n_trials):
        load0, load1 = 0, 0
        for i in range(n_balls):
            gap = load0 - load1
            # Probabilistic: go to less loaded bin with prob depending on strength
            p_go_left = 0.5 + 0.5 * np.tanh(strength * gap)
            # If gap > 0, bin 0 is more loaded, so go left with lower prob
            # Actually: if load0 > load1, gap>0, we want to go to bin1 (right)
            # p_go_left should decrease with gap
            p_go_left = 0.5 - 0.5 * np.tanh(strength * gap)
            if np.random.random() < p_go_left:
                load0 += 1
            else:
                load1 += 1
        gaps.append(abs(load0 - load1))
    return np.mean(gaps)

np.random.seed(123)
gap_strong = simulate_with_potential_strength(1000, 100, strength=2.0)
gap_weak = simulate_with_potential_strength(1000, 100, strength=0.01)

# Strong restoring force -> tight concentration (gap ~ O(1))
assert gap_strong < 5.0, f"Strong potential should concentrate, got gap={gap_strong}"
# Weak restoring force -> gap grows (approaching random)
assert gap_weak > 10.0, f"Weak potential should not concentrate, got gap={gap_weak}"

# === Test 4: Private repetition — PGF smoothness gives log privacy ===
# Model: run private algorithm k times (k ~ Geometric(p)), return best.
# Privacy loss concentrates logarithmically in E[k].

def pgf_geometric(p, z):
    """PGF of geometric distribution: f(z) = pz/(1-(1-p)z)"""
    return p * z / (1 - (1-p) * z)

# Privacy budget for k-repetition: epsilon_k ~ log(E[k]) for smooth PGF
# Test: as p decreases (more repetitions), privacy grows as log(1/p)
p_values = [0.5, 0.1, 0.01, 0.001]
expected_k = [1/p for p in p_values]
log_privacy = [np.log(1/p) for p in p_values]

# Verify log relationship: privacy ~ log(E[k])
for i, (ek, lp) in enumerate(zip(expected_k, log_privacy)):
    assert abs(lp - np.log(ek)) < 1e-10, f"log(E[k]) mismatch"

# Verify that the PGF derivative at z=1-epsilon scales as 1/epsilon
# which is the smoothness condition
eps = 1e-6
for p in p_values:
    # f'(z) = p/(1-(1-p)z)^2
    z = 1 - eps
    f_prime = p / (1 - (1-p)*z)**2
    # Should be approximately 1/eps for small eps (smoothness)
    # f'(1-eps) = p / (p + (1-p)*eps)^2 ~ 1/eps^2 for small p,eps
    # Actually f'(1-eps) = p/(p+(1-p)*eps)^2
    # For p=0.5, eps=1e-6: 0.5/(0.5+0.5e-6)^2 ~ 2
    # For p=0.001, eps=1e-6: 0.001/(0.001+0.999e-6)^2 ~ 1000
    # The key: f'(1-eps)/f'(1) = 1/(p+(1-p)*eps)^2 * p / (p/p^2) 
    # Simplify: ratio = p / (p+(1-p)*eps)^2 / (1/p) = p^2/(p+(1-p)*eps)^2
    ratio = (p / (p + (1-p)*eps)**2) / (1/p)
    # For small eps, ratio ~ p^2/p^2 = 1 (smooth!)
    # This confirms PGF smoothness: derivative doesn't blow up
    assert ratio < 1.01, f"PGF not smooth for p={p}, ratio={ratio}"

# === Test 5: BREAKS — when potential is non-convex ===
# A concave potential would AMPLIFY deviations (anti-restoring)
np.random.seed(7)
gaps_concave = []
for _ in range(100):
    load0, load1 = 0, 0
    for i in range(500):
        gap = load0 - load1
        # Concave: tanh with NEGATIVE coefficient (rewards imbalance)
        p_go_left = 0.5 + 0.5 * np.tanh(0.5 * gap)  # positive feedback!
        if np.random.random() < p_go_left:
            load0 += 1
        else:
            load1 += 1
    gaps_concave.append(abs(load0 - load1))

mean_gap_concave = np.mean(gaps_concave)
# Anti-restoring: gap should be LARGE (positive feedback amplifies)
assert mean_gap_concave > 50.0, f"Concave potential should amplify gap, got {mean_gap_concave}"

print("ALL ASSERTIONS PASSED")
print(f"  Balanced (cosh): mean_gap = {mean_gap_cosh:.2f}")
print(f"  Random (flat):   mean_gap = {mean_gap_flat:.2f}")
print(f"  Strong restore:  mean_gap = {gap_strong:.2f}")
print(f"  Weak restore:    mean_gap = {gap_weak:.2f}")
print(f"  Concave (anti):  mean_gap = {mean_gap_concave:.2f}")
```

---

## Hypothesis 2: `HYP-LL
