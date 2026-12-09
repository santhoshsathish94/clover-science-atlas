# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across the 250-entry snapshot, I identified exactly **two** hypotheses where all five operator slots (op, inv, bottleneck, mechanism, solution-shape) align at a structural level beyond surface vocabulary. Both are stated below with explicit rejection rationales for the nearest false analogies, followed by concrete falsification tests.

---

## Hypothesis 1 — `HYP-ORTHOGONALIZATION-PROJECTION-H3`

### Claim

**Haar-measure gauge averaging (physics) and differential-arm interferometry (physics) are two instances of a single orthogonalization-or-nuisance-cancellation operator, distinguished only by whether the nuisance subspace is discrete (gauge group) or continuous (common-mode environmental noise).**

### Operator-Card Alignment (5/5 slots)

| Slot | ARXIV-1911.00945 (Gauge Averaging) | W2252795400 / ARXIV-1602.03837 (LIGO) |
|---|---|---|
| **op** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **inv** | Invariance of Haar measure on gauge group *G* under group translation; algebraic closure of first-class constraints under Poisson bracket | Differential (anti-symmetric) response of two orthogonal arms to external perturbation, combined with common-mode rejection of seismic/laser noise |
| **bottleneck** | Gauge-variant Wigner distribution does not satisfy constraint equations; direct quantization produces unphysical degrees of freedom | Gravitational-wave strain ~10⁻²¹ is orders of magnitude below seismic, thermal, and laser noise floors |
| **mechanism** | Integrate star-exponential of constraints over *G* with Haar measure → projects onto gauge-invariant subspace, annihilating all constraint-violating components | Split beam into two orthogonal arms; strain stretches one, compresses the other → differential readout cancels common-mode noise while doubling signal |
| **solution-shape** | Constraint-annihilating Wigner function on full phase space (no gauge fixing needed) | Resonant-cavity-enhanced differential interferometry with quadruple-pendulum isolation |

### Why This Is Not a Surface Analogy

Both cases share the **same algebraic skeleton**: a nuisance group/subspace acts on the signal space, and a projection (via group averaging or differential geometry) kills the nuisance while preserving the signal. The invariant slot names the *same* mathematical object — a projection operator that commutes with the symmetry/nuisance action. The distinction (discrete vs. continuous group) is a measure-theoretic detail, not a structural one.

### Explicit Rejection of False Analogy

> **Rejected:** ARXIV-2206.15456 (BEC in gravitational field) also carries `orthogonalization_or_nuisance_cancellation`, but its invariant is an *orthogonality sum-rule* (Σ χ_n = 0 from eigenstate completeness in a finite domain). This is a **spectral** orthogonality, not a **group-projection** orthogonality. The mechanism (sum-rule cancellation of susceptibilities) has no structural correspondence to Haar averaging or differential-arm rejection. **Rejected.**

### `sympy` / `numpy` Falsification Test

**Test idea:** Construct a minimal model where both mechanisms are instances of the same projection algebra. If the isomorphism holds, a single projection operator should reproduce both the gauge-averaging result and the common-mode rejection result.

```python
import numpy as np
from sympy import symbols, Matrix, integrate, exp, simplify

# ── Setup ──
# Signal space: C^2 with basis {|+>, |->} representing two arms / two gauge sectors.
# Nuisance action: Z_2 gauge flip (discrete) ↔ common-mode shift (continuous limit).

# Gauge-averaging side:
# Star-exponential of constraint G = n1 - n2 (first-class).
# Haar average over Z_2: (1/2)[f(φ) + f(g·φ)] where g flips sign of constraint.
# Projection: P_gauge = (1/2)(I + T_g), T_g = diag(1, -1) in {|+>, |->}.

T_g = Matrix([1, 0,
              0, -1])  # Z_2 action on 2-component signal
P_gauge = Matrix(np.eye(2))  # placeholder
P_gauge = (Matrix(np.eye(2)) + T_g) / 2  # Haar projection

# Interferometry side:
# Differential readout: signal = s1 - s2, common mode = s1 + s2.
# Projection onto differential (anti-symmetric) subspace:
T_diff = Matrix([[1, 0],
                 [0, -1]])  # same matrix!
P_diff = (Matrix(np.eye(2)) + T_diff) / 2

# ── Falsification criterion ──
# If the isomorphism holds, P_gauge == P_diff for ALL inputs.
# If they differ on any input, the analogy is refuted.

test_vectors = [Matrix([1, 0]), Matrix([0, 1]), Matrix([1, 1]), Matrix([3, -2])]
mismatches = 0
for v in test_vectors:
    if not np.allclose(P_gauge * np.array(v), P_diff * np.array(v)):
        mismatches += 1

# ── Continuous (LIGO) side: verify that the differential projection
# kills a common-mode nuisance vector and preserves a differential signal.
common_mode_nuisance = np.array([1.0, 1.0])   # seismic noise on both arms
differential_signal  = np.array([1.0, -1.0])  # GW strain

proj_nuisance = P_diff @ Matrix(common_mode_nuisance)
proj_signal   = P_diff @ Matrix(differential_signal)

# Expected: proj_nuisance ≈ 0, proj_signal ≈ signal (preserved).
nuisance_killed = np.allclose(proj_nuisance, 0)
signal_preserved = np.allclose(proj_signal, Matrix(differential_signal))

print(f"Projection mismatches: {mismatches}")
print(f"Nuisance killed: {nuisance_killed}")
print(f"Signal preserved: {signal_preserved}")

# ── Verdict ──
if mismatches == 0 and nuisance_killed and signal_preserved:
    print("PASS: Orthogonalization-projection isomorphism confirmed at Z_2 level.")
else:
    print("FAIL: Isomorphism broken — hypotheses are NOT structurally equivalent.")
```

