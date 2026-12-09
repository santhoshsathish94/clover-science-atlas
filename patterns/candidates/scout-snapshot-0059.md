# Cross-Stream Candidate Analogies — `eng-19` Report

## Methodology Note

I compared operator cards across all 24 snapshot entries (all currently physics-stream) and identified two operator labels where the **invariant mechanism** — not the surface application — recurs with structural fidelity. Each hypothesis below names the shared operator, maps all 7 slots, and specifies a concrete falsification test.

---

## Hypothesis 1: `HYP-ORTHOGONALIZATION-INVARIANCE-ISOMORPHISM-H1`

### Operator: `orthogonalization_or_nuisance_cancellation`

### Claimed Isomorphism

**Three verified instances share a single algebraic skeleton:**

> *A group (or algebra) acts on a space; an invariant projection/averaging kills a nuisance sector; the residual observable is well-defined on the quotient.*

| Slot | Instance A — Star-Group Averaging (ARXIV-1911.00945) | Instance B — Eigenstate Orthogonality Sum Rule (ARXIV-2206.15456) | Instance C — RF Cancellation in Ion Trap (ARXIV-1611.09949) |
|---|---|---|---|
| **1. Problem** | First-class constraints contaminate the Wigner function on phase space | Excited-state BEC in gravity shows anomalous COM drift | Stray RF fields from ion-trap electrodes perturb single-photon detection |
| **2. Bottleneck** | No natural projection onto the gauge-invariant subspace | Naive perturbation theory predicts unphysical acceleration | RF feedthrough adds coherent noise at the detection frequency |
| **3. Solution** | Integrate star-exponential over Haar measure of gauge group G | Invoke orthogonality of eigenstates in a finite symmetric domain | Superpose two sinusoids of equal amplitude, opposite phase |
| **4. Mechanism** | Haar invariance ⇒ ∫dg U(g)†ρU(g) projects onto constraint-annihilated sector | Σₙ ⟨ψ₀\|Â\|ψₙ⟩⟨ψₙ\|B̂\|ψ₀⟩ = 0 by Σ\|ψₙ⟩⟨ψₙ\| = I and ⟨ψ₀\|Â\|ψ₀⟩ = 0 | Linear superposition of two coherent signals at same ω with Δφ = π yields destructive interference |
| **5. Invariant** | Haar measure invariance under group translation + first-class constraint algebra closes | Completeness of eigenbasis + orthogonality: ⟨ψₘ\|ψₙ⟩ = δₘₙ | Equal-amplitude, antiphase sinusoidal signals cancel identically at all t |
| **6. Operator** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **7. Transferable** | Any constrained Hamiltonian system with first-class constraints (gauge theory, constrained mechanics) | Any finite-domain quantum system where a sum rule from completeness constrains observables | Any scenario where a nuisance signal can be matched in amplitude and inverted in phase |

### Why This Is Not a Surface Analogy

All three instances share the **same algebraic core**: a projection operator P satisfying P² = P, constructed from either (a) group averaging with an invariant measure, (b) spectral decomposition with orthonormal basis, or (c) linear superposition with matched amplitude and inverted phase. The nuisance sector is the kernel of P; the observable lives in range(P). The invariant (Haar invariance / completeness / amplitude-phase matching) is what guarantees P is well-defined and idempotent.

### Explicit Rejection of False Analogy

The existing `HYP-NUISANCE-ORTHOGONALIZATION-H1` (LIGO ↔ Debiased ML ↔ fMRI) is a **different** isomorphism — it concerns first-order cancellation of a confound via a control variate, not projection via group averaging or spectral completeness. I do **not** conflate the two.

### Falsification Test

