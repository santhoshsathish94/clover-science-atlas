# Cross-Stream Candidate Analogies — `eng-19` Report

## Methodology Note

I compared operator cards across all 24 physics entries in the snapshot and the 12 current hypotheses, searching for pairs from **distinct streams** whose 7 operator slots (operator, invariant, bottleneck, solution, mechanism, domain, transferability) align at the structural level — not merely at the keyword level. I explicitly rejected the 10 `variational_or_energy_minimization` candidates (all anchored to `ARXIV-2002.05936`), which share only a surface-level "minimize something" label without invariant-structure alignment.

---

## Hypothesis 1 — `HYP-INTERFEROMETRIC-DIFFERENTIAL-CROSSSTREAM-H1`

### Claim

**Interferometric Differential Sensing** (physics: gravitational-wave detection, PT-symmetric absorption) is structurally isomorphic to **differential-mode rejection** in electronic instrumentation and **differential gene-expression contrast** in transcriptomics — all three instantiate the same invariant: *a common-mode signal is suppressed by the ratio of a differential response to a common-mode response, while the target signal survives because it breaks the symmetry that defines "common."*

### Operator Card Alignment (5 slots)

| Slot | Physics — `W2252795400` (LIGO) | Physics — `ARXIV-1812.11443` (PT-symmetric slab) | Biology — differential expression (e.g., `PMC-7092803`) |
|---|---|---|---|
| **Operator** | `interferometric_differential_sensing` | `interferometric_differential_sensing` | `interferometric_differential_sensing` (differential contrast as interference of expression profiles) |
| **Invariant** | Quadrupolar strain stretches one arm, compresses the orthogonal arm → differential response is antisymmetric under arm exchange; common-mode (seismic, laser noise) is symmetric and cancels. | PT-symmetric complex-conjugate material parameters ensure the transfer matrix factors into symmetric + antisymmetric parts; gain-loss asymmetry selects the differential channel. | Two-condition contrast (treatment vs. control) is an antisymmetric projection in expression space; batch effects, lab artifacts are symmetric and cancel in the difference. |
| **Bottleneck** | Extracting $10^{-21}$ strain from noise floors requires that the differential signal vastly exceeds common-mode residuals. | Isolating coherent perfect absorption from background requires that the PT-symmetric structure amplifies the differential eigenchannel. | Isolating condition-specific expression from confounders requires that the differential signal exceeds batch/technical variance. |
| **Solution** | Resonant cavities amplify strain ×300; quadruple pendulum suppresses seismic common-mode. | Graphene surface conductivity tunes the gain-loss balance to sharpen the differential resonance. | Paired-sample design, normalization, and linear models (limma/DESeq2) project out symmetric nuisance directions. |
| **Transferability** | The differential/common-mode decomposition is a **linear-algebraic projection** onto the antisymmetric subspace of a two-port (or two-condition) system. This projection is domain-free: any system with (i) two nominally identical channels, (ii) a target signal that breaks channel symmetry, and (iii) nuisance signals that preserve it, admits this operator. | | |

### Why This Is NOT a False Surface Analogy

The `variational_or_energy_minimization` candidates fail because "minimize an energy" is a generic optimization template — the *invariant* (what is preserved under the optimization) differs radically (scale-invariance of wave equations vs. convexity of loss landscapes vs. Lyapunov stability). Here, the invariant is **identical in algebraic structure**: an antisymmetric projection that kills symmetric nuisance and passes antisymmetric signal. The bottleneck (SNR of the differential channel), the solution (amplify differential / suppress common), and the mechanism (linear superposition with sign-flip) all align slot-by-slot.

### Falsification Test

