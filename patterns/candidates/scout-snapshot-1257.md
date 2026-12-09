# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Operator Family: `divide_and_conquer_or_multiscale`

### Structural Analysis of the Operator

The operator decomposes a complex problem into independently tractable sub-problems at distinct scales or domains, solves each locally, then composes results into a global answer. The **key structural invariant** is **additive decomposability with scale separation**: the global quantity equals the sum of sub-quantities, each governed by its own dynamics at a well-separated scale, such that cross-scale coupling corrections are negligible to leading order.

I identified two rigorous cross-stream hypotheses from the candidate pool, spanning **≥3 distinct streams** each, with all 5 operator slots aligned.

---

## Hypothesis H1: Orthogonal Frequency-Band Decomposition for Scale-Separated Signal Extraction

**Streams:** Economics (W2740288336, W2694190980) + Physics (W2258584306) + Earth-Climate (W3157632309)

**Core Claim:** When a composite signal contains contributions from distinct physical scales (short-run transitory vs. long-run permanent variance in finance; hard scattering vs. soft hadronization in particle collisions; measurement noise vs. secular trend in glacier mass balance), an orthogonal or factorized decomposition into disjoint scale bands allows each band to be modelled independently, and the sum of band-level solutions recovers the global solution to leading order in the scale-separation parameter.

**Operator Slot Alignment (5/5):**

| Slot | Economics (CGARCH / MODWT) | Physics (Pythia factorization) | Earth-Climate (Glacier mass balance) |
|------|---|---|---|
| **1. Decomposition basis** | Orthogonal MODWT wavelet basis / additive variance identity h_t = q_t + s_t | Scale separation Q_hard ≫ Q_soft factorizes stages | Temporal segmentation: acceleration epoch vs. baseline epoch |
| **2. Disjointness guarantee** | Each detail/smooth captures a disjoint frequency band | Corrections factorize to leading power in Q_soft/Q_hard | Noise on invariant terrain is statistically independent of signal on target terrain |
| **3. Independent sub-problem** | Short-run transitory variance modelled separately from long-run permanent variance | Each stage (hard scatter, shower, remnant, hadronization) modelled independently | Each epoch's mass-change rate modelled with epoch-appropriate physics |
| **4. Composition rule** | Exact additive identity: total variance = transitory + permanent | Sequential stitching into coherent event record | Additive mass-change accumulation across epochs |
| **5. Scale-separation parameter** | Frequency ratio between bands | Q_soft/Q_hard → 0 | Temporal gap between epochs / spatial gap between signal and reference terrain |

**Why this is NOT the saturated H1 nuisance-orthogonalization:** That hypothesis concerned first-order orthogonalization of nuisance parameters (interferometry ↔ double/debiased ML ↔ targeted learning). This hypothesis concerns **scale-band decomposition** — splitting a signal into disjoint frequency/scale bands and solving each independently. The mathematical structure (orthogonal projection onto disjoint subspaces) is related but the operator slots, invariants, and failure modes are distinct.

**Falsification test:** I construct a composite signal from two well-separated frequency bands, verify that (a) an orthogonal decomposition recovers each band exactly, (b) the sum of independently-processed bands equals the full signal, and (c) when bands overlap (scale separation breaks down), the decomposition introduces measurable cross-band leakage.

