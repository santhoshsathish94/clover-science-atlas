<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: FAIL: projection fails for polynomial nuisance, corr=nan) -->
# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across all 262 verified breakthroughs, I identified exactly **two** hypotheses where all five operator slots (op, inv, bottleneck, solution_mechanism, domain_boundary) align at a structural rather than surface level. I explicitly reject three tempting false analogies at the end.

---

## HYP-ORTHOGONALIZATION-PROJECTION-H3

**Operator:** `orthogonalization_or_nuisance_cancellation`
**Streams:** `physics` ↔ `neuroscience`
**Confidence:** 0.72 (provisional — pending falsification test)

### Structural Alignment Table

| Slot | Anchor A — ARXIV-1611.09949 (Physics) | Anchor B — fMRI Targeted Contrasts (Neuroscience) |
|---|---|---|
| **op** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **inv** | Linear superposition of coherent sinusoids at the same frequency: two sinusoids of equal amplitude and opposite phase cancel exactly, projecting out the rf-micromotion nuisance from the single-photon detection channel. | The design matrix is decomposed into a target contrast column **t** and a nuisance subspace **N** (motion parameters, drift, scanner artifacts). The GLS projection $P_{N^\perp} = I - N(N^\top N)^{-1}N^\top$ annihilates all nuisance variance, leaving only the component of the hemodynamic response orthogonal to confounds. |
| **bottleneck** | RF crosstalk from ion-trap electrodes leaks into the single-photon avalanche detector, swamping the quantum signal at the 10⁻³ level. | Head-motion, cardiac/respiratory cycles, and slow scanner drift contaminate the BOLD time-series at amplitudes 10–100× the task-evoked signal. |
| **solution** | Two coherent sinusoidal cancellation signals are phase-locked and amplitude-matched to the rf tone, producing destructive interference at the detector port. | Nuisance regressors are included in the GLM; the OLS/GLS estimator projects the data onto the orthogonal complement of the nuisance column space, yielding an unbiased target-contrast estimate. |
| **domain_boundary** | Requires (i) the nuisance to be a *known-frequency* coherent sinusoid, (ii) linear superposition to hold, (iii) amplitude/phase tunability of the cancellation signal. | Requires (i) the nuisance to be *linearly spanned* by known regressors, (ii) the GLM to be linear in parameters, (iii) the nuisance subspace to have dimension ≪ number of timepoints. |

### Why This Is Not Surface-Level

Both cases implement the **same linear-algebraic operation**: given a signal $y = \alpha\, s + \beta\, n + \epsilon$, construct a projection (or cancellation) that maps $y \mapsto y - \hat{\beta}\, n$, isolating $s$. The physics case does this in the *time-domain* via destructive interference of sinusoids; the neuroscience case does it in the *regressor-space* via orthogonal projection. The invariant — that a nuisance component living in a known low-dimensional subspace can be exactly removed by a linear projection without loss of the orthogonal signal component — is identical.

### `sympy` / `numpy` Falsification Test

```python
import numpy as np
from numpy.linalg import lstsq

# ── Setup ──
np.random.seed(42)
T = 10_000  # timepoints
t = np.arange(T)

# Nuisance: known-frequency sinusoid (analogous to rf tone)
freq_nuis = 0.05  # cycles/sample
nuisance = np.column_stack([np.sin(2*np.pi*freq_nuis*t),
                            np.cos(2*np.pi*freq_nuis*t)])

# Target signal: step function (analogous to task-evoked BOLD)
target = (t > T//2).astype(float)

# Mixed observation
beta_nuis = 3.0   # nuisance amplitude >> target amplitude
alpha_sig = 0.1
y = alpha_sig * target + beta_nuis * nuisance @ np.array([1.0, 0.5]) + 0.01*np.random.randn(T)

# ── Projection (orthogonalization) ──
# Project out nuisance subspace
Q, _ = np.linalg.qr(nuisance)          # orthonormal basis for nuisance
y_clean = y - Q @ (Q.T @ y)            # P_{N⊥} y

# ── Falsification criterion ──
# 1. Residual nuisance power should be < 1e-10 of original
nuisance_power_before = np.var(nuisance @ np.array([1.0, 0.5]))
nuisance_power_after  = np.var(Q.T @ y_clean)  # should be ~0
assert nuisance_power_after < 1e-10 * nuisance_power_before, \
    "FAIL: nuisance not fully projected out"

# 2. Target signal should be preserved (correlation with clean target)
corr = np.corrcoef(y_clean, target)[0, 1]
assert corr > 0.95, \
    f"FAIL: target signal corrupted, corr={corr:.4f}"

# 3. Cross-stream check: does the SAME projection matrix work
#    if we swap the nuisance model from sinusoidal to polynomial?
#    (This tests whether the invariant is truly subspace-agnostic.)
nuisance_poly = np.vander(t[:100], 3)  # degree-2 polynomial nuisance
Q2, _ = np.linalg.qr(nuisance_poly)
y_poly = alpha_sig * target[:100] + 5.0 * nuisance_poly @ np.array([1,2,3]) + 0.01*np.random.randn(100)
y_poly_clean = y_poly - Q2 @ (Q2.T @ y_poly)
corr_poly = np.corrcoef(y_poly_clean, target[:100])[0, 1]
assert corr_poly > 0.90, \
    f"FAIL: projection fails for polynomial nuisance, corr={corr_poly:.4f}"

print("ALL CHECKS PASSED — orthogonalization invariant holds across nuisance types")
```

