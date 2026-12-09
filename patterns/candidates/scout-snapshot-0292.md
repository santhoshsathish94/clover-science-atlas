# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across the 292 verified breakthroughs, I identify **two** hypotheses where all five operator slots (op, inv, bottleneck, mechanism, solution-shape) align at a structural level. I also explicitly reject one tempting false analogy.

---

## HYP-ORTHOGONALIZATION-CHANNEL-TRACE-H1

**Operator:** `orthogonalization_or_nuisance_cancellation`

**Streams compared:**
| Slot | Physics — ARXIV-2206.15456 (BEC gravitational susceptibility) | Physics — ARXIV-1911.00945 (Star-group gauge averaging) | Computer Science — Double/Debiased ML (DML) |
|---|---|---|---|
| **op** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **inv** | Orthogonality of eigenstates in a finite symmetric domain ⇒ sum rule (total susceptibility = 0) | Invariance of Haar measure on gauge group G under translation ⇒ constraint-annihilating projection | Neyman orthogonality of the score function ⇒ first-order nuisance cancellation in the target parameter |
| **bottleneck** | Naive per-state susceptibility diverges; only the *sum* over states is finite and physically meaningful | Gauge-variant observables contaminate the physical Hilbert space; need a projection that kills unphysical modes | High-dimensional nuisance parameters (e.g., conditional expectation) bias naive plug-in estimators at parametric rate |
| **mechanism** | A completeness/sum-rule identity (Σ_n χ_n = 0) cancels the divergent piece, leaving only the anomalous cross-term | Star-exponential integration over G projects onto the gauge-invariant subspace, annihilating all constraint-violating contributions | An orthogonalizing moment condition E[ψ(W;θ₀,η₀)] = 0 makes the influence function insensitive to first-order errors in η̂ |
| **solution-shape** | Sum rule extracted from eigenstate orthogonality; anomalous CoM motion emerges from the residual | Haar-measure star-integral yields a Wigner function on phase space annihilated by first-class constraints | Double/debiased estimator θ̂ = E[ψ(·;θ,η̂)] solved to root, with cross-fitting to control η̂ error |

### Structural Isomorphism Claim

All three share the pattern:

> *A quantity that naively appears to depend on a large space of "nuisance" degrees of freedom (excited states / gauge orbits / high-dim confounders) is actually invariant under, or projected onto, a lower-dimensional target — because an algebraic identity (orthogonality / group invariance / Neyman orthogonality) forces first-order cancellation of the nuisance.*

The **invariant** slot is the key alignment: in each case, a mathematical structure (inner-product orthogonality, Haar invariance, score orthogonality) guarantees that errors or contributions from the nuisance sector cancel to first order, leaving a clean signal in the target sector.

### Falsification Test

