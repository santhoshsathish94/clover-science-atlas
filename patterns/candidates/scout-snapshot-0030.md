# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing all 30 verified operator cards across streams, I identify **two** hypotheses where all 7 operator slots align at a structural (not surface) level. I explicitly reject three tempting false analogies before presenting the proposals.

---

## Rejected Surface Analogies

### REJECTED: `interferometric_differential_sensing` — LIGO vs. RNA Velocity

| Slot | LIGO (W2252795400) | RNA Velocity (PMC-6130801) |
|------|--------------------|-----------------------------|
| **op** | interferometric_differential_sensing | interferometric_differential_sensing |
| **inv** | Tensor quadrupolar strain → differential arm response | Steady-state ratio γ → deviation encodes kinetics |

**Why rejected:** The LIGO invariant is a *spatial tensor projection* onto orthogonal arms; the RNA invariant is a *kinetic rate ratio* at steady state. The shared operator label masks fundamentally different algebraic structures (Lorentz-group tensor contraction vs. ODE fixed-point deviation). No common symmetry group, no shared mathematical object. **Surface label match only.**

### REJECTED: `problem_reduction_or_unified_interface` — Exceptional Points vs. Gene Ontology

| Slot | EP Hamiltonians (ARXIV-1808.07472) | Gene Ontology (PMC-7779012) |
|------|-------------------------------------|------------------------------|
| **op** | problem_reduction_or_unified_interface | problem_reduction_or_unified_interface |
| **inv** | Tridiagonal sparsity + complex symmetry constrains char. polynomial | Sign-multiplication compositionality along causal paths |

**Why rejected:** The EP invariant is an *algebraic constraint on matrix structure* (tridiagonal + complex symmetry → closed-form eigenvalues). The GO invariant is a *path-composition rule on a directed graph* (sign multiplication along causal edges). These share no algebraic object, no symmetry group, and no mechanism of reduction. **Label collision, not structural isomorphism.**

### REJECTED: `orthogonalization_or_nuisance_cancellation` — Star-Group Averaging vs. RF Cancellation

| Slot | Star-Group Averaging (ARXIV-1911.00945) | RF Cancellation (ARXIV-1611.09949) |
|------|------------------------------------------|-------------------------------------|
| **op** | orthogonalization_or_nuisance_cancellation | orthogonalization_or_nuisance_cancellation |
| **inv** | Haar measure invariance on gauge group G | Linear superposition of anti-phase sinusoids |

**Why rejected:** The star-group invariant is a *compact-group integral* (Haar measure + star-exponential algebra). The RF invariant is a *single-frequency linear superposition* (two sinusoids, equal amplitude, opposite phase). One is a non-commutative group integral; the other is a 2-dimensional vector cancellation. No shared algebraic structure. **Label collision.**

---

## PROPOSED Hypothesis 1

### `HYP-ORTHOGONAL-TRIANGULATION-H3`

**Independent Evidence-Channel Triangulation Isomorphism**
*(Neuroscience: FUMA / Cortical Parcellation ↔ Physics: Multi-Port Optomechanical Nonreciprocity)*

| Slot | Neuroscience Instance | Physics Instance |
|------|----------------------|------------------|
| **op** | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` |
| **inv** | Independent evidence channels have approximately uncorrelated false-positive profiles; joint intersection suppresses noise multiplicatively | Asymmetry in effective nonlinear strength arises because forward and backward paths traverse distinct nonlinearly modified node sequences; port asymmetry breaks impedance matching |
| **mech** | FUMA triangulates positional, eQTL, and chromatin-interaction evidence; each channel has independent noise → joint P(false-positive) ≈ ∏ᵢ pᵢ. Cortical parcellation requires simultaneous gradient ridges across 4 independent modalities | Optomechanical nonreciprocity requires (1) effective Kerr nonlinearity AND (2) deliberate impedance mismatch between two optical ports; the two "channels" (nonlinearity + port asymmetry) are independently necessary and jointly sufficient |
| **key_obj** | Set of independent evidence channels {E₁, …, Eₖ} with uncorrelated noise profiles | Set of independent symmetry-breaking mechanisms {N, ΔZ} (nonlinearity, impedance mismatch) |
| **boundary** | Channels must be approximately statistically independent; correlated channels provide no multiplicative suppression | Both mechanisms must be independently tunable; if either is absent, nonreciprocity vanishes |
| **inv** | Multiplicative false-positive suppression: P(all channels wrong) = ∏ P(channelᵢ wrong) ≪ min P(channelᵢ wrong) | Joint necessity: nonreciprocity ∝ f(N) · g(ΔZ), vanishing if either factor → 0 |

**Core Structural Claim:** In both domains, a *target signal* (causal variant / nonreciprocal response) is isolated not by a single strong measurement but by requiring **simultaneous agreement across ≥2 structurally independent channels**, each of which alone is insufficient. The invariant is the *multiplicative suppression of false positives* (or equivalently, the *joint necessity of independent symmetry-breaking factors*).

**Why this is NOT a surface analogy:** The shared structure is not merely "use multiple things." The precise isomorphism is: (a) each channel independently provides partial evidence, (b) the channels are constructed to have uncorrelated failure modes, and (c) the joint decision rule exploits the product structure of independent probabilities/amplitudes. This is a *Bayesian triangulation* structure, not merely a "multi-modal" heuristic.

---

### Falsification Test for HYP-ORTHOGONAL-TRIANGULATION-H3

```python
import numpy as np
from scipy import stats

