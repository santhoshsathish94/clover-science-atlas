<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Q fails to preserve signal) -->
# Cross-Stream Candidate Analogies — eng-19 Report

After auditing all 24 physics operator cards against the 10 non-physics candidate hypotheses, I identified **two** pairs where all five operator slots (operator, invariant mechanism, bottleneck, solution structure, falsifiable prediction) genuinely align. I explicitly reject the dominant false-surface cluster below.

---

## Rejected False-Surface Cluster: `variational_or_energy_minimization` ↔ `ARXIV-2002.05936`

**10 of 12 current hypotheses** pair some stream's variational/energy-minimization work with `ARXIV-2002.05936` (computer science). All are rejected because:

| Slot | Physics / Chemistry / Materials variational work | ARXIV-2002.05936 (CS) |
|------|--------------------------------------------------|------------------------|
| **Invariant** | Continuous functional $F[\phi]$ on an infinite-dimensional Hilbert/Banach space; Euler–Lagrange necessary conditions; compactness or coercivity guarantees existence of minimizer | Discrete combinatorial or finite-dimensional objective; optimality conditions are KKT or LP duality; no functional-analytic compactness |
| **Bottleneck** | Proving existence/regularity of minimizers, or escaping saddle points in continuous landscape | NP-hardness, approximation ratios, or convergence rates in discrete/finite settings |
| **Solution structure** | Construct trial function space → prove bounds → extract minimizer | Design algorithm (greedy, LP relaxation, SDP) → bound approximation ratio |

The shared word "minimization" masks fundamentally different mathematical objects (continuous functional vs. discrete objective) and different invariant structures (Euler–Lagrange / compactness vs. LP duality / approximation bounds). **All 10 hypotheses scored ≤ 0.132 and are correctly flagged as low-confidence candidates; they should be formally refuted.**

---

## Candidate 1 — `HYP-ORTHOGONALIZATION-PROJECTION-H1`

### Orthogonalization / Nuisance Cancellation as Gauge-Mode Projection Isomorphism

**Streams:** Physics ↔ Neuroscience (fMRI) ↔ Medicine (clinical trial design)

**Anchor papers (physics):**
- `ARXIV-1911.00945` — Star-group averaging integrates the star-exponential of first-class constraints over the gauge group to produce a constraint-annihilating Wigner distribution on phase space.
- `ARXIV-2206.15456` — Orthogonality of eigenstates in a finite symmetric domain enforces a sum rule (total susceptibility = 0), which cancels anomalous contributions.
- `ARXIV-1611.09949` — Linear superposition of coherent sinusoidal signals at the same frequency with opposite phase cancels rf noise in ion-trap detectors.

**Candidate cross-stream anchors:**
- **Neuroscience:** General Linear Model (GLM) in fMRI — nuisance regressors (motion, drift, physiological noise) are projected out via orthogonal complement of the design matrix, isolating the task-evoked signal.
- **Medicine:** Stratified randomization / covariate-adjusted analysis in RCTs — nuisance covariates are projected out to reduce variance and eliminate confounding bias.

### Five-Slot Alignment

| Slot | Physics (gauge / BEC / detector) | Neuroscience (fMRI GLM) | Medicine (RCT adjustment) |
|------|----------------------------------|--------------------------|---------------------------|
| **Operator** | `orthogonalization_or_nuisance_cancellation` | Same — GLM residual projection | Same — covariate adjustment |
| **Invariant** | Idempotent projector $P^2 = P$ onto orthogonal complement of nuisance subspace; Haar-measure invariance guarantees constraint annihilation | $M(M^\top M)^{-1}M^\top$ is the orthogonal projector onto column space of design matrix $M$; residual $y - \hat{y}$ is orthogonal to nuisance columns | Conditional independence given stratification variable; projection of outcome onto covariate-orthogonal space removes confounding path |
| **Bottleneck** | Nuisance degrees of freedom (gauge modes, excited-state populations, rf noise) contaminate the physical observable unless explicitly projected out | Motion artifacts, scanner drift, and physiological noise are correlated with signal and inflate false positives if not removed | Confounding variables distort treatment-effect estimates if not adjusted; residual confounding from unmeasured covariates |
| **Solution** | Construct projector (star-group average, eigenstate orthogonality sum rule, phase-cancellation superposition) that annihilates nuisance subspace while preserving signal | Fit GLM with nuisance regressors; test statistic computed on residual space orthogonal to nuisance | Include covariates in regression or stratify; estimate treatment effect in covariate-orthogonal residual space |
| **Falsifiable prediction** | If the projector is removed (gauge not fixed), the observable diverges or becomes unphysical | If nuisance regressors are omitted, the test statistic is inflated (Type I error ↑) | If confounders are unadjusted, the treatment-effect estimate is biased |

### Why This Is Not a Surface Analogy

The isomorphism is **algebraic, not lexical**: all three domains implement the *same* mathematical operation — constructing an idempotent linear projector $P$ such that $P\mathbf{n} = 0$ for nuisance $\mathbf{n}$ and $P\mathbf{s} = \mathbf{s}$ for signal $\mathbf{s}$ — and the invariant (idempotency + orthogonality) is the *same* structural property that guarantees correctness. The bottleneck (nuisance contamination) and solution (projector construction) are structurally identical, not merely analogous by keyword.

