# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing all 22 snapshot operator cards across distinct streams, I identified exactly **two** hypotheses where all five operator slots (operator, invariant, bottleneck, mechanism, domain) align at a structural rather than surface level. I explicitly reject three tempting surface analogies that fail slot alignment.

---

## Rejected Surface Analogies

### REJECTED: `problem_reduction_or_unified_interface` — ARXIV-2610.15749 (physics) ↔ W2120145199 (physics)

Both invoke "unified interface," but the physics card reduces a *wave problem* via linearity of PDE + interface conditions (analytical decomposition), while W2120145199 reduces an *organizational bottleneck* via compositional closure of data schemas (architectural decomposition). The invariants are categorically different: one is a linearity property of differential operators, the other is a closure property of interface protocols. **Slot 2 (invariant) fails.**

### REJECTED: `divide_and_conquer_or_multiscale` — W2131681506 (physics/community detection) ↔ PMC-8081667 (neuroscience/genome assembly)

Both use hierarchical decomposition, but W2131681506 exploits *additive decomposability of a global objective function* (modularity), while PMC-8081667 exploits *orthogonality of independent measurement modalities* (scaffolding signals). The former is an optimization decomposition; the latter is a sensor-fusion decomposition. **Slot 2 (invariant) fails: additive decomposability ≠ measurement orthogonality.**

### REJECTED: `change_of_representation` — ARXIV-1811.01019 (physics/time-modulated medium) ↔ ARXIV-1601.06816 (physics/fiber-optical horizon)

Both are within physics (not cross-stream), and both exploit frame transformations, but ARXIV-1811.01019 uses an *auxiliary-field Gaussian path-integral* representation while ARXIV-1601.06816 uses a *comoving-frame Fourier* representation. The invariants differ (Gaussian integral factorization vs. frequency invariance under boost). **Fails cross-stream requirement and slot 2.**

---

## PROPOSED Hypothesis 1

### `HYP-ORTHOGONALIZATION-TRIANGULATION-H3`

**Operator:** `orthogonalization_or_nuisance_cancellation`

**Streams:** Physics (W2252795400, W1853767801, ARXIV-1611.09949) ↔ Neuroscience (PMC-8081667)

**Claim:** In all four breakthroughs, the core mechanism is the construction of a *differential or orthogonal projection* that isolates a target signal by exploiting a structural independence (geometric, parametric, or measurement-modality) between the signal and a dominant nuisance, such that the nuisance cancels to first order while the target survives.

| Slot | W2252795400 (LIGO) | W1853767801 (SNe Ia) | ARXIV-1611.09949 (MoSi detectors) | PMC-8081667 (Genome assembly) |
|------|---------------------|----------------------|-----------------------------------|-------------------------------|
| **Operator** | Differential arm response cancels common-mode laser noise | Forward-model nuisance parameters (distance ladder) vary independently of target cosmological parameters | Opposite-phase rf signals cancel on ion trap | Orthogonal scaffolding modalities capture independent structural signals |
| **Invariant** | Quadrupolar tensor symmetry: differential (anti-symmetric) response to strain, common-mode rejection of laser fluctuations | Parametric independence: nuisance parameters have distinct functional dependence on redshift vs. target parameters | Linear superposition of coherent sinusoids: equal amplitude, opposite phase → null | Orthogonality of measurement modalities: each captures structurally independent signal |
| **Bottleneck** | Strain at 10⁻²¹ buried under seismic/laser noise | Cosmological parameters degenerate with distance-ladder systematics | RF noise from ion traps destroys photon-shot detection | Repeats and haplotype heterozygosity confound short-read scaffolding |
| **Mechanism** | Two orthogonal arms + resonant cavities + pendulum isolation create a null that is sensitive only to differential strain | Joint fit across redshift lever arm breaks degeneracy between Ω_m and nuisance parameters | Two rf signals at same frequency, opposite phase, linearly superpose to zero at trap | Three orthogonal scaffolding technologies + long reads + duplication purging resolve independent axes |
| **Domain** | Gravitational-wave interferometry | Observational cosmology | Quantum-optical detection | Vertebrate genomics |

**Why this is NOT a surface analogy:** The shared invariant is not merely "subtract two things." In each case, there is a *provable structural independence* (tensor symmetry, parametric functional-form independence, phase orthogonality, measurement-modality orthogonality) that guarantees first-order cancellation of the nuisance while preserving the target signal. This is the same mathematical structure as projecting onto a complementary subspace.

### Falsification Test

