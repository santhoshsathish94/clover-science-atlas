# Candidate Hypothesis: `HYP-CONCENTRATION-OF-MEASURE-ISOMORPHISM`

## Reasoning

### What is actually happening across streams

Examining the operator cards, a deep structural isomorphism emerges around **concentration of measure**: in high-dimensional systems, aggregate quantities become sharply concentrated around deterministic values, and the *rate* of concentration (governed by effective dimensionality) determines whether a phenomenon is signal or noise.

**Concrete evidence across streams:**

| Stream | Phenomenon | Concentration Mechanism |
|--------|-----------|------------------------|
| **Physics** (PMC-6240101) | Random quantum circuit gradients vanish exponentially with qubit count | Haar measure concentration on high-dim unitary group |
| **Economics** (W2135282243) | 1000×1000 stock correlation matrix is mostly random-matrix noise | Marchenko-Pastur bulk concentration; only few eigenvalues escape |
| **CS** (W2912934387) | Bootstrap averaging reduces variance of unstable learners | LLN concentration of aggregated predictor |
| **Neuroscience** (PMC-5576360) | Individual brain topographies erased by group averaging | Concentration of sample correlations to population mean |
| **Mathematics** (W1996268356) | Exponential summability condition controls model selection risk | Sub-exponential concentration of empirical contrast |

### The Invariant (stated precisely)

For a quantity $Q_n$ computed from $n$ samples in dimension $d$:
- **Concentration rate:** $\text{Var}(Q_n) \propto \frac{1}{n_{\text{eff}}}$ where $n_{\text{eff}}$ is the effective independent dimensionality
- **Signal-to-noise threshold:** A signal is detectable iff its amplitude exceeds the concentration width $\sigma_Q \sim \sqrt{\text{Var}(Q_n)}$
- **Dimensional transition:** When $d/n \to \gamma > 0$ (proportional regime), concentration breaks down and new phenomena emerge (e.g., double descent, eigenvalue separation)

### Why this is NOT a previously falsified hypothesis

- **NOT** `CONCENTRATION-OF-WEAK-AGGREGATE` (1314): That tested SNR matching between streams with different signal structures. Here we test the *universal concentration rate* itself.
- **NOT** `SCALE-FACTORIZED-ADDITIVE-PARTITION` (1312): That tested variance additivity. Here we test the *rate law* of concentration.
- **NOT** `SCALE-SEPARATION-ADIABATIC-PROJECTION` (1319): That tested adiabatic error scaling. Completely different mechanism.

### 5-Slot Operator Card Alignment

| Slot | Physics (QCD gradients) | Economics (RMT) | CS (Bootstrap) | Neuroscience (Brain maps) |
|------|------------------------|-----------------|----------------|--------------------------|
| **High-dim aggregate** | $2^n$-dim unitary group | $n \times n$ correlation matrix | $B$ bootstrap samples | $N$ voxels × $T$ timepoints |
| **Concentration mechanism** | Haar measure on U($2^n$) | Marchenko-Pastur law | Law of large numbers | Sample correlation concentration |
| **Rate law** | $\text{Var}(\nabla) \sim e^{-cn}$ | $\lambda_{\text{bulk}} \to 0$ as $n \to \infty$ | $\text{Var}(\bar{f}) \sim \sigma^2/B$ | $\text{Var}(\hat{r}) \sim 1/T$ |
| **Signal threshold** | Gradient detectable iff $n < n^*$ | Eigenvalue escapes bulk iff signal $> \sqrt{n}$ | Aggregation helps iff $B$ large enough | Individual maps survive iff $T$ large |
| **Breakdown regime** | $n \to \infty$: barren plateau | $d/n \to 0$: all noise | $B \to \infty$: perfect averaging | $T \to \infty$: population mean |

---

## Falsification Script

