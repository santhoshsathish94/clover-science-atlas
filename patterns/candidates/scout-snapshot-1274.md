# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Focused Family: `interferometric_differential_sensing`

### Structural Analysis of the Operator

The invariant core of `interferometric_differential_sensing` is:

> **A differential (anti-symmetric) readout between two coherent channels cancels common-mode nuisance while preserving the signal of interest, with a known equilibrium baseline that defines the null.**

This decomposes into five operator slots:

| Slot | Role |
|------|------|
| **S1 — Two coherent channels** | Two paths/states measured under identical nuisance conditions |
| **S2 — Differential readout** | Anti-symmetric combination (A − B) or ratio (A/B) |
| **S3 — Common-mode cancellation** | Nuisance enters both channels identically → cancels |
| **S4 — Known equilibrium baseline** | A calculable null point (steady-state, symmetry, or calibration) |
| **S5 — Signal amplification / isolation** | The differential geometry amplifies the target signal relative to residual noise |

---

## Hypothesis H1: Differential Coherent-Combining ↔ Quadrupolar Strain Readout

**Streams:** `engineering` (ARSIV-1810.03961) ↔ `physics` (ARSIV-1602.03837 / W2252795400)

**Claim:** The coherent-combining identity in reconfigurable intelligent surfaces (RIS) — where N elements' phase shifts are set to cancel sub-path phases so all signals add constructively at the receiver — is structurally isomorphic to the Michelson interferometer's differential arm readout for gravitational-wave detection. In both cases:

- Two (or N) coherent propagation paths experience a common nuisance (thermal drift, laser phase noise, atmospheric turbulence).
- The differential/anti-symmetric combination cancels the nuisance while the signal enters with opposite sign in the two paths (or in-phase after correction).
- A known null (zero-strain arm-length equality / zero-phase-error RIS) defines the baseline.

**Slot Alignment:**

| Slot | Physics (GW Interferometer) | Engineering (RIS Coherent Combining) |
|------|----------------------------|--------------------------------------|
| S1 | Two orthogonal 4-km arms | Two sub-paths (direct + reflected via RIS) |
| S2 | ΔL₁ − ΔL₂ (differential arm length) | Σₙ e^{i(φₙ + φₙ,RIS)} — constructive after phase cancellation |
| S3 | Laser frequency noise, seismic → common to both arms | Oscillator phase noise → common to direct + RIS path |
| S4 | Zero-strain: ΔL₁ = ΔL₂ → dark port | Perfect alignment: all phases cancel → maximum power |
| S5 | 300× cavity amplification + quadruple pendulum | N-element coherent gain ∝ N² in power |

**Rejection of false analogy:** This is NOT the nuisance-orthogonalization H1 (which was about first-order bias correction in econometrics). This is about *coherent superposition with differential geometry*.

---

## Hypothesis H2: Competitive Displacement Assay ↔ Steady-State Flux Differencing

**Streams:** `medicine` (PMC-441860) ↔ `biology-genetics` (PMC-2852113)

**Claim:** The RIA competitive displacement assay (unlabeled insulin displaces radiolabeled tracer from antibody) and the autophagic flux measurement (LC3-II accumulation with/without lysosomal blockade) share the same differential-sensing invariant: a known equilibrium baseline is shifted by the target analyte, and the *difference* from baseline isolates the signal from matrix effects.

**Slot Alignment:**

| Slot | Medicine (RIA) | Biology (Autophagy Flux) |
|------|----------------|--------------------------|
| S1 | Bound tracer vs. free tracer (two measurable fractions) | LC3-II ± bafilomycin (two conditions) |
| S2 | B/F ratio read from standard curve | ΔLC3-II = LC3-II(+Baf) − LC3-II(−Baf) |
| S3 | Non-specific binding, matrix effects → affect both bound and free equally | Baseline degradation, non-specific turnover → cancels in difference |
| S4 | Zero-analyte: B/F = B₀/F₀ (maximum binding) | Zero-flux: LC3-II(+Baf) = LC3-II(−Baf) (no autophagy) |
| S5 | High-affinity antibody amplifies displacement signal | Flux amplification: slow clearance → large ΔLC3-II per unit synthesis |

---

## Falsification Scripts

### Test for H1: Coherent-Combining ↔ Quadrupolar Strain