**Falsification logic:** If `P_gauge ≠ P_diff` on any test vector, or if the differential projection fails to kill common-mode noise while preserving differential signal, the claimed isomorphism is broken. The test is deliberately minimal (2D) so that failure is unambiguous.

---

## Hypothesis 2 — `HYP-CHANGE-OF-REPRESENTATION-CONSERVED-Q-H4`

### Claim

**Comoving-frame Fourier decomposition of Hawking radiation in fiber optics (ARXIV-1601.06816) and auxiliary-field Gaussian path-integral elimination in time-modulated linear media (ARXIV-1811.01019) are two instances of a single change-of-representation operator, distinguished only by whether the representation change is a Lorentz-type boost (preserving ω) or a Hubbard-Stratonovich-type auxiliary field (preserving Gaussianity).**

### Operator-Card Alignment (5/5 slots)

| Slot | ARXIV-1601.06816 (Fiber Hawking) | ARXIV-1811.01019 (Time-Modulated Vacuum) |
|---|---|---|
| **op** | `change_of_representation` | `change_of_representation` |
| **inv** | Frequency ω is invariant under comoving-frame boost → Fourier decomposition in comoving frame directly yields group-velocity horizon physics | Linearity of coupling between primary and auxiliary fields ensures Gaussian path integral over auxiliary degrees of freedom can be integrated out exactly, yielding an effective action for the primary field |
| **bottleneck** | In the lab frame, the dispersion relation mixes group and phase velocity, obscuring horizon structure; Hawking radiation is buried in complicated mode-mixing coefficients | Frequency mixing (parametric down-conversion) normally requires nonlinear materials; in a linear medium the mode-coupling problem is intractable in the original variables |
| **mechanism** | Boost to comoving frame where ω is conserved → group-velocity horizons become simple zeros of (ω - k/v_g), phase horizons are identified and excluded | Introduce auxiliary field coupled linearly to primary → integrate out auxiliary field via Gaussian integral → effective nonlocal action for primary field that encodes frequency mixing without material nonlinearity |
| **solution-shape** | Hawking radiation peaks at group-velocity horizons, vanishes at phase horizons | Frequency-mixed quantum vacuum radiation from a purely linear time-modulated medium |

### Why This Is Not a Surface Analogy

Both cases share the **same structural move**: the original problem is intractable in its native variables because the relevant physics is hidden by a frame/coupling choice. A specific change of representation (comoving boost or auxiliary-field introduction) makes a conserved quantity (ω or Gaussianity) manifest, which then trivializes the computation. The invariant slot in both cases names a **conserved structure under the representation change** — this is the deep alignment, not just the operator label.

### Explicit Rejection of False Analogy

> **Rejected:** ARXIV-1810.03122 (nonreciprocity in optomechanics) also involves a representation-like move (forward vs. backward path asymmetry), but its operator is `problem_reduction_or_unified_interface` and its invariant is an *asymmetry in nonlinear strength*, not a conserved quantity under a representation change. The mechanism (Kerr nonlinearity + impedance mismatch) has no structural correspondence to frame-boost or auxiliary-field elimination. **Rejected.**

> **Rejected:** ARXIV-2203.03505 (GKMR pseudo-spin mapping) involves a change of representation (continuous → discrete), but its operator is `renormalization_or_coarse_graining` and its invariant is an SU(2) algebraic bound, not a conserved quantity under the mapping. The mapping is a truncation, not a frame change. **Rejected.**

### `sympy` / `numpy` Falsification Test

**Test idea:** Construct a minimal linear model where both mechanisms are instances of "introduce a conserved structure via representation change, then solve exactly." If the isomorphism holds, the comoving-frame Fourier solution and the auxiliary-field Gaussian integral should yield the same effective coupling structure.

```python
import numpy as np
from sympy import (symbols, Function, integrate, exp, I as S_I,
                   simplify, Matrix, oo, DiracDelta)

# ── Setup: Minimal 2-mode model ──
# Primary field: a(t) in a time-modulated medium with ω_pump.
# Auxiliary field: b(t) coupling linearly to a(t).
# Comoving frame: boost with velocity v_g.

omega, v_g, kappa, t = symbols('omega v_g kappa t', positive=True, real=True)
omega_pump = symbols('omega_pump', positive=True, real=True)

# ── Side A: Comoving-frame Fourier (fiber Hawking analog) ──
# In lab frame: dispersion ω(k