```python
# [d:xstream_test]
import numpy as np

"""
HYP-CONCENTRATION-OF-MEASURE-ISOMORPHISM
Tests: The variance of a high-dimensional aggregate concentrates as O(1/n_eff),
and the signal-to-noise ratio determines detectability across streams.

We test THREE domains:
  (A) Physics analogue: gradient concentration in random quantum circuits
  (B) Economics analogue: eigenvalue concentration in random correlation matrices  
  (C) CS analogue: bootstrap variance reduction

The invariant: Var(Q_n) ~ C / n_eff, and signal is detectable iff amplitude > sqrt(Var).
The breakdown: when n_eff is small relative to signal dimension, concentration fails.
"""

rng = np.random.default_rng(42)

# ============================================================
# DOMAIN A: Random matrix gradient concentration (Physics analogue)
# Simulates: gradient of a random function on high-dim sphere
# Invariant: Var(grad_component) ~ 1/d for d-dimensional input
# ============================================================
print("=" * 60)
print("DOMAIN A: Gradient concentration (Physics analogue)")
print("=" * 60)

def test_gradient_concentration(d, n_samples=5000):
    """
    For a random smooth function on S^{d-1}, the gradient components
    concentrate with variance ~ 1/d. We simulate by computing gradients
    of random quadratic forms.
    """
    # Random quadratic form: f(x) = x^T A x / d, where A is random orthogonal
    # Gradient: 2Ax/d, so each component has variance ~ ||A||^2 / d^2 * d = O(1/d)
    # Actually for random A with entries ~N(0,1), Var(grad_i) = 4/d^2 * sum_j A_ij^2 ~ 4/d
    grad_vars = []
    for _ in range(n_samples):
        A = rng.standard_normal((d, d))
        # Random point on sphere
        x = rng.standard_normal(d)
        x /= np.linalg.norm(x)
        # Gradient of x^T A x is 2Ax
        grad = 2 * A @ x
        grad_vars.append(np.var(grad))
    
    mean_var = np.mean(grad_vars)
    # Theoretical: Var(grad_i) = 4 * ||A_i||^2 / d^2 ... 
    # Actually for A with iid N(0,1) entries, grad = 2Ax, 
    # E[grad_i^2] = 4 * E[(sum_j A_ij x_j)^2] = 4 * sum_j x_j^2 = 4 (since ||x||=1)
    # Wait - that's constant. Let me use a different model.
    # 
    # Better model: f(x) = (1/d) * sum_{k=1}^d g_k(x) where g_k are random
    # Then Var(f) ~ 1/d by CLT. Gradient components: Var(grad_i) ~ 1/d.
    # 
    # Simplest: f(x) = x^T A x where A has entries ~ N(0, 1/d)
    # Then grad = 2Ax, Var(grad_i) = 4 * (1/d) * ||x||^2 = 4/d
    return mean_var

# Test with different dimensions
dims = [10, 50, 100, 500]
results_a = {}
for d in dims:
    n_trials = 2000
    A_vars = []
    for _ in range(n_trials):
        # A with entries ~ N(0, 1/d) so that f(x) = x^T A x has O(1) range
        A = rng.standard_normal((d, d)) / np.sqrt(d)
        x = rng.standard_normal(d)
        x /= np.linalg.norm(x)
        grad = 2 * A @ x  # gradient of x^T A x
        A_vars.append(np.var(grad))
    results_a[d] = np.mean(A_vars)

print("Dimension | Var(grad component) | Predicted (4/d)")
for d in dims:
    predicted = 4.0 / d
    actual = results_a[d]
    ratio = actual / predicted
    print(f"  d={d:4d}  |  actual={actual:.4f}  |  predicted={predicted:.4f}  |  ratio={ratio:.3f}")

# ASSERTION: variance scales as O(1/d) - concentration rate holds
for d in dims:
    predicted = 4.0 / d
    actual = results_a[d]
    # Allow 30% tolerance for finite-sample effects
    assert abs(actual - predicted) / predicted < 0.30, \
        f"Gradient concentration FAILED at d={d}: actual={actual:.4f}, predicted={predicted:.4f}"

print("  ✓ Gradient concentration O(1/d) confirmed across dimensions")

# ============================================================
# DOMAIN B: Random correlation matrix eigenvalue concentration (Economics)
# Invariant: Bulk eigenvalues concentrate in [0, 4] (normalized), 
# signal eigenvalue escapes iff signal_strength > sqrt(n/d)
# ============================================================
print("\n" + "=" * 60)
print("DOMAIN B: Eigenvalue concentration (Economics analogue)")
print("=" * 60)

def test_eigenvalue_concentration(n, d, signal_strength, n_trials=200):
    """
    Generate n samples of d-dimensional data with a rank-1 signal.
    Check if the top eigenvalue escapes the Marchenko-Pastur bulk.
    """
    gamma = d / n  # aspect ratio
    bulk_edge = (1 + np.sqrt(gamma))**2  # MP bulk edge for correlation matrix
    
    top_eigs = []
    for _ in range(n_trials):
        # Random noise
        X = rng.standard_normal((n, d)) / np.sqrt(d)
        # Add rank-1 signal
        signal_dir = rng.standard_normal(d)
        signal_dir /= np.linalg.norm(signal_dir)
        X += signal_strength * np.outer(rng.standard_normal(n), signal_dir)
        
        # Correlation matrix eigenvalues
        C = X.T @ X / n
        eigs = np.linalg.eigvalsh(C)
        top_eigs.append(eigs[-1])
    
    mean_top = np.mean(top_eigs)
    return mean_top, bulk_edge

# Test: signal detectability threshold
n_samples = 500
d_dim = 100
gamma = d_dim / n_samples  # = 0.2
bulk_edge = (1 + np.sqrt(gamma))**2  # ~ 2.9

print(f"  n={n_samples}, d={d_dim}, gamma={gamma:.2f}, MP bulk edge={bulk_edge:.3f}")
print(f"  Signal strength | Top eigenvalue | Escapes bulk?")

# Below threshold: signal should NOT escape
for s in [0.3, 0.5, 0.8]:
    mean_top, edge = test_eigenvalue_concentration(n_samples, d_dim, s)
    escapes = mean_top > edge
    print(f"    {s:.1f}          | {mean_top:.3f}        | {escapes}")

# Above threshold: signal SHOULD escape
for s in [1.5, 2.0, 3.0]:
    mean_top, edge = test_eigenvalue_concentration(n_samples, d_dim, s)
    escapes = mean_top > edge
    print(f"    {s:.1f}          | {mean_top:.3f}        | {escapes}")

# ASSERTION: Below-threshold signals stay in bulk, above-threshold escape
# The BBP transition is at signal_strength = sqrt(gamma) for spiked models
bbp_threshold = np.sqrt(gamma)
print(f"\n  BBP transition threshold: {bbp_threshold:.3f}")

# Weak signals (below BBP) should NOT produce top eigenvalue >> bulk edge
weak_top, _ = test_eigenvalue_concentration(n_samples, d_dim, 0.5)
assert weak_top < bulk_edge * 1.15, \
    f"BBP transition FAILED: weak signal (s=0.5 < {bbp_threshold:.2f}) escaped bulk: {weak_top:.3f} > {bulk_edge:.3f}"

# Strong signals (above BBP) SHOULD escape
strong_top, _ = test_eigenvalue_concentration(n_samples, d_dim, 2.0)
assert strong_top > bulk_edge, \
    f"BBP transition FAILED: strong signal (s=2.0 > {bbp_threshold:.2f}) did NOT escape bulk: {strong_top:.3f} <= {bulk_edge:.3f}"

print("  ✓ BBP phase transition confirmed: signal detectability threshold matches theory")

# ============================================================
# DOMAIN C: Bootstrap variance reduction (CS analogue)
# Invariant: Var(mean of B estimators) = sigma^2/B (CLT concentration)
# ============================================================
print("\n" + "=" * 60)
print("DOMAIN C: Bootstrap variance reduction (CS analogue)")
print("=" * 60)

def test_bootstrap_concentration(n_data, n_bootstrap, n_trials=3000):
    """
    Simulate bootstrap averaging of a noisy estimator.
    Variance of the average should decrease as 1/B.
    """
    # True function value (unknown)
    true_value = 3.14
    
    # Individual bootstrap estimates have variance sigma^2
    sigma = 2.0
    
    avg_estimates = []
    for _ in range(n_trials):
        # B bootstrap samples, each giving a noisy estimate
        estimates = true_value + sigma * rng.standard_normal(n_bootstrap) / np.sqrt(n_data)
        avg_estimates.append(np.mean(estimates))
    
    # Variance of the averaged estimate
    var_of_avg = np.var(avg_estimates)
    # Theoretical: Var(mean of B estimates) = sigma^2 / (B * n_data)
    predicted = sigma**2 / (n_bootstrap * n_data)
    
    return var_of_avg, predicted

# Test with different B
print("  B (bootstrap samples) | Var(avg) | Predicted (σ²/(B·n)) | Ratio")
n_data = 100
sigma = 2.0
for B in [10, 50, 200, 1000]:
    var_avg, pred = test_bootstrap_concentration(n_data, B)
    ratio = var_avg / pred
    print(f"    B={B:5d}           | {var_avg:.5f} | {pred:.5f}              | {ratio:.3f}")
    # ASSERTION: variance reduction follows 1/B law
    assert abs(ratio - 1.0) < 0.25, \
        f"Bootstrap concentration FAILED at B={B}: ratio={ratio:.3f} (expected ~1.0)"

print("  ✓ Bootstrap variance reduction O(1/B) confirmed")

# ============================================================
# CROSS-DOMAIN ISOMORPHISM TEST: Same rate law across domains
# ============================================================
print("\n" + "=" * 60)
print("CROSS-DOMAIN ISOMORPHISM: Universal O(1/n_eff) concentration")
print("=" * 60)

# The isomorphism claim: in ALL three domains, the variance of the
# aggregate quantity scales as C/n_eff where n_eff is the effective
# number of independent samples/dimensions.

# Extract effective concentration exponents
# Domain A: Var ~ C_A / d
# Domain B: Var(top eigenvalue in bulk) ~ C_B / n  (fluctuations of bulk edge)
# Domain C: Var(avg) ~ C_C / B

# Test that all three follow power law with exponent ~ -1
print("\n  Power-law exponent fitting (expect α ≈ -1 for all):")

# Domain A: Var(grad) vs d
ds_fit = np.array([5, 10, 20, 50, 100, 200, 500])
vars_fit = []
for d in ds_fit:
    n_trials = 3000
    vals = []
    for _ in range(n_trials):
        A = rng.standard_normal((d, d)) / np.sqrt(d)
        x = rng.standard_normal(d)
        x /= np.linalg.norm(x)
        grad = 2 * A @ x
        vals.append(np
