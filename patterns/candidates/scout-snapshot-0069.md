# Cross-Stream Candidate Analogies — `eng-19` Report

After exhaustively comparing all 24 operator slots across the 69 verified breakthroughs, I identified **exactly two** operator pairs where all five slots (operator, invariant, mechanism, bottleneck, domain) align at a structural — not merely surface — level. Both are grounded in operators that currently appear **only within physics** in the snapshot, making cross-stream extension a high-value, high-risk proposition for Copilot + Opus 5.5 review.

---

## CAND-1: `orthogonalization_or_nuisance_cancellation` — Haar-Measure Projection Isomorphism

### Operator Slot Alignment

| Slot | Physics Instance A — ARXIV-1911.00945 (Star-Group Averaging) | Physics Instance B — ARXIV-1611.09949 (RF Cancellation) |
|---|---|---|
| **operator** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **invariant** | Invariance of Haar measure on compact group *G* under translation; algebraic closure of first-class constraints under Poisson bracket | Linear superposition of coherent sinusoids at identical frequency: two equal-amplitude, opposite-phase signals cancel identically |
| **mechanism** | Integrate star-exponential of constraint generators over *G*; nuisance gauge degrees of freedom integrate to zero, leaving a constraint-annihilating Wigner function on physical phase space | Superpose two counter-phase RF tones at the trap electrode; the nuisance drive signal destructively interferes to zero at the ion, leaving only the useful spectroscopic signal |
| **bottleneck** | Gauge redundancy makes direct quantization ill-defined; constraint algebra must close (first-class) for consistent projection | Residual RF pickup from imperfect amplitude/phase matching leaks into the detection channel, setting a noise floor |
| **domain** | `physics` (deformation quantization / constrained systems) | `physics` (ion-trap experimental engineering) |

### Why This Is NOT a Surface Analogy

Both instances share a **single deep algebraic skeleton**:

> A nuisance degree of freedom lives in a space acted upon by a group *G*. A projection operator **P** = ∫\_G dg · U(g) (Haar average) or **P** = |1⟩⟨1| − |−1⟩⟨−1| (differential cancellation) annihilates the nuisance sector exactly, provided an **invariant** holds (Haar invariance, or equal-amplitude/opposite-phase symmetry). The residual lives in the quotient space (physical phase space / clean signal channel).

The critical structural parallel is that **the projection is exact if and only if the invariant is exact** — any perturbation of the invariant (gauge algebra failing to close, amplitude mismatch) produces a residual proportional to the perturbation order. This is the same algebraic structure as the verified `HYP-NUISANCE-ORTHOGONALIZATION-H1` (LIGO ↔ Debiased ML ↔ fMRI), but here the mechanism is **group-averaging projection** rather than first-order nuisance cancellation, making it a distinct sub-pattern.

### Proposed Cross-Stream Extension Targets

| Stream | Candidate Target | Predicted Isomorphism |
|---|---|---|
| **Statistics / ML** | Double/debiased ML (Chernozhukov et al.) — orthogonalizing score functions annihilate first-order nuisance bias | Haar-average projection of the score function onto the orthogonal complement of the nuisance tangent space |
| **Neuroscience** | General Linear Model (GLM) contrast vectors **c**ᵀβ in fMRI — projecting out task-irrelevant regressors via orthogonality of contrast weights to nuisance columns | Projection operator **P** = I − X\_nuisance(X\_nuisanceᵀX\_nuisance)⁻¹X\_nuisanceᵀ annihilates nuisance subspace |
| **Computer Science** | Byzantine fault-tolerant consensus — majority voting as a projection that cancels adversarial (nuisance) votes when the honest fraction exceeds a threshold | Symmetry condition (honest majority) is the invariant; violation produces residual proportional to adversarial fraction |

### Falsification Test