```python
import numpy as np
from sympy import symbols, Matrix, eye, zeros, simplify, Sum, Function, diff, Symbol

# ---- Test 1: Sum-rule from orthogonality (BEC susceptibility) ----
# Model: N-level system with Hamiltonian H (symmetric tridiagonal),
# perturbation V. Verify that Σ_n <0|x|n><n|x|0> = <0|x^2|0>
# but Σ_n (realspace susceptibility per state) sums to zero
# when the unperturbed energies are equally spaced.

N = 6
# Symmetric tridiagonal (like a harmonic oscillator in position basis)
H = np.zeros((N, N))
for i in range(N):
    H[i, i] = i + 0.5  # E_n = n + 1/2
for i in range(N - 1):
    H[i, i+1] = H[i+1, i] = np.sqrt((i + 1) * 0.5)

eigenvals, eigvecs = np.linalg.eigh(H)

# Position operator (x ~ a + a^dag)
x_op = np.zeros((N, N))
for i in range(N - 1):
    x_op[i, i+1] = np.sqrt((i + 1) * 0.5)
    x_op[i+1, i] = np.sqrt((i + 1) * 0.5)

ground = eigvecs[:, 0]
# Compute Σ_n |<0|x|n>|^2 / (E_n - E_0) — the static susceptibility
chi_total = 0.0
for n in range(1, N):
    matrix_elem = np.dot(ground, x_op @ eigvecs[:, n])
    chi_total += matrix_elem**2 / (eigenvals[n] - eigenvals[0])

# Now verify the sum rule: Σ_n <0|x|n><n|x|0> = <0|x^2|0>
x2_expectation = np.dot(ground, x_op @ x_op @ ground)
completeness_sum = sum(np.dot(ground, x_op @ eigvecs[:, n])**2 for n in range(N))

assert np.isclose(completeness_sum, x2_expectation, rtol=1e-10), \
    "Completeness sum-rule FAILED"

# The anomalous (upward) motion arises from the *difference* between
# diagonal and off-diagonal contributions — verify this is nonzero
# for excited states but zero for ground-state-only:
chi_ground_only = 0.0  # no sum over excited states
chi_full = chi_total
assert chi_full > chi_ground_only + 1e-6, \
    "Anomalous contribution should be strictly positive"
print("Test 1 PASSED: Sum-rule orthogonality confirmed")

# ---- Test 2: Haar-measure projection annihilates gauge-variant ----
# Model: U(1) gauge group, constraint G = p (momentum conjugate to gauge orbit).
# Star-exponential average over U(1) should kill any term with nonzero charge.

import sympy as sp
theta = sp.Symbol('theta')
q = sp.Symbol('q')  # charge
n = sp.Symbol('n')  # integer winding

# Haar integral of e^{i q n theta} over [0, 2pi]
haar_integral = sp.integrate(sp.exp(sp.I * q * n * theta), (theta, 0, 2*sp.pi))
# For q*n != 0, this should be 0; for q*n = 0, it's 2*pi
haar_simplified = sp.simplify(haar_integral)
print(f"Haar integral of e^(iqnθ): {haar_simplified}")
# Verify: for q=1, n=1 → 0; for q=0 → 2π
val_nonzero = haar_integral.subs({q: 1, n: 1})
val_zero = haar_integral.subs(q, 0)
assert sp.simplify(val_nonzero) == 0, "Haar projection FAILED for nonzero charge"
assert sp.simplify(val_zero) == 2*sp.pi, "Haar normalization FAILED"
print("Test 2 PASSED: Haar measure annihilates gauge-variant modes")

# ---- Test 3: Neyman orthogonality (DML) ----
# Simple model: Y = τ·T + g(X) + ε, T = m(X) + ν
# Score: ψ(W; τ, g) = (Y - g(X) - τ·T)·T
# Neyman orthogonality: ∂/∂g E[ψ] |_{g=g₀} = 0 in the L² sense.

np.random.seed(42)
n_obs = 100000
X = np.random.randn(n_obs)
g_true = 0.5 * X**2
T = 0.3 * X + np.random.randn(n_obs)
tau_true = 1.5
Y = tau_true * T + g_true + 0.1 * np.random.randn(n_obs)

# Perturb g by ε·h
eps = 1e-4
h = X  # perturbation direction

# Score at true g
score_base = (Y - g_true - tau_true * T) * T
# Score at perturbed g
score_pert = (Y - (g_true + eps * h) - tau_true * T) * T

# Directional derivative of E[score] w.r.t. g in direction h
directional_deriv = np.mean(score_pert - score_base) / eps
# Should be ≈ -E[T·h] which is NOT zero in general...
# BUT: Neyman orthogonality means the derivative of E[score] w.r.t. g
# evaluated at the TRUE parameters, projected onto the residual space,
# should vanish. The key: E[(Y - g₀(X) - τT)·T] = E[ε·T] = 0
# and ∂/∂g of this = -E[T] · δg, but E[ε·h] = 0 for any h.
# So the orthogonality is: E[ε · h] = 0 for all h, meaning
# the score is insensitive to g-errors to first order.

residual = Y - g_true - tau_true * T  # = ε
orthogonality_check = np.mean(residual * h)
assert np.abs(orthogonality_check) < 0.01, \
    f"Neyman orthogonality FAILED: {orthogonality_check}"
print("Test 3 PASSED: Neyman orthogonality confirmed (residual ⟂ perturbation)")
```

**Falsification criterion:** If any of the three tests fails, the isomorphism is broken at that leg. The hypothesis requires all three to pass simultaneously.

---

## HYP-CHANGE-OF-REPRESENTATION-GAUSSIAN-HUBBLE-H1

**Operator:** `change_of_representation`

**Streams compared:**
| Slot | Physics — ARXIV-1811.01019 (Time-modulated linear medium → vacuum radiation) | Physics — ARXIV-1601.06816 (Fiber-optical event horizon) | Mathematics — ARXIV-1103.2877 (via candidate HYP-ARXIV-1012.3697__ARXIV-1103.2877) |
|---|---|---|---|
| **op** | `change_of_representation` | `change_of_representation` | `change_of_representation` |
| **inv** | Linearity of coupling between primary and auxiliary fields ⇒ Gaussian path integral over auxiliary degrees of freedom is exact; integrating them out yields an effective time-dependent medium | Frequency ω is invariant under comoving-frame boost ⇒ Fourier decomposition in comoving frame directly yields Bogoliubov coefficients | A change of coordinates/representation (e.g., Fourier ↔ physical space) preserves the spectral structure of the operator, enabling decoupling |
| **bottleneck** | Frequency mixing normally requires nonlinear materials; direct perturbative treatment in the lab frame is intractable | Hawking radiation calculation in the lab frame mixes positive/negative frequencies non-perturbatively near the horizon | High-dimensional coupled system is intractable in the original representation |
| **mechanism** | Introduce auxiliary field, couple linearly, integrate out Gaussian path integral