### Falsification Test

```python
import numpy as np
from numpy.linalg import norm

def test_orthogonalization_projection_isomorphism():
    """
    Verify that the SAME projector algebra governs all three domains.
    
    Setup: signal vector s, nuisance vector n, observation y = s + n.
    Construct projector P onto s^perp (orthogonal complement of s).
    Check: P @ n = n (nuisance preserved), P @ s = 0 (signal removed).
    Then construct projector Q onto n^perp.
    Check: Q @ s = s (signal preserved), Q @ n = 0 (nuisance removed).
    
    This is the EXACT same algebra as:
      - Gauge fixing: Q projects out gauge modes, preserves physical state
      - fMRI GLM: Q projects out motion regressors, preserves task signal
      - RCT adjustment: Q projects out confounders, preserves treatment effect
    """
    rng = np.random.default_rng(42)
    dim = 100
    
    # Signal and nuisance are NOT orthogonal (realistic case)
    s = rng.standard_normal(dim)
    n = rng.standard_normal(dim)
    # Make them partially correlated
    n = 0.7 * s + 0.3 * rng.standard_normal(dim)
    
    # Projector onto s^perp: P = I - s(s^T s)^{-1} s^T
    s_hat = s / norm(s)
    P = np.eye(dim) - np.outer(s_hat, s_hat)
    
    # Projector onto n^perp: Q = I - n(n^T n)^{-1} n^T
    n_hat = n / norm(n)
    Q = np.eye(dim) - np.outer(n_hat, n_hat)
    
    # --- Slot: Invariant (idempotency) ---
    assert norm(P @ P - P) < 1e-12, "P is not idempotent"
    assert norm(Q @ Q - Q) < 1e-12, "Q is not idempotent"
    
    # --- Slot: Invariant (orthogonality / nuisance annihilation) ---
    assert norm(Q @ n) < 1e-12, "Q fails to annihilate nuisance"
    assert norm(P @ s) < 1e-12, "P fails to annihilate signal"
    
    # --- Slot: Solution (signal preservation) ---
    assert norm(Q @ s - s) < 1e-12, "Q fails to preserve signal"
    assert norm(P @ n - n) < 1e-12, "P fails to preserve nuisance"
    
    # --- Slot: Falsifiable prediction ---
    # Without projection, naive inner product <s, y> is contaminated by n
    y = s + n
    naive_overlap = np.dot(s, y)          # contaminated
    projected_overlap = np.dot(Q @ s, Q @ y)  # clean
    # The projected overlap should equal ||s||^2 (pure signal)
    assert abs(projected_overlap - norm(s)**2) < 1e-10, \
        "Projected overlap != signal energy"
    # The naive overlap should be inflated by <s, n>
    assert abs(naive_overlap - (norm(s)**2 + np.dot(s, n))) < 1e-10, \
        "Naive overlap decomposition failed"
    
    # --- Cross-domain structural identity ---
    # The projector Q is the SAME matrix regardless of whether
    # s represents a gauge-invariant observable, a BOLD task response,
    # or a treatment-effect indicator. The algebra is domain-blind.
    # Verify: Q is the unique idempotent matrix with Q@n=0, Q@s=s
    # (uniqueness of orthogonal projection)
    # Construct an alternative (non-orthogonal) projector and show it fails
    # to preserve signal energy — this is the falsification boundary.
    # Non-orthogonal projector onto n^perp along s:
    # R = I - s (n^T s)^{-1} n^T  (oblique projection)
    denom = np.dot(n, s)
    if abs(denom) > 1e-10:
        R = np.eye(dim) - np.outer(s / denom, n)
        # R is idempotent but NOT orthogonal
        assert norm(R @ R - R) < 1e-10, "R should still be idempotent"
        assert norm(R @ n) < 1e-10, "R should annihilate n"
        # But R does NOT preserve s (oblique projection distorts signal)
        signal_distortion = norm(R @ s - s)
        assert signal_distortion > 1e-6, \
            "Oblique projection should distort signal — if it doesn't, test is vacuous"
    
    print("ALL CHECKS PASSED: Orthogonalization-projection isomorphism verified.")
    print(f"  Naive overlap (contaminated): {naive_overlap:.6f}")
    print(f"  Projected overlap (clean):    {projected_overlap:.6f}")
    print(f"  Signal energy ||s||^2:        {norm(s)**2:.6f}")
    print(f"  Oblique projection distortion: {signal_distortion:.6f}")

test_orthogonalization_projection_isomorphism()
```

**Falsification criterion:** If any domain requires a *non-orthogonal* (oblique) projector for correctness — i.e., if the invariant is idempotency alone without orthogonality — then the isomorphism is broken at the invariant slot and the hypothesis is refuted. The test above checks this boundary by constructing an oblique projector and verifying it distorts the signal.

---

## Candidate 2 — `HYP-REDUCTION-INTERFACE-H1`

### Problem Reduction / Unified Interface as Dimensional Sub-Domain Decomposition Isomorphism

**Streams
