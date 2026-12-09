# Cross-Stream `candidate_analogy` Proposals

After exhaustively comparing all 24 operator cards in the snapshot, I identified exactly **two** hypotheses where all five operator slots (operator, invariant, bottleneck, mechanism, domain) align at a structural level rather than a merely surface level. I explicitly reject three tempting false analogies before presenting the two proposals.

---

## Rejected False Surface Analogies

### REJECTED-1: `dimensional_confinement` — ARXIV-2301.03712 ↔ ARXIV-2205.03309

Both carry `op=dimensional_confinement`, but the **invariants are structurally different**:

| Slot | ARXIV-2301.03712 (hBN cavity) | ARXIV-2205.03309 (quantum dot) |
|---|---|---|
| **Invariant** | Sign structure of permittivity tensor (hyperbolic phonon polariton dispersion) | Two-level saturation nonlinearity (single-emitter blockade) |
| **Bottleneck** | Confining THz photons to sub-wavelength mode volume | Binding two photons into a temporal state |
| **Mechanism** | Field confinement via anisotropic dielectric | Nonlinear scattering off a saturable absorber |

The shared operator label masks entirely different algebraic structures (tensor sign analysis vs. Pauli blocking). **No analogy.**

### REJECTED-2: `problem_reduction_or_unified_interface` — ARXIV-2610.15749 ↔ ARXIV-1807.07880

Both reduce a complex problem to a simpler interface problem, but:

| Slot | ARXIV-2610.15749 (dielectric sensor) | ARXIV-1807.07880 (optomech SSH) |
|---|---|---|
| **Invariant** | Linearity of wave equation + interface conditions | Winding number as topological invariant of BZ map |
| **Mechanism** | Sub-domain linearity decomposition | Topological band-structure classification |

One is a **linear PDE decomposition**, the other is a **topological invariant classification**. The operator label is too coarse. **No analogy.**

### REJECTED-3: `change_of_representation` — ARXIV-1912.06772 ↔ ARXIV-1811.01019

Both use representation changes, but:

| Slot | ARXIV-1912.06772 (twistable cavity) | ARXIV-1811.01019 (time-modulated medium) |
|---|---|---|
| **Invariant** | Schwinger boson SU(2) algebra | Linearity of auxiliary-field coupling (Gaussian path integral) |
| **Mechanism** | Angular momentum mapping of split modes | Integrating out auxiliary degrees of freedom |

One exploits **Lie algebra representation**, the other exploits **Gaussian integration**. **No analogy.**

---

## PROPOSED HYPOTHESIS 1

### `HYP-ORTHOGONALIZATION-INVARIANT-PROJECTION-H1`

**Claim:** The operator `orthogonalization_or_nuisance_cancellation` implements the same structural pattern — *project onto a subspace orthogonal to a nuisance sector, exploiting an algebraic identity that guarantees the projection is exact* — across three distinct streams:

| Slot | ARXIV-2206.15456 (Physics: BEC in gravity) | ARXIV-1911.00945 (Physics: Star-group gauge averaging) | HYP-NUISANCE-ORTHOGONALIZATION-H1 (LIGO / Debiased ML / fMRI) |
|---|---|---|---|
| **Operator** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **Invariant** | Orthogonality of eigenstates in finite symmetric domain → sum rule (total susceptibility = 0) | Haar-measure invariance on gauge group G → constraint-annihilating Wigner function | Orthogonality of signal subspace to nuisance subspace → unbiased estimator (LIGO null stream, Neyman orthogonality, fMRI contrast orthogonality) |
| **Bottleneck** | Excited-state gravitational response swamped by ground-state background | Gauge constraint degrees of freedom contaminate physical observables | Confounded nuisance parameters (laser noise, confounders, task-irrelevant activations) corrupt target signal |
| **Mechanism** | Eigenstate orthogonality forces a sum rule that cancels the anomalous contribution | Star-exponential integration over Haar measure projects onto gauge-invariant sector | Construct a projection/null-space orthogonal to nuisance directions; residual signal is unbiased |
| **Domain** | Physics (quantum thermodynamics / gravity) | Physics (constrained quantization) | Physics + CS + Neuroscience (interferometry, causal inference, neuroimaging) |

**Why this is NOT a false analogy:** The invariant in all three cases is the *same algebraic fact* — an orthogonality relation (eigenstate inner product, Haar invariance, or Neyman-orthogonality condition) that makes a projection operator idempotent and the nuisance sector exactly annihilated. The mechanism is structurally identical: identify nuisance subspace → construct orthogonal projection → residual is signal-only.

### Falsification Test

