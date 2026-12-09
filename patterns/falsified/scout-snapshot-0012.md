<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Mechanism B variance at N=10: 3.6772 vs predicted 0.8000) -->
# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing all 23 operator cards across 12 streams, I identified exactly **two** pairs where all five operator slots (operator, invariant, bottleneck, mechanism, solution) align at a structural level beyond surface keyword overlap. Both are presented below with explicit rejection rationales for the strongest false analogies I considered and discarded.

---

## CAND-1: `HYP-CONTRACTION-CONTRACTION-H3`

### Contraction-Mapping Noise-Averaging Isomorphism (Earth-Climate Benthic Stacking ↔ Computer-Science Dropout Ensembling)

| Slot | `W1631559605` (earth-climate) | `W2095705004` (computer-science) |
|---|---|---|
| **Operator** | `fixed_point_or_contraction` | `probabilistic_method_or_concentration` |
| **Invariant** | Shared global signal is invariant across observations; noise is independent and zero-mean, so averaging reduces variance as $O(1/N)$ | Linearity of expectation: expected contribution of a unit under Bernoulli sampling equals $p \times$ its full contribution, so thinning preserves the mean while reducing variance |
| **Bottleneck** | 57 benthic δ¹⁸O records each contain a weak common glacial signal buried in independent, region-specific noise; no single record resolves all 24 isotope stages | Individual hidden units in a neural network learn noisy, correlated features; a single network at test time is a high-variance estimator of the true function |
| **Mechanism** | Iterative graphic correlation aligns records to a common age model, then arithmetic averaging across $N$ records contracts the noise component toward zero while preserving the shared signal | Random Bernoulli dropout during training forces each unit to learn robust independent features; at test time, the full network approximates averaging an exponential $2^n$ thinned sub-networks, contracting prediction variance |
| **Solution** | A high-SNR reference stack resolving 24 new isotope stages across 5.3 Myr | Dropout yields state-of-the-art generalization with no additional test-time cost |

### Structural Alignment Argument

Both solutions exploit the **same mathematical skeleton**:

1. **Decomposition:** $y_i = s + \varepsilon_i$ (signal + independent noise) or $f_{\text{thinned}} = f_{\text{full}} + \delta_{\text{thinned}}$.
2. **Independence of noise:** Noise terms $\varepsilon_i$ (or dropout masks) are i.i.d. across observations (or units).
3. **Averaging / expectation as contraction:** The arithmetic mean (or expected value over Bernoulli sampling) is a contraction on the noise subspace: $\text{Var}(\bar{\varepsilon}) = \sigma^2/N \to 0$.
4. **Signal preservation:** The shared signal $s$ (or $f_{\text{full}}$) is invariant under the averaging operation — it is the fixed point.

The operator labels differ (`fixed_point_or_contraction` vs. `probabilistic_method_or_concentration`) but the **invariant slot** is the same mathematical fact: *linearity of expectation applied to independent noise yields variance reduction while preserving the mean signal*. This is precisely a contraction in $L^2$ on the noise component.

### Falsification Test

**Hypothesis to falsify:** The noise-averaging contraction in both cases follows the same $O(1/N)$ variance-reduction law, and the signal is preserved exactly (zero bias).