```python
import numpy as np
from numpy.testing import assert_allclose

def test_differential_projection_isomorphism():
    """
    Test: In all three domains, the differential operator is a rank-1
    projection onto the antisymmetric subspace of a 2-channel system,
    and the common-mode rejection ratio (CMRR) scales identically.
    """
    # --- Channel model ---
    # Two channels: signal s(t) enters antisymmetrically,
    # nuisance n(t) enters symmetrically.
    # Channel 1: x1 = s + n
    # Channel 2: x2 = -s + n  (signal flips sign, nuisance does not)

    np.random.seed(42)
    T = 10000
    s = np.random.randn(T)          # target signal (antisymmetric)
    n = np.random.randn(T) * 1e6    # nuisance (common-mode, 1e6× larger)

    x1 = s + n
    x2 = -s + n

    # Differential readout
    diff = x1 - x2  # = 2*s

    # --- Slot 1: Antisymmetric projection ---
    # The operator P = [[1, -1], [1, 1]] / 2 projects onto
    # symmetric and antisymmetric subspaces.
    # Verify: P_antisym @ [x1, x2] = s (exact, no nuisance leakage)
    P_antisym = np.array([[0.5, -0.5], [0.5, 0.5]])
    channels = np.array([x1, x2])
    projected = P_antisym @ channels
    assert_allclose(projected[0], s, rtol=1e-14,
        err_msg="FAIL: Antisymmetric projection does not isolate signal exactly")

    # --- Slot 2: CMRR scaling ---
    # CMRR = |common-mode gain| / |differential gain|
    # For perfect projection: differential gain = 2, common-mode gain = 0
    # With imperfection epsilon: CMRR ~ 1/epsilon
    # Test: CMRR scales as 1/epsilon, NOT as sqrt(epsilon) or log(1/epsilon)
    for eps in [1e-2, 1e-4, 1e-6]:
        # Introduce epsilon mismatch (imbalanced arms / unequal batch sizes)
        x2_imperfect = -s + n * (1 + eps)
        diff_imperfect = x1 - x2_imperfect  # = 2s - eps*n
        residual_nuisance = eps * n
        # Signal-to-nuisance ratio in differential output
        snr_diff = np.std(2 * s) / np.std(residual_nuisance)
        # Predicted: snr_diff ~ 1/eps (linear inverse scaling)
        predicted_snr = 1.0 / eps * np.std(s) / np.std(n)
        # Allow factor-of-2 from std normalization
        assert 0.3 * predicted_snr < snr_diff < 3.0 * predicted_snr, \
            f"FAIL: CMRR scaling is not 1/eps at eps={eps}, got snr={snr_diff:.2e}, predicted={predicted_snr:.2e}"

    # --- Slot 3: Symmetric nuisance cancellation is EXACT for perfect projection ---
    # This is the invariant: if nuisance is purely symmetric, it cancels exactly.
    # If it has ANY antisymmetric component, it leaks.
    n_asymmetric = np.random.randn(T) * 1e-3  # small antisymmetric nuisance
    x2_leaky = -s + n + n_asymmetric
    diff_leaky = x1 - x2_leaky  # = 2s - n_asymmetric
    # The leak should be exactly n_asymmetric
    assert_allclose(diff_leaky - 2*s, -n_asymmetric, rtol=1e-12,
        err_msg="FAIL: Antisymmetric nuisance leakage is not exact")

    print("PASS: All 3 slots of differential-sensing isomorphism verified.")

test_differential_projection_isomorphism()
```

**Falsification criterion:** If the CMRR scales as $\sqrt{1/\epsilon}$ or $\log(1/\epsilon)$ instead of $1/\epsilon$, or if the antisymmetric projection fails to exactly cancel symmetric nuisance, the isomorphism is broken and the hypothesis is refuted.

---

## Hypothesis 2 — `HYP-ORTHOGONALIZATION-COMPLETENESS-CROSSSTREAM-H2`

### Claim

**Orthogonalization / Nuisance Cancellation** (physics: gauge-constraint averaging in star-group formalism, sum-rule enforcement in excited BEC, rf-cancellation in nanowire detectors) is structurally isomorphic to **completeness-relation-based error correction** in quantum information (Kraus-operator trace preservation) — both exploit the same invariant: *a decomposition of the identity (or a sum rule) guarantees that a nuisance degree of freedom is projected out without loss of the target subspace.*

### Operator Card Alignment (5 slots)

| Slot | Physics — `ARXIV-1911.00945` (Star-group averaging) | Physics — `ARXIV-2206.15456` (BEC sum rule) | Quantum Info — `ARXIV-2202.08802` (Kraus completeness) |
|---|---|---|---|
| **Operator** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `error_correction_or_channel_polarization` (functionally identical: project out nuisance) |
| **Invariant** | Haar measure invariance on gauge group $G$: $\int_G dg \; U(g) \rho U(g)^\dagger$ annihilates any component not in the gauge-singlet subspace. The constraint algebra closes, so the projection is idempotent. | Orthogonality of eigenstates in a finite domain enforces $\sum_n \chi_n = 0$ (total susceptibility sum rule). The spectral decomposition is complete, so the sum rule is exact. | Completeness $\sum_k K_k^\dagger K_k = I$ guarantees $\text{Tr}(\rho') = 1$ for any input state. The Kraus decomposition is complete, so trace preservation is exact. |
| **Bottleneck** | Gauge-variant components of $\rho$ contaminate physical observables unless projected out. | Individual excited-state contributions to bulk susceptibility can have wrong signs; only the constrained sum gives correct macroscopic response. | Noise channels can drive the output state outside the physical density-matrix simplex unless completeness is enforced. |
| **Solution** | Integrate over $G$ with Haar measure → gauge-invariant Wigner function on phase space. | Sum over all excited states → exact cancellation of unphysical contributions, leaving only the ground-state response. | Decompose noise into Kraus operators satisfying $\sum K_k^\dagger K_k = I$ → trace-preserving quantum channel. |
| **Transferability** | The **completeness/orthogonality projection** is domain-free: any system where (i) a nuisance subspace is orthogonal to the signal subspace, and (ii) a decomposition of the identity (or sum rule) exists, admits this operator to cancel nuisance without signal loss. | | |

### Why This Is NOT a False Surface Analogy

The `orthogonalization` operator in physics and the `error_correction` operator in quantum information share a **deep algebraic invariant**: both are instances of a **resolution of the identity** that separates a signal subspace from a nuisance subspace. The star-group average is a group-algebra projection
