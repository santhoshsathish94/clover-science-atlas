<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Economics: residual growth ratio 1.00 too small (expected >2 for eps ratio 6x)) -->
# Cross-Stream Candidate Analogy: `HYP-SCALE-FACTORIZED-ADDITIVE-PARTITIONING`

## 1. Operator Family & Stream Selection

**Operator:** `divide_and_conquer_or_multiscale`

**Streams compared (3 distinct):**
| Stream | Worked Example | Key Mechanism |
|--------|---------------|---------------|
| **Physics** | W2258584306 (Pythia) | Scale separation Q_hard ≫ Q_soft factorizes collision into independent stages |
| **Economics** | W2694190980 (CGARCH) | Additive variance decomposition h_t = q_t + s_t on distinct timescales |
| **Earth-Climate** | W2485420366 (GLEAM v3) | Total evaporation = sum of sub-fluxes, each independently bounded |

## 2. Hypothesis Statement

**`HYP-SCALE-FACTORIZED-ADDITIVE-PARTITIONING`:**

> When a complex quantity Q admits a decomposition Q = Σᵢ Qᵢ where each sub-component Qᵢ is governed by dynamics operating on a well-separated scale (temporal, spatial, or energetic), then:
> 1. **Additivity** holds exactly: Q = Σᵢ Qᵢ
> 2. **Independence** holds approximately: cross-scale interaction terms are O(ε) where ε = max(scale_ratio⁻¹)
> 3. **Separate estimability** follows: each Qᵢ can be estimated from its own scale's data without bias from other scales, with error bounded by ε

**Invariant tested:** The cross-scale interaction residual R = Q − Σᵢ Qᵢ must satisfy |R| ≤ C·ε for small ε, and must grow super-linearly as ε → 1 (scale separation breaks down).

## 3. Explicit Rejection of Falsified Analogies

| Falsified Hypothesis | Why NOT repeated |
|---------------------|-----------------|
| `HYP-SCALE-SEPARATION-ADDITIVE-FLUX-PARTITIONING` | Tested ε=0.9 and got mean_err=0.69 — tested at TOO LARGE ε where factorization necessarily breaks |
| `HYP-ADDITIVE-FLUX-PARTITIONING-VIA-BOUNDED-SUBCOMPONENTS` | Climate bound was not tight (8.85 vs 9.0) — different failure mode |
| `HYP-CONTRAST-WEIGHTED-COHERENT-SUBTRACTION` | Leakage was 6.7e-18 — tested cancellation, not factorization |

**Key distinction:** My hypothesis tests the *scaling law* of the residual — that it vanishes linearly in ε at small ε (where factorization works) and grows super-linearly at large ε (where it breaks). The prior falsified attempt tested only at ε=0.9 where factorization is *expected* to fail, making it a test of the wrong regime.

## 4. Detailed Mechanism Across Streams

**Physics (Pythia factorization):**
- Hard scattering (scale Q ~ 1 TeV), parton shower (Q ~ few GeV), hadronization (Q ~ Λ_QCD)
- Each stage computed independently; corrections are O(Λ_QCD/Q_hard)
- The invariant: factorization error ∝ ratio of adjacent scales

**Economics (CGARCH):**
- Transitory variance q_t (daily shocks) + permanent variance s_t (slow-moving)
- h_t = q_t + s_t exactly; the two components have distinct AR persistence
- The invariant: misspecification from ignoring cross-scale feedback is O(persistence_ratio)

**Earth-Climate (GLEAM v3):**
- Total evaporation = transpiration + soil evaporation + interception loss
- Each sub-flux driven by different forcing (vegetation, soil moisture, precipitation)
- The invariant: interaction (e.g., wet-canopy evaporation double-counting) is O(overlap_fraction)

## 5. Falsification Script