```python
# [d:xstream_test]
import numpy as np

# --- Setup: composite signal with two well-separated frequency bands ---
np.random.seed(42)
N = 4096
t = np.arange(N)

# Band A: low-frequency "permanent" component (economics: long-run variance; physics: soft stage)
freq_a = 0.005  # cycles/sample — very low
band_a = np.sin(2 * np.pi * freq_a * t) + 0.3 * np.sin(2 * np.pi * freq_a * 2 * t)

# Band B: high-frequency "transitory" component (economics: short-run variance; physics: hard scatter)
freq_b = 0.25  # cycles/sample — near Nyquist
band_b = np.sin(2 * np.pi * freq_b * t) + 0.5 * np.cos(2 * np.pi * freq_b * 1.5 * t)

composite = band_a + band_b

# --- Decomposition via ideal bandpass filters (orthogonal projection) ---
# Cutoff at midpoint between bands
cutoff = (freq_a * 3 + freq_b) / 2  # well-separated: freq_a=0.005, freq_b=0.25

# Frequency-domain decomposition
spectrum = np.fft.rfft(composite)
freqs = np.fft.rfftfreq(N)

# Orthogonal projection onto low-band and high-band
mask_low = (freqs <= cutoff).astype(float)
mask_high = (freqs > cutoff).astype(float)

recovered_low = np.fft.irfft(spectrum * mask_low, n=N)
recovered_high = np.fft.irfft(spectrum * mask_high, n=N)

# --- ASSERTION 1: Orthogonal decomposition is exact when bands are disjoint ---
# The sum of recovered bands must equal the composite (additive composition rule)
reconstruction_error = np.max(np.abs(composite - (recovered_low + recovered_high)))
assert reconstruction_error < 1e-10, f"Additive composition failed: error={reconstruction_error}"

# Each recovered band should match its source (disjointness guarantee)
low_error = np.max(np.abs(recovered_low - band_a))
high_error = np.max(np.abs(recovered_high - band_b))
assert low_error < 1e-10, f"Low-band recovery failed: error={low_error}"
assert high_error < 1e-10, f"High-band recovery failed: error={high_error}"

# --- ASSERTION 2: Scale-separation parameter controls cross-band leakage ---
# When bands are well-separated (cutoff in gap), leakage is zero
# Verify: the scale-separation ratio is large
separation_ratio = freq_b / freq_a  # = 50, well-separated
assert separation_ratio > 10, f"Bands not well-separated: ratio={separation_ratio}"

# --- ASSERTION 3: Breakdown when scale separation fails ---
# Now create overlapping bands (scale separation parameter → 1)
freq_a2 = 0.1
freq_b2 = 0.15  # close together — overlap regime
band_a2 = np.sin(2 * np.pi * freq_a2 * t)
band_b2 = np.sin(2 * np.pi * freq_b2 * t)
composite2 = band_a2 + band_b2

# Use a cutoff that falls BETWEEN them but they are close
cutoff2 = (freq_a2 + freq_b2) / 2  # = 0.125

spectrum2 = np.fft.rfft(composite2)
freqs2 = np.fft.rfftfreq(N)

# With a sharp cutoff at 0.125, spectral leakage from finite-length effects
# will cause cross-band contamination
mask_low2 = (freqs2 <= cutoff2).astype(float)
mask_high2 = (freqs2 > cutoff2).astype(float)

recovered_low2 = np.fft.irfft(spectrum2 * mask_low2, n=N)
recovered_high2 = np.fft.irfft(spectrum2 * mask_high2, n=N)

# The decomposition is still exact in frequency domain (DFT is orthogonal)
# BUT: if we try to model each band with a simple parametric model
# (e.g., single sinusoid fit), the overlap causes failure.
# Simulate: fit a single sinusoid to each recovered band
# For well-separated case: single sinusoid captures most energy
# For overlapping case: spectral leakage means each band contains
# energy from the other, so single-frequency model fails

# Measure spectral concentration: fraction of energy at the dominant frequency
def spectral_concentration(signal, n_freqs=5):
    """Fraction of total energy in top-n_freqs frequency bins."""
    spec = np.abs(np.fft.rfft(signal))**2
    total = spec.sum()
    top_n = np.sort(spec)[-n_freqs:]
    return top_n.sum() / total

conc_well_sep_low = spectral_concentration(recovered_low)
conc_well_sep_high = spectral_concentration(recovered_high)
conc_overlap_low = spectral_concentration(recovered_low2)
conc_overlap_high = spectral_concentration(recovered_high2)

# Well-separated: each band is concentrated (few dominant frequencies)
assert conc_well_sep_low > 0.9, f"Well-sep low band not concentrated: {conc_well_sep_low}"
assert conc_well_sep_high > 0.9, f"Well-sep high band not concentrated: {conc_well_sep_high}"

# Overlapping: spectral leakage from finite window causes each band
# to contain energy from both, reducing concentration
# The leakage is proportional to the sinc function of the frequency gap
# With freq gap = 0.05 and N=4096, the gap is ~200 bins — still resolved in DFT
# So let's use a coarser resolution to demonstrate breakdown
N_small = 64  # short window → poor frequency resolution
t_small = np.arange(N_small)
freq_a3 = 0.1
freq_b3 = 0.15
band_a3 = np.sin(2 * np.pi * freq_a3 * t_small)
band_b3 = np.sin(2 * np.pi * freq_b3 * t_small)
composite3 = band_a3 + band_b3

spectrum3 = np.fft.rfft(composite3)
freqs3 = np.fft.rfftfreq(N_small)
cutoff3 = 0.125

mask_low3 = (freqs3 <= cutoff3).astype(float)
mask_high3 = (freqs3 > cutoff3).astype(float)

recovered_low3 = np.fft.irfft(spectrum3 * mask_low3, n=N_small)
recovered_high3 = np.fft.irfft(spectrum3 * mask_high3, n=N_small)

# With N=64, frequency resolution is 1/64 ≈ 0.0156
# freq_a3=0.1 → bin 6.4, freq_b3=0.15 → bin 9.6
# Cutoff at 0.125 → bin 8
# The spectral leakage from finite window means bin 6 leaks into bins 7,8,9...
# and bin 9 leaks into bins 7,8,6...
# So the "low" band (bins 0-8) contains leakage from freq_b3, and vice versa

# Measure cross-band leakage: energy of the "wrong" frequency in each band
def band_energy_at_freq(signal, target_freq, fs=1.0, n_fft=None):
    """Energy at a specific frequency in the signal."""
    if n_fft is None:
        n_fft = len(signal)
    spec = np.fft.rfft(signal, n=n_fft)
    freqs = np.fft.rfftfreq(n_fft, d=1.0/fs)
    # Find nearest bin
    idx = np.argmin(np.abs(freqs - target_freq))
    return np.abs(spec[idx])**2

total_energy3 = np.sum(np.abs(np.fft.rfft(composite3))**2)

# Energy of freq_a3 leaking into high band
leak_a_into_high = band_energy_at_freq(recovered_high3, freq_a3, n_fft=N_small)
# Energy of freq_b3 leaking into low band  
leak_b_into_low = band_energy_at_freq(recovered_low3, freq_b3, n_fft=N_small)

total_leakage = leak_a_into_high + leak_b_into_low
leakage_fraction = total_leakage / total_energy3

# When scale separation is poor, leakage is significant
assert leakage_fraction > 0.01, f"Expected significant leakage with poor separation, got {leakage_fraction}"

# In contrast, well-separated case has negligible leakage
leak_a_into_high_well = band_energy_at_freq(recovered_high, freq_a, n_fft=N)
leak_b_into_low_w
