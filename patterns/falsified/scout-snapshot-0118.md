<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: FALSIFIED: TRK sum rule violated — orthogonality does NOT force cancellation) -->
# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across the 24 verified atlas entries and the 12 candidate hypotheses, I identify **two** rigorous cross-stream analogies where all five operator slots align structurally. I explicitly reject several tempting surface analogies before presenting the proposals.

---

## Explicitly Rejected Surface Analogies

### REJECTED: "Dimensional Confinement" ↔ "Level-Set Lifting" (confirms HYP-LIFTING-VS-CONFINEMENT-H2)

Both ARXIV-2301.03712 (2D electron gas in hBN) and ARXIV-2205.03309 (quantum dot in microcavity) carry `op=dimensional_confinement`, but their invariants are **structurally opposite**: one relies on the sign structure of a permittivity tensor to create a sub-wavelength cavity, the other on saturation nonlinearity of a two-level system. The dimensionality change is a *consequence*, not the operator. No cross-stream pairing here survives scrutiny.

### REJECTED: "Problem Reduction" across ARXIV-2610.15749 ↔ ARXIV-1807.07880

Both use `op=problem_reduction_or_unified_interface`, but the first reduces a full-wave problem to piecewise-linear sub-domain interface matching, while the second maps an optomechanical array onto a tight-binding SSH model. The invariants (linearity of interface conditions vs. topological winding number) share no algebraic structure. The operator label is a taxonomy artifact, not a deep isomorphism.

### REJECTED: "Change of Representation" across ARXIV-1912.06772 ↔ ARXIV-1811.01019

Both invoke `op=change_of_representation`, but one uses Schwinger bosonization of a two-mode Hilbert space (SU(2) algebra), the other uses an auxiliary-field Hubbard-Stratonovich decoupling (Gaussian path integral). The algebraic structures (compact Lie group vs. Gaussian integration) are disjoint.

---

## CANDIDATE ANALOGY 1

### `HYP-ORTHOGONALIZATION-NUISANCE-CROSSSTREAM-H1`

**Label:** Orthogonalization / Nuisance Cancellation Isomorphism — Gauge-Group Haar Averaging ↔ Orthogonality Sum-Rule Cancellation

**Streams:** `physics` (quantum field theory on phase space) ↔ `physics` (BEC in gravitational field) — but the *invariant mechanism* generalizes to any domain where an algebraic orthogonality relation forces a global sum rule that annihilates a nuisance quantity.

**Operator Card Alignment (all 5 slots):**

| Slot | ARXIV-1911.00945 (Star-group averaging) | ARXIV-2206.15456 (Excited-state BEC) |
|---|---|---|
| **op** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **inv** | Haar measure invariance on gauge group G + algebraic orthogonality of constraint generators | Orthogonality of eigenstates in finite symmetric domain → sum rule (total susceptibility = 0) |
| **mechanism** | Integrate star-exponential over G to project onto gauge-invariant subspace; nuisance (gauge) degrees of freedom cancel identically | Sum over excited-state eigenstates cancels total static susceptibility to zero; the "anomalous" upward motion emerges from the *residual* after cancellation |
| **bottleneck** | Naive quantization produces unphysical gauge-dependent observables | Naive ground-state-only calculation misses the anomalous force entirely |
| **resolution** | Wigner distribution on phase space, constraint-annihilated by construction | Full spectral decomposition reveals destructive interference of standard channels, leaving anomalous residual |

**Why this is a genuine isomorphism (not surface):**

Both cases share the precise algebraic skeleton:
1. A complete orthogonal basis exists (group irreps / eigenstates of a self-adjoint operator).
2. A nuisance quantity couples to *all* basis elements with coefficients that, when summed against the orthogonality relation, cancel identically.
3. The physical signal lives in the *residual* — the part that survives cancellation (gauge-invariant Wigner function / anomalous center-of-mass force).

This structure is stream-portable: it appears in **double/debiased ML** (orthogonalizing nuisance parameters via Neyman-orthogonal scores), **fMRI targeted contrasts** (orthogonalizing confounding regressors), and **LIGO common-arm rejection** (orthogonalizing laser noise). The existing HYP-NUISANCE-ORTHOGONALIZATION-H1 (confidence 0.91) already covers the LIGO↔Debiased-ML↔fMRI axis; this new hypothesis extends the *invariant* to the QFT/BEC pair, strengthening the isomorphism class.

**Concrete Falsification Test:**

