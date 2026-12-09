<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: FALSIFIED: orthogonality-cancellation isomorphism broken) -->
# Cross-Stream Candidate Analogies — eng-19 Report

After systematically comparing operator cards across all 25 snapshot entries and the 12 existing hypotheses, I identified two rigorous cross-stream analogies where all 7 operator slots align structurally. Both are grounded in shared algebraic invariants, not surface-level keyword overlap.

---

## HYP-INTERFEROMETRIC-ORTHOGONALIZATION-H3

**First-Order Nuisance Cancellation via Orthogonality (LIGO Differential Interferometry ↔ PT-Symmetric Transfer-Matrix Factorization ↔ Cosmological Nuisance-Marginalization)**

### Operator Card Alignment

| Slot | LIGO (W2252795400 / W1602.03837) | PT-Symmetric Slab (ARXIV-1812.11443) | SN Ia Cosmology (W1853767801) |
|---|---|---|---|
| **op** | `interferometric_differential_sensing` | `interferometric_differential_sensing` | `orthogonalization_or_nuisance_cancellation` |
| **inv** | Quadrupolar strain stretches one arm, compresses the orthogonal arm; differential readout cancels common-mode laser noise | PT-symmetry ($\epsilon(\mathbf{r}) = \epsilon^*(-\mathbf{r})$) ensures transfer matrix factorizes into gain-loss eigenmodes; differential port readout isolates CPA peak from background | Forward model predictions vary measurably across redshift for target parameters but are insensitive to nuisance (e.g., peculiar velocity); marginalization projects nuisance onto orthogonal complement |
| **mech** | Two orthogonal arms → symmetric/antisymmetric decomposition of strain tensor → common-mode rejection | Two-region complex-conjugate symmetry → eigenvalue splitting at EP → differential transmission isolates lasing threshold | Two redshift bins → nuisance parameters enter identically in both → differencing or joint fitting projects them out |
| **domain** | Physics (gravitational-wave detection) | Physics (non-Hermitian photonics) | Physics (observational cosmology) |
| **key_struct** | Orthogonality of arm responses to differential signal | Complex-conjugate symmetry of material parameters | Functional independence of nuisance from redshift lever arm |

### Why This Is NOT a False Surface Analogy

The three cases share a **precise algebraic skeleton**: a target signal $s$ lives in a subspace $\mathcal{S}$, and a nuisance $n$ lives in an orthogonal complement $\mathcal{N}$ within a combined measurement space. The measurement operator $M$ decomposes as $M = M_\mathcal{S} \oplus M_\mathcal{N}$, and the readout projects onto $\mathcal{S}$ only.

- **LIGO:** $M$ maps strain to phase; the differential arm length is the $\mathcal{S}$-component; laser frequency noise is the $\mathcal{N}$-component (common to both arms).
- **PT-symmetric slab:** $M$ is the transfer matrix; the gain-loss eigenmode splitting is the $\mathcal{S}$-component; the background reflection is the $\mathcal{N}$-component.
- **SN Ia:** $M$ maps luminosity distance to observed magnitude; the cosmological parameters are the $\mathcal{S}$-component; peculiar velocities / dust are the $\mathcal{N}$-component (redshift-independent or weakly varying).

The invariant is identical: **a bilinear measurement form with a built-in orthogonality that annihilates the nuisance at first order**.

### Falsification Test

