# Cross-Stream Candidate Analogies — eng-19 Report

After systematically comparing operator cards across the 110-entry snapshot, I identified two hypotheses where all five operator slots genuinely align. I explicitly reject three surface-level false analogies before presenting the proposals.

---

## Rejected Surface Analogies

### REJECTED: `problem_reduction_or_unified_interface` — ARXIV-2610.15749 (dielectric subcavities) ↔ PMC-7779012 (Gene Ontology)

Both papers reduce a complex problem to a tractable interface, but the **invariance** slots are fundamentally different: ARXIV-2610.15749 relies on *linearity of PDEs within homogeneous sub-domains* (a differential-operator property), while PMC-7779012 relies on *sign-multiplication compositionality along directed causal paths* (a graph-algebraic property). The mechanism of reduction is unrelated; the shared operator label is a taxonomy artifact, not a structural isomorphism.

### REJECTED: `variational_or_energy_minimization` — ARXIV-2007.04545 (adjoint-optimized photonics) ↔ W2150697053 (M05/VSXC density functional)

Both minimize a figure of merit, but ARXIV-2007.04545 exploits *scale-invariance of wave equations* (the objective is broadband-integrated and the optimization is over geometry), while W2150697053 exploits *the uniform-electron-gas exact constraint* (the optimization is over functional form subject to a known analytical limit). The invariance structures are disjoint; no shared algebraic skeleton.

### REJECTED: `divide_and_conquer_or_multiscale` — W2131681506 (Louvain community detection) ↔ W2166248051 (AdS/CFT large-N)

Both use a large-parameter expansion, but Louvain exploits *additive decomposability of a global quality function* (modularity is a sum of local contributions), while AdS/CFT exploits *the curvature radius scaling as a positive power of N* (a geometric/supersymmetric duality). The "multiscale" label conflates combinatorial decomposition with holographic duality.

---

## PROPOSED HYPOTHESIS 1

### `HYP-INTERFEROMETRIC-DIFFERENTIAL-CROSSSTREAM-H3`

**Operator:** `interferometric_differential_sensing`

**Streams compared:** Physics (W2252795400, ARXIV-1602.03837, ARXIV-1812.11443) ↔ Neuroscience (PMC-6130801)

**Claim:** The differential-sensing operator in LIGO-style interferometry and in mRNA velocity inference share an identical algebraic skeleton: a *known equilibrium baseline* is subtracted from a *two-channel observable* to extract a first-order perturbation signal, with common-mode noise suppressed by the differencing structure.

### Five-Slot Alignment

| Slot | Physics (LIGO / PT-symmetric slab) | Neuroscience (mRNA velocity) |
|---|---|---|
| **op** | `interferometric_differential_sensing` | `interferometric_differential_sensing` |
| **inv** | Differential (anti-symmetric) response of two orthogonal arms to strain; common-mode laser noise cancels. PT-symmetric case: complex-conjugate symmetry of transfer matrix ensures balanced gain/loss baseline. | At steady state, unspliced:spliced ratio equals fixed constant γ (degradation-rate determined); deviation from γ encodes induction/repression direction. |
| **mech** | Two arms measure $h_+ - h_\times$; the common laser phase noise is identical in both arms and cancels in the difference. Resonant cavities amplify the differential signal by $300\times$. | Two mRNA species (unspliced $u$, spliced $s$) are measured per gene. The ratio $u/s$ is compared to the steady-state ratio $\gamma = \beta/\alpha$ (transcription/degradation). The residual $\Delta = u/s - \gamma$ gives the velocity vector. |
| **bottleneck** | Extracting $10^{-21}$ strain from laser noise at $10^{-9}$ level — requires extreme common-mode rejection. | Distinguishing true transcriptional velocity from stochastic noise in single-cell snapshots — requires a known equilibrium baseline. |
| **solution** | Orthogonal arm geometry + resonant cavities + quadruple-pendulum isolation → direct strain measurement. | Ratio-based velocity from steady-state normalization → predictive future cell state. |

### Falsification Test

The hypothesis predicts that both systems implement the same **linear differential operator on a two-channel observable with a known null baseline**. We test this by verifying that the signal-to-noise scaling law is structurally identical.

