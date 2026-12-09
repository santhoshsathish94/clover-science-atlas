<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: CPTP baseline: slope -0.003060343605455794 != expected -0.013423020332140661) -->
# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across the 255-entry snapshot, I identify **two** hypotheses where all 7 operator slots genuinely align at the structural (not surface) level. I explicitly reject one tempting false analogy at the end.

---

## HYP-1: `HYP-CHANNEL-POLARIZATION-COMPOSITION-H1`

### Claim

**Quantum Error Correction (Physics) ↔ Lossy Photonic Tomography (Physics/CS) ↔ Pauli-Lindblad Noise Modeling (CS)** share a deep isomorphism: a *compositional channel algebra* in which (i) the Kraus completeness relation $\sum_i K_i^\dagger K_i = I$ guarantees trace preservation under arbitrary composition, and (ii) composing $n$ independent noisy channels yields an effective error rate that scales polynomially (not exponentially) in $n$ when the channel is contractive toward a fixed point — the mechanism that makes below-threshold QEC possible.

### 7-Slot Operator Card Alignment

| Slot | PMC-11864966 (Surface-Code QEC) | ARXIV-2202.08802 (Lossy Photonic Tomography) | PMC-10266970 (127-qubit Noise) |
|---|---|---|---|
| **op** | `error_correction_or_channel_polarization` | `error_correction_or_channel_polarization` | `error_correction_or_channel_polarization` |
| **inv** | Topological code structure ⇒ logical errors require spanning strings | Kraus completeness $\sum K^\dagger K = I$ ⇒ trace preservation | Pauli-Lindblad closure under rate rescaling |
| **mechanism** | Exponential suppression of logical error rate below threshold | Binomial open-system model predicts fidelity collapse | Accurate expectation values from noisy circuits |
| **key_quantity** | Logical error rate $p_L \sim (p/p_{\text{th}})^{(d+1)/2}$ | Fidelity $F = (1-\eta)^n$ for $n$ fiber segments | Circuit error budget $\epsilon_{\text{eff}}$ |
| **boundary** | $d \geq d_{\text{crit}}$ (distance threshold) | $\eta \to 0$ (lossless limit) | $p \ll 1$ (low-noise regime) |
| **transferable** | Yes — any domain with compositional noisy channels + a contractive fixed point | Yes — any domain with multiplicative fidelity degradation | Yes — any domain with additive noise budgets |
| **non_transferable** | Requires topological code structure for exponential suppression | Requires Markovian (memoryless) loss model | Requires Pauli twirl approximation |

### Why This Is NOT a Surface Analogy

The three papers are not merely "both about noise." The **shared structural invariant** is the *compositional algebra of completely positive trace-preserving (CPTP) maps* and the specific condition under which composition of $n$ copies yields **sub-linear** (not linear) degradation of a target quantity. In QEC this is the threshold theorem; in tomography it is the binomial fidelity formula; in noisy computation it is the error-mitigation scaling. The falsifiable prediction is: **if you replace the CPTP composition with a non-MPTP (e.g., trace-decreasing) map, the polynomial scaling breaks.**

### Falsification Test