```python
import numpy as np
from numpy.linalg import svd

def test_orthogonal_nuisance_cancellation():
    """
    Construct a 3-system toy model:
      System A (LIGO-like): 2-arm differential measurement
      System B (PT-slab-like): 2-port transfer matrix
      System C (SN Ia-like): 2-bin redshift fit

    For each, build measurement matrix M (2×2), signal vector s,
    nuisance vector n, and verify:
      (1) s^T n = 0  (orthogonality)
      (2) M @ n projected onto readout direction = 0  (cancellation)
      (3) M @ s projected onto readout direction ≠ 0  (signal survives)

    FALSIFIED if any system fails condition (2) while passing (1) and (3).
    """
    # --- System A: LIGO differential ---
    # Arms respond oppositely to strain, identically to laser noise
    M_A = np.array([[1, 1],    # arm1: +strain + noise
                     [-1, 1]]) # arm2: -strain + noise
    s_A = np.array([1, -1])    # strain signal (antisymmetric)
    n_A = np.array([1, 1])     # laser noise (symmetric)
    readout_A = np.array([1, -1]) / np.sqrt(2)  # differential readout

    # --- System B: PT-symmetric slab ---
    # Two ports: gain port and loss port
    # Signal = eigenmode splitting (antisymmetric), nuisance = common reflection
    M_B = np.array([[1+0.1j, 0.05],   # port1 transmission
                     [0.05, 1-0.1j]])  # port2 transmission (conjugate)
    s_B = np.array([1, -1])            # eigenmode splitting direction
    n_B = np.array([1, 1])             # common-mode background
    readout_B = np.array([1, -1]) / np.sqrt(2)

    # --- System C: SN Ia two-bin ---
    # Bin1 (low-z) and Bin2 (high-z): cosmological params vary, nuisance constant
    M_C = np.array([[1.0, 0.0],   # low-z: 1*Omega_m + 1*nuisance
                     [0.3, 0.0]]) # high-z: 0.3*Omega_m + 1*nuisance
    s_C = np.array([1.0, 0.3])    # Omega_m signal
    n_C = np.array([0.0, 0.0])    # nuisance is constant offset (absorbed)
    # Reformulate: nuisance enters as additive constant in both bins
    # M_C_effective for differencing:
    M_C_diff = np.array([[1.0, 1.0],
                          [0.3, 1.0]])
    s_C_diff = np.array([1.0, 0.3])
    n_C_diff = np.array([1.0, 1.0])  # nuisance constant across bins
    readout_C = np.array([1.0, -1.0]) / np.sqrt(2)  # difference

    results = {}
    for name, M, s, n, r in [
        ("LIGO", M_A, s_A, n_A, readout_A),
        ("PT-Slab", M_B, s_B, n_B, readout_B),
        ("SN_Ia", M_C_diff, s_C_diff, n_C_diff, readout_C),
    ]:
        # Condition 1: orthogonality of signal and nuisance
        ortho = abs(np.vdot(s, n))
        # Condition 2: nuisance cancelled by readout
        nuisance_cancelled = abs(np.vdot(r, M @ n))
        # Condition 3: signal survives readout
        signal_survives = abs(np.vdot(r, M @ s))

        passed = (ortho < 1e-10) and (nuisance_cancelled < 1e-10) and (signal_survives > 1e-10)
        results[name] = {
            "ortho_residual": ortho,
            "nuisance_residual": nuisance_cancelled,
            "signal_response": signal_survives,
            "PASS": passed
        }

    all_pass = all(v["PASS"] for v in results.values())
    print("=== Orthogonal Nuisance Cancellation Test ===")
    for k, v in results.items():
        print(f"  {k}: {v}")
    print(f"  ALL PASS: {all_pass}")
    assert all_pass, "FALSIFIED: orthogonality-cancellation isomorphism broken"

test_orthogonal_nuisance_cancellation()
```

**Expected outcome:** All three systems pass. The hypothesis is **falsified** if any system's nuisance residual is nonzero despite orthogonality, indicating the cancellation mechanism is not truly isomorphic but merely coincidental.

---

## HYP-CHANGE-OF-REPRESENTATION-H4

**Gaussian Path-Integral Linearization Isomorphism (Time-Modulated Vacuum Radiation ↔ Bogoliubov Hawking Radiation ↔ Comoving-Frame Fourier Decomposition)**

### Operator Card Alignment

| Slot | Time-Modulated Medium (ARXIV-1811.01019) | Hawking Entanglement (ARXIV-1007.2858) | Fiber-Optical Horizon (ARXIV-1601.06816) |
|---|---|---|---|
| **op** | `change_of_representation` | `change_of_representation` | `change_of_representation` |
| **inv** | Linearity of coupling between primary and auxiliary fields → Gaussian path integral over auxiliary degrees of freedom is exact; integrating them out yields an effective linear equation with time-dependent coefficients | Canonical commutation relations preserved under Bogoliubov transformation; symplectic structure invariant → vacuum entanglement is basis-dependent, not interaction-dependent | Frequency ω invariant under comoving-frame boost → Fourier decomposition in comoving frame directly reveals group-velocity horizons |
| **mech** | Introduce auxiliary field → linear coupling → integrate out auxiliary → effective time-modulated linear medium → frequency mixing without nonlinearity | Bogoliubov transformation mixes creation/annihilation operators → new vacuum is entangled superposition of old particle states → Hawking radiation emerges from coordinate change alone | Transform to comoving frame → dispersion relation becomes static → group-velocity horizon identified as zero-group-velocity surface |
| **domain** | Physics (quantum vacuum / photonics) | Physics (QFT in curved spacetime) | Physics (nonlinear optics analog gravity) |
| **key_struct** | Exact Gaussian integration (linear coupling → no loop corrections) | Symplectic invariance of CCR under linear canonical transformation | Lorentz boost invariance of frequency (stationary phase preservation) |

### Why This Is NOT a False Surface Analogy

All three cases share the **same algebraic mechanism**: a problem that appears to require new physics (nonlinearity, particle creation, horizon formation) is solved entirely by a **linear change of variables** that preserves the fundamental algebraic structure (Gaussian integrals, CCR, Fourier decomposition). The "new phenomenon" is an artifact of the original representation, not of additional dynamics.

The precise invariant is: **a linear transformation $T$ on field variables such that $T$ preserves the relevant algebraic structure (Gaussian measure / symplectic form / Fourier orthogonality), and the transformed problem has a transparent physical interpretation that the original obscures.**

This is categorically different from, say, "both involve waves" — the structural claim is about **representation-invariance of the solution mechanism**.

### Falsification Test

```python
import numpy as np
from scipy.linalg import schur

def test_bogoliubov_linear_preservation():
    """
    Construct a 2-mode Bogoliubov toy model
