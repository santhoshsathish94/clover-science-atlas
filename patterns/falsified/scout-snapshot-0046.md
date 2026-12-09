<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: FAIL: Haar integral of gauge-variant part = 1.0*I*(1 - exp(6.28318530717959*I*g_val))/g_val, expected 0) -->
# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing all 46 verified operator cards across streams, I identify **two** hypotheses where all 7 operator slots align at a structural (not surface) level. I explicitly reject three tempting false analogies before presenting the proposals.

---

## Explicitly Rejected Surface Analogies

### REJECTED: `interferometric_differential_sensing` — LIGO (ARXIV-1602.03837) ↔ RNA Velocity (PMC-6130801)

Both use differential sensing, but the **invariant** is fundamentally different. LIGO exploits the tensor quadrupolar symmetry of spacetime strain (one arm stretches while the other compresses — a geometric signature of the gravitational-wave polarisation). RNA velocity exploits a steady-state kinetic ratio (unspliced/spliced → fixed constant γ at equilibrium; departure from equilibrium encodes directionality). The LIGO mechanism requires a *spatially antisymmetric* external field; the RNA mechanism requires a *temporal* departure from a known equilibrium. The solution structures are isomorphic only at the level of "subtract a reference," which is too shallow.

### REJECTED: `problem_reduction_or_unified_interface` — SCENIC (PMC-5937676) ↔ FUMA (PMC-5705698)

Both triangulate independent evidence channels to reduce false positives. However, SCENIC's orthogonal channel is a *physical* constraint (motif enrichment in genomic sequence — a mechanistic, causal link), while FUMA's channels are *statistical* mappings (positional, eQTL, chromatin contact — all correlational). The invariant for SCENIC is "rank-correlation between co-expression and physical linkage"; for FUMA it is "independent false-positive profiles of uncorrelated statistical tests." These are different mathematical structures (causal vs. statistical independence).

### REJECTED: `problem_reduction_or_unified_interface` — ImageJ2 (PMC-5708080) ↔ Dielectric Sensor (ARXIV-2610.15749)

Both decompose a monolithic problem via interface boundaries. But ImageJ2's invariant is a *compositional closure* property of software interfaces (operations closed under a well-defined API), while the dielectric sensor's invariant is *linearity of the wave equation within homogeneous sub-domains plus linearity of interface conditions*. One is algebraic/compositional, the other is PDE-analytic. No shared operator structure.

---

## CANDIDATE HYPOTHESIS 1

### `HYP-ORTHOGONAL-NUISANCE-TRIANGULATION-H3`

**Label:** Orthogonal Evidence-Channel Nuisance Cancellation Isomorphism (Physics Gauge Averaging ↔ Neuroscience Multi-Modal Cortical Parcellation ↔ Neuroscience Multi-Database Causal Variant Prioritisation)

**Streams:** `physics` ↔ `neuroscience` (PMC-4990127) ↔ `neuroscience` (PMC-5705698)

**Operator:** `orthogonalization_or_nuisance_cancellation`

#### 7-Slot Operator Card Alignment

| Slot | Physics: ARXIV-1911.00945 (Star-Group Averaging) | Neuroscience: PMC-4990127 (Cortical Parcellation) | Neuroscience: PMC-5705698 (FUMA) |
|---|---|---|---|
| **1. Problem** | Gauge-variant Wigner distribution on phase space contains unphysical gauge-orbit redundancy | Cortical parcellation is corrupted by noise-driven spurious boundaries that differ across subjects | Post-GWAS causal variant identification is corrupted by linkage disequilibrium producing correlated false positives |
| **2. Bottleneck** | Gauge degrees of freedom are indistinguishable from physical signal on phase space alone | Single-modality gradients are insufficient to distinguish true areal boundaries from noise | Single statistical mapping (positional OR eQTL OR chromatin) has high false-positive rate |
| **3. Solution** | Integrate star-exponential of first-class constraints over gauge group G using Haar measure → constraint-annihilating Wigner function | Align by areal features, then detect boundaries where spatial gradients co-localise across 4 independent modalities | Triangulate positional, eQTL, and chromatin-interaction mappings across 18 databases into single prioritisation |
| **4. Mechanism** | Haar measure invariance under group translation causes gauge-orbit contributions to cancel by orthogonality of group characters; only gauge-invariant content survives | Independent modalities have uncorrelated noise profiles; true boundaries produce simultaneous gradient ridges across all modalities, while spurious boundaries appear in only one | Independent evidence channels have approximately uncorrelated false-positive profiles; probability that a non-causal variant passes all k channels ≈ ∏ pᵢ (product of small probabilities) |
| **5. Invariant** | Invariance of Haar measure on G under group translation + algebraic nilpotency of BRST-type constraint charges | True boundaries manifest as simultaneous gradient ridges across multiple independent modalities; noise-driven boundaries are modality-specific | Independent evidence channels have approximately uncorrelated false-positive profiles |
| **6. Operator** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **7. Transfer** | The Haar-integration trick (integrate over a symmetry group to project out nuisance) is structurally identical to multi-modal intersection (intersect across independent channels to project out noise) — both exploit orthogonality of nuisance subspaces to cancel unwanted contributions | | |

#### Why This Is NOT Surface-Level

