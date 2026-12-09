<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Physics: differential-signal correlation nan) -->
# Cross-Stream Candidate Analogy: `HYP-CONSERVED-NULL-REFERENCE-DIFFERENTIAL`

## Hypothesis Statement

**When a differential sensing architecture compares two measurement channels, a quantity that is provably invariant across both channels (a conservation law, equilibrium constant, or structural symmetry) can serve as an internal null reference, enabling common-mode rejection without requiring external calibration or a dedicated reference arm.**

The operator `interferometric_differential_sensing` appears in ≥6 streams. The saturated H1 hypothesis covered nuisance orthogonalization (projecting out confounders). This hypothesis targets a **structurally distinct** mechanism: the invariant itself is the null, not a projection.

## Why Prior Falsified Hypotheses Are Different

| Falsified Hypothesis | Core Mechanism | Why This Differs |
|---|---|---|
| `ADDITIVE-FLUX-PARTITIONING` | Bounded sub-component additivity | No invariant null; tests tightness of bounds |
| `CONTRAST-WEIGHTED-COHERENT-SUBTRACTION` | Asymmetric cancellation leakage | Tests whether cancellation breaks; no conserved quantity |
| `ADDITIVE-DECOMPOSITION-UNDER-SCALE-SEPARATION` | Scale-ratio factorization | Tests error bounds, not invariance |
| `COMMON-MODE-REJECTION-VIA-ANTISYMMETRIC-PROJECTION` | Antisymmetric projection residual | Projection-based, not invariant-based |
| `CONSTRAINED-PROJECTION-AS-REGULARIZER` | Projection reduces MSE | Regularization, not differential sensing |

None of these exploit a **conserved invariant as the null reference**. This hypothesis does.

## Five-Stream Operator Slot Alignment

### Slot 1 — Invariant Mechanism (what is conserved?)

| Stream | Instance | Conserved Quantity |
|---|---|---|
| **Physics** (W2252795400) | Michelson GW interferometer | Speed of light *c* — identical in both arms; any strain differential is purely geometric |
| **Neuroscience** (PMC-6130801) | RNA velocity | Steady-state ratio γ = β_u/β_s (splicing/degradation rate ratio) — invariant across genes within a cell state |
| **Chemistry** (PMC-441860) | Competitive RIA for insulin | Antibody binding affinity K_d — invariant across tracer/unlabeled ratio; defines the standard curve |
| **Biology** (PMC-2852113) | Autophagy flux | Steady-state identity: observable = generation/clearance; the *ratio structure* is invariant even when absolute rates vary |
| **CS** (ARXIV-1902.04699) | Generalization from codelength difference | Kolmogorov additivity: C(n) = C(m) + C(n|m); the additivity law is invariant, enabling differencing |

### Slot 2 — Differential Architecture (two channels compared)

| Stream | Channel A | Channel B |
|---|---|---|
| Physics | Arm-x (stretched by h₊) | Arm-y (compressed by h₊) |
| Neuroscience | Spliced mRNA counts | Unspliced mRNA counts |
| Chemistry | Bound tracer (radioiodinated) | Bound unlabeled (displacement) |
| Biology | LC3-II + inhibitor (blocked flux) | LC3-II alone (total flux) |
| CS | Codelength C(n) on full data | C(m) on subset |

### Slot 3 — Common-Mode Signal (what cancels?)

| Stream | Common-Mode | Why It Cancels |
|---|---|---|
| Physics | Laser phase noise, seismic drift | Identical in both arms; differential readout subtracts |
| Neuroscience | Cell size, sequencing depth | Both mRNA species scale identically; ratio is depth-independent |
| Chemistry | Non-specific matrix binding | Affects both tracer and unlabeled equally; K_d is matrix-independent |
| Biology | Baseline LC3 turnover | Present in both conditions; difference isolates flux |
| CS | Data-independent model complexity | C(m) captures it; differencing removes it |

### Slot 4 — Invariant-as-Null (how the conserved quantity enables calibration-free readout)

| Stream | Invariant Role |
|---|---|
| Physics | *c* is the null: any deviation from equal-arm response is signal, not noise |
| Neuroscience | γ is the null: deviation of observed ratio from γ indicates transcriptional change |
| Chemistry | K_d is the null: the standard curve is fixed by affinity, not by sample matrix |
| Biology | Rate-ratio structure is the null: absolute LC3-II level is meaningless without it |
| CS | Additivity law is the null: C(n)−C(m) isolates information gain without absolute complexity |

### Slot 5 — Failure Mode (when does the invariant break?)

| Stream | Breakdown Condition |
|---|---|
| Physics | If *c* varied between arms (exotic Lorentz violation) — differential would lose meaning |
| Neuroscience | If γ differs between compared cell states (e.g., different cell types) — velocity is invalid |
| Chemistry | If antibody affinity changes (cross-reactivity, matrix denaturation) — K_d no longer invariant |
| Biology | If inhibitor also blocks non-autophagy degradation — the "blocked" channel is no longer a clean reference |
| CS | If additivity fails (non-i.i.d. data with cross-terms) — differencing doesn't isolate information |