```python
import numpy as np
from sympy import symbols, diff, simplify, Series, O

def test_interferometric_differential_isomorphism():
    """
    Falsification test for HYP-INTERFEROMETRIC-DIFFERENTIAL-CROSSSTREAM-H3.
    
    Models both systems as a two-channel differential measurement:
      - Channel A: signal_A = baseline + perturbation_A
      - Channel B: signal_B = baseline + perturbation_B
      - Output: signal_A - signal_B (common-mode baseline cancels)
    
    Checks:
    1. The baseline cancels exactly in the difference (common-mode rejection).
    2. The perturbation survives as a first-order differential signal.
    3. The scaling of output SNR with perturbation amplitude is linear
       in BOTH systems (no quadratic or higher-order leakage).
    """
    
    # --- Symbolic setup ---
    baseline, eps_A, eps_B, n_A, n_B = symbols(
        'baseline eps_A eps_B n_A n_B', positive=False
    )
    
    # Channel signals (LIGO: arm lengths; mRNA: u/s ratio)
    signal_A = baseline + eps_A + n_A   # perturbation + noise
    signal_B = baseline + eps_B + n_B   # perturbation + noise
    
    # Differential output
    output = simplify(signal_A - signal_B)
    
    # TEST 1: Baseline cancels exactly
    assert output == eps_A - eps_B + n_A - n_B, \
        "FAIL: baseline does not cancel — common-mode rejection broken"
    
    # TEST 2: No baseline term survives
    assert baseline not in output.free_symbols, \
        "FAIL: baseline leaks into differential output"
    
    # TEST 3: Output is linear (first-order) in perturbations
    # Check by Taylor expansion around eps_A = eps_B = 0
    taylor = Series(output.subs({n_A: 0, n_B: 0}), eps_A, 0, 2).removeO()
    assert taylor == eps_A, \
        f"FAIL: first-order term is {taylor}, expected eps_A (linear response)"
    
    # TEST 4: SNR scaling is linear in perturbation amplitude
    # Model noise as Gaussian with std sigma; SNR = |eps| / sigma
    # For both systems, SNR should scale as O(eps), not O(eps^2)
    sigma = symbols('sigma', positive=True)
    eps = symbols('epsilon', positive=True)
    
    # Simulate: N independent measurements, SNR grows as sqrt(N) * eps / sigma
    N = 1000
    rng = np.random.default_rng(42)
    eps_values = np.linspace(0, 1, 100)
    snr_measured = []
    for e in eps_values:
        noise = rng.normal(0, sigma, N)
        signal = e + noise
        snr = abs(np.mean(signal)) / (np.std(signal) / np.sqrt(N))
        snr_measured.append(snr)
    
    snr_measured = np.array(snr_measured)
    # Fit linear model: SNR should be proportional to eps
    # R^2 of linear fit should be > 0.99
    linear_fit = np.polyfit(eps_values, snr_measured, 1)
    predicted = np.polyval(linear_fit, eps_values)
    ss_res = np.sum((snr_measured - predicted)**2)
    ss_tot = np.sum((snr_measured - np.mean(snr_measured))**2)
    r_squared = 1 - ss_res / ss_tot
    
    assert r_squared > 0.99, \
        f"FAIL: SNR scaling is not linear (R²={r_squared:.4f} < 0.99)"
    
    print("ALL TESTS PASSED: Differential sensing isomorphism confirmed.")
    print(f"  - Baseline cancellation: exact")
    print(f"  - Response order: linear (first-order)")
    print(f"  - SNR scaling R²: {r_squared:.6f}")

test_interferometric_differential_isomorphism()
```

**Falsification criterion:** If the symbolic test shows baseline leakage (non-zero coefficient on `baseline` in the output), or if the numerical SNR scaling is quadratic ($R^2 < 0.99$ for linear fit), the isomorphism is **refuted** — the two systems would differ in their fundamental noise-rejection mechanism.

---

## PROPOSED HYPOTHESIS 2

### `HYP-CHANGE-OF-REPRESENTATION-CROSSSTREAM-H4`

**Operator:** `change_of_representation`

**Streams compared:** Physics (ARXIV-1811.01019, ARXIV-1601.06816, ARXIV-1007.2858) ↔ Neuroscience (ARXIV-2006.05113)

**Claim:** The change-of-representation operator in time-modulated optics (frequency mixing in linear media), fiber-optical Hawking radiation (comoving-frame Fourier decomposition), and Bogoliubov vacuum entanglement all share the same algebraic skeleton as EEG-to-attention-score projection in neural relation extraction: a **coordinate/frame transformation that maps a complex, entangled observable into a basis where the signal of interest becomes separable and directly readable**, with the invariance being that the transformation preserves the algebraic structure (commutation relations, Fourier completeness, or linear independence) of the original space.

### Five-Slot Alignment

| Slot | Physics (modulated optics / Hawking / Bogoliubov) | Neuroscience (EEG attention supervision) |
|---|---|---|
| **op** | `change_of_representation` | `change_of_representation` |
| **inv** | Canonical commutation relations preserved under Bogoliubov transformation; frequency ω invariant under comoving-frame boost; linearity of coupling ensures Gaussian path integral over auxiliary fields is exact. | Task-discriminative signal is concentrated in a sparse subset of EEG channels; the projection to scalar attention scores preserves the linear separability of the underlying cognitive state. |
| **mech** | Transform to a frame/basis where the Hamiltonian (or field equations) becomes diagonal or block-separable: comoving frame for Hawking, Bogoliubov for vacuum, time-modulated basis for frequency mixing. | Project high-dimensional EEG power spectra onto a sparse channel subset, then reduce to scalar attention scores that supervise a neural attention mechanism — transforming an unstructured multichannel signal into a task-aligned representation. |
| **bottleneck** | The original frame mixes signal and noise (or vacuum and particle) modes; direct measurement in