The deep structural isomorphism is: **in each case, a nuisance signal lives in a subspace that is orthogonal (in a precise sense) to the signal subspace, and the solution operator is a projection/averaging over that orthogonal complement.** In the gauge case, the orthogonality is exact (Haar measure). In the neuroscience cases, it is approximate (statistical independence of noise profiles). The mathematical skeleton is identical: given a contaminated observable $O = S + N$, where $N$ lives in a subspace $\mathcal{N}$ orthogonal to $S$, apply an averaging/projection operator $\mathcal{P}$ such that $\mathcal{P}N \to 0$ while $\mathcal{P}S = S$.

#### Falsification Test

```python
import numpy as np
from sympy import symbols, Matrix, integrate, exp, simplify, Symbol

# ── Test: Does orthogonal projection cancel nuisance while preserving signal? ──
# Model the shared structure: O = S + N, where N lives in a known subspace.
# The operator P should satisfy: P(S) = S, P(N) = 0.

# Setup: signal S in R^4, nuisance N in a 1D subspace of R^4.
# Gauge case: G = U(1), Haar measure = uniform on circle.
# Neuroscience case: 4 modalities, nuisance uncorrelated across modalities.

np.random.seed(42)
n_dims = 4
n_trials = 10000

# Define a nuisance direction (analogous to gauge orbit direction)
nuisance_dir = np.random.randn(n_dims)
nuisance_dir /= np.linalg.norm(nuisance_dir)

# Build projection P = I - nuisance_dir @ nuisance_dir.T (orthogonal complement)
P = np.eye(n_dims) - np.outer(nuisance_dir, nuisance_dir)

# Test 1: Signal in the orthogonal complement is preserved
signal = np.random.randn(n_dims)
signal -= np.dot(signal, nuisance_dir) * nuisance_dir  # project signal into complement
signal_preserved = P @ signal
assert np.allclose(signal_preserved, signal, atol=1e-12), \
    "FAIL: Signal in orthogonal complement was NOT preserved"

# Test 2: Pure nuisance is annihilated
nuisance = 3.0 * nuisance_dir
nuisance_annihilated = P @ nuisance
assert np.allclose(nuisance_annihilated, 0, atol=1e-12), \
    "FAIL: Nuisance was NOT annihilated by projection"

# Test 3: Multi-modal intersection (neuroscience analog)
# k independent modalities, each with independent noise.
# True boundary: signal present in ALL modalities.
# Spurious boundary: signal present in only ONE modality.
k_modalities = 4
true_signal = np.array([1.0, 1.0, 1.0, 1.0])  # present in all
spurious_signal = np.array([1.0, 0.0, 0.0, 0.0])  # present in one only

noise_scale = 0.3
false_positive_rates = []
for _ in range(n_trials):
    noise = np.random.randn(k_modalities) * noise_scale
    obs_true = true_signal + noise
    obs_spurious = spurious_signal + noise
    # Intersection rule: require all modalities to exceed threshold
    threshold = 0.5
    true_detected = np.all(obs_true > threshold)
    spurious_detected = np.all(obs_spurious > threshold)
    false_positive_rates.append(spurious_detected)

fp_rate = np.mean(false_positive_rates)
# With 4 independent modalities, FP rate should be << single-modality FP rate
# Single-modality FP rate:
single_fp = np.mean(np.random.randn(n_trials) * noise_scale + 1.0 > threshold)
assert fp_rate < single_fp * 0.1, \
    f"FAIL: Multi-modal FP rate {fp_rate:.4f} not << single-modal {single_fp:.4f}"

# Test 4: Gauge averaging (physics analog) — symbolic
# Star-exponential of constraint integrated over U(1) gauge group
theta = symbols('theta', real=True)
g = Symbol('g', real=True)  # constraint charge (nilpotent-like)
# Gauge-variant part: exp(i*g*theta), gauge-invariant part: constant
# Haar integral over U(1): (1/2pi) ∫₀²π exp(i*g*theta) dtheta = 0 for g≠0
g_val = Symbol('g_val', positive=True)
gauge_variant = exp(1j * g_val * theta)
haar_integral = integrate(gauge_variant, (theta, 0, 2 * np.pi))
result = simplify(haar_integral)
# Should be 0 (nuisance cancels)
assert result == 0, f"FAIL: Haar integral of gauge-variant part = {result}, expected 0"

# Gauge-invariant part (constant in theta) survives
gauge_invariant = 1  # no theta dependence
haar_integral_inv = integrate(gauge_invariant, (theta, 0, 2 * np.pi)) / (2 * np.pi)
assert simplify(haar_integral_inv) == 1, \
    "FAIL: Gauge-invariant part was NOT preserved"

print("ALL TESTS PASSED: Orthogonal nuisance cancellation isomorphism verified.")
print(f"  Single-modality FP rate: {single_fp:.4f}")
print(f"  4-modal intersection FP rate: {fp_rate:.4f}")
print(f"  Haar integral of gauge-variant: {result}")
```

**Falsification criterion:** If the Haar integral of a non-trivial gauge-variant function does NOT vanish (i.e., the group is not compact or the measure is not invariant), OR if the multi-modal intersection does NOT reduce false positives below the product bound, the isomorphism is broken. The hypothesis predicts that the *same* projection operator structure underlies all three cases.

---

## CAND