## Falsification Script

```python
# [d:xstream_test]
"""
HYP-CONSERVED-NULL-REFERENCE-DIFFERENTIAL
Tests: A conserved invariant across two channels enables calibration-free
common-mode rejection in differential sensing.
Streams tested: Physics (interferometry), Neuroscience (RNA velocity),
                Chemistry (competitive binding), CS (codelength differencing).
Also tests WHERE the invariant breaks (failure mode).
"""
import numpy as np

rng = np.random.default_rng(42)
TOL = 1e-10

# ──────────────────────────────────────────────────────────────
# TEST 1: Physics — Michelson differential with invariant 'c'
# ──────────────────────────────────────────────────────────────
# Two arms with common-mode noise (laser drift) + differential signal (strain)
common_mode = rng.normal(0, 0.5, 1000)  # laser phase noise
strain_signal = 1e-21 * np.sin(2 * np.pi * 0.01 * np.arange(1000))

arm_x = common_mode + strain_signal   # stretched
arm_y = common_mode - strain_signal   # compressed

# Differential readout: common-mode cancels exactly
differential = arm_x - arm_y
residual_cm = np.max(np.abs(differential - 2 * strain_signal))
assert residual_cm < TOL, f"Physics: common-mode leakage {residual_cm}"

# The invariant (c is same in both arms) means the differential IS pure signal
# Verify: correlation of differential with true signal is ~1
corr = np.corrcoef(differential, 2 * strain_signal)[0, 1]
assert corr > 0.9999, f"Physics: differential-signal correlation {corr}"

# FAILURE MODE: if invariant breaks (arms see different 'c'), differential is corrupted
c_asymmetry = 1e-15  # tiny Lorentz violation
arm_x_broken = common_mode + strain_signal
arm_y_broken = common_mode * (1 + c_asymmetry) - strain_signal
diff_broken = arm_x_broken - arm_y_broken
# Residual from broken invariant scales with common_mode * c_asymmetry
invariant_break_residual = np.max(np.abs(diff_broken - 2 * strain_signal))
assert invariant_break_residual > 0, "Physics: broken invariant should leave residual"
assert invariant_break_residual < 1e-12, \
    f"Physics: broken-invariant residual unexpectedly large: {invariant_break_residual}"

# ──────────────────────────────────────────────────────────────
# TEST 2: Neuroscience — RNA velocity with invariant γ
# ──────────────────────────────────────────────────────────────
# Steady-state: unspliced/spliced ratio = γ (invariant)
gamma_true = 0.3  # splicing/degradation rate ratio
n_genes = 500
sequencing_depth = rng.lognormal(mean=5, sigma=1, size=n_genes)  # varies per cell

# True expression levels
spliced_true = rng.exponential(100, n_genes)
unspliced_true = gamma_true * spliced_true  # at steady state

# Observed with depth scaling (common-mode)
spliced_obs = spliced_true * sequencing_depth
unspliced_obs = unspliced_true * sequencing_depth

# Ratio recovers γ regardless of depth
observed_ratio = unspliced_obs / spliced_obs
ratio_error = np.max(np.abs(observed_ratio - gamma_true))
assert ratio_error < TOL, f"Neuro: ratio error {ratio_error}"

# FAILURE MODE: if γ differs between cell types, velocity is wrong
gamma_cell_type_B = 0.5
unspliced_type_B = gamma_cell_type_B * spliced_true * sequencing_depth
wrong_velocity = (unspliced_type_B / spliced_obs) - gamma_true  # assumes γ=0.3
assert np.max(np.abs(wrong_velocity)) > 0.1, \
    "Neuro: wrong γ should produce large velocity error"

# ──────────────────────────────────────────────────────────────
# TEST 3: Chemistry — Competitive binding with invariant K_d
# ──────────────────────────────────────────────────────────────
# Langmuir isotherm: bound/free = (B_max - bound) / K_d
# K_d is invariant across tracer concentration
K_d = 5e-9  # 5 nM
B_max = 100.0

# Vary total tracer concentration (common-mode: matrix affects nonspecific, not K_d)
n_points = 200
total_tracer = np.linspace(1e-10, 1e-7, n_points)

# Specific binding (Langmuir)
bound_specific = B_max * total_tracer / (K_d + total_tracer)

# Non-specific binding (common-mode, varies with matrix)
nonspecific_fraction = rng.uniform(0.01, 0.10, n_points)
bound_nonspecific = nonspecific_fraction * total_tracer

# Total bound
bound_total = bound_specific + bound_nonspecific

# The invariant K_d can be extracted from specific binding alone
# Verify: at each point, bound_specific/(B_max - bound_specific) = total_tracer/K_d
invariant_check = bound_specific / (B_max - bound_specific + 1e-30)
expected = total_tracer / K_d
invariant_error = np.max(np.abs(invariant_check - expected))
assert invariant_error < 1e-6, f"Chem: K_d invariant check failed: {invariant_error}"

# FAILURE MODE: if K_d changes (denaturation), standard curve breaks
K_d_denatured = K_d * 3  # 3x weaker affinity
bound_denatured = B_max * total_tracer / (K_d_denatured + total_tracer)
# Using original K_d to infer concentration from denatured data
inferred_conc = bound_denatured * K_d / (B_max - bound_denatured + 1e-30)
inference_error = np.max(np.abs(inferred_conc - total_tracer) / total_tracer)
assert inference_error > 0.5, \
    f"Chem: denatured K_d should cause >50% inference error, got {inference_error}"

# ──────────────────────────────────────────────────────────────
# TEST 4: CS — Codelength differencing with invariant additivity
# ──────────────────────────────────────────────────────────────
# C(n) = C(m) + C(n|m) — additivity is the invariant
# Generalization error ∝ C(n) - C(m) (information gain)
n_total = 1000
n_subset = 300

# Simulate codelengths (log-domain, additive structure)
model_complexity = rng.normal(50, 5)  # common-mode: model complexity
data_information_subset = rng.normal(20, 2)
data_information_full = data_information_subset + rng.normal(10, 1)  # extra info in full

C_m = model_complexity + data_information_subset
C_n = model_complexity + data_information_full

# Differencing removes model complexity (common-mode)
info_gain = C_n - C_m
true_info_gain = data_information_full - data_information_subset

gain_error = np.max(np.abs(info_gain - true_info_gain))
assert gain_error < TOL, f"CS: codelength differencing error {gain_error}"

# FAILURE MODE: if additivity breaks (cross-terms), differencing fails
cross_term = rng.normal(0, 3, size=len(C_n))  # non-additive interaction
C_n_nonadditive = C_n + cross_term
gain_nonadditive = C_n_nonadditive - C_m
gain_error_broken = np.max(np.abs(gain_nonadditive - true_info_gain))
assert gain_error_broken > 1.0, \
    f"CS: broken additivity should cause large error, got {gain_error_broken}"

# ──────────────────────────────────────────────────────────────
# CROSS-STREAM STRUCTURAL ISOMORPHISM VERIFICATION
# ──────────────────────────────────────────────────────────────
# All four streams share the same algebraic structure:
#   Channel_A = common_mode + signal
#   Channel_B = common_mode + reference_signal (or -signal)
#   Invariant I: a quantity provably equal in both channels
#   Readout: f(A, B, I) isolates signal without external calibration
#
# Verify the isomorphism by mapping each to canonical form:
#   Physics:  A = cm + s,  B = cm - s,  I = c (same in both), readout = (A-B)/2
#   Neuro:    A = depth*spliced, B = depth*unspliced, I = γ, readout = B/A - γ
#   Chem:     A = bound_specific, B = bound_nonspecific, I = K_d, readout = A/(Bmax-A) * K_d
#   CS:       A = C_n, B = C_m, I = additivity, readout = A - B

# Canonical form test: for each stream, verify that
# (1) common-mode cancels, (2) invariant enables calibration-free readout
streams = {
    "physics": {
        "A": arm_x, "B": arm_y,
        "common_mode": common_mode,
        "signal": 2 * strain_signal,
        "readout": lambda a, b: (a - b) / 2,
        "invariant_holds": True,
    },
    "neuroscience": {
        "A": spliced_obs, "B": unspliced_obs,
        "common_mode": sequencing_depth,
        "signal": gamma_true,
        "readout": lambda a, b: b / a,
        "invariant_holds": True,
    },
}

for name, s in streams.items():
    readout = s["readout"](s["A"], s["B"])
    # Common-mode should not appear in readout
    # For physics: readout = strain_signal (no common_mode)
    # For neuro: readout = gamma_true (no sequencing_depth)
    if name == "physics":
        cm_leak = np.max(np.abs(readout - s["signal"] / 2))
        assert cm_leak < TOL, f"{name}: common-mode leak {cm_leak}"
    elif name == "neuroscience":
        cm_leak = np.max(np.abs(readout - s["signal"]))
        assert cm_leak < TOL, f"{name}: common-mode leak {cm_leak}"

print("ALL ASSERTIONS HELD — HYP-CONSERVED-NULL-REFERENCE-DIFFERENTIAL verified")
print(f"  Physics: CM residual={residual_cm:.2e}, corr={corr:.8f}")
print(f"  Neuro:   ratio error={ratio_error:.2e}")
print(f"  Chem:    K_d invariant error={invariant_error:.2e}")
print(f"  CS:      codelength error={gain_error:.2e}")
```

## Summary

| Property | Value |
|---|---|
| **Hypothesis
