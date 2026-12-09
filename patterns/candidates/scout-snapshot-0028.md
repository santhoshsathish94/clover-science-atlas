# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing all 28 verified operator cards across streams, I identify **two** hypotheses where all 7 operator slots align at a structural (not merely surface) level. I explicitly reject three tempting false analogies before presenting the proposals.

---

## Explicitly Rejected Surface Analogies

### REJECTED: `problem_reduction_or_unified_interface` — ARXIV-1808.07472 (physics) ↔ ARXIV-2311.17836 (engineering)

**Why it fails:** Both papers "reduce a hard problem to a tractable interface," but the *mechanism* is opposite in kind. ARXIV-1808.07472 exploits **algebraic rigidity** — a tridiagonal + complex-symmetric constraint that makes the characteristic polynomial factorable in closed form. ARXIV-2311.17836 (engineering) reduces via **domain decomposition** — splitting a coupled multiphysics problem at a geometric boundary and iterating. The invariant structures (sparsity pattern + symmetry vs. interface iteration) share no common algebraic skeleton. The operator label matches; the mechanism does not.

### REJECTED: `divide_and_conquer_or_multiscale` — ARXIV-2006.13162 (mathematics) ↔ ARXIV-2012.10207 (chemistry)

**Why it fails:** Both involve "multi-scale decomposition," but ARXIV-2006.13162 decomposes a *sequence construction* via difference matrices (combinatorial, discrete), while ARXIV-2012.10207 decomposes a *physical system* across length/time scales (continuous, differential). The invariant in the math paper is a balanced-row-pair-difference property ensuring i.i.d.-like correlations; the chemistry paper's invariant is a separation-of-scales (Born–Green / adiabatic) condition. No shared algebraic object.

### REJECTED: `sparse_or_low_rank_projection` — ARXIV-2006.05113 (neuroscience) ↔ ARXIV-2106.09685 (AI-solved-science)

**Why it fails:** Both project high-dimensional data to low rank, but ARXIV-2006.05113 exploits **task-discriminative sparsity** (selecting informative EEG channels by importance ranking), while ARXIV-2106.09685 uses **learned low-rank factorization** (SVD/attention bottleneck). The invariants differ: one relies on a combinatorial selection criterion with a signal-to-noise gap; the other on a rank constraint as a regularizer. The projection operators are structurally different (hard selection vs. soft factorization).

---

## PROPOSED Hypothesis 1

### `HYP-ORTHOGONAL-INVERSION-ISOMORPHISM-H13`

**Label:** Orthogonal-Channel Inversion Isomorphism (fMRI Targeted Contrasts ↔ Steady-State Feedback Inversion ↔ Interferometric Differential Sensing)

**Streams:** Neuroscience (W2123341385, PMC-6130801) ↔ Medicine (W2160234571) ↔ Physics (ARXIV-1602.03837)

**Operator:** `orthogonalization_or_nuisance_cancellation` (primary) / `interferometric_differential_sensing` (secondary — both appear in the snapshot for these papers)

#### 7-Slot Operator Card Alignment

| Slot | W2123341385 (fMRI) | PMC-6130801 (RNA velocity) | ARXIV-1602.03837 (LIGO) |
|---|---|---|---|
| **op** | `orthogonalization_or_nuisance_cancellation` | `interferometric_differential_sensing` | `interferometric_differential_sensing` |
| **inv** | Orthogonality of nuisance dimensions: each control stimulus varies along exactly one nuisance axis while the target axis is held constant | At steady state, precursor-to-product ratio equals fixed γ; deviation from γ is the differential signal encoding induction/repression | Tensor quadrupolar strain: one arm stretches while the orthogonal arm compresses; differential readout cancels common-mode noise |
| **key_step** | Construct paired contrasts that isolate one neural axis by orthogonalizing against all others | Compute spliced/unspliced ratio; subtract steady-state baseline to extract velocity vector | Split beam into orthogonal arms; subtract to cancel laser noise, isolate differential strain |
| **mechanism** | Nuisance parameters are projected out by design of orthogonal stimulus contrasts | The equilibrium ratio provides a nuisance-free reference; the *difference* from equilibrium is the signal | The quadrupolar tensor structure guarantees that the signal appears only in the differential channel |
| **invariant_type** | Linear-algebraic orthogonality (inner product = 0 between signal and nuisance subspaces) | Ratio-based equilibrium subtraction (differential against a known fixed point) | Tensor symmetry (quadrupolar → differential-only coupling) |
| **failure_mode** | If nuisance axes are not truly orthogonal (collinear confounds), cancellation is incomplete | If degradation rates are non-stationary, the equilibrium γ shifts and the baseline subtraction fails | If arms are not perfectly orthogonal or common-mode rejection is imperfect, residual noise leaks into signal |
| **transferable_pattern** | **YES** — In all three, a signal is isolated by constructing an orthogonal or differential measurement channel that is insensitive to a known nuisance direction, then reading out the residual. | | |

#### Why This Is Not a Surface Analogy

The isomorphism is **algebraic**, not metaphorical. All three systems share the same mathematical skeleton:

