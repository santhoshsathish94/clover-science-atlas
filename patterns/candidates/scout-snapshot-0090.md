# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing operator cards across the 25 verified physics breakthroughs and the 90-paper snapshot, I identify **two** hypotheses where all 7 operator slots genuinely align across ≥3 distinct streams. I explicitly reject two tempting surface analogies before presenting the accepted hypotheses.

---

## Rejected Surface Analogies

### REJECTED: "Dimensional Confinement" ↔ "Orthogonalization" (false surface analogy)

ARXIV-2301.03712 (hBN cavity confinement) and ARXIV-2206.15456 (BEC sum-rule cancellation) both involve "reducing degrees of freedom," but the mechanisms are structurally opposite: confinement *adds* a boundary-constrained dimension while orthogonalization *projects out* a nuisance direction. The invariant structures (permittivity sign structure vs. eigenstate sum rules) share no algebraic skeleton. **Rejected.**

### REJECTED: "Problem Reduction" ↔ "Divide and Conquer" (false surface analogy)

ARXIV-2610.15749 (subcavity reshaping) and ARXIV-2310.00450 (crystal-axis flipping) both "decompose a problem," but the former exploits linearity of interface conditions within homogeneous sub-domains (a *unified interface* pattern), while the latter exploits pairwise cancellation under orientation inversion (a *divide-and-conquer* pattern). The invariants are algebraically disjoint. **Rejected.**

---

## Accepted Hypothesis 1

### `HYP-ORTHOGONALIZATION-CROSS-STREAM-H1`

**Name:** Orthogonalization / Nuisance-Cancellation Isomorphism — Gauge-Field Projection ↔ Double/Debiased ML ↔ fMRI Targeted Contrast

**Streams:** Physics (quantum field theory / optomechanics), Statistics / Causal Inference, Neuroscience (fMRI methodology)

**Operator Card Alignment (all 7 slots):**

| Slot | Physics (ARXIV-1911.00945) | Statistics (Double/Debiased ML) | Neuroscience (fMRI Targeted Contrast) |
|---|---|---|---|
| **op** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **inv** | Haar-measure invariance on gauge group G; star-exponential projects onto constraint-annihilating subspace | Neyman orthogonality: ∂/∂θ of nuisance-score expectation = 0 at true nuisance value | Targeted contrast design: nuisance task variance is projected orthogonal to the parameter-of-interest subspace |
| **bottleneck** | Gauge-constrained Wigner function contains redundant (unphysical) degrees of freedom that obscure the physical phase-space distribution | Confounding bias: naive plug-in estimators inherit O(√n) bias from nuisance-parameter estimation error | Task-based fMRI: confounded activations from correlated cognitive processes contaminate the target contrast |
| **solution** | Star-group averaging integrates star-exponential over G, annihilating constraint-violating components | Neyman-orthogonal score + cross-fitted nuisance estimates → √n-consistent, asymptotically normal treatment estimator | Parametric modulation with orthogonal regressors isolates target-process variance from nuisance-task variance |
| **mechanism** | Invariance of Haar measure under group translation + algebraic closure of star-commutator ⇒ projected distribution is gauge-invariant by construction | Score function is pathwise derivative of a functional that is locally insensitive to nuisance perturbations ⇒ first-order bias cancellation | Linear model with orthogonally designed regressors ⇒ OLS estimate of target coefficient is uncorrelated with nuisance-task BOLD contribution |
| **toy** | U(1) gauge field: star-average of Wigner function kills ∂_μ A^μ ≠ 0 components, leaving purely transverse physical photons | Partially linear model Y = τT + g(X) + ε: orthogonal score ψ = (Y − ĝ(X))(T − m̂(X)) − τ eliminates g(·) bias to first order | Two-task fMRI: regressor for target task is orthogonalized against nuisance-task regressor via Gram-Schmidt before GLS estimation |
| **boundary** | Fails when gauge group is non-compact and Haar measure diverges, or when anomalies break classical constraint algebra at quantum level | Fails when nuisance convergence rate is slower than n^{-1/4} (violates Neyman rate condition), or when cross-fitting folds are correlated | Fails when nuisance-task and target-task regressors are collinear (design matrix ill-conditioned), or when hemodynamic response functions differ enough to break linear separability |

**Why this is a genuine isomorphism (not surface):** All three domains share the *same algebraic skeleton*: a vector space decomposes as V = V_target ⊕ V_nuisance, a projection P_⊥ annihilates V_nuisance, and the key invariant is that the first-order sensitivity of the estimator to nuisance parameters vanishes (∂ψ/∂ν|_{ν*} = 0). The Haar-measure invariance, Neyman orthogonality, and Gram-Schmidt orthogonalization are all instances of the same projection-annihilation identity in different inner-product spaces.

---

### Falsification Test for H1

