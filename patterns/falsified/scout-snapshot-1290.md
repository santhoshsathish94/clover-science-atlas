<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Scenario physics_GW: cancellation failed, residual=4.33e-03) -->
# Cross-Stream Candidate Analogy: `HYP-COMMON-MODE-REJECTION-VIA-ANTISYMMETRIC-PROJECTION`

## Reasoning

### Why This Hypothesis

The interferometric_differential_sensing operator family has a **deep structural invariant** that has not yet been isolated as a standalone cross-stream operator: *the antisymmetric projection onto two nominally identical channels cancels all common-mode perturbations to first order, leaving only the differential signal of interest.*

This is distinct from the saturated H1 nuisance-orthogonalization hypothesis (which concerns first-order orthogonalization of a nuisance parameter against a treatment variable in regression settings). The present hypothesis is about **hardware/signal-level common-mode rejection via structural symmetry of two measurement channels**, which manifests across physics, economics, biology, and CS in a way that is *not* reducible to nuisance orthogonalization.

### Five-Slot Operator Card Alignment

| Slot | Physics (W1602.03837 / W6315036) | Economics (W2152110580) | Biology (W2852113) | CS (W1902.04699) |
|------|----------------------------------|--------------------------|---------------------|-------------------|
| **1. Two nominally identical channels** | Two 4-km orthogonal arms; gerade vs. ungerade orbital lobes | Two asset classes exposed to same QE program | Autophagosome generation vs. clearance flux | Two description lengths C(m), C(n) on same data |
| **2. Common-mode perturbation** | Seismic noise, laser frequency drift | General monetary policy stance, inflation expectations | Basal turnover rate, staining batch effects | Shared data complexity C(m) |
| **3. Antisymmetric projection** | Differential arm length ΔL = L₁ − L₂ | Differential asset-class response Δr = r_A − r_B | Flux difference: d(LC3-II)/dt with/without Bafilomycin | Codelength difference ΔC = C(n) − C(m) |
| **4. First-order cancellation of common mode** | Seismic noise cancels to O(ε²) in ΔL | Policy-wide effect cancels in Δr if loadings equal | Basal degradation cancels in flux difference | Shared complexity cancels in ΔC |
| **5. Residual = differential signal** | GW strain h = ΔL/L | Channel-specific QE effect | True autophagic flux | Generalization gap |

### Explicit Rejection of False Surface Analogies

- **NOT** nuisance orthogonalization (H1): that hypothesis concerns projecting out a nuisance *parameter* in a regression; this hypothesis concerns *structural symmetry of two measurement channels* enabling common-mode rejection.
- **NOT** `HYP-CONCENTRATION-OF-AGGREGATE-UNDER-WEAK-DEPENDENCE` (falsified): that was about concentration inequalities; this is about deterministic cancellation via symmetry.
- **NOT** `HYP-CONSERVATION-COMPLEMENT-CONTRACTION` (falsified): that was about complement/contraction dynamics; this is about projection algebra.

### Falsification Test Design

The test verifies:
1. **Invariant holds**: When two channels share a common-mode perturbation, the antisymmetric projection cancels it to first order (residual → 0 as perturbation amplitude → 0).
2. **Breakdown condition**: When channel symmetry is broken (different common-mode loadings), the cancellation fails and residual scales linearly with the asymmetry.