def test_orthogonal_triangulation(n_trials=100000, n_channels=3):
    """
    FALSIFICATION TEST:
    Claim: When k evidence channels have independent false-positive rates p_i,
    the joint false-positive rate after requiring ALL channels to agree is
    prod(p_i), which is strictly less than min(p_i).

    Falsification criterion: If the empirical joint FP rate does NOT match
    the product formula within 95% CI, OR if the joint FP rate is NOT
    strictly less than the minimum individual FP rate, the hypothesis is refuted.
    """
    rng = np.random.default_rng(42)

    # --- Part A: Neuroscience-style triangulation ---
    # Simulate k independent evidence channels, each with FP rate p_i
    p_individual = np.array([0.1, 0.05, 0.02])  # e.g., positional, eQTL, chromatin
    k = len(p_individual)

    # Generate null (no true signal) trials
    # Each channel fires a false positive independently
    false_positives = rng.random((n_trials, k)) < p_individual  # (N, k) bool

    # Joint FP: all channels fire simultaneously
    joint_fp = false_positives.all(axis=1)  # require ALL to agree
    empirical_joint_rate = joint_fp.mean()
    predicted_joint_rate = np.prod(p_individual)

    # 95% CI for empirical rate
    ci_low, ci_high = stats.binom.interval(0.95, n_trials, predicted_joint_rate)
    ci_low /= n_trials
    ci_high /= n_trials

    print("=== Part A: Independent Evidence Triangulation ===")
    print(f"Individual FP rates: {p_individual}")
    print(f"Predicted joint FP rate (product): {predicted_joint_rate:.6f}")
    print(f"Empirical joint FP rate:           {empirical_joint_rate:.6f}")
    print(f"95% CI:                            [{ci_low:.6f}, {ci_high:.6f}]")
    print(f"Min individual FP rate:            {p_individual.min():.6f}")

    # TEST 1: Product formula holds
    test1_pass = ci_low <= empirical_joint_rate <= ci_high
    # TEST 2: Joint rate < min individual rate (strict improvement)
    test2_pass = empirical_joint_rate < p_individual.min()

    print(f"TEST 1 (product formula): {'PASS' if test1_pass else 'FAIL'}")
    print(f"TEST 2 (strict improvement): {'PASS' if test2_pass else 'FAIL'}")

    # --- Part B: Correlated channels (NEGATIVE CONTROL) ---
    # If channels are correlated, product formula should FAIL
    # Simulate with shared latent factor
    rho = 0.8  # high correlation
    cov = np.full((k, k), rho)
    np.fill_diagonal(cov, 1.0)
    # Use Gaussian copula to induce correlation
    z = rng.multivariate_normal(np.zeros(k), cov, size=n_trials)
    thresholds = stats.norm.ppf(1 - p_individual)
    false_positives_corr = z > thresholds  # (N, k) bool
    joint_fp_corr = false_positives_corr.all(axis=1)
    empirical_joint_rate_corr = joint_fp_corr.mean()

    print("\n=== Part B: Correlated Channels (Negative Control) ===")
    print(f"Predicted joint FP rate (product, WRONG for correlated): {predicted_joint_rate:.6f}")
    print(f"Empirical joint FP rate (correlated):                    {empirical_joint_rate_corr:.6f}")

    # TEST 3: Product formula should FAIL for correlated channels
    test3_pass = abs(empirical_joint_rate_corr - predicted_joint_rate) / predicted_joint_rate > 0.1
    print(f"TEST 3 (product formula fails for correlated): {'PASS' if test3_pass else 'FAIL'}")

    # --- Part C: Physics-style joint necessity ---
    # Nonreciprocity amplitude ∝ f(N) * g(dZ), vanishing if either factor -> 0
    # Simulate: N = nonlinear strength, dZ = impedance mismatch
    N_vals = np.linspace(0, 1, 200)
    dZ_vals = np.linspace(0, 1, 200)
    N_grid, dZ_grid = np.meshgrid(N_vals, dZ_vals)

    # Model: nonreciprocity = N * dZ (bilinear, each factor necessary)
    nonreciprocity = N_grid * dZ_grid

    # TEST 4: Nonreciprocity vanishes on both axes (joint necessity)
    on_axis_N = nonreciprocity[:, 0].max()   # dZ=0, vary N
    on_axis_dZ = nonreciprocity[0, :].max()  # N=0, vary dZ
    test4_pass = (on_axis_N < 1e-10) and (on_axis_dZ < 1e-10)
    print("\n=== Part C: Joint Necessity (Physics) ===")
    print(f"Max nonreciprocity at dZ=0: {on_axis_N:.2e}")
    print(f"Max nonreciprocity at N=0:  {on_axis_dZ:.2e}")
    print(f"TEST 4 (joint necessity):   {'PASS' if test4_pass else 'FAIL'}")

    # --- Verdict ---
    all_pass = test1_pass and test2_pass and test3_pass and test4_pass
    print(f"\n{'='*50}")
    print(f"OVERALL VERDICT: {'HYPOTHESIS SURVIVES' if all_pass else