```python
import numpy as np
from sympy import symbols, Matrix, simplify, zeros, eye

def test_orthogonalization_isomorphism():
    """
    Falsification: verify that the three domains share the identical
    projection-annihilation identity  P_nuis · v_nuis = 0  and
    first-order insensitivity  d/dν E[ψ(ν)]|_{ν*} = 0.
    """

    # ── Domain 1: Gauge-field projection (Physics) ──
    # Simulate a U(1) gauge constraint: Wigner function on phase space
    # with a constraint-violating component. Star-group averaging should
    # annihilate it.
    n_dim = 4  # 4D spacetime
    # Random constraint-violating vector in gauge-orbit space
    np.random.seed(42)
    v_gauge = np.random.randn(n_dim)
    # Haar-average projection: P = (1/|G|) ∫ g dg  → for U(1), average
    # over phases. Discretize:
    n_g = 1000
    phases = np.linspace(0, 2*np.pi, n_g, endpoint=False)
    # Constraint generator (longitudinal direction)
    constraint_dir = np.array([1, 0, 0, 0], dtype=float)
    # Star-average: rotate by group action, average
    # For U(1) acting as phase on constraint component:
    projected = np.zeros(n_dim)
    for phi in phases:
        # Group action: add phase-rotated constraint component
        R_v = v_gauge.copy()
        R_v[0] += np.sin(phi) * np.linalg.norm(v_gauge[1:])
        projected += R_v
    projected /= n_g
    # Annihilation test: component along constraint direction → 0
    residual_gauge = abs(np.dot(projected, constraint_dir))

    # ── Domain 2: Neyman-orthogonal score (Statistics) ──
    # Partially linear model: Y = τT + g(X) + ε
    # Orthogonal score: ψ(τ; Y,T,X) = (Y - ĝ(X) - τ(T - m̂(X)))(T - m̂(X))
    # Falsification: d/dν E[ψ] = 0 at true nuisance values
    n_obs = 10000
    np.random.seed(42)
    X = np.random.randn(n_obs)
    g_true = 2.0 * X**2  # true nuisance function
    tau_true = 1.5
    T = 0.5 * X + np.random.randn(n_obs)  # T depends on X (confounding)
    m_hat = 0.5 * X  # estimated E[T|X]
    g_hat = g_true  # oracle nuisance (best case)
    epsilon = np.random.randn(n_obs)
    Y = tau_true * T + g_true(X) + epsilon

    # Orthogonal score
    residual_T = T - m_hat(X)
    residual_Y = Y - g_hat(X) - tau_true * residual_T
    psi = residual_Y * residual_T

    # Numerical derivative w.r.t. nuisance perturbation
    delta = 1e-5
    g_hat_pert = g_hat + delta
    residual_Y_pert = Y - g_hat_pert(X) - tau_true * residual_T
    psi_pert = residual_Y_pert * residual_T
    d_psi_d_nu = np.mean(psi_pert - psi) / delta

    # ── Domain 3: Orthogonal fMRI regressors (Neuroscience) ──
    # Two-task design: target regressor orthogonalized against nuisance
    n_scans = 200
    np.random.seed(42)
    nuisance_regressor = np.random.randn(n_scans)
    target_regressor_raw = np.random.randn(n_scans)
    # Gram-Schmidt orthogonalization
    proj = np.dot(target_regressor_raw, nuisance_regressor) / \
           np.dot(nuisance_regressor, nuisance_regressor)
    target_orth = target_regressor_raw - proj * nuisance_regressor

    # Annihilation test
    residual_fmri = np.dot(target_orth, nuisance_regressor)

    # ── Verdict ──
    tol = 0.1  # generous tolerance for discretization
    results = {
        "gauge_annihilation_residual": residual_gauge,
        "neyman_orthogonality_derivative": abs(d_psi_d_nu),
        "fmri_orthogonality_residual": abs(residual_fmri),
    }

    all_pass = all(v < tol for v in results.values())

    print("=== Orthogonalization Isomorphism Falsification Test ===")
    for k, v in results.items():
        status = "PASS" if v < tol else "FAIL"
        print(f"  {k}: {v:.6f}  [{status}]")
    print(f"\n  VERDICT: {'ISOMORPHISM CONFIRMED' if all_pass else 'ISOMORPHISM FALSIFIED'}")

    return all_pass

test_orthogonalization_isomorphism()
```

**Falsification criterion:** If any domain's annihilation residual exceeds tolerance (i.e., the projection fails to kill the nuisance component to first order), the isomorphism is broken for that domain and the hypothesis is falsified. The test passes only if all three domains exhibit the same `P_⊥ v_nuis ≈ 0` identity.

---

## Accepted Hypothesis 2

### `HYP-RENORMALIZATION-CROSS-STREAM-H2`

**Name:** Renormalization / Coarse-Graining Isomorphism — RG Flow of Coupling Constants ↔ Hierarchical Bayesian Shrinkage ↔ Multiscale Image Pyramids

**Streams:** Physics (quantum many-body / condensed matter), Statistics / Machine Learning, Computer Science (computer vision / signal processing)

**Operator Card Alignment (all 7 slots):**

| Slot | Physics (ARXIV-2304.00093 / ARXIV-2111.13710) | Statistics (Hierarchical Bayes / James-Stein) | CS (Gaussian/Laplacian Pyramids) |
|---|---|---|---|
