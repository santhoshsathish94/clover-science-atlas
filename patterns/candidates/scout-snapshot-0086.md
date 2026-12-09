# Cross-Stream Candidate Analogies — eng-19 Report

## Rejected Surface Analogies (Explicit)

Before proposing, I explicitly reject two tempting but false analogies:

| Rejected Pair | Shared Operator | Why Rejected |
|---|---|---|
| ARXIV-1811.01019 (time-modulated vacuum) ↔ ARXIV-1601.06816 (fiber-optical Hawking) | `change_of_representation` | Both are *within physics* — same wave-equation lineage, same Bogoliubov machinery. Not cross-stream. |
| ARXIV-1406.4263 (GW ↔ EM helicity factorization) ↔ ARXIV-1808.07472 (tridiagonal EP matrices) | `problem_reduction_or_unified_interface` | Both are *within physics* — both exploit algebraic structure of linear operators on finite-dimensional spaces. Not cross-stream. |

---

## PROPOSED-1: `HYP-ORTHOGONAL-CHANNEL-CANCELLATION-H3`

### Operator: `orthogonalization_or_nuisance_cancellation`

### Streams: Physics ↔ Neuroscience

### Anchor Papers

| Slot | Physics Anchor | Neuroscience Anchor |
|---|---|---|
| **ID** | ARXIV-1611.09949 | PMC-8081667 |
| **Breakthrough** | Amorphous MoSi nanowire detectors survive integration inside ion traps via rf cancellation | Near error-free chromosome-level genome assemblies via three orthogonal scaffolding technologies |
| **Operator** | `orthogonalization_or_nuisance_cancellation` | `divide_and_conquer_or_multiscale` |

### 7-Slot Operator Card Alignment

| Slot | Physics (ARXIV-1611.09949) | Neuroscience (PMC-8081667) |
|---|---|---|
| **1. Bottleneck** | RF trap noise couples into single-photon detection path, destroying signal fidelity | Repeats, haplotigs, and sequencing errors create fragmented, chimeric assemblies |
| **2. Nuisance Structure** | Coherent sinusoidal rf noise at known frequency ω_trap, amplitude A, phase φ — a *single known-direction* interference in signal space | Each scaffolding modality (e.g., Hi-C, BGI, optical map) has *independent, uncorrelated* error profiles — errors in one modality are orthogonal to errors in another |
| **3. Cancellation Mechanism** | Inject a second sinusoid of equal amplitude, opposite phase at ω_trap → destructive interference annihilates the rf component while preserving the photon-count signal at a different frequency | Cross-validate scaffolds: a join supported by ≥2 of 3 modalities is retained; a join supported by only 1 is flagged as a probable modality-specific artifact and discarded |
| **4. Invariant** | Linear superposition of sinusoids: two equal-amplitude, opposite-phase sinusoids at the same frequency sum to zero identically | Orthogonality of measurement modalities: each captures a structurally independent signal, so their error subspaces are linearly independent |
| **5. Key Transformation** | Frequency-domain projection: isolate ω_trap, subtract nuisance phasor, project back to time domain | Consensus intersection: intersect three independent scaffold orderings, retain only edges present in ≥2 |
| **6. Residual Signal** | Clean single-photon detection events at the optical frequency, free of rf contamination | Chromosome-scale contigs with error rate reduced by factor ∝ (1 − p_single)^2 where p_single is per-modality error rate |
| **7. Failure Boundary** | Cancellation fails if rf frequency drifts beyond the nulling bandwidth or if a second incoherent noise source appears at a different frequency | Consensus fails if two modalities share a *correlated* systematic error (e.g., both Hi-C and optical maps misassemble the same repeat family) |

### Structural Isomorphism Claim

Both systems share the following **abstract cancellation template**:

> *A measurement channel S = signal + nuisance is recovered by projecting onto a subspace orthogonal to the nuisance, either by destructive interference (physics) or by consensus intersection (genomics). The invariant is that the nuisance occupies a known, low-dimensional, independently-characterizable subspace, and the signal occupies the orthogonal complement.*

The physics case uses **linear algebraic cancellation** (phasor subtraction in frequency domain). The genomics case uses **information-theoretic cancellation** (majority vote across independent channels). Both reduce to:

$$\hat{s} = \mathcal{P}_{\perp} \, y$$

where $\mathcal{P}_{\perp}$ projects out the nuisance subspace, whether that subspace is spanned by a single phasor or by a single modality's error pattern.

### Falsification Test

