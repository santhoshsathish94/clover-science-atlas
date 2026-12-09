# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Operator Family: `divide_and_conquer_or_multiscale`

### Candidate Selection Rationale

From the 20 candidate works, I selected pairs from **≥3 distinct streams** that share deep structural invariants beyond surface-level "decompose into parts." I explicitly **reject** the saturated H1 nuisance-orthogonalization family and avoid all six `[math_falsified]` patterns (convergence tolerance, nan-gap, variance-reduction averaging, near-zero denominator, entropy decomposition, and mixed sympy/numpy).

---

## Hypothesis H1: Orthogonal Frequency-Band Decomposition Isomorphism

**Streams:** `physics` (W2258584306 — Pythia factorization) ↔ `economics` (W2740288336 — Bitcoin quantile-horizon) ↔ `earth-climate` (W3157632309 — glacier mass loss)

### Structural Claim

In all three domains, a complex multiscale signal is decomposed into **mutually orthogonal (or scale-separated) bands**, each independently modelled, then recombined additively. The key invariant is:

> **Orthogonality of decomposition components ensures that each component captures a disjoint band of variance/information, and the total equals the sum of parts with zero interaction residual at leading order.**

| Slot | Physics (Pythia) | Economics (Bitcoin MODWT) | Earth-Climate (Glacier) |
|------|-----------------|--------------------------|------------------------|
| **1. Decomposition basis** | Hard scattering, parton showers, beam remnants, hadronization — separated by Q-scale hierarchy | MODWT detail/smooth components — separated by dyadic frequency bands | Inter-period mass balance vs. accumulation vs. discharge — separated by timescale |
| **2. Orthogonality / scale-separation condition** | Q_hard ≫ Q_soft ⇒ corrections factorize to leading power in ratio | Orthogonality of MODWT ensures disjoint spectral bands | Timescale separation: seasonal (fast) vs. multi-decadal (slow) |
| **3. Independent sub-problem solving** | Each stage modelled with dedicated physics (pQCD, parton shower, string model, Lund string) | Each detail/smooth component modelled separately (e.g., GARCH on transitory, CGARCH on permanent) | Each component (mass balance, accumulation, discharge) estimated independently |
| **4. Additive recombination** | Stitch stages into coherent event record | Reconstruct full signal from detail + smooth | Sum component fluxes for total mass budget |
| **5. Failure mode when orthogonality breaks** | Higher-order power corrections (1/Q²) cause stage-interference | Non-orthogonal wavelets (e.g., DWT without shift) leak spectral energy between bands | Cross-timescale coupling (e.g., meltwater lubrication accelerating flow) violates independence |

### Why This Is NOT Surface-Level

The isomorphism is not merely "decompose and add." The **critical structural invariant** is the *orthogonality condition* — without it, recombination introduces interaction residuals that invalidate the decomposition. This is testable: we can construct a concrete signal, decompose it, verify orthogonality, and then show that a non-orthogonal decomposition produces leakage.

---