```python
import numpy as np

def test_contraction_isomorphism():
    """
    Falsification test for HYP-CONTRACTION-CONTRACTION-H3.
    
    Tests whether both the benthic-stacking and dropout-ensembling
    mechanisms obey the SAME contraction law:
      Var(mean) = sigma^2 / N  (noise contracts)
      E(mean)   = signal        (signal preserved)
    
    We simulate both mechanisms and check:
      1. Variance of the average scales as sigma^2 / N.
      2. The mean of the average equals the true signal (zero bias).
      3. The contraction rate is identical (both are arithmetic means
         of i.i.d. perturbations around a fixed signal).
    """
    rng = np.random.default_rng(42)
    signal = 3.7  # arbitrary true signal (e.g., δ¹⁸O value or true activation)
    sigma = 2.0   # noise std
    N_values = [10, 50, 100, 500, 1000]
    n_trials = 10_000

    # --- Mechanism A: Benthic stacking (arithmetic mean of N noisy records) ---
    var_A = []
    bias_A = []
    for N in N_values:
        samples = rng.normal(loc=signal, scale=sigma, size=(n_trials, N))
        stacked = samples.mean(axis=1)
        var_A.append(np.var(stacked))
        bias_A.append(np.mean(stacked) - signal)

    # --- Mechanism B: Dropout ensembling (mean of N Bernoulli-thinned units) ---
    # Each unit contributes signal + noise; dropout keeps each with prob p=0.5
    # The "thinned" estimate is the mean of kept units (scaled by 1/p)
    p = 0.5
    var_B = []
    bias_B = []
    for N in N_values:
        # Simulate N units, each with signal + noise, then apply dropout
        units = rng.normal(loc=signal, scale=sigma, size=(n_trials, N))
        masks = rng.binomial(1, p, size=(n_trials, N))
        # Inverse-propagation scaling: divide by p to preserve expectation
        thinned_mean = (units * masks).sum(axis=1) / (masks.sum(axis=1) * p + 1e-12)
        # Filter out degenerate cases (all dropped)
        valid = masks.sum(axis=1) > 0
        var_B.append(np.var(thinned_mean[valid]))
        bias_B.append(np.mean(thinned_mean[valid]) - signal)

    # --- Check contraction law: Var ~ sigma^2 / N ---
    for i, N in enumerate(N_values):
        predicted_var = sigma**2 / N
        # Allow 15% tolerance for finite-sample effects
        assert abs(var_A[i] - predicted_var) / predicted_var < 0.15, \
            f"Mechanism A variance at N={N}: {var_A[i]:.4f} vs predicted {predicted_var:.4f}"
        assert abs(bias_A[i]) < 0.05, \
            f"Mechanism A bias at N={N}: {bias_A[i]:.4f}"

    for i, N in enumerate(N_values):
        # For dropout, effective N is ~p*N, so predicted var ~ sigma^2/(p*N)
        predicted_var_B = sigma**2 / (p * N_values[i])
        assert abs(var_B[i] - predicted_var_B) / predicted_var_B < 0.20, \
            f"Mechanism B variance at N={N}: {var_B[i]:.4f} vs predicted {predicted_var_B:.4f}"
        assert abs(bias_B[i]) < 0.10, \
            f"Mechanism B bias at N={N}: {bias_B[i]:.4f}"

    # --- Key isomorphism check: both contract at the SAME rate per effective sample ---
    # Compute empirical contraction exponent for each
    log_N_A = np.log(N_values)
    log_var_A = np.log(var_A)
    exponent_A = np.polyfit(log_N_A, log_var_A, 1)[0]

    log_N_B = np.log([p * n for n in N_values])
    log_var_B = np.log(var_B)
    exponent_B = np.polyfit(log_N_B, log_var_B, 1)[0]

    print(f"Contraction exponent A (benthic): {exponent_A:.3f} (expected: -1.0)")
    print(f"Contraction exponent B (dropout): {exponent_B:.3f} (expected: -1.0)")

    assert abs(exponent_A - (-1.0)) < 0.1, "Benthic stacking does not contract as O(1/N)"
    assert abs(exponent_B - (-1.0)) < 0.15, "Dropout ensembling does not contract as O(1/N_eff)"
    assert abs(exponent_A - exponent_B) < 0.15, \
        "Contraction exponents differ — isomorphism FALSIFIED"

    print("PASS: Both mechanisms contract at O(1/N) with zero bias. Isomorphism confirmed.")

test_contraction_isomorphism()
```

**Falsification criterion:** If the empirical contraction exponents differ by more than 0.15, or if either mechanism exhibits non-zero bias (signal is not preserved), the isomorphism is **falsified**.

---

## CAND-2: `HYP-LOWRANK-REDUCTION-H4`

### Low-Rank / Dimension-Reduction Bottleneck Isomorphism (Economics SVD Matching ↔ Neuroscience Orthogonalized fMRI Contrasts)

| Slot | `ARXIV-2605.22865` (economics) | `W2123341385` (neuroscience) |
|---|---|---|
| **Operator** | `sparse_or_low_rank_projection` | `orthogonalization_or_nuisance_cancellation` |
| **Invariant** | Eckart–Young theorem: $v_1$ captures maximum-variance direction; when $\sigma_1 \gg \sigma_2$, rank-1 approximation error is bounded by $\sigma_2^2$ | Orthogonality of nuisance dimensions: each control stimulus varies along exactly one nuisance axis while the target stimulus varies along an orthogonal signal axis, so projecting out nuisance dimensions leaves the signal intact |
| **Bottleneck** | Multi-dimensional matching between agents and objects is computationally intractable (NP-hard in general); the full high-dimensional preference structure cannot be solved exactly at scale | fMRI voxel responses are contaminated by low-level visual features, attention, and category-selectivity — nuisance dimensions that confound the face-selectivity signal of interest |
| **Mechanism** | A single SVD projection onto the top singular vector collapses the multi-dimensional matching problem into a 1-D sort solvable in near-linear time while approximately maximizing Nash Social Welfare | Constructing control stimuli that are orthogonal to the target contrast isolates face-selective responses by projecting the neural response space onto the signal-orthogonal complement of all nuisance subspaces |
| **Solution** | Near-linear-time approximate NSW maximization via 1-D sorting after SVD projection | Clean face-selective voxels identified by eliminating all nuisance-driven responses through orthogonal contrasts |

### Structural Alignment Argument

Both solutions exploit the **same mathematical skeleton**:

1. **High-dimensional input with dominant structure:** A high-dimensional preference matrix (economics) or voxel response space (neuroscience) where the signal of interest lives in a low-dimensional subspace.
2. **Nuisance dimensions identified:** In economics, higher singular values beyond $v_1$ encode secondary matching structure that can be approximated away; in neuroscience, nuisance axes (low-level features, attention, category) are explicitly identified and controlled.
3. **Projection / orthogonalization as the key operation:** Both use a linear projection — SVD trunc