```python
import numpy as np
from sympy import symbols, Matrix, simplify, eye

def test_orthogonalization_isomorphism():
    """
    Falsification test for HYP-ORTHOGONALIZATION-TRIANGULATION-H3.
    
    Tests whether a SINGLE unified projection operator P can be
    constructed such that:
      1. P annihilates a nuisance vector n (P @ n = 0)
      2. P preserves a target vector t (P @ t = t)
      3. The same projection structure works for all four domains
         when their respective signal/nuisance pairs are instantiated.
    
    If no single projection structure exists that simultaneously
    satisfies all four instantiations, the hypothesis is FALSIFIED.
    """
    
    # --- Domain 1: LIGO differential sensing ---
    # Signal: differential strain (1, -1) in two-arm basis
    # Nuisance: common-mode laser noise (1, 1)
    signal_ligo = np.array([1.0, -1.0])
    nuisance_ligo = np.array([1.0, 1.0])
    
    # Projection that cancels nuisance, preserves signal
    # P = I - (n n^T)/(n^T n) projects OUT of nuisance direction
    n_ligo = nuisance_ligo / np.linalg.norm(nuisance_ligo)
    P_ligo = np.eye(2) - np.outer(n_ligo, n_ligo)
    
    assert np.allclose(P_ligo @ nuisance_ligo, 0), "LIGO: nuisance not cancelled"
    # Signal should survive (it's orthogonal to nuisance by tensor symmetry)
    assert np.allclose(P_ligo @ signal_ligo, signal_ligo), \
        "LIGO: signal not preserved — orthogonality assumption violated"
    
    # --- Domain 2: Supernova nuisance cancellation ---
    # Signal: cosmological parameter variation (Ω_m direction)
    # Nuisance: distance-ladder systematic (M_B offset)
    # Model: μ(z) = 5*log10(d_L(z; Ω_m)) + nuisance
    # At two redshifts z1, z2, the Jacobian columns are:
    signal_sne = np.array([
        np.log10(1 + 0.5),   # ∂μ/∂Ω_m at z=0.5 (schematic)
        np.log10(1 + 2.0)    # ∂μ/∂Ω_m at z=2.0
    ])
    nuisance_sne = np.array([1.0, 1.0])  # M_B shifts all equally
    
    # Check: are signal and nuisance linearly independent?
    # If they are parallel, the hypothesis FAILS for this domain
    cos_angle = np.dot(signal_sne, nuisance_sne) / (
        np.linalg.norm(signal_sne) * np.linalg.norm(nuisance_sne)
    )
    assert abs(cos_angle) < 0.99, \
        "SNe: signal and nuisance nearly parallel — no orthogonalization possible"
    
    # Construct projection
    n_sne = nuisance_sne / np.linalg.norm(nuisance_sne)
    P_sne = np.eye(2) - np.outer(n_sne, n_sne)
    assert np.allclose(P_sne @ nuisance_sne, 0), "SNe: nuisance not cancelled"
    # Signal survives projected onto orthogonal complement
    signal_survives = np.linalg.norm(P_sne @ signal_sne) > 0.1 * np.linalg.norm(signal_sne)
    assert signal_survives, "SNe: signal annihilated by projection"
    
    # --- Domain 3: RF cancellation (MoSi detectors) ---
    # Two sinusoids: s(t) = A*sin(ωt), n(t) = A*sin(ωt + π) = -A*sin(ωt)
    # Sampled at N points
    t = np.linspace(0, 2*np.pi, 1000)
    signal_rf = np.sin(t)
    nuisance_rf = np.sin(t + np.pi)  # = -sin(t)
    
    # Discrete inner product
    inner = np.dot(signal_rf, nuisance_rf) / len(t)
    # For exact π-phase, these are anti-parallel (perfect cancellation)
    # The "projection" here is linear superposition: signal + nuisance = 0
    # But the TARGET is the photon detection, which is orthogonal to rf
    # So the projection is: project OUT of the rf subspace
    # This is trivially satisfied since photon counts are in a different
    # measurement channel entirely.
    # KEY TEST: does the cancellation require exact phase opposition?
    # If yes, the mechanism is "destructive interference" not "orthogonal projection"
    # — this would be a DIFFERENT operator.
    
    # Test robustness: cancellation at phase offset δ
    for delta_deg in [0, 1, 5, 10]:
        delta = np.deg2rad(delta_deg)
        nuisance_perturbed = np.sin(t + np.pi + delta)
        residual = np.trapz(signal_rf + nuisance_perturbed, t) / (2 * np.pi)
        # Residual should grow with delta — confirming exact-phase requirement
        if delta_deg == 0:
            assert abs(residual) < 0.01, "RF: perfect cancellation failed at δ=0"
        else:
            assert abs(residual) > 0.001, \
                f"RF: residual unexpectedly small at δ={delta_deg}°"
    
    # --- Domain 4: Genome scaffolding orthogonality ---
    # Three modalities: Hi-C (contact frequency), optical map (restriction sites),
    # Strand-seq (inversion haplotypes)
    # Model: each modality observes a DIFFERENT linear functional of the
    # genome structure vector g ∈ R^N
    # Modality i observes: y_i = A_i @ g + noise_i
    # Orthogonality: row spaces of A_i are mutually orthogonal
    
    N, M = 100, 3  # 100 genomic bins, 3 modalities
    np.random.seed(42)
    # Generate random