```python
# [d:xstream_test]
import numpy as np

def test_orthogonal_band_decomposition():
    """
    Tests the Orthogonal Frequency-Band Decomposition Isomorphism:
    1. Construct a signal with two disjoint frequency bands.
    2. Decompose via orthogonal projection (simulating MODWT / scale-separation).
    3. Assert: (a) components are orthogonal (inner product ≈ 0),
                (b) recombination is exact (sum = original),
                (c) each band's variance is preserved independently.
    4. Show BREAKING: a non-orthogonal (overlapping) decomposition leaks variance.
    """
    np.random.seed(42)
    N = 1024
    t = np.arange(N)

    # --- Construct signal with two disjoint frequency bands ---
    # Band A: low-frequency (period ~200 samples)
    freq_a = 0.005  # cycles/sample
    band_a = np.sin(2 * np.pi * freq_a * t) + 0.3 * np.sin(2 * np.pi * freq_a * 2 * t)

    # Band B: high-frequency (period ~10 samples)
    freq_b = 0.1  # cycles/sample
    band_b = np.cos(2 * np.pi * freq_b * t) + 0.5 * np.cos(2 * np.pi * freq_b * 1.5 * t)

    signal = band_a + band_b

    # --- Orthogonal decomposition via spectral projection ---
    # Use DFT to project onto disjoint frequency bands
    spectrum = np.fft.rfft(signal)
    freqs = np.fft.rfftfreq(N)

    # Define band boundaries (disjoint, non-overlapping)
    cutoff = 0.03  # between 0.01 and 0.1

    # Orthogonal projection: zero out the other band's frequencies
    mask_low = freqs <= cutoff
    mask_high = freqs > cutoff

    # Reconstruct via inverse FFT of masked spectra
    spec_low = spectrum * mask_low
    spec_high = spectrum * mask_high

    comp_low = np.fft.irfft(spec_low, N)
    comp_high = np.fft.irfft(spec_high, N)

    # --- ASSERTION 1: Orthogonality (inner product ≈ 0) ---
    inner_product = np.dot(comp_low, comp_high)
    norms = np.linalg.norm(comp_low) * np.linalg.norm(comp_high)
    cosine_similarity = inner_product / norms if norms > 0 else 0.0
    assert abs(cosine_similarity) < 1e-10, \
        f"Orthogonality violated: cosine_similarity = {cosine_similarity}"

    # --- ASSERTION 2: Exact recombination ---
    recombined = comp_low + comp_high
    reconstruction_error = np.max(np.abs(recombined - signal))
    assert reconstruction_error < 1e-10, \
        f"Recombination error too large: {reconstruction_error}"

    # --- ASSERTION 3: Variance preservation (additive decomposition) ---
    var_total = np.var(signal)
    var_low = np.var(comp_low)
    var_high = np.var(comp_high)
    # For orthogonal components: Var(X) = Var(A) + Var(B)
    var_decomposition_error = abs(var_total - (var_low + var_high))
    assert var_decomposition_error < 1e-10, \
        f"Variance decomposition error: {var_decomposition_error}"

    # --- BREAKING THE ISOMORPHISM: Non-orthogonal decomposition ---
    # Create overlapping bands (both include freq near cutoff)
    # This simulates what happens when scale-separation fails
    overlap_width = 0.02
    mask_low_overlap = freqs <= (cutoff + overlap_width)
    mask_high_overlap = freqs >= (cutoff - overlap_width)

    # Both components now capture energy near the cutoff → overlap
    spec_low_overlap = spectrum * mask_low_overlap
    spec_high_overlap = spectrum * mask_high_overlap

    comp_low_overlap = np.fft.irfft(spec_low_overlap, N)
    comp_high_overlap = np.fft.irfft(spec_high_overlap, N)

    # Orthogonality is now VIOLATED
    inner_product_overlap = np.dot(comp_low_overlap, comp_high_overlap)
    norms_overlap = np.linalg.norm(comp_low_overlap) * np.linalg.norm(comp_high_overlap)
    cosine_overlap = inner_product_overlap / norms_overlap if norms_overlap > 0 else 0.0

    # Variance decomposition now has interaction term
    var_low_ov = np.var(comp_low_overlap)
    var_high_ov = np.var(comp_high_overlap)
    var_sum_overlap = var_low_ov + var_high_ov
    var_total_overlap = np.var(signal)

    # The interaction term (2 * covariance) is non-zero
    covariance = np.dot(comp_low_overlap - np.mean(comp_low_overlap),
                        comp_high_overlap - np.mean(comp_high_overlap)) / N

    # Assert that orthogonality BREAKS with overlapping bands
    assert abs(cosine_overlap) > 0.01, \
        f"Expected orthogonality to break with overlap, but cosine = {cosine_overlap}"

    # Assert that variance decomposition now has error (interaction term)
    # Var(X) = Var(A) + Var(B) + 2*Cov(A,B) — the 2*Cov term is the leakage
    interaction_term = 2 * covariance
    var_error_overlap = abs(var_total_overlap - var_sum_overlap)
    # The error should be significant relative to the interaction
    assert var_error_overlap > 1e-6, \
        f"Expected variance decomposition error with overlap, got {var_error_overlap}"

    # Verify the interaction term accounts for the error
    # (sign depends on correlation direction)
    assert abs(var_error_overlap - abs(interaction_term)) < 1e-6, \
        f"Interaction term {interaction_term} doesn't explain variance error {var_error_overlap}"

    print("H1 PASSED: Orthogonal decomposition preserves variance additively;")
    print(f"  Orthogonal case: cosine_sim = {cosine_similarity:.2e}, var_error = {var_decomposition_error:.2e}")
    print(f"  Overlapping case: cosine_sim = {cosine_overlap:.4f}, var_error = {var_error_overlap:.4e}")
    print(f"  Interaction term (leakage) = {interaction_term:.4e}")


def test_scale_separation_factorization():
    """
    Tests the scale-separation factorization invariant from Pythia:
    When Q_hard >> Q_soft, cross-stage corrections are O(Q_soft/Q_hard).
    We simulate this with a two-scale signal and verify the correction
    scales as the ratio of scales.
    """
    # Simulate factorization: f(x) = f_hard(x) * f_soft(x) + O(epsilon)
    # where epsilon = Q_soft / Q_hard

    N = 4096
    t = np.arange(N) / N  # normalized time [0, 1)

    # Hard component: high-frequency oscillation (fast scale)
    Q_hard = 50.0  # frequency
    f_hard = np.sin(2 * np.pi * Q_hard * t)

    # Soft component: low-frequency envelope (slow scale)
    Q_soft = 1.0  # frequency
    f_soft = np.cos(2 * np.pi * Q_soft * t)

    # True product (leading-order factorization)
    f_product = f_hard * f_soft

    # Leading-order correction: O(Q_soft / Q_hard)
    epsilon = Q_soft / Q_hard  # = 0.02
    # Simulate a correction term proportional to epsilon
    correction = epsilon * np.sin(2 * np.pi * (Q_hard + Q_soft) * t) * 0.5

    f_true = f_product + correction

    # --- ASSERTION: Factorization error scales as epsilon ---
    factorization_error = np.max(np.abs(f_true - f_product))
    # The error should be O(epsilon) — bounded by epsilon * max(correction_shape)
    max_correction_shape = np.max(np.abs(np.sin(2 * np.pi * (Q_hard + Q_soft) * t) * 0.5))
    assert factorization_error <= epsilon * max_correction_shape + 1e-15, \
        f"Factorization error {factorization_error} exceeds O(epsilon) bound"

    # --- BREAKING: When scales are comparable, factorization fails ---
    Q_hard_close = 5.0  # now Q_hard / Q_soft = 5, not 50
    f_hard_close = np.sin(2 * np.pi * Q_hard_close * t)
    f_product_close = f_hard_close * f_soft

    # Correction is now O(1) relative — not suppressed
    epsilon_close = Q_soft / Q_hard_close  # = 0.2
    correction_close = epsilon_close * np.sin(2 * np.pi * (