**Falsification logic:** If the projection fails to simultaneously (a) annihilate the nuisance and (b) preserve the target for *both* sinusoidal and polynomial nuisance bases, the claimed isomorphism is broken — the invariant is basis-specific, not subspace-generic, and the hypothesis is refuted.

---

## HYP-CHANGE-OF-REPRESENTATION-GAUGE-H4

**Operator:** `change_of_representation`
**Streams:** `physics` ↔ `chemistry`
**Confidence:** 0.68 (provisional — pending falsification test)

### Structural Alignment Table

| Slot | Anchor A — ARXIV-1811.01019 (Physics) | Anchor B — ARXIV-1905.03101 (Chemistry) |
|---|---|---|
| **op** | `change_of_representation` | `change_of_representation` |
| **inv** | The linearity of the coupling between primary and auxiliary fields ensures the Gaussian path integral over auxiliary degrees of freedom can be integrated out exactly, yielding an effective action for the physical field alone. The frequency ω is invariant under the comoving-frame boost, so the Fourier decomposition in the comoving frame directly exposes the horizon structure. | A unitary (or canonical) transformation of the electronic basis — e.g., from the atomic-orbital basis to a molecular-orbital or natural-orbital basis — diagonalizes the one-electron reduced density matrix, making the correlated problem separable into independent modes. The invariant is that the trace of any operator (energy, density) is basis-independent, so the physical observable is preserved under the change of representation. |
| **bottleneck** | Time-modulated linear media produce frequency mixing that is intractable in the lab frame because the time-dependent permittivity couples all Fourier modes. | Electron correlation in many-body quantum chemistry couples all orbital pairs, making the Schrödinger equation exponentially hard in the atomic-orbital basis. |
| **solution** | Transform to a frame (comoving or auxiliary-field-augmented) where the Hamiltonian becomes block-diagonal or Gaussian-integrable, reducing an infinite-mode problem to a finite set of decoupled equations. | Transform to the natural-orbital basis where the Fock matrix is diagonal, reducing the CI/CC expansion to a sum over independent orbital occupations — the full N-electron Hilbert space factorizes. |
| **domain_boundary** | Requires (i) linearity of the field equations (or Gaussianity of the action), (ii) existence of a global invertible transformation (boost / auxiliary-field integral), (iii) the transformed Hamiltonian to be block-diagonal or exactly solvable. | Requires (i) a one-electron Hamiltonian that can be diagonalized, (ii) the transformation to be unitary (preserving inner products), (iii) the residual correlation to be tractable in the new basis (e.g., low entanglement in the natural-orbital occupation numbers). |

### Why This Is Not Surface-Level

Both cases exploit the **same mathematical move**: identify a linear (or unitary) change of basis/frame that *block-diagonalizes* an otherwise fully-coupled problem, converting an $O(N^2)$ or $O(e^N)$ problem into $O(N)$ decoupled sub-problems. The physics case does this via a Lorentz-like boost or auxiliary-field Hubbard-Stratonovich transform; the chemistry case does this via a unitary orbital rotation. The shared invariant is: **when a problem's coupling structure is encoded in an off-diagonal block of a linear operator, there exists a representation in which that block is diagonal, and the physical content is basis-independent.**

### `sympy` / `numpy` Falsification Test

```python
import numpy as np
from numpy.linalg import eigvalsh, matrix_rank

# ── Setup: simulate a coupled two-mode problem ──
# Physics analog: two coupled cavity modes with time-modulated coupling
# Chemistry analog: two correlated orbitals with off-diagonal Fock element

np.random.seed(7)

# Coupled Hamiltonian (off-diagonal coupling = the "hard" part)
coupling = 2.5  # coupling strength
H_coupled = np.array([
    [1.0,  coupling],
    [coupling, 3.0]
])

# ── Change of representation: diagonalize ──
eigvals, eigvecs = np.linalg.eigh(H_coupled)

# Transformed Hamiltonian should be diagonal
H_diag = eigvecs.T @ H_coupled @ eigvecs
off_diag_max = np.max(np.abs(H_diag - np.diag(np.diag(H_diag))))
assert off_diag_max < 1e-12, \
    f"FAIL: diagonalization incomplete, off-diag residual={off_diag_max:.2e}"

# ── Falsification criterion 1: observable preservation ──
# Trace must be basis-independent (shared invariant)
trace_original = np.trace(H_coupled)
trace_diagonal = np.trace(H_diag)
assert abs(trace_original - trace_diagonal) < 1e-12, \
    "FAIL: trace not preserved under change of representation"

# ── Falsification criterion 2: does the decoupled solution match? ──
# Solve coupled ODE: dy/dt = -i H y, y(0) = [