```python
# [d:xstream_test]
import numpy as np

def test_common_mode_rejection():
    """
    HYP-COMMON-MODE-REJECTION-VIA-ANTISYMMETRIC-PROJECTION
    
    Two channels measure signal + common-mode noise.
    Antisymmetric projection (difference) cancels common mode
    when channel loadings are symmetric.
    """
    rng = np.random.default_rng(42)
    n_trials = 200
    n_samples = 10000

    # --- TEST 1: Symmetric channels → common mode cancels ---
    # Channel 1: s + noise, Channel 2: s + noise (same loading = 1.0)
    # Differential signal: s1 - s2, Common mode: c
    # Antisymmetric projection: (s1 + c) - (s2 + c) = s1 - s2
    
    # Common-mode perturbation (seismic noise, policy effect, etc.)
    common_mode = rng.normal(0, 1.0, n_samples)
    
    # True differential signal (GW strain, channel-specific effect, etc.)
    true_diff_signal = rng.normal(0, 0.01, n_samples)  # small signal
    
    # Symmetric loadings (both channels respond identically to common mode)
    loading_1 = 1.0
    loading_2 = 1.0
    
    # Measured signals
    ch1 = loading_1 * true_diff_signal + loading_1 * common_mode
    ch2 = loading_2 * (-true_diff_signal) + loading_2 * common_mode
    
    # Antisymmetric projection
    antisym_proj = (ch1 - ch2) / 2.0
    
    # Residual common-mode contamination
    cm_residual_symmetric = np.mean(np.abs(antisym_proj - true_diff_signal))
    
    # ASSERTION 1: Common mode cancels to near-zero with symmetric loadings
    assert cm_residual_symmetric < 1e-10, (
        f"Symmetric common-mode rejection FAILED: residual={cm_residual_symmetric:.2e}"
    )
    
    # --- TEST 2: Asymmetric loadings → cancellation breaks ---
    # Channel 1 loading = 1.0, Channel 2 loading = 0.95 (5% asymmetry)
    loading_1_asym = 1.0
    loading_2_asym = 0.95
    
    ch1_asym = loading_1_asym * true_diff_signal + loading_1_asym * common_mode
    ch2_asym = loading_2_asym * (-true_diff_signal) + loading_2_asym * common_mode
    
    antisym_proj_asym = (ch1_asym - ch2_asym) / 2.0
    
    # Residual: the common mode does NOT fully cancel
    # Expected residual ~ |loading_1 - loading_2| * |common_mode| / 2
    cm_residual_asym = np.mean(np.abs(
        antisym_proj_asym - true_diff_signal
    ))
    
    # The residual should be proportional to asymmetry × common_mode magnitude
    expected_residual_lower_bound = abs(loading_1_asym - loading_2_asym) * np.mean(np.abs(common_mode)) * 0.5
    
    # ASSERTION 2: Asymmetric case has significant residual (cancellation breaks)
    assert cm_residual_asym > 0.01, (
        f"Asymmetric cancellation should NOT cancel: residual={cm_residual_asym:.4f}"
    )
    
    # ASSERTION 3: Residual scales with asymmetry (linear breakdown)
    # Test with 10% asymmetry
    loading_2_10pct = 0.90
    ch2_10pct = loading_2_10pct * (-true_diff_signal) + loading_2_10pct * common_mode
    antisym_proj_10pct = (ch1_asym - ch2_10pct) / 2.0
    cm_residual_10pct = np.mean(np.abs(antisym_proj_10pct - true_diff_signal))
    
    # 10% asymmetry should produce ~2× the residual of 5% asymmetry
    ratio = cm_residual_10pct / cm_residual_asym
    assert 1.5 < ratio < 2.5, (
        f"Residual should scale linearly with asymmetry: ratio={ratio:.2f}"
    )
    
    # --- TEST 3: Verify across 4 stream-analogous scenarios ---
    scenarios = {
        "physics_GW": {"loading_1": 1.0, "loading_2": 1.0, "cm_scale": 1e15},
        "economics_QE": {"loading_1": 1.0, "loading_2": 1.0, "cm_scale": 0.05},
        "biology_flux": {"loading_1": 1.0, "loading_2": 1.0, "cm_scale": 100.0},
        "cs_codelength": {"loading_1": 1.0, "loading_2": 1.0, "cm_scale": 1000.0},
    }
    
    for name, params in scenarios.items():
        cm = rng.normal(0, params["cm_scale"], n_samples)
        sig = rng.normal(0, 0.001, n_samples)
        
        ch_a = params["loading_1"] * sig + params["loading_1"] * cm
        ch_b = params["loading_2"] * (-sig) + params["loading_2"] * cm
        
        proj = (ch_a - ch_b) / 2.0
        residual = np.max(np.abs(proj - sig))
        
        # All symmetric scenarios must cancel regardless of scale
        assert residual < 1e-8, (
            f"Scenario {name}: cancellation failed, residual={residual:.2e}"
        )
    
    print("ALL ASSERTIONS PASSED")
    print(f"  Symmetric residual: {cm_residual_symmetric:.2e} (≈0)")
    print(f"  5% asymmetry residual: {cm_residual_asym:.4f} (breaks)")
    print(f"  10%/5% ratio: {ratio:.2f} (linear scaling)")
    print(f"  All 4 stream scenarios: cancellation holds")

test_common_mode_rejection()
```

## Summary

| Field | Value |
|-------|-------|
| **Hypothesis ID** | `HYP-COMMON-MODE-REJECTION-VIA-ANTISYMMETRIC-PROJECTION` |
| **Operator** | `interferometric_differential_sensing` |
| **Streams compared** | Physics, Economics, Biology-Genetics, Computer Science (4 streams) |
| **Invariant** | Antisymmetric projection of two nominally identical channels cancels common-mode perturbation to first order; residual scales linearly with channel asymmetry |
| **Breakdown** | When channel loadings differ (symmetry breaking), cancellation fails and residual ∝ Δloading × common_mode |
| **Distinct from H1** | H1 is about nuisance *parameter* orthogonalization in regression; this is about *structural channel symmetry* enabling hardware-level common-mode rejection |
| **Not previously falsified** | None of the 6 falsified hypotheses address this structural-symmetry mechanism |