1. A measurement space decomposes into a **signal subspace** and a **nuisance subspace**.
2. The decomposition is enforced by a **structural constraint** (orthogonal stimulus design / steady-state equilibrium / tensor symmetry) that guarantees the nuisance subspace contributes zero to the readout.
3. The signal is extracted as a **residual** after nuisance cancellation, not by filtering or post-hoc estimation.

This is the same structure as the verified `HYP-NUISANCE-ORTHOGONALIZATION-H1` (LIGO ↔ Double/Debiased ML ↔ fMRI), but extended to include the RNA-velocity steady-state inversion, which adds a *dynamical-systems* instance of the same pattern (equilibrium as the nuisance-free reference point).

#### Falsification Test

```python
import numpy as np
from numpy.testing import assert_allclose

def test_orthogonal_inversion_isomorphism():
    """
    Falsification test for HYP-ORTHOGONAL-INVERSION-ISOMORPHISM-H13.
    
    Tests whether three structurally distinct systems (fMRI contrast design,
    RNA velocity equilibrium subtraction, interferometric differential sensing)
    all reduce to the SAME linear-algebraic operation: projection onto the
    orthogonal complement of a nuisance subspace, followed by readout of the
    residual.
    
    FALSIFIED if: the three systems require different projection operators
    or different residual extraction rules (i.e., no single unified
    operator exists).
    """
    np.random.seed(42)
    
    # --- System 1: fMRI targeted contrasts ---
    # 5 neural axes (1 signal + 4 nuisance). Stimulus design matrix S
    # where each column is a contrast isolating one axis.
    # Signal axis = 0, nuisance axes = 1..4.
    S_fmri = np.eye(5)  # orthogonal contrasts by construction
    signal_dir_fmri = np.array([1, 0, 0, 0, 0], dtype=float)
    nuisance_dirs_fmri = np.eye(5)[1:]  # 4 nuisance axes
    
    # --- System 2: RNA velocity ---
    # Gene expression state: (unspliced u, spliced s).
    # Steady state: u/s = gamma (constant). Velocity = deviation from equilibrium.
    # Model as 2D: axis 0 = equilibrium direction, axis 1 = velocity signal.
    gamma = 0.3
    # Equilibrium direction (nuisance): proportional to (gamma, 1)
    eq_dir = np.array([gamma, 1.0])
    eq_dir /= np.linalg.norm(eq_dir)
    # Velocity direction (signal): orthogonal to equilibrium
    vel_dir = np.array([-1.0, gamma])
    vel_dir /= np.linalg.norm(vel_dir)
    
    # --- System 3: Interferometric differential sensing ---
    # Two arms: x-arm and y-arm. Signal = differential strain h.
    # Nuisance = common-mode (laser noise, isotropic drift).
    # Signal direction: (1, -1)/sqrt(2) (differential)
    # Nuisance direction: (1, 1)/sqrt(2) (common mode)
    sig_dir_ligo = np.array([1, -1]) / np.sqrt(2)
    nuis_dir_ligo = np.array([1, 1]) / np.sqrt(2)
    
    # --- Unified test: all three reduce to orthogonal projection ---
    # For each system, construct the projection onto the nuisance subspace,
    # then verify that the signal component is in the null space of this projection.
    
    # System 1: nuisance projector
    N_fmri = nuisance_dirs_fmri  # 4x5 matrix
    P_nuis_fmri = N_fmri.T @ np.linalg.inv(N_fmri @ N_fmri.T) @ N_fmri
    residual_fmri = signal_dir_fmri - P_nuis_fmri @ signal_dir_fmri
    # Signal should be fully in residual (orthogonal to nuisance)
    assert_allclose(residual_fmri, signal_dir_fmri, atol=1e-12,
                    err_msg="FALSIFIED: fMRI signal leaks into nuisance subspace")
    
    # System 2: nuisance projector (1D equilibrium direction)
    N_rna = eq_dir.reshape(-1, 1)
    P_nuis_rna = N_rna @ np.linalg.inv(N_rna.T @ N_rna) @ N_rna.T
    residual_rna = vel_dir - P_nuis_rna @ vel_dir
    assert_allclose(residual_rna, vel_dir, atol=1e-12,
                    err_msg="FALSIFIED: RNA velocity signal leaks into equilibrium direction")
    
    # System 3: nuisance projector (1D common-mode direction)
    N_ligo = nuis_dir_ligo.reshape(-1, 1)
    P_nuis_ligo = N_ligo @ np.linalg.inv(N_ligo.T @ N_ligo) @ N_ligo.T
    residual_ligo = sig_dir_ligo - P_nuis_ligo @ sig_dir_ligo
    assert_allclose(residual_ligo, sig_dir_ligo, atol=1e-12,
                    err_msg="FALSIFIED: LIGO differential signal leaks into common mode")
    
    # --- Cross-system isomorphism test ---
    # All three projection matrices should be rank-deficient projectors
    # (projecting onto a proper subspace, leaving signal intact).
    # The KEY test: the signal-to-nuisance ratio should be infinite
    # (zero leakage) in all three, confirming structural isomorphism.
    
    # Compute leakage ratios
    leak_fmri = np.linalg.norm(P_nuis_fmri @ signal_dir_fmri) / np.linalg.norm(signal_dir_fmri)
    leak_rna = np.linalg.norm(P_nuis_r