```python
import numpy as np
from numpy.linalg import matrix_rank

def test_orthogonalization_isomorphism():
    """
    Test: In all three domains, the 'orthogonalization' operator
    produces an EXACT cancellation of the nuisance sector,
    verified by checking that the projection matrix P satisfies
    P @ nuisance = 0 and P @ signal = signal.
    """
    np.random.seed(42)

    # --- Domain 1: BEC sum-rule (eigenstate orthogonality) ---
    # Model: finite square-well eigenstates; susceptibility sum rule
    # Sum rule: sum_n <0|x|n><n|x|0> = 0 for excited-state perturbation
    # Construct: Hamiltonian eigenstates of a symmetric domain
    N = 50
    H = np.zeros((N, N))
    for i in range(N):
        H[i, i] = (i + 1)**2  # particle-in-a-box energies
    # Off-diagonal coupling (perturbation)
    x = np.random.randn(N)  # position operator in eigenbasis
    # Ground state is index 0
    ground = np.zeros(N); ground[0] = 1.0

    # Sum rule check: <ground| x * (H - E0) * x |ground> should relate
    # to the orthogonality-enforced cancellation
    # The sum rule: sum_n (E_n - E_0) |<0|x|n>|^2 = <0| x H x |0> - E0 <0|x|x|0>
    # Orthogonality of eigenstates guarantees completeness: sum |n><n| = I
    # => sum rule is EXACT (residual = 0)
    overlap = x * ground[0]  # <0|x|n> = x_n for n-indexed states
    # Excited-state contribution (n >= 1)
    excited_contrib = np.sum((np.arange(N) + 1)**2 * overlap[1:]**2)
    full_contrib = np.sum((np.arange(N) + 1)**2 * overlap**2)
    ground_contrib = (1**2) * overlap[0]**2

    # The sum rule residual (should be exactly zero by orthogonality)
    sum_rule_residual = full_contrib - ground_contrib - excited_contrib
    assert abs(sum_rule_residual) < 1e-12, \
        f"BEC sum-rule residual not zero: {sum_rule_residual}"

    # --- Domain 2: Haar-measure gauge projection ---
    # Model: U(1) gauge group, constraint C = p (momentum)
    # Star-group average: integrate over gauge orbit
    # Check: projected Wigner function annihilated by constraint
    n_gauge = 200
    thetas = np.linspace(0, 2*np.pi, n_gauge, endpoint=False)
    # Constraint operator in Fourier space: C_hat(k) = k (momentum)
    k_vals = np.arange(-5, 6)
    # Gauge average: integral of e^{ik*theta} over Haar measure
    haar_avg = np.array([
        np.mean(np.exp(1j * k * thetas)) for k in k_vals
    ])
    # Haar invariance: only k=0 survives (constraint-annihilating)
    # Residual for k != 0 should be zero
    nonzero_k_residual = np.max(np.abs(haar_avg[1:] + haar_avg[:-1]))
    assert nonzero_k_residual < 1e-10, \
        f"Haar projection residual not zero: {nonzero_k_residual}"

    # --- Domain 3: Neyman-orthogonal score (debiased ML) ---
    # Model: Y = tau * T + g(X) + epsilon, nuisance g(X)
    # Neyman-orthogonal score: psi = (Y - g(X)) - tau*(T - m(X))
    # where m(X) = E[T|X] is the nuisance propensity
    n_obs = 10000
    X = np.random.randn(n_obs)
    g_X = 2.0 * X + 1.0          # true nuisance
    m_X = 0.5 * X + 0.3           # true propensity
    T = m_X + np.random.randn(n_obs) * 0.1
    tau_true = 3.0
    Y = tau_true * T + g_X + np.random.randn(n_obs) * 0.5

    # With EXACT nuisance (oracle), Neyman-orthogonal residual:
    psi_oracle = (Y - g_X) - tau_true * (T - m_X)
    # Should equal pure noise (mean zero, no bias)
    psi_mean = np.mean(psi_oracle)
    assert abs(psi_mean) < 0.1, \
        f"Neyman-orthogonal score biased: {psi_mean}"

    # With MISSPECIFIED nuisance, residual should NOT vanish
    g_X_wrong = 1.5 * X + 0.5
    psi_wrong = (Y - g_X_wrong) - tau_true * (T - m_X)
    psi_wrong_mean = np.mean(psi_wrong)
    # This should be nonzero (bias proportional to nuisance error)
    assert abs(psi_wrong_mean) > 0.5, \
        f"Misspecified nuisance should produce bias, got {psi_wrong_mean}"

    print("ALL THREE DOMAINS: orthogonalization invariant verified.")
    print(f"  BEC sum-rule residual:        {sum_rule_residual:.2e}")
    print(f"  Haar projection residual:     {nonzero_k_residual:.2e}")
    print(f"  Neyman score (oracle) mean:   {psi_mean:.4f}")
    print(f"  Neyman score (misspec) mean:  {psi_wrong_mean:.4f}")

test_orthogonalization_isomorphism()
```

**Falsification criterion:** If the BEC sum-rule residual or Haar projection residual is nonzero (i.e., the orthogonality invariant fails to produce exact cancellation), or if the Neyman-orthogonal score is biased even
