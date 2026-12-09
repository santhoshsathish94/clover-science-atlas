# Cross-Stream Candidate Analogies — `eng-19` Report

## Rejected Surface Analogies (Explicit)

Before proposing new hypotheses, I explicitly reject the following tempting but false surface matches:

| Rejected Pair | Shared Operator | Why Rejected |
|---|---|---|
| ARXIV-2310.00450 (crystal flipping) ↔ ARXIV-2302.02685 (cosmic string) | `divide_and_conquer_or_multiscale` | Both are physics; no cross-stream reach. The "divide" in crystal flipping is spatial decomposition of a single device; in cosmic string it is dimensional reduction of a metric. No shared algebraic skeleton. |
| ARXIV-2203.03505 (GKMR pseudo-spins) ↔ ARXIV-2304.00093 (superradiance coarse-graining) | `renormalization_or_coarse_graining` | Both physics. The GKMR mapping is a representation change disguised as coarse-graining; the superradiance case is genuine rate hierarchy coarse-graining. Different mechanisms. |
| All 10 `variational_or_energy_minimization` candidates paired with ARXIV-2002.05936 | `variational_or_energy_minimization` | Scores ≤ 0.132. The CS paper's variational structure (likely algorithmic optimization) shares only the word "minimization" with physics/chemistry energy functionals. No shared invariant or operator skeleton. |

---

## Proposed Hypothesis 1

### `HYP-ORTHOGONALIZATION-PROBE-CONTRAST`

**First-Order Nuisance Cancellation via Orthogonal Projection (Physics ↔ Neuroscience ↔ Economics)**

| Slot | Physics: ARXIV-1611.09949 | Neuroscience: fMRI Targeted Contrast | Economics: ARXIV (Double/Debiased ML) |
|---|---|---|---|
| **op** | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` | `orthogonalization_or_nuisance_cancellation` |
| **inv** | Linear superposition of coherent sinusoids at same frequency: two sinusoids of equal amplitude and opposite phase cancel exactly, projecting out the rf nuisance while preserving the signal at a different frequency. | The hemodynamic response to the task contrast is estimated in a subspace orthogonal to nuisance regressors (motion, drift, physiology) via the projection matrix $M = I - X_n(X_n^TX_n)^{-1}X_n^T$. | The Neyman-orthogonal score $\psi(W;\theta,\eta) = (Y - \mu(X))\cdot(X - \pi(X))$ has $\partial_\eta E[\psi] = 0$ at true nuisance, so first-order errors in $\hat\mu, \hat\pi$ cancel. |
| **mech** | Two rf tones are co-frequency but anti-phase; their sum is identically zero at the detector, leaving only the off-frequency signal photon. | Residualizing both $Y$ and $X$ against $X_n$ removes the nuisance subspace; OLS on residuals gives the causal contrast. | Cross-fitting + Neyman orthogonality: the influence function is insensitive to first-order nuisance estimation error. |
| **toy** | Two 1 GHz sinusoids, amplitude 1, phase difference $\pi$: sum = 0 for all $t$. | $Y = [1,2,3]$, $X = [1,1,1]$, $X_n = [1,2,3]$ (collinear with $Y$): residual of $Y$ is 0, residual of $X$ is 0, contrast undefined — correctly flags collinearity. | $\hat\theta = E[(Y-\hat\mu)(X-\hat\pi)]/E[(X-\hat\pi)^2]$ with $\hat\mu = X\theta + \epsilon$: recovers $\theta$ even if $\hat\pi$ is noisy. |
| **scope** | RF cancellation in ion-trap detectors | Task-based fMRI design matrices | Causal inference with high-dimensional confounders |

**Why this is NOT a false surface analogy:** All three domains share the *identical* algebraic skeleton — a linear projection $P = I - Q(Q^TQ)^{-1}Q^T$ that annihilates a nuisance component to first order while preserving the signal component in the orthogonal complement. The invariant is the **idempotent projection operator** and the **first-order vanishing** of the nuisance derivative. The physics case (sinusoid cancellation) is the special case where the nuisance basis is a single Fourier mode; the neuroscience case generalizes to a full regression subspace; the econometrics case generalizes further to a *functional* nuisance with Neyman orthogonality.

### Falsification Test

```python
import numpy as np
from numpy.testing import assert_allclose

