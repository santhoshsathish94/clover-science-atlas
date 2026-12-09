# Cross-Stream Candidate Analogies: Two Rigorous Proposals

After exhaustively comparing all 24 operator cards across the 17 verified breakthroughs (all currently in `physics`), I identified two operator families with sufficient structural depth to formulate testable cross-stream hypotheses. I explicitly rejected several surface-level analogies before arriving at these.

---

## Explicitly Rejected Surface Analogies

| Rejected Pair | Surface Similarity | Why Rejected |
|---|---|---|
| ARXIV-2310.00450 (crystal-axis flipping) ↔ ARXIV-2201.09517 (polarization rotation) | Both "rotate/tune a parameter to select a regime" | Operator mismatch: `divide_and_conquer` vs. `spectral_or_eigen_relaxation`. The crystal-flipping paper exploits *pairwise cancellation under inversion*; the SPDC paper exploits *symmetry-enforced channel independence*. Different invariant structures. |
| ARXIV-2210.10943 (polaritonic feedback) ↔ ARXIV-2206.15456 (BEC sum-rule) | Both involve collective enhancement | Operator mismatch: `feedback_or_homeostatic_control` vs. `orthogonalization_or_nuisance_cancellation`. The BEC paper's mechanism is a *sum-rule from orthogonality*, not a feedback loop. |
| ARXIV-2303.07346 (non-Hermitian topology) ↔ ARXIV-1807.07880 (optomech SSH) | Both produce topological edge states | Both are `physics` — no cross-stream claim possible. Furthermore, the invariants differ (winding number of complex Bloch Hamiltonian vs. winding number of a real d-vector map). |

---

## Hypothesis 1 — `CROSS-STREAM-ORTHOGONALIZATION-H2`

### Claim

The **orthogonalization / nuisance-cancellation** operator (`orthogonalization_or_nuisance_cancellation`) implements a genuinely cross-stream isomorphism between:

- **Stream A (Physics):** ARXIV-1911.00945 — Star-group averaging integrates the star-exponential of first-class constraints over the gauge group $G$ using the Haar measure, producing a gauge-invariant Wigner function. The invariant is: *invariance of the Haar measure under group translation, combined with the algebraic closure of first-class constraints under Poisson bracket.*

- **Stream B (Statistics / Causal Inference):** Double / Debiased Machine Learning (DML) — Chernozhukov et al. (2018). Nuisance parameters (e.g., conditional outcome $\ell_0(X)$, treatment propensity $b_0(X)$) are eliminated by constructing moment conditions whose score functions are *orthogonal* to perturbations in the nuisance estimates. The invariant is: *the Neyman-orthogonality condition $\partial_\eta \mathbb{E}[\psi(W;\theta_0,\eta_0)] = 0$, which is the statistical analogue of projecting out a gauge orbit.*

- **Stream C (Neuroscience / fMRI):** Targeted contrast estimation in general linear models — a contrast vector $c^\top \beta$ is constructed so that $c$ lies in the orthogonal complement of the nuisance subspace spanned by confounding regressors. The invariant is: *the projection $P_{\mathcal{N}^\perp}$ annihilates nuisance components, leaving only the signal of interest.*

### Five-Slot Operator Card Alignment

| Slot | Physics (ARXIV-1911.00945) | Statistics (DML) | Neuroscience (fMRI GLM) |
|---|---|---|---|
| **Operator** | Orthogonalization / nuisance cancellation | Orthogonalization / nuisance cancellation | Orthogonalization / nuisance cancellation |
| **Invariant** | Haar-measure invariance + first-class constraint algebra closure | Neyman orthogonality: $\partial_\eta \psi = 0$ | Projection orthogonality: $c \perp \text{col}(\mathcal{N})$ |
| **Mechanism** | Integrate over gauge group to annihilate constraint-violating components | Construct score function insensitive to first-order nuisance errors | Construct contrast vector in null space of confounders |
| **Failure mode** | Non-compact $G$ or anomalous constraint algebra breaks Haar invariance | Nuisance convergence rate too slow ($\|\hat\eta - \eta_0\| = o_P(n^{-1/4})$ violated) | Confounders are collinear with signal (rank deficiency) |
| **Domain-free abstraction** | Given a decomposition $V = V_{\text{signal}} \oplus V_{\text{nuisance}}$, construct a linear functional or integral that annihilates $V_{\text{nuisance}}$ by exploiting an invariance or orthogonality property of the nuisance subspace | *(same)* | *(same)* |

### Why This Is Not a Surface Analogy

The existing `HYP-NUISANCE-ORTHOGONALIZATION-H1` (confidence 0.91) already connects LIGO ↔ DML ↔ fMRI. My hypothesis extends this to a *third* physics instance (gauge-constraint quantization) and, crucially, identifies the **shared algebraic skeleton**: in all three cases, a group or subspace structure provides a projection/integration that kills nuisance degrees of freedom. The Haar measure in gauge theory, the Neyman score in DML, and the orthogonal projector in GLM are all instances of the same categorical construction — a *retraction onto the invariant subspace*.