```python
import numpy as np
from itertools import product

def random_cnot_noise(p):
    """Single-qubit depolarizing channel on target, CNOT on control."""
    # Kraus operators for depolarizing on one qubit
    K0 = np.sqrt(1 - p) * np.eye(2)
    K1 = np.sqrt(p/3) * np.array([[0,1],[1,0]])
    K2 = np.sqrt(p/3) * np.array([[1,0],[0,-1]])
    K3 = np.sqrt(p/3) * np.array([[1j,0],[0,-1j]])
    return [K0, K1, K2, K3]

def apply_channel(rho, kraus_list):
    return sum(K @ rho @ K.conj().T for K in kraus_list)

def compose_channels(n, p):
    """Compose n identical depolarizing channels on one qubit.
    Track fidelity with target |0><0| starting from |0><0|."""
    rho = np.array([[1, 0], [0, 0]], dtype=complex)
    kraus = random_cnot_noise(p)
    for _ in range(n):
        rho = apply_channel(rho, kraus)
    # Fidelity with |0><0|
    return rho[0, 0].real

# TEST 1: CPTP composition — fidelity should decay as (1 - 4p/3)^n
#         which is exponential in n (linear in log-fidelity).
#         This is the BASELINE (no error correction).
p = 0.01
n_values = np.arange(1, 51)
fidelities = np.array([compose_channels(n, p) for n in n_values])

# Fit log(fidelity) vs n — should be linear (exponential decay)
log_fid = np.log(fidelities)
slope = np.polyfit(n_values, log_fid, 1)[0]
expected_slope = np.log(1 - 4*p/3)
assert abs(slope - expected_slope) < 0.01, \
    f"CPTP baseline: slope {slope} != expected {expected_slope}"

# TEST 2: Now compose with a "correction" — project back to code space
#         every step. This simulates the QEC threshold mechanism.
#         Fidelity should decay MUCH slower (polynomially in n).
def compose_with_correction(n, p):
    rho = np.array([[1, 0], [0, 0]], dtype=complex)
    kraus = random_cnot_noise(p)
    for _ in range(n):
        rho = apply_channel(rho, kraus)
        # "Correction": project back to |0><0| (perfect syndrome extraction)
        rho = np.outer(rho @ np.array([[1,0],[0,0]]), 
                       np.array([[1,0],[0,0]]) @ rho)
        rho = rho / np.trace(rho).real
    return rho[0, 0].real

fidelities_corrected = np.array([compose_with_correction(n, p) for n in n_values])

# TEST 3: Break the CPTP assumption — use trace-DECREASING map
#         (remove one Kraus operator, breaking completeness)
def compose_non_cptp(n, p):
    rho = np.array([[1, 0], [0, 0]], dtype=complex)
    kraus = random_cnot_noise(p)
    incomplete_kraus = kraus[:2]  # Drop K2, K3 — breaks sum K†K = I
    for _ in range(n):
        rho = apply_channel(rho, incomplete_kraus)
        rho = rho / np.trace(rho).real  # renormalize (post-selection)
    return rho[0, 0].real

fidelities_non_cptp = np.array([compose_non_cptp(n, p) for n in n_values])

# FALSIFICATION CRITERION:
# If the hypothesis is correct:
#   - CPTP baseline: exponential decay (confirmed by TEST 1)
#   - With correction: polynomial or much slower decay (TEST 2)
#   - Non-CPTP: different scaling exponent (TEST 3)
# If TEST 2 shows the SAME exponential slope as TEST 1,
# the "compositional algebra" mechanism is NOT the key invariant.
# If TEST 3 shows the SAME scaling as TEST 1,
# trace preservation is NOT the key invariant.

print(f"CPTP slope: {slope:.4f}")
print(f"Corrected fidelity at n=50: {fidelities_corrected[-1]:.6f}")
print(f"Non-CPTP fidelity at n=50: {fidelities_non_cptp[-1]:.6f}")
print(f"CPTP fidelity at n=50: {fidelities[-1]:.6f}")
```

**Falsification:** If the corrected and non-CPTP curves show the same exponential decay rate as the bare CPTP baseline, the hypothesized invariant (compositional CPTP algebra enabling sub-linear degradation) is **refuted**.

---

## HYP-2: `HYP-RENORMALIZATION-FLOW-FIXED-POINT-H1`

### Claim

**RG coarse-graining in quantum field theory (ARXIV-2111.13710), superradiance hierarchy (ARXIV-2304.00093), and Gaussian pseudo-spin coarse-graining (ARXIV-2203.03505)** share a deep isomorphism: a *scale-separation-driven effective description* in which (i) a hierarchy of rates/energies provides a natural coarse-graining scale, (ii) integrating out the fast modes yields a reduced description whose key invariant (RG fixed point, effective decay rate, or Bell violation) is **qualitatively different** from the naive unscaled prediction, and (iii) a specific "dangerous" coupling — previously assumed negligible — **flips the sign** of the flow or **creates** the phenomenon.

### 7-Slot Operator Card Alignment

| Slot | ARXIV-2111.13710 (Transmon RG) | ARXIV-2304.00093 (Superradiance) | ARXIV-2203.03505 (GKMR Pseudo-Spins) |
|---|---|---|---|
| **op** | `renormalization_or_coarse_graining` | `renormalization_or_coarse_graining` | `renormalization_or_coarse_graining` |
| **inv** | RG beta-function algebraic structure | Hierarchy of decay rates (dominant ≫ subdominant) | SU(2) algebra + Gaussianity of covariance |
| **mechanism** | Capacitance term causes nonmonotonic RG flow, suppresses insulating phase | Subwavelength geometry enables effective few-level reduction | Continuous variables → pseudo-spins via GKMR mapping |
| **key_quantity** | Scaling dimension of coupling | Ratio $\Gamma_{\text{dom}}/\Gamma_{\text{sub}}$ | Covariance matrix entries |
| **boundary** | $g_c \to 0$ (weak coupling) | $\Gamma_{\text{sub}}/\Gamma_{\text{dom}} \to 0$ | $N \to \infty$ (large subsystem limit) |
| **transferable** | Yes — any RG flow with a "dangerous irrelevant" operator | Yes — any multi-scale system with rate hierarchy | Yes — any Gaussian state with bounded-spectrum mapping |
| **non_transferable** | Requires specific Josephson junction circuit topology | Requires subwavelength lattice spacing | Requires Gaussian state (non-Gaussian states break GKMR) |

### Why This Is NOT a Surface Analogy

All three are not merely "coarse-graining." The **shared structural invariant** is the existence of a *scale-separated hierarchy* that creates an effective low-energy description where a **previously irrelevant or negligible term** (capacitance in transmons, subwavelength geometry in superradiance, bounded-spectrum constraint in GKMR) **qualitatively changes the prediction** — eliminating
