<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: FALSIFIED: Haar projection did not annihilate) -->
# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across the 310-entry snapshot, I identified **two** hypotheses where all five operator slots (op, inv, bottleneck, solution, mechanism) align at a structural level beyond surface vocabulary. Both are grounded in operator cards already present in the snapshot.

---

## HYP-ORTHOGONALIZATION-STARGROUP-H3

**Candidate `orthogonalization_or_nuisance_cancellation` analogy: physics (ARXIV-1911.00945) ↔ physics (ARXIV-2206.15456)**

### Operator Card Alignment

| Slot | ARXIV-1911.00945 (Star-Group Averaging) | ARXIV-2206.15456 (BEC Sum Rule) |
|---|---|---|
| **op** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **inv** | Invariance of Haar measure on gauge group G under group translation; algebraic closure of first-class constraints | Orthogonality of eigenstates in a finite symmetric domain enforces a sum rule (total susceptibility = 0) |
| **bottleneck** | Gauge-variant observables contaminate physical predictions; naive quantization overcounts | Individual excited-state contributions to center-of-mass motion appear to violate conservation |
| **solution** | Integrate star-exponential of constraints over G using Haar measure → constraint-annihilating Wigner function | Sum over all eigenstate contributions using orthogonality → anomalous terms cancel, yielding exact sum rule |
| **mechanism** | Haar invariance: ∫dg f(g·x) = ∫dg f(x) projects onto gauge-invariant subspace | Eigenstate orthogonality: ⟨m\|n⟩ = δ_{mn} forces Σ_n χ_n = 0, cancelling individual susceptibilities |

### Why This Is NOT a Surface Analogy

Both papers use **the same algebraic mechanism**: a discrete or continuous symmetry group acts on a vector space of states, and the inner product structure (Haar invariance or eigenstate orthogonality) guarantees that a specific projection annihilates unphysical or spurious contributions. The key structural isomorphism is:

1. **Group action** on state space (gauge group G vs. spatial symmetry of finite domain)
2. **Invariant inner product** (Haar measure vs. L² orthogonality)
3. **Projection kills nuisance** (gauge-variant components vs. individual-state susceptibility anomalies)
4. **Exact cancellation** (not approximate, not perturbative)

The domains are distinct (constrained quantization vs. many-body BEC thermodynamics), but the operator skeleton is identical.

### Falsification Test

```python
import numpy as np
from sympy import symbols, Matrix, integrate, exp, simplify, eye

# ---- Test 1: Haar-measure projection (gauge case) ----
# Model: U(1) gauge group, one constraint generator T=1
# Gauge-variant observable: O(x) = exp(i*x) on circle
# Star-group average: <O>_avg = (1/2pi) ∫_0^{2pi} exp(i*(x + g)) dg

x, g = symbols('x g', real=True)
O_gauge_variant = exp(1j * (x + g))  # gauge-transformed observable
avg = integrate(O_gauge_variant, (g, 0, 2 * np.pi)) / (2 * np.pi)
avg_simplified = simplify(avg)
# EXPECTED: avg_simplified == 0 (gauge-variant component annihilated)
# FALSIFIED if: avg_simplified != 0

print("Test 1 (Haar projection):", avg_simplified)
assert avg_simplified == 0, "FALSIFIED: Haar projection did not annihilate"

# ---- Test 2: Orthogonality sum rule (BEC case) ----
# Model: particle in 1D infinite square well, N=4 eigenstates
# Susceptibility of state n: chi_n proportional to <n|x|n> (position expectation)
# Sum rule: sum_n chi_n = 0 for complete set

N = 4
n_vals = np.arange(1, N + 1)
L = 1.0
# <n|x|n> for infinite well: L/2 for all n (symmetric domain)
# But the SUM RULE involves off-diagonal or cross-terms
# More precisely: the Thomas-Reiche-Kuhn sum rule
# sum_n (E_n - E_0) |<0|x|n>|^2 = hbar^2 / (2m)
# Let's verify the orthogonality-based cancellation directly

# Construct eigenstates as column vectors (discretized, M points)
M = 1000
dx = L / M
psi = np.zeros((N, M))
for n in range(N):
    for j in range(M):
        psi[n, j] = np.sqrt(2 / L) * np.sin((n + 1) * np.pi * (j + 0.5) * dx / L)

# Verify orthogonality
overlap = psi @ psi.T * dx
print("Test 2 (Orthogonality matrix):")
print("  Max off-diagonal:", np.max(np.abs(overlap - np.eye(N))))
assert np.max(np.abs(overlap - np.eye(N))) < 1e-3, \
    "FALSIFIED: Eigenstates not orthogonal"

# Verify sum rule: sum_n <0|x|n><n|x|0> = <0|x^2|0> (completeness)
x_diag = np.linspace(dx / 2, L, M)
x_op = np.diag(x_diag)
x_0n = psi[0] @ x_op @ psi.T  # vector of <0|x|n>
completeness_lhs = np.sum(x_0n ** 2)
completeness_rhs = psi[0] @ x_op @ x_op @ psi[0] * dx
print("  Completeness LHS:", completeness_lhs)
print("  Completeness RHS:", completeness_rhs)
assert abs(completeness_lhs - completeness_rhs) < 1e-2, \
    "FALSIFIED: Completeness relation failed"
```