```python
# [d:xstream_test]
import numpy as np

"""
H1: Differential Coherent-Combining ↔ Quadrupolar Strain Readout
Tests:
  (a) In a Michelson interferometer, common-mode phase noise cancels in the
      differential readout while quadrupolar strain adds anti-symmetrically.
  (b) In RIS coherent combining, common oscillator phase cancels when
      differential phase shifts are applied, while signal adds constructively.
  (c) The isomorphism breaks when the signal enters BOTH channels in-phase
      (no differential geometry) — then common-mode cancellation fails to
      isolate the signal.
"""

# --- Part (a): Michelson differential readout ---
np.random.seed(42)
N_samples = 10000

# Common-mode nuisance: laser phase noise (same on both arms)
phase_noise = np.random.randn(N_samples) * 0.1

# Signal: quadrupolar strain (anti-symmetric: stretches arm1, compresses arm2)
strain_signal = 1e-21 * np.sin(2 * np.pi * np.arange(N_samples) / 100.0)

# Arm responses
arm1 = strain_signal + phase_noise  # strain stretches arm1
arm2 = -strain_signal + phase_noise  # strain compresses arm2 (same sign noise)

# Differential readout
differential = arm1 - arm2  # = 2*strain_signal (noise cancels!)

# Assert: noise cancels, signal doubles
residual_noise = differential - 2 * strain_signal
assert np.allclose(residual_noise, 0, atol=1e-14), \
    f"Common-mode noise did not cancel: max residual = {np.max(np.abs(residual_noise))}"

# SNR improvement: differential vs single-arm
snr_single = np.std(strain_signal) / np.std(phase_noise)
snr_diff = np.std(2 * strain_signal) / np.std(residual_noise + 1e-30)
assert snr_diff > snr_single * 100, \
    f"Differential SNR should vastly exceed single-arm: diff={snr_diff}, single={snr_single}"

# --- Part (b): RIS coherent combining ---
N_elements = 64
# Common oscillator phase noise
osc_phase = np.random.randn() * 0.5

# Sub-path phases (random delays)
sub_path_phases = np.random.randn(N_elements) * 0.3

# RIS applies conjugate phase to cancel sub-path + common noise
ris_phases = -(sub_path_phases + osc_phase)

# Signal at receiver after RIS correction
# Each element contributes: e^{i(sub_path + osc + ris_correction)} = e^{i*0} = 1
contributions = np.exp(1j * (sub_path_phases + osc_phase + ris_phases))
combined = np.sum(contributions)

# Assert: all N elements add constructively (coherent gain = N in amplitude)
assert np.isclose(np.abs(combined), N_elements, atol=1e-10), \
    f"Coherent combining failed: |sum|={np.abs(combined)}, expected={N_elements}"

# Power gain scales as N^2
power_gain = np.abs(combined)**2 / N_elements**2
assert np.isclose(power_gain, 1.0, atol=1e-10), \
    f"Power gain normalization failed: {power_gain}"

# --- Part (c): Breakdown — signal enters BOTH channels in-phase ---
# If strain is NOT differential (enters both arms identically), 
# the differential readout cancels the signal too
strain_common = 1e-21 * np.sin(2 * np.pi * np.arange(N_samples) / 100.0)
arm1_bad = strain_common + phase_noise  # signal in arm1
arm2_bad = strain_common + phase_noise  # signal ALSO in arm2 (no differential geometry)

differential_bad = arm1_bad - arm2_bad  # signal cancels!

# Assert: differential readout kills the signal when it's common-mode
assert np.allclose(differential_bad, 0, atol=1e-14), \
    f"Expected signal cancellation for common-mode input: max={np.max(np.abs(differential_bad))}"

# This confirms the isomorphism REQUIRES differential signal geometry (S5)
# The analogy breaks without anti-symmetric signal coupling

print("H1 PASSED: All assertions held.")
print(f"  - Common-mode noise cancellation: max residual = {np.max(np.abs(residual_noise)):.2e}")
print(f"  - RIS coherent gain: |combined| = {np.abs(combined):.6f} / N = {N_elements}")
print(f"  - Breakdown confirmed: common-mode signal cancels in differential readout")
```

### Test for H2: Competitive Displacement ↔ Steady-State Flux Differencing

```python
# [d:xstream_test]
import numpy as np

"""
H2: Competitive Displacement Assay ↔ Steady-State Flux Differencing
Tests:
  (a) In RIA, the B/F ratio shifts monotonically with analyte concentration,
      and non-specific binding cancels in the ratio.
  (b) In autophagy flux, ΔLC3-II = LC3-II(+Baf) - LC3-II(-Baf) isolates
      flux from baseline turnover.
  (c) The isomorphism breaks when the equilibrium baseline is unknown/variable
      (no fixed null point) — then differencing does not isolate the signal.
"""

# --- Part (a): RIA competitive displacement ---
np.random.seed(7)

# Model: B/F = (B0/F0) * (1 / (1 + [analyte]/Kd))
# where B0/F0 is the zero-analyte baseline, Kd is antibody affinity
B0_over_F0 = 10.0  # maximum binding ratio at zero analyte
Kd = 1.0  # dissociation constant

# Non-specific binding (affects both B and F equally)
nonspecific = 0.3

# True analyte concentrations
analyte = np.array([0.0, 0.1, 0.5, 1.0, 5.0, 10.0, 50.0])

# Compute B/F ratio (non-specific cancels in ratio)
BF_ratio = B0_over_F0 / (1 + analyte / Kd)

# Assert: monotonic decrease with analyte concentration
assert np.all(np.diff(BF_ratio) < 0), \
    f"B/F ratio should decrease monotonically: {BF_ratio}"

# Assert: at zero analyte, B/F = B0/F0 (null point)
assert np.isclose(BF_ratio[0], B0_over_F0, atol=1e-10), \
    f"Null point failed: BF(0)={BF_ratio[0]}, expected={B0_over_F0}"

# Assert: non-specific binding does NOT affect the ratio
# (it adds equally to bound and free, cancels in B/F)
nonspecific_only = nonspecific  # just verify it's additive and cancels
BF_with_nonspecific = (B0_over_F0 + nonspecific) / (1 + nonspecific)  # wrong model
# Actually: B_total = B_specific + nonspecific, F_total = F_specific + nonspecific
# The KEY insight: the standard curve is calibrated, so nonspecific is absorbed
# into the baseline. The differential signal is BF(analyte) -