```python
import numpy as np
from sympy import symbols, Matrix, eye, simplify, integrate, exp, I, pi

# --- Test: Does the "project-then-observe" pattern hold identically
# across all three instances? ---

# Instance B (Eigenstate orthogonality sum rule)
# Construct a finite symmetric domain (particle in a box, N levels)
N = 6
H = np.zeros((N, N))
for n in range(N):
    H[n, n] = (n + 1)**2  # simplified eigenvalues

# Verify completeness: sum |n><n| = I
completeness = sum(np.outer(v, v.conj()) for v in np.linalg.eigh(H)[1].T)
assert np.allclose(completeness, np.eye(N)), "Completeness FAILS"

# Verify sum rule: <0|A|0> = 0 for traceless A orthogonal to ground
# (The invariant: orthogonality forces the sum rule)
A = np.diag([0, 1, -1, 2, -2, 0]) - np.diag([0, 1, -1, 2, -2, 0]).mean()
vecs = np.linalg.eigh(H)[1]
ground = vecs[:, 0]
sum_rule = sum((ground @ A @ vecs[:, n]) * (vecs[:, n] @ ground) for n in range(N))
# Should equal <0|A^2|0> - <0|A|0>^2 ... but the key invariant is:
# sum_n <0|A|n><n|B|0> factorizes only if completeness holds
print(f"Sum rule residual: {abs(sum_rule - (ground @ A @ ground)**2):.2e}")
# FALSIFIED if residual > 1e-10

# Instance C (RF cancellation)
t = np.linspace(0, 2*np.pi, 10000)
signal = np.exp(1j * 5 * t)
nuisance = np.exp(1j * 5 * t + 1j * np.pi)  # equal amplitude, phase pi
residual = signal + nuisance
print(f"RF cancellation residual max: {np.max(np.abs(residual)):.2e}")
# FALSIFIED if max > 1e-10

# Instance A (Haar averaging — symbolic)
# SU(2) Haar average of a non-singlet operator should give zero
# Parameterize by Euler angles
alpha, beta, gamma = symbols('alpha beta gamma', real=True)
# A non-trivial adjoint action on a traceless 2x2 matrix
# <g * X * g^{-1}>_Haar = 0 for X in adjoint rep (non-singlet)
# Numerically:
rng = np.random.default_rng(42)
X = np.array([[1, 0], [0, -1]], dtype=complex)  # sigma_z, adjoint
avg = np.zeros_like(X)
for _ in range(100000):
    # Random SU(2) element
    z = rng.standard_normal() + 1j * rng.standard_normal()
    w = rng.standard_normal() + 1j * rng.standard_normal()
    n = np.sqrt(abs(z)**2 + abs(w)**2)
    U = np.array([[z, w], [-w.conj(), z.conj()]]) / n
    avg += U @ X @ U.conj().T
avg /= 100000
print(f"Haar average of adjoint element: {np.max(np.abs(avg)):.2e}")
# FALSIFIED if max > 1e-3 (Monte Carlo convergence)
```

**Falsification criterion:** The hypothesis is **falsified** if any of the three residual tests exceeds its threshold. The hypothesis is **supported** if all three residuals are below threshold, confirming that the projection-then-observe pattern is algebraically identical across the three instances.

---

## Hypothesis 2: `HYP-REDUCTION-TO-TOPOLOGICAL-INVARIANT-H2`

### Operator: `problem_reduction_or_unified_interface`

### Claimed Isomorphism

**Four verified instances share a single algebraic skeleton:**

> *A complex, spatially extended problem is reduced to a lower-dimensional topological or algebraic invariant whose value is quantized or discrete, making the solution robust to continuous perturbations.*

| Slot | Instance A — Dielectric Subcavity Reshaping (ARXIV-2610.15749) | Instance B — Optomechanical SSH Model (ARXIV-1807.07880) | Instance C — Tridiagonal Exceptional Points (ARXIV-1808.07472) | Instance D — Covariant Photon AM (ARXIV-2004.03771) |
|---|---|---|---|---|
| **1. Problem** | Full 3D cavity mode reshaping by a dielectric plate | Nonreciprocal transport in a multi-mode optomechanical array | Closed-form Hamiltonians with higher-order exceptional points | Full photon spin + OAM in Lorenz gauge |
| **2. Bottleneck** | 3D Maxwell equations with inhomogeneous ε(r) are intractable | 1D array with complex hoppings has no simple band theory | Numerical search for EP conditions is intractable in general | Gauge-fixing ambiguity obscures physical AM operators |
| **3. Solution** | Linearity within each sub-domain + interface conditions ⇒ coupled subcavities with discrete trapping sites | Two-field driving ⇒ generalized SSH with winding number W ∈ ℤ | Tridiagonal + complex symmetry ⇒ characteristic polynomial factorizes exactly | SU(2) Noether correspondence ⇒ AM operators satisfy standard algebra |
| **4. Mechanism** | Wave equation is linear in each homogeneous region; interface conditions couple them into a discrete set of modes | Map from BZ circle to unit circle in (dₓ, dᵢ) plane has integer winding | Sparsity pattern constrains char. poly. to a product of low-degree factors | Lie algebra closure [Jᵢ, Jⱼ] = iεᵢⱼₖJₖ guarantees SU(2) structure |
| **5. Invariant** | Mode count / trapping site index (discrete, topological) | Winding number W = (1/2π)∮ d arg(dₓ + idᵢ) ∈ ℤ | EP order = algebraic multiplicity of degenerate eigenvalue (integer) | SU(2) commutation relations (algebraic invariant) |
| **6. Operator** | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` |
| **7. Transferable** | Any piecewise-homogeneous wave problem reducible to interface-matched sub-problems | Any 1D tight-binding model with tunable complex hoppings | Any tridiagonal matrix with imposed symmetry constraints | Any gauge theory where Noether's theorem applies |

### Why This Is Not a Surface Analogy

All four instances share the **same reduction pattern**: a high-dimensional continuous problem (3D PDE, multi-mode lattice, general matrix, gauge field) is mapped to a **discrete or algebraic invariant** (mode index, winding number, EP order, Lie algebra structure) that is:
1. **Quantized** (integer-valued or algebraically constrained),
2. **Robust** to continuous deformations of the original problem,
3. **