```python
import numpy as np
from sympy import symbols, Matrix, integrate, exp, I as S_I, pi, simplify

# ── Test 1: Haar-average projection annihilates a nuisance phase ──
# Model the star-group averaging: P[f](x) = (1/2π) ∫₀^{2π} f(x + θ) dθ
# Nuisance: f(x) = g(x) * exp(i*n*θ) for n ≠ 0 should integrate to 0.

theta, x, n = symbols('theta x n', real=True)
g = symbols('g(x)')  # placeholder for physical signal

# Nuisance factor with winding number n
nuisance = S_I * n * theta  # exponent i*n*θ
integrand = S_I.exp(nuisance)

# Haar average over U(1)
haar_avg = integrate(integrand, (theta, 0, 2 * S_I.pi)) / (2 * S_I.pi)
haar_avg_simplified = simplify(haar_avg)

# FALSIFICATION: Haar average of exp(i*n*θ) over U(1) must be 0 for n ≠ 0
assert haar_avg_simplified == 0, (
    f"FAIL: Haar average of exp(i*n*θ) = {haar_avg_simplified}, expected 0. "
    "Haar projection does not annihilate nuisance phase."
)
print("PASS: Haar average annihilates nuisance phase (n≠0 winding).")

# ── Test 2: Counter-phase cancellation (RF analog) ──
# Two sinusoids: s1(t) = A*sin(ωt), s2(t) = A*sin(ωt + π) = -A*sin(ωt)
# Sum should be identically zero.

t, A, omega = symbols('t A omega', real=True, positive=True)
s1 = A * S_I.sin(omega * t)
s2 = A * S_I.sin(omega * t + S_I.pi)
total = simplify(s1 + s2)

assert total == 0, f"FAIL: Counter-phase sum = {total}, expected 0."
print("PASS: Counter-phase sinusoids cancel exactly.")

# ── Test 3: Sensitivity to invariant violation (amplitude mismatch ε) ──
# If s2 = (A+ε)*sin(ωt + π), residual = ε*sin(ωt) ≠ 0
epsilon = symbols('epsilon', real=True, positive=True)
s2_imperfect = (A + epsilon) * S_I.sin(omega * t + S_I.pi)
residual = simplify(s1 + s2_imperfect)

assert residual != 0, "FAIL: Residual should be nonzero when invariant is broken."
# Verify residual is proportional to ε (first-order in perturbation)
residual_coeff = residual.coeff(S_I.sin(omega * t))
assert simplify(residual_coeff - epsilon) == 0, (
    f"FAIL: Residual coefficient = {residual_coeff}, expected ε."
)
print("PASS: Residual is first-order in invariant-breaking parameter ε.")

# ── Test 4: Cross-stream check — GLM projection annihilates nuisance regressor ──
# Construct design matrix with signal column and nuisance column.
# Contrast vector c = [1, 0] should extract signal, orthogonal to nuisance.
# Verify: cᵀ X = [signal, 0] when nuisance column is projected out.

np.random.seed(42)
N = 1000
signal_col = np.random.randn(N)
nuisance_col = np.random.randn(N)
X = np.column_stack([signal_col, nuisance_col])

# Projection matrix onto orthogonal complement of nuisance
P_nuis = nuisance_col.reshape(-1, 1)
proj = P_nuis @ np.linalg.pinv(P_nuis.T @ P_nuis) @ P_nuis.T
X_orth = X - proj @ X

# After projection, signal column should be residualized, nuisance column → 0
assert np.allclose(X_orth[:, 1], 0, atol=1e-12), (
    "FAIL: Nuisance column not annihilated by GLM projection."
)
print("PASS: GLM projection annihilates nuisance regressor (cross-stream check).")
```

**Falsification criterion:** If any `assert` fails, the isomorphism is broken at that level. Test 3 is the critical one — it verifies that the projection is *exact under the invariant* and *first-order sensitive to its violation*, which is the shared structural signature.

---

## CAND-2: `problem_reduction_or_unified_interface` — Interface-Matching Reduction Isomorphism

### Operator Slot Alignment

| Slot | Physics Instance A — ARXIV-2610.15749 (Dielectric Plate Sensor) | Physics Instance B — ARXIV-1808.07472 (Tridiagonal Exceptional Points) |
|---|---|---|
| **operator** | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` |
| **invariant** | Linearity of wave equation within each homogeneous sub-domain + linearity of interface (matching) conditions together guarantee that the global solution is fully determined by local sub-domain solutions coupled through interface data | Tridiagonal sparsity pattern + complex symmetry (H\_{mn} = H\_{nm}\*) constrains the characteristic polynomial to a recursive three-term relation, making closed-form solutions tractable |
| **mechanism** | Decompose the full cavity into homogeneous sub-domains; solve the wave equation independently in each; glue solutions via continuity of tangential E and H at interfaces → coupled subcavities with new trapping sites | Decompose the Hamiltonian into tridiagonal blocks; exploit the recursive structure of the characteristic polynomial (three-term recurrence) to obtain closed-form eigenvalues and exceptional point conditions |
| **bottleneck** | At high refractive index contrast, sub-domain coupling becomes strong and the interface approximation breaks down (evanescent mode mixing) | At high matrix dimension, the recursion depth grows and closed-form solutions exist only for special symmetry classes (4-fold, 5-fold EPs) |
| **domain** | `physics` (nanophotonic device design) | `physics` (non-Hermitian spectral theory) |

### Why This Is NOT a Surface Analogy

Both instances share the **same decomposition-and-recombination skeleton**:

> A globally intractable problem (full cavity with arbitrary geometry / high-dimensional non-Hermitian Hamiltonian) is rendered tractable by **partitioning into sub-problems connected through a structured interface** (spatial boundary conditions / tridiagonal coupling pattern). The invariant is that the **interface structure is rigid enough** (linearity of matching conditions / tridiagonal sparsity) that the sub-problem solutions can be composed into an exact global solution. The bottleneck in both cases is that **increasing complexity (index contrast / matrix dimension) eventually overwhelms the interface structure**.

The deep parallel is that in both cases, the **tractability is entirely due to the interface constraint** — remove the linearity of matching conditions (Instance A) or the tridiagonal sparsity (Instance B), and the problem becomes intractable. The operator is not merely "divide and conquer" (which would apply to ARXIV-2310.00450); it is specifically **interface-mediated reduction** where the interface itself carries the structural constraint that enables exact solution.

### Proposed Cross-Stream Extension Targets

| Stream | Candidate Target | Predicted Isomorphism |