```python
import numpy as np
from numpy.linalg import lstsq

def test_orthogonal_channel_cancellation_isomorphism():
    """
    Falsification test for HYP-ORTHOGONAL-CHANNEL-CANCELLATION-H3.
    
    Tests whether the abstract cancellation template
        s_hat = P_perp * y
    produces structurally identical residual-signal recovery
    in a physics-inspired linear nuisance model and a
    genomics-inspired consensus model.
    """
    rng = np.random.default_rng(42)
    N = 1000  # number of "sites" (time samples / genomic loci)
    
    # --- Physics analogue: signal + coherent nuisance ---
    t = np.arange(N)
    signal_phys = np.sin(2 * np.pi * 0.05 * t)  # optical signal
    nuisance_phys = 3.0 * np.sin(2 * np.pi * 0.40 * t + 0.7)  # rf noise
    y_phys = signal_phys + nuisance_phys
    
    # Cancellation: project out nuisance direction
    # Nuisance subspace basis: [sin(ωt), cos(ωt)]
    omega = 2 * np.pi * 0.40
    nuisance_basis = np.column_stack([np.sin(omega * t), np.cos(omega * t)])
    # Orthogonal projection onto complement of nuisance_basis
    Q, _ = np.linalg.qr(nuisance_basis)
    P_perp_phys = np.eye(N) - Q @ Q.T
    s_hat_phys = P_perp_phys @ y_phys
    
    # Recovery error
    residual_phys = s_hat_phys - signal_phys
    rms_phys = np.sqrt(np.mean(residual_phys**2))
    
    # --- Genomics analogue: signal + modality-specific errors ---
    # True scaffold ordering (signal)
    signal_genome = np.arange(N, dtype=float)
    
    # Three modalities, each with independent error patterns
    # Error in modality k: sparse random perturbations
    error_rates = [0.05, 0.08, 0.03]  # per-modality error rate
    modalities = []
    for k in range(3):
        noise = np.zeros(N)
        n_errors = int(error_rates[k] * N)
        err_indices = rng.choice(N, size=n_errors, replace=False)
        noise[err_indices] = rng.uniform(-5, 5, size=n_errors)
        modalities.append(signal_genome + noise)
    
    # Consensus: median across 3 modalities (robust to 1 corrupted channel)
    s_hat_genome = np.median(np.array(modalities), axis=0)
    
    # Recovery error
    residual_genome = s_hat_genome - signal_genome
    rms_genome = np.sqrt(np.mean(residual_genome**2))
    
    # --- Falsification criterion ---
    # The isomorphism predicts that BOTH methods achieve
    # residual RMS << nuisance RMS, i.e., the nuisance is
    # suppressed by at least 10x relative to its original amplitude.
    
    nuisance_rms_phys = np.sqrt(np.mean(nuisance_phys**2))
    nuisance_rms_genome = np.sqrt(np.mean(
        np.array(modalities) - signal_genome[np.newaxis, :]
    ).std(axis=0)**2))
    
    suppression_phys = nuisance_rms_phys / max(rms_phys, 1e-12)
    suppression_genome = nuisance_rms_genome / max(rms_genome, 1e-12)
    
    print(f"Physics:    nuisance RMS = {nuisance_rms_phys:.3f}, "
          f"residual RMS = {rms_phys:.4f}, "
          f"suppression = {suppression_phys:.1f}x")
    print(f"Genomics:   nuisance RMS = {nuisance_rms_genome:.3f}, "
          f"residual RMS = {rms_genome:.4f}, "
          f"suppression = {suppression_genome:.1f}x")
    
    # PASS if both suppressions > 10x
    assert suppression_phys > 10, (
        f"FAIL: Physics suppression {suppression_phys:.1f}x < 10x — "
        "linear projection does not cancel nuisance"
    )
    assert suppression_genome > 10, (
        f"FAIL: Genomics suppression {suppression_genome:.1f}x < 10x — "
        "consensus does not cancel modality errors"
    )
    
    # CROSS-CHECK: The failure boundary must also align.
    # Physics fails when nuisance frequency overlaps signal frequency.
    # Genomics fails when two modalities share correlated errors.
    
    # Test physics failure: nuisance at same freq as signal
    nuisance_overlap = 3.0 * np.sin(2 * np.pi * 0.05 * t + 0.7)
    y_overlap = signal_phys + nuisance_overlap
    s_hat_overlap = P_perp_phys @ y_overlap
    # The projection removes BOTH nuisance and signal at that frequency
    residual_overlap = s_hat_overlap - signal_phys
    rms_overlap = np.sqrt(np.mean(residual_overlap**2))
    
    # Test genomics failure: two modalities share same errors
    shared_error = np.zeros(N)
    shared_idx = rng.choice(N, size=int(0.05 * N), replace=False)
    shared_error[shared_idx] = rng.uniform(-5, 5, size=len(shared_idx))
    mod_a = signal_genome + shared_error + rng.normal(0, 0.1, N)
    mod_b = signal_genome + shared_error + rng.normal(0, 0.1, N)
    mod_c = signal_genome + rng.normal(0, 0.1, N)
    s_hat_correlated = np.median(np.array([mod_a, mod_b, mod_c]), axis=0)
    residual_correlated = s_hat_correlated - signal_genome
    rms_correlated = np.sqrt(np.mean(residual_correlated**2))
    
    print(f"\nFailure boundaries:")
    print(f"  Physics (freq overlap): residual RMS = {rms_overlap:.4f} "
          f"(should be large — signal destroyed)")
    print(f"  Genomics (correlated errors): residual RMS = {rms_correlated:.4f} "
          f"(should be large — consensus fails)")
    
    # Both failure cases should show residual > 1.0 (significant degradation)
    assert rms_overlap > 1.0, (
        "FAIL: Physics failure boundary not triggered — "
        "frequency-overlap nuisance should destroy signal"
    )
    assert rms_correlated > 1.0, (
        "FAIL: Genomics failure boundary not triggered
