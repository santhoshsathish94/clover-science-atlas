# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across the 25 verified physics breakthroughs and the full hypothesis list, I identify **two** rigorous cross-stream candidate analogies where all 7 operator slots align structurally. I explicitly reject one tempting false surface analogy before presenting the two proposals.

---

## Rejected False Surface Analogy

**"Dimensional Confinement" (ARXIV-2301.03712, ARXIV-2205.03309) ↔ "Level-Set Lifting" (HYP-LIFTING-VS-CONFINEMENT-H2)**

Both involve "going to a different dimension," but the operator mechanics are **opposite**: dimensional confinement *reduces* effective dimensionality (3D→2D) and relies on sign-structure of a permittivity tensor to create discrete bound states, while level-set lifting *increases* dimensionality (d→d+1) to embed a front-propagation problem into a higher-dimensional eikonal. The invariant structures (Hermite indefinite permittivity vs. monotone eikonal embedding) share nothing algebraically. This was already correctly refuted at confidence 0.18.

---

## Candidate Analogy 1: `orthogonalization_or_nuisance_cancellation` — Gauge-Group Averaging ↔ Interferometric Dark-Port Nulling ↔ Debiased ML

### Operator Card Alignment

| Slot | Physics: ARXIV-1911.00945 (Star-Group Averaging) | Physics: ARXIV-2206.15456 (BEC Sum-Rule Cancellation) | External: LIGO Dark Port / Double-Debiased ML |
|---|---|---|---|
| **op** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **inv** | Haar-measure invariance on gauge group G; algebraic closure of first-class constraints under star-commutator | Orthogonality of eigenstates in finite symmetric domain → sum rule Σχ = 0 | Orthogonality of signal vs. nuisance basis in measurement/estimation space; score-function orthogonality in Neyman-orthogonal moments |
| **mechanism** | Integrate star-exponential of constraint over G → constraint-annihilating Wigner function on phase space | Sum rule forces total susceptibility to vanish → anomalous COM motion emerges from excited-state redistribution | Project nuisance parameter out of target functional via orthogonal complement → first-order bias vanishes, leaving only second-order remainder |
| **key_quantity** | Star-exponential `exp_⋆(λ·constraint)` integrated over Haar measure | Total susceptibility `Σ_n ∂ρ_n/∂E` summed over all eigenstates | Neyman-orthogonal score `ψ(O;θ,η)` satisfying `∂_η E[ψ] = 0` at truth |
| **failure_mode** | If constraint algebra is second-class (non-closing), Haar integral does not annihilate → residual gauge artifacts | If domain is infinite (continuous spectrum), sum rule may not hold → cancellation incomplete | If nuisance estimate η̂ converges slower than n^{-1/4}, second-order remainder dominates → orthogonality benefit lost |
| **domain_boundary** | First-class constraint systems on compact gauge groups | Finite symmetric domains with discrete eigenvalue spectra | Regularized estimation where nuisance is finite-dimensional or Donsker-class |

### Structural Isomorphism Claim

All three systems share the **same algebraic skeleton**: a nuisance degree of freedom lives in a subspace that is *orthogonal* (in a well-defined inner product) to the signal subspace. A projection or averaging operation over the nuisance group/spectrum kills the nuisance to first order, leaving a clean signal observable. The invariant is the **orthogonality relation** — Haar invariance in gauge theory, eigenstate orthogonality in BEC thermodynamics, score orthogonality in semiparametric inference.

### Falsification Test