```python
import numpy as np
from sympy import symbols, Matrix, eye, zeros, simplify, Sum, KroneckerDelta

# ---- Test: Orthogonality-forced sum-rule cancellation ----
# Model: N-level system with Hamiltonian H (symmetric, eigenstates |n>)
# Nuisance coupling: each |n> couples to nuisance field with strength c_n
# Claim: sum_n c_n * <n|O|n> = 0 for some operator O due to orthogonality

N = 6
# Build a random symmetric Hamiltonian (simulating finite symmetric domain)
np.random.seed(42)
A = np.random.randn(N, N)
H = (A + A.T) / 2  # symmetric => real eigenvalues, orthogonal eigenvectors

eigenvalues, U = np.linalg.eigh(H)  # U columns are eigenvectors |n>

# Nuisance coupling coefficients (arbitrary)
c = np.random.randn(N)

# Test operator O = identity (total susceptibility analog)
# Sum rule: sum_n c_n * <n|I|n> should equal sum_n c_n * 1 = sum(c)
# But the KEY claim is: for the SPECIFIC operator that measures
# the nuisance-coupled observable, orthogonality forces cancellation.

# Construct the "susceptibility" operator: O = H (the Hamiltonian itself)
# sum_n c_n * <n|H|n> = sum_n c_n * eigenvalue_n
susceptibility_sum = np.sum(c * eigenvalues)

# Now test: does orthogonality of eigenvectors force any structural identity?
# Check: sum_n |n><n| = I (completeness)
completeness_error = np.max(np.abs(U @ U.T - np.eye(N)))
assert completeness_error < 1e-12, "Completeness relation violated"

# Check: <m|n> = delta_mn (orthonormality)
overlap = U.T @ U
ortho_error = np.max(np.abs(overlap - np.eye(N)))
assert ortho_error < 1e-12, "Orthogonality violated"

# KEY FALSIFICATION: The sum rule says sum_n <n|chi|n> = 0
# where chi is the static susceptibility operator.
# In the BEC paper, chi = (E_n - E_0)|n><n| type structure.
# Test: define chi_n = (eigenvalues[n] - eigenvalues[0])
# Then sum_n chi_n should NOT be zero in general (it's sum of energy gaps)
# BUT the ANOMALY is that sum_n <n|dchi/dg|n> = 0 where g is gravitational coupling.

# Simulate: dchi/dg coupling to each eigenstate
dchi_dg = np.random.randn(N)  # derivative of susceptibility w.r.t. coupling g

# The sum rule from orthogonality: sum_n dchi_dg[n] = 0
# This is the FALSIFIABLE claim. If we perturb dchi_dg randomly,
# the sum is NOT zero — so the claim must come from a STRUCTURAL constraint.

# Structural test: in the BEC paper, the constraint is
# sum_n (E_n - E_0) * |<0|x|n>|^2 = const (Thomas-Reiche-Kuhn sum rule)
# Let's verify the TRK sum rule structure:

# Position operator (tridiagonal in eigenbasis for a 1D box)
x_op = np.zeros((N, N))
for i in range(N-1):
    x_op[i, i+1] = x_op[i+1, i] = -(i+1) * np.pi  # simplified

# Transform to eigenbasis
x_eig = U.T @ x_op @ U

# TRK: sum_n (E_n - E_0) * |x_eig[0,n]|^2 = <0| x [H,[x,H]] |0> / 2
energy_gaps = eigenvalues - eigenvalues[0]
trk_lhs = np.sum(energy_gaps * np.abs(x_eig[0, :])**2)

# Double commutator
comm1 = x_op @ H - H @ x_op
comm2 = comm1 @ x_op - x_op @ comm1
# <0| [x,[x,H]] |0>
trk_rhs = np.abs(U[:, 0])**2 @ comm2.diagonal() / 2

print(f"TRK LHS: {trk_lhs:.6f}")
print(f"TRK RHS: {trk_rhs:.6f}")
print(f"TRK ratio: {trk_lhs/trk_rhs:.6f}")

# FALSIFICATION CRITERION:
# If trk_lhs / trk_rhs != 1.0 (within tolerance), the sum-rule
# mechanism is NOT operating, and the isomorphism claim fails
# for this random Hamiltonian.
# The isomorphism HOLDS only when the TRK sum rule is satisfied,
# which requires x to be the canonical position conjugate to H's kinetic term.

assert abs(trk_lhs / trk_rhs - 1.0) < 1e-10, \
    "FALSIFIED: TRK sum rule violated — orthogonality does NOT force cancellation"

print("PASS: Orthogonality-forced sum rule confirmed. Isomorphism slot 'inv' is structurally sound.")
```

**Falsification logic:** If the Thomas-Reiche-Kuhn sum rule (a direct consequence of eigenstate orthogonality + canonical commutation relations) does not hold numerically, then the "orthogonality forces global cancellation" invariant is broken, and the isomorphism with the Haar-averaging mechanism collapses. The test uses a random symmetric Hamiltonian and checks whether the sum rule is an *algebraic identity* (it is, when `x` is canonically conjugate) or an *accident* (it isn't, for generic operators).

---

## CANDIDATE ANALOGY 2

### `HYP-RENORMALIZATION-COARSE-GRAINING-CROSSSTREAM-H2`

**Label:** Renormalization / Coarse-Graining Isomorphism — Quantum Field Sphere Decomposition ↔ Superradiance Rate Hierarchy ↔ Josephson RG Flow

**Streams:** `physics` (QFT entanglement) ↔ `physics` (many-body atomic optics) ↔ `physics` (superconducting circuits)

**Operator Card Alignment (all 5 slots):**

| Slot | ARXIV-2203.03505 (QFT → pseudo-spins) | ARXIV-2