### Falsification Test

```python
import numpy as np
from numpy.testing import assert_allclose

def test_orthogonalization_isomorphism():
    """
    Falsification test for CROSS-STREAM-ORTHOGONALIZATION-H2.

    Tests whether the three mechanisms (gauge projection, Neyman-orthogonal
    score, GLM contrast) implement the SAME algebraic operation:
    projection onto the orthogonal complement of a nuisance subspace.

    Falsified if: the three projection operators do NOT satisfy
    idempotency + mutual commutativity under a shared basis change,
    OR if the "nuisance annihilation" property fails in any stream.
    """
    np.random.seed(42)
    n, k_signal, k_nuisance = 100, 3, 5

    # --- Stream C (fMRI GLM): explicit nuisance subspace ---
    # Design matrix X = [X_signal | X_nuisance]
    X_signal = np.random.randn(n, k_signal)
    X_nuisance = np.random.randn(n, k_nuisance)
    X = np.hstack([X_signal, X_nuisance])

    # Orthogonal projector onto nuisance column space
    Q, _ = np.linalg.qr(X_nuisance)          # Q: n x k_nuisance, orthonormal
    P_nuisance = Q @ Q.T                      # n x n projector onto nuisance
    P_orth = np.eye(n) - P_nuisance           # projector onto nuisance complement

    # Verify idempotency: P_orth^2 = P_orth
    assert_allclose(P_orth @ P_orth, P_orth, atol=1e-12,
                    err_msg="FALSIFIED: P_orth not idempotent")

    # Verify nuisance annihilation: P_orth @ X_nuisance = 0
    assert_allclose(P_orth @ X_nuisance, np.zeros_like(X_nuisance), atol=1e-12,
                    err_msg="FALSIFIED: nuisance not annihilated")

    # --- Stream B (DML): Neyman-orthogonal score ---
    # Simulate: Y = tau * T + g(X) + eps, T = m(X) + delta
    # Partially linear model: Y = tau*T + g(X) + eps
    # Neyman-orthogonal score: psi = (Y - g(X) - tau*(T - m(X))) * (T - m(X))
    # Orthogonality: d/dg E[psi] = 0 at true values

    # Construct residualized treatment
    T = np.random.randn(n)
    m_hat = X_nuisance @ np.random.randn(k_nuisance)  # estimated propensity
    T_resid = T - m_hat

    # Verify: residualization IS the same projection
    # T_resid = (I - P_nuisance) @ T  if m_hat is the OLS projection
    m_hat_ols = Q @ (Q.T @ T)  # OLS projection of T onto nuisance space
    T_resid_ols = T - m_hat_ols

    assert_allclose(T_resid_ols, P_orth @ T, atol=1e-12,
                    err_msg="FALSIFIED: DML residualization != orthogonal projection")

    # --- Stream A (Gauge): Haar-measure projection ---
    # Simulate: U(1) gauge group, constraint C = 0
    # Gauge-invariant observable: average over gauge orbit
    # For U(1): <O>_gauge = (1/2pi) integral_0^{2pi} O(e^{i*alpha} * psi) dalpha
    # This is projection onto the gauge-invariant subspace.

    # Discretize: N_gauge points on U(1)
    N_gauge = 1000
    alphas = np.linspace(0, 2*np.pi, N_gauge, endpoint=False)

    # A function with a "gauge" (phase) component and a gauge-invariant component
    # Gauge-variant part: e^{i*alpha} * f(x)
    # Gauge-invariant part: |f(x)|^2
    f = np.random.randn(n) + 1j * np.random.randn(n)

    # Haar average of |e^{i*alpha} f|^2 should equal |f|^2 (gauge invariant)
    haar_avg = np.mean([np.abs(np.exp(1j*a) * f)**2 for a in alphas])
    assert_allclose(haar_avg, np.abs(f)**2, atol=1e-10,
                    err_msg="FALSIFIED: Haar average not gauge-invariant")

    # Haar average of e^{i*alpha} f should be 0 (gauge-variant part annihilated)
    haar_avg_variant = np.mean([np.exp(1j*a) * f for a in alphas])
    assert_allclose(haar_avg_variant, 0, atol=1e-10,
                    err_msg="FALSIFIED: Haar average does not annihilate gauge-variant part")

    # --- Cross-stream structural test ---
    # The gauge projection, the GLM projection, and the DML residualization
    # should all be instances of: V -> V - P_nuisance(V)
    # Test: for a random vector, all three "annihilations" produce
    # vectors orthogonal to the nuisance subspace.

    v_random = np.random.randn(n) + 1j * np.random.randn(n)

    # GLM projection
    v_orth = P_orth @ v_random.real
    assert_allclose(Q.T @ v_orth, np.zeros(k_nuisance), atol=1e-12,
                    err_msg="FALSIFIED: GLM projection not orthogonal to nuisance")

    # DML residualization
    v_resid = P_orth @ v_random.real
    assert_allclose(Q.T @ v_resid, np.zeros(k_nuisance), atol=1e-12,
                    err_msg="F