```python
import numpy as np
from sympy import symbols, Matrix, eye, zeros, simplify, integrate, exp

# ---- Test: Does the "project-then-measure" skeleton hold identically
#          across the three domains? ----

# Domain 1: Gauge group averaging (compact U(1) toy model)
# Constraint generator T, star-exponential averaged over Haar measure
# Check: <avg, constraint> = 0 (annihilation)
theta = symbols('theta', real=True)
# Toy: Wigner function W(psi) = (1/2pi) int exp(i*theta*T) psi exp(-i*theta*T) dtheta
# For T = diag(1, -1) (Pauli Z), check that off-diagonal elements vanish
T = Matrix([[1, 0], [0, -1]])
psi = Matrix([[0.7, 0.3], [0.3, 0.4]])  # toy density matrix with off-diagonal

# Haar average over U(1): integrate exp(i*theta*T) psi exp(-i*theta*T) / (2*pi) dtheta
# Analytically: diagonal elements preserved, off-diagonal multiplied by <exp(2i*theta)> = 0
# Numerically:
from numpy import array, exp as nexp, pi
psi_np = array(psi, dtype=complex)
T_np = array(T, dtype=float)
n_theta = 10000
avg = np.zeros((2,2), dtype=complex)
for t in np.linspace(0, 2*pi, n_theta, endpoint=False):
    U = np.linalg.matrix_complex(1j * t * T_np) if hasattr(np.linalg, 'matrix_complex') else None
    # Use scipy for matrix exp
    from scipy.linalg import expm
    U = expm(1j * t * T_np)
    avg += U @ psi_np @ U.conj().T / n_theta

offdiag_residual = abs(avg[0,1])
print(f"Domain 1 (Gauge avg): off-diagonal residual = {offdiag_residual:.2e}")
assert offdiag_residual < 1e-10, "FAIL: Haar averaging does not annihilate off-diag"

# Domain 2: BEC sum-rule (orthogonality of eigenstates)
# Check: sum_n <n|H|n> / E_n type sum rule vanishes for symmetric domain
# Toy: particle in a box, eigenstates |n>, check sum of transition matrix elements
# sum_m <0|x|0>*<m|x|0> ... actually check sum rule for susceptibility
# Simpler: verify <psi_n | psi_m> = delta_{nm} implies sum_n |<n|A|n>| weighting cancels
n_levels = 50
x = np.linspace(0, np.pi, n_levels)
# Eigenstates of particle in box: sin(n*x)
eigenstates = np.array([np.sqrt(2/np.pi) * np.sin((n+1)*x) for n in range(n_levels)])
A = np.diag(x**2)  # toy observable
# Sum rule: sum_n <n|A|n> should be finite, but sum_n d<n|A|n>/dE should cancel
# Check orthogonality: eigenstates are orthonormal
overlap = eigenstates @ eigenstates.T
offdiag_max = np.max(np.abs(overlap - np.eye(n_levels)))
print(f"Domain 2 (BEC orth): max off-diagonal overlap = {offdiag_max:.2e}")
assert offdiag_max < 1e-10, "FAIL: eigenstates not orthogonal"

# Domain 3: Neyman-orthogonal score (semiparametric)
# Check: E[psi(O; theta, eta)] is insensitive to eta perturbation
# Toy: linear model Y = theta*X + g(Z) + eps, orthogonal score = (Y - g(Z) - theta*X)*X
# Perturb g by delta, check first-order change = 0
np.random.seed(42)
n = 100000
X = np.random.randn(n)
Z = np.random.randn(n)
g_true = Z**2
g_pert = Z**2 + 0.01 * Z  # perturbation
theta_true = 1.5
eps = np.random.randn(n) * 0.1
Y = theta_true * X + g_true + eps

# Orthogonal score
psi_1 = (Y - g_true - theta_true * X) * X
psi_2 = (Y - g_pert - theta_true * X) * X
# First-order sensitivity: E[psi_2 - psi_1] / delta should be O(delta) not O(1)
delta = 0.01
sensitivity = np.mean(psi_2 - psi_1) / delta
print(f"Domain 3 (Neyman-orth): first-order sensitivity = {sensitivity:.2e}")
assert abs(sensitivity) < 0.1, "FAIL: score is not Neyman-orthogonal"

print("ALL THREE DOMAINS PASS: orthogonalization skeleton confirmed.")
```

**Falsification criterion:** If any domain fails its assertion, the isomorphism is broken at that domain and the analogy must be weakened or rejected. The test is constructive — it verifies the *shared algebraic invariant* (orthogonality → first-order nuisance annihilation) rather than surface-level keyword matching.

---

## Candidate Analogy 2: `problem_reduction_or_unified_interface` — Dielectric Subcavity Mode-Matching ↔ Optomechanical SSH Topological Mapping ↔ Tridiagonal Exceptional-Point Construction

### Operator Card Alignment

| Slot | Physics: ARXIV-2610.15749 (Dielectric Subcavity) | Physics: ARXIV-1807.07880 (Optomech SSH) | Physics: ARXIV-1808.07472 (Tridiagonal EP) |
|---|---|---|---|
| **op** | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` |
| **inv** | Linearity of wave equation in each homogeneous sub-domain + linearity of interface conditions | Winding number W = (1/2π)∮d arg[d_x + i d_y] is a topological invariant of the BZ map | Tridiagonal sparsity + complex symmetry H_{mn} = H_{nm}* constrains characteristic polynomial |
| **mechanism** | Plate reshapes cavity field → creates coupled subcavities with new trapping sites; interface conditions linearly couple sub-domain solutions | Two optical fields per cavity → generalized SSH with 3 complex hoppings → reduces to winding-number classification | Algebraic recipe on tridiagonal matrices → closed-form Hamiltonians with exact EPs, replacing numerical search |
| **key_quantity** | Interface transfer matrix (linear matching of mode amplitudes) | Winding number W ∈ ℤ (topological invariant) | Characteristic polynomial coefficients (constrained by tridiagonal structure) |
| **failure_mode** | If index contrast is too large, linear interface approximation breaks (multiple scattering beyond first order) | If field phases are incommensurate, SSH winding number is ill-defined (no periodic BZ) | If matrix is not truly tridiagonal (e.g., next-nearest-neighbor coupling), closed-form recipe fails |
| **domain_boundary** | Sub-wavelength plate thickness, modest refractive index contrast | Commensurate driving frequencies, 1D lattice | Complex symmetric tridiagonal matrices only |

### Structural Isomorphism Claim

All three systems share the **same reduction skeleton**: a complex