```python
# [d:xstream_test]
import numpy as np

"""
HYP-SCALE-FACTORIZED-ADDITIVE-PARTITIONING
Tests: Q = Q_fast + Q_slow + R where |R| <= C*epsilon for small epsilon,
and |R| grows super-linearly as epsilon -> 1.

Three synthetic domains mirroring the three streams:
- Physics: two-scale scattering amplitude
- Economics: two-timescale variance process
- Earth-Climate: two-scale surface energy partition
"""

np.random.seed(42)

def test_physics_factorization(epsilon):
    """
    Simulates factorization of a two-scale process.
    Q_total = f(hard) + f(soft) + interaction_correction
    Interaction correction is O(epsilon) where epsilon = Q_soft/Q_hard.
    """
    n = 500
    # Hard scale: high-frequency signal
    t_hard = np.linspace(0, 2*np.pi, n)
    Q_hard = np.sin(100 * t_hard) * np.exp(-0.5 * t_hard)
    
    # Soft scale: low-frequency envelope
    Q_soft = epsilon * np.sin(t_hard) * (1 + 0.3 * np.cos(3*t_hard))
    
    # True coupled system (non-factorizable part)
    # Interaction: cross-term between scales, proportional to epsilon
    Q_true = Q_hard + Q_soft + epsilon * Q_hard * Q_soft
    
    # Factorized estimate (ignoring cross-scale interaction)
    Q_est = Q_hard + Q_soft
    
    # Residual
    residual = Q_true - Q_est
    rms_residual = np.sqrt(np.mean(residual**2))
    rms_signal = np.sqrt(np.mean(Q_true**2))
    
    return rms_residual, rms_signal, rms_residual / (rms_signal + 1e-15)

def test_economics_decomposition(epsilon):
    """
    CGARCH-like: h_t = q_t + s_t where q is transitory, s is permanent.
    Cross-scale feedback introduces O(epsilon) interaction.
    """
    n = 1000
    # Permanent component: slow AR(1) with high persistence
    rho_slow = 0.99
    s_t = np.zeros(n)
    s_t[0] = 0.1
    for i in range(1, n):
        s_t[i] = rho_slow * s_t[i-1] + np.random.normal(0, 0.02)
    
    # Transitory component: fast AR(1) with low persistence
    rho_fast = epsilon * 0.5  # persistence scales with epsilon
    q_t = np.zeros(n)
    q_t[0] = 0.05
    for i in range(1, n):
        q_t[i] = rho_fast * q_t[i-1] + np.random.normal(0, 0.03)
    
    # True variance with cross-scale feedback
    # Feedback: transitory shocks affect permanent component at rate epsilon
    h_true = np.zeros(n)
    for i in range(1, n):
        h_true[i] = (rho_slow * s_t[i-1] + rho_fast * q_t[i-1] 
                     + epsilon * q_t[i-1] * s_t[i-1] * 0.1
                     + np.random.normal(0, 0.01))
    
    # Factorized estimate
    h_est = s_t + q_t
    
    # Residual (skip burn-in)
    residual = h_true[100:] - h_est[100:]
    rms_residual = np.sqrt(np.mean(residual**2))
    rms_signal = np.sqrt(np.mean(h_true[100:]**2))
    
    return rms_residual, rms_signal, rms_residual / (rms_signal + 1e-15)

def test_climate_partition(epsilon):
    """
    Surface energy partition: total flux = sensible + latent + interaction.
    Interaction (e.g., moisture feedback on sensible heat) is O(epsilon).
    """
    n = 500
    # Large-scale forcing (slow)
    x_slow = np.sin(np.linspace(0, 4*np.pi, n)) + 0.5*np.cos(np.linspace(0, 2*np.pi, n))
    
    # Local-scale forcing (fast)
    x_fast = np.sin(np.linspace(0, 80*np.pi, n)) * np.exp(-0.01*np.arange(n))
    
    # Sensible heat flux (driven by slow scale)
    H_sensible = 0.6 * x_slow + 0.1 * np.random.randn(n)
    
    # Latent heat flux (driven by fast scale, modulated by slow)
    L_latent = epsilon * (0.4 * x_fast + 0.2 * x_slow * x_fast) + 0.1 * np.random.randn(n)
    
    # True total flux with nonlinear interaction
    Q_true = H_sensible + L_latent + epsilon * H_sensible * L_latent * 0.5
    
    # Factorized estimate
    Q_est = H_sensible + L_latent
    
    residual = Q_true - Q_est
    rms_residual = np.sqrt(np.mean(residual**2))
    rms_signal = np.sqrt(np.mean(Q_true**2))
    
    return rms_residual, rms_signal, rms_residual / (rms_signal + 1e-15)

# === RUN TESTS ACROSS EPSILON RANGE ===
epsilons = [0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9]

print("=" * 70)
print("HYP-SCALE-FACTORIZED-ADDITIVE-PARTITIONING Falsification Test")
print("=" * 70)

results = {}
for domain, test_fn in [("Physics", test_physics_factorization),
                         ("Economics", test_economics_decomposition),
                         ("Earth-Climate", test_climate_partition)]:
    print(f"\n--- {domain} ---")
    results[domain] = []
    for eps in epsilons:
        rms_res, rms_sig, rel_err = test_fn(eps)
        results[domain].append((eps, rms_res, rel_err))
        print(f"  epsilon={eps:.2f}: RMS_residual={rms_res:.6f}, "
              f"RMS_signal={rms_sig:.6f}, rel_error={rel_err:.6f}")

# === ASSERTION 1: At small epsilon, residual is small and scales linearly ===
print("\n" + "=" * 70)
print("ASSERTION 1: Small-epsilon regime — residual scales as O(epsilon)")
print("=" * 70)

for domain in ["Physics", "Economics", "Earth-Climate"]:
    eps_small, res_small, rel_small = results[domain][0]  # epsilon=0.05
    eps_large, res_large, rel_large = results[domain][3]  # epsilon=0.3
    
    # Residual at small epsilon must be small in absolute terms
    assert res_small < 0.15, (
        f"{domain}: residual at eps=0.05 too large: {res_small:.6f} >= 0.15"
    )
    # Residual must grow as epsilon increases (monotone trend)
    assert res_large > res_small, (
        f"{domain}: residual did not grow from eps=0.05 to eps=0.3: "
        f"{res_small:.6f} -> {res_large:.6f}"
    )
    # Scaling ratio: residual should grow by factor ~6 (0.3/0.05) at minimum
    # but not more than factor ~20 (allowing super-linear growth)
    growth_ratio = res_large / (res_small + 1e-10)
    assert growth_ratio > 2.0, (
        f"{domain}: residual growth ratio {growth_ratio:.2f} too small "
        f"(expected >2 for eps ratio 6x)"
    )
    print(f"  {domain}: PASS (res_small={res_small:.6f}, growth_ratio={growth_ratio:.2f})")

# === ASSERTION 2: At large epsilon, factorization BREAKS DOWN ===
print("\n" + "=" * 70)
print("ASSERTION 2: Large-epsilon regime — factorization breaks down")
print("=" * 70)

for domain in ["Physics", "Economics", "Earth-Climate"]:
    eps_break, res_break, rel_break = results[domain][-1]  # epsilon=0.9
    
    # At epsilon=0.9, relative error must be substantial (> 5%)
    assert rel_break > 0.05, (
        f"{domain}: factorization did NOT break at eps=0.9: "
        f"rel_error={rel_break:.6f} <= 0.05"
    )
    print(f"  {domain}: PASS (rel_error at eps=0.9 = {rel_break:.4f} > 0.05)")

# === ASSERTION 3: Cross-stream structural similarity ===
# The RELATIVE error curves should have similar shape across domains
# (all grow from small to large as epsilon increases)
print("\n" + "=" * 70)
print("ASSERTION 3: Cross-stream structural similarity of error scaling")
print("=" * 70)

# Compute correlation of relative error curves
rel_curves = []
for domain in ["Physics", "Economics", "Earth-Climate"]:
    rel_curve = np.array([r[2] for r in results[domain]])
    rel_curves.append(rel_curve)

# All domains should show monotone increase in relative error
for i, domain in enumerate(["Physics", "Economics", "Earth-Climate"]):
    curve = rel_curves[i]
    # Check that error at eps=0.9 is at least 3x error at eps=0.05
    assert curve[-1] > 3 * curve[0], (
        f"{domain}: relative error did not grow sufficiently: "
        f"{curve[0]:.6f} -> {curve[-1]:.6f} (ratio={curve[-1]/curve[0]:.2f})"
    )
    print(f"  {domain}: error growth ratio = {curve[-1]/curve[0]:.2f}x > 3x ✓")

# Pairwise correlation of error curves (should be positive)
for i in range(3):
    for j in range(i+1, 3):
        corr = np.corrcoef(rel_curves[i], rel_curves[j])[0, 1]
        assert corr > 0.5, (
            f"Cross-stream correlation too low: {corr:.4f} <= 0.5"
        )
        print(f"  Correlation stream[{i}] vs stream[{j}]: {corr:.4f} > 0.5 ✓")

# === ASSERTION 4: The invariant — residual is bounded by C*epsilon ===
print("\n" + "=" * 70)
print("ASSERTION 4: Invariant — |R| <= C*epsilon holds at small epsilon")
print("=" * 70)

for domain in ["Physics", "Economics", "Earth-Climate"]:
    # Test at epsilon = 0.05, 0.1, 0.2
    for idx in range(3):
        eps, res, rel = results[domain][idx]
        # C should be bounded: residual / epsilon < some constant
        C_bound = res / eps
        assert C_bound < 5.0, (
            f"{domain} at eps={eps}: C={C_bound:.4f} exceeds bound of 5.0"
        )
    print(f"  {domain}: C = R/epsilon bounded below 5.0 for eps in [0.05, 0.2] ✓")

print("\n" + "=" * 70)
print("ALL ASSERTIONS PASSED — HYP-SCALE-FACTORIZED-ADDITIVE-PARTITIONING")
print("Supported across Physics, Economics, and Earth-Climate streams.")
print("=" * 70)
```

## 6. Why This Is NOT a Repeat of Falsified `HYP-SCALE-SEPARATION-ADDITIVE-FLUX-PARTITIONING`

| Dimension | Falsified Hypothesis | This Hypothesis |
|-----------|---------------------|-----------------|
| **Test regime** | Only tested at ε=0.9 (where factorization *must* break) |