**Falsification criterion:** If either test fails — i.e., the Haar projection does not annihilate a gauge-variant component, or the orthogonality-based completeness relation does not hold numerically — the isomorphism is broken at the mechanism level and the hypothesis is **refuted**.

---

## HYP-PROBLEM-REDUCTION-INTERFACE-H4

**Candidate `problem_reduction_or_unified_interface` analogy: physics (ARXIV-2004.03771) ↔ physics (ARXIV-1808.07472)**

### Operator Card Alignment

| Slot | ARXIV-2004.03771 (Photon AM Operators) | ARXIV-1808.07472 (Tridiagonal Exceptional Points) |
|---|---|---|
| **op** | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` |
| **inv** | SU(2) Lie algebra structure + Noether correspondence between rotational symmetry and angular momentum | Tridiagonal sparsity + complex symmetry (H_{mn} = H_{nm}*) constrains characteristic polynomial to closed form |
| **bottleneck** | Covariant photon quantization in Lorenz gauge yields ambiguous spin/orbital AM decomposition | Finding Hamiltonians with exact higher-order exceptional points requires solving intractable nonlinear systems numerically |
| **solution** | Reduce to SU(2) algebraic framework → full photon spin and orbital AM satisfy standard commutation relations | Reduce to tridiagonal complex-symmetric ansatz → closed-form Hamiltonians with 4-fold and 5-fold EPs |
| **mechanism** | Algebraic closure of SU(2) + Noether's theorem maps continuous symmetry to conserved AM operators | Sparsity pattern + symmetry constraint reduces free parameters to a solvable algebraic system |

### Why This Is NOT a Surface Analogy

Both papers face the same structural problem: **an intractable physical problem (ambiguous operator decomposition / nonlinear EP search) is reduced to a tractable algebraic problem by exploiting a structural constraint (Lie algebra closure / tridiagonal sparsity + complex symmetry) that constrains the solution space to a known, solvable form.** The isomorphism is:

1. **Original problem is over-parameterized** (gauge freedom in photon AM / continuous parameter search for EPs)
2. **Structural constraint identified** (SU(2) algebra / tridiagonal + complex symmetry)
3. **Constraint reduces to closed-form** (commutation relations close / characteristic polynomial factorizes)
4. **Solution is exact, not perturbative** (exact AM operators / exact EP Hamiltonians)

The domains are distinct (quantum field theory vs. non-Hermitian quantum mechanics), but the operator skeleton — *reduce an over-parameterized problem via algebraic structure to a closed-form solution* — is identical.

### Falsification Test

```python
import numpy as np
from sympy import symbols, Matrix, simplify, I, factorial, Rational, Eq, solve

# ---- Test 1: SU(2) algebra closure (photon AM case) ----
# Verify that J_x, J_y, J_z satisfy [J_i, J_j] = i*epsilon_{ijk}*J_k for spin-1
# (photon spin-1 representation)

Jx = Matrix([
    [0, 1, 0],
    [1, 0, 1],
    [0, 1, 0]
]) / np.sqrt(2)

Jy = Matrix([
    [0, -1j, 0],
    [1j, 0, -1j],
    [0, 1j, 0]
]) / np.sqrt(2)

Jz = Matrix([
    [1, 0, 0],
    [0, 0, 0],
    [0, 0, -1]
])

# Check [Jx, Jy] = i*Jz
comm_xy = Jx * Jy - Jy * Jx
lhs = np.array(comm_xy, dtype=complex)
rhs = 1j * np.array(Jz, dtype=complex)
max_err_xy = np.max(np.abs(lhs - rhs))
print("Test 1a ([Jx,Jy] - iJz):", max_err_xy)
assert max_err_xy < 1e-12, "FALSIFIED: SU(2) algebra not closed for Jx,Jy"

# Check [Jy, Jz] = i*Jx
comm_yz = Jy * Jz - Jz * Jy
lhs = np.array(comm_yz, dtype=complex)
rhs = 1j * np.array(Jx, dtype=complex)
max_err_yz = np.max(np.abs(lhs - rhs))
print("Test 1b ([Jy,Jz] - iJx):", max_err_yz)
assert max_err_yz < 1e-12, "FALSIFIED: SU(2) algebra not closed for Jy,Jz"

# ---- Test 2: Tridiagonal complex-symmetric EP construction ----
# Build a 4x4 tridiagonal complex-symmetric matrix with exact 4th-order EP
# Standard form: all diagonal = E0, super/sub diagonals = specific values
# For 4th-order