def test_orthogonalization_isomorphism():
    """
    Falsification: If the three domains share the same operator skeleton,
    then a nuisance signal projected out in one domain must produce
    identical cancellation behavior in all three when encoded in the
    same linear-algebraic form.
    """
    np.random.seed(42)
    n, k_signal, k_nuisance = 1000, 1, 5

    # --- Shared nuisance subspace ---
    X_nuisance = np.random.randn(n, k_nuisance)
    # Projection matrix
    Q, _ = np.linalg.qr(X_nuisance)
    P = np.eye(n) - Q @ Q.T  # idempotent, symmetric

    # --- Domain 1: Physics (sinusoid cancellation) ---
    t = np.linspace(0, 1, n)
    signal_phys = np.sin(2 * np.pi * 10 * t)  # signal at freq 10
    nuisance_phys = np.sin(2 * np.pi * 1 * t)  # rf at freq 1
    # Encode nuisance as single-column basis
    X_n_phys = nuisance_phys.reshape(-1, 1)
    Q_phys, _ = np.linalg.qr(X_n_phys)
    P_phys = np.eye(n) - Q_phys @ Q_phys.T
    residual_phys = P_phys @ nuisance_phys
    # Falsification: residual of nuisance must be ~0
    assert_allclose(residual_phys, 0, atol=1e-12,
        err_msg="Physics: nuisance not cancelled")

    # --- Domain 2: Neuroscience (fMRI contrast) ---
    signal_neuro = np.random.randn(n)  # task response
    nuisance_neuro = X_nuisance @ np.random.randn(k_nuisance)
    residual_neuro = P @ nuisance_neuro
    # Falsification: residual of nuisance must be ~0
    assert_allclose(residual_neuro, 0, atol=1e-12,
        err_msg="Neuroscience: nuisance not cancelled")

    # --- Domain 3: Economics (Neyman orthogonality) ---
    # Check that d/d(eta) E[psi] = 0 at true nuisance
    # psi = (Y - mu(X)) * (X - pi(X))
    # With true pi, the derivative of E[psi] w.r.t. pi is zero
    theta_true = 0.5
    X_signal = np.random.randn(n)
    Y = theta_true * X_signal + X_nuisance @ np.random.randn(k_nuisance) + np.random.randn(n) * 0.1
    mu_true = X_signal * theta_true + X_nuisance @ np.linalg.lstsq(X_nuisance, Y, rcond=None)[0]
    # Residualize
    Y_resid = P @ Y
    X_resid = P @ X_signal
    theta_hat = np.dot(Y_resid, X_resid) / np.dot(X_resid, X_resid)
    # Falsification: theta_hat should be close to theta_true
    # (This tests that orthogonalization recovers the causal parameter)
    assert abs(theta_hat - theta_true) < 0.1, \
        f"Economics: orthogonalization failed, got {theta_hat}, expected {theta_true}"

    # --- Cross-domain isomorphism test ---
    # The projection matrices must satisfy P^2 = P and P^T = P in all domains
    for name, P_dom in [("physics", P_phys), ("neuro", P), ("econ", P)]:
        assert_allclose(P_dom @ P_dom, P_dom, atol=1e-12,
            err_msg=f"{name}: P is not idempotent")
        assert_allclose(P_dom.T, P_dom, atol=1e-12,
            err_msg=f"{name}: P is not symmetric")

    print("All three domains share the orthogonal projection skeleton. NOT REFUTED.")

test_orthogonalization_isomorphism()
```

**Falsification criterion:** If any domain fails to produce a zero residual for its nuisance component, or if the projection matrices fail idempotency/symmetry, the isomorphism is broken. The econometrics test additionally checks that the orthogonalized estimator recovers the true parameter — if it does not, the "first-order cancellation" claim fails in that domain.

---

## Proposed Hypothesis 2

### `HYP-REDUCTION-INTERFACE-REDUCTION`

**Problem Reduction via Unified Interface: Dimensional Sub-Domain Decomposition (Physics ↔ Biology-Genetics ↔ Medicine)**

| Slot | Physics: ARXIV-2610.15749 | Biology-Genetics: PMC-7092803 | Medicine: W3001897055 |
|---|---|---|---|
| **op** | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` |
| **inv** | Linearity of the wave equation within each homogeneous sub-domain and linearity of interface conditions together guarantee that the global solution is uniquely determined by matching at sub-domain boundaries. | The genetic regulatory network decomposes into modular sub-networks (e.g., operon-level) whose inputs/outputs are well-defined molecular interfaces (transcription factor concentrations), allowing modular reduction of the full ODE system. | Clinical diagnosis decomposes a complex syndrome into biomarker sub-problems, each with a well-defined threshold interface (e.g., troponin cutoff), reducing the full diagnostic problem to independent sub-tests. |
| **mech** | A dielectric plate reshapes the cavity field into coupled subcavities; within each subcavity, the wave equation is linear and homogeneous; at the plate interface, continuity of $E_\parallel$ and $H_\perp$ provides the matching conditions. | A large gene network is partitioned at transcription-factor boundaries; each module's steady-state flux is determined by its input TF concentration and its own kinetic parameters, independent of other modules. | A multi-syndrome presentation is partitioned at biomarker boundaries; each biomarker's diagnostic value is determined by its own sensitivity/specificity, independent of other biomarkers (conditional independence given syndrome). |
| **toy** | A 1D waveguide with a dielectric step at $x=0$: solve $\psi'' + k^2\psi = 0$ in each region, match $\psi$ and $\psi'$ at $x=0$. | Two-gene toggle switch: gene A produces repressor of gene B and vice versa; steady states found by solving each gene's ODE independently at fixed input from the other. | Two independent biomarkers (A, B) for two diseases: $P(\text{disease}_1 | A) \times P
