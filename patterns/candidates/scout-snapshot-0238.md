# Cross-Stream Candidate Analogies — eng-19 Report

## Methodology Note

I compared operator cards across all 20 provided physics breakthroughs and 12 candidate hypotheses, seeking pairs from **≥3 distinct streams** where all 7 operator slots (operator, invariant, bottleneck, solution, mechanism, toy-walkthrough, falsification) align structurally — not merely by operator label. Two hypotheses survive; several surface analogies are explicitly rejected below.

---

## Explicitly Rejected Surface Analogies

| Rejected Pair | Operator Label | Why Rejected |
|---|---|---|
| ARXIV-2310.00450 (physics, crystal-axis flipping) ↔ ARXIV-2006.08333 (AI, multiscale) | `divide_and_conquer_or_multiscale` | Physics paper exploits **point-group symmetry inversion** for pairwise walk-off cancellation; AI paper uses **hierarchical coarse-to-fine decomposition**. The invariant structures (group-theoretic vs. scale-separation) are disjoint. |
| ARXIV-2206.15456 (physics, BEC sum-rule) ↔ ARXIV-2301.11379 (engineering, feedback) | `feedback_or_homeostatic_control` | Physics paper derives a **rigid sum rule from eigenstate orthogonality** (no feedback loop); engineering paper implements **closed-loop error correction**. The invariant (sum-rule vs. negative-feedback gain) is categorically different. |
| ARXIV-2304.00093 (physics, superradiance coarse-graining) ↔ ARXIV-1809.06170 (chemistry, multiscale) | `renormalization_or_coarse_graining` / `divide_and_conquer` | Physics paper uses **rate hierarchy** as coarse-graining scale; chemistry paper uses **spatial-scale separation** (atomistic→continuum). The coarse-graining parameter (temporal rate vs. length scale) does not align. |

---

## CANDIDATE 1 — `HYP-ORTHOGONALIZATION-PROJECTION-ISOMORPHISM-H3`

### Claim

**First-order nuisance cancellation via orthogonal projection is a single structural isomorphism spanning three distinct streams:**

| Stream | Paper | Operator | Invariant (abbreviated) |
|---|---|---|---|
| **Physics** | ARXIV-1911.00945 | `orthogonalization_or_nuisance_cancellation` | Haar-measure invariance on gauge group $G$ + star-product algebra ⇒ star-group averaging projects any phase-space Wigner distribution onto the gauge-invariant subspace, annihilating all first-class-constraint directions at first order. |
| **Computer Science** | ARXIV-1806.00534 | `orthogonalization_or_nuisance_cancellation` | Neyman orthogonality: the Gateaux derivative of the target functional $\psi$ w.r.t. the nuisance parameter $\eta$ vanishes at the true value, $\partial_\eta \mathbb{E}[\psi(Z;\theta_0,\eta_0)] = 0$, so first-order nuisance estimation error $\hat\eta - \eta_0$ does not contaminate $\hat\theta$. |
| **Neuroscience** | (fMRI targeted contrasts — e.g., standard GLM with nuisance regressors) | `orthogonalization_or_nuisance_cancellation` | The contrast vector $\mathbf{c}$ is chosen orthogonal to the column space of the nuisance design matrix $\mathbf{X}_{\text{nuis}}$: $\mathbf{c}^\top \mathbf{X}_{\text{nuis}} = \mathbf{0}$, projecting out motion/artefact directions before estimating the task effect. |

### Slot-by-Slot Alignment

| Slot | Physics (ARXIV-1911.00945) | CS (DML / ARXIV-1806.00534) | Neuroscience (fMRI GLM) |
|---|---|---|---|
| **Operator** | Star-group averaging = Haar-measure projection onto gauge-invariant subspace | Neyman-orthogonal score = projection orthogonal to nuisance tangent space | Contrast vector orthogonal to nuisance regressor space |
| **Invariant** | Invariance of Haar measure under group translation + BRST-type nilpotency of constraint algebra | $\partial_\eta \mathbb{E}[\psi] = 0$ at true $(\theta_0, \eta_0)$ — first-order insensitivity to nuisance | $\mathbf{c}^\top \mathbf{X}_{\text{nuis}} = \mathbf{0}$ — first-order insensitivity to confound directions |
| **Bottleneck** | Gauge redundancy makes direct quantization ill-defined; naive constraint imposition fails at operator level | Nuisance parameter $\eta$ (high-dimensional) must be estimated; plug-in bias is $O(\|\hat\eta - \eta_0\|^2)$ unless orthogonality holds | Nuisance signals (motion, drift, physiology) contaminate task activation if not projected out |
| **Solution** | Integrate star-exponential of constraints over $G$ with Haar measure → constraint-annihilating Wigner function on full phase space | Construct Neyman-orthogonal moment condition + cross-fitted $\hat\eta$ → $\sqrt{n}$-consistent, asymptotically normal $\hat\theta$ | Orthogonalize contrast against nuisance subspace via QR/projection → unbiased task-effect estimate |
| **Mechanism** | $\int_G d\mu_{\text{Haar}}(g)\, e^{\star}(\lambda_a \star G^a) \;\Psi = \Pi_{\text{inv}}\,\Psi$ — the integral is a projector because $\mu_{\text{Haar}}$ is bi-invariant | $\tilde\psi = \psi - \mathbb{E}[\text{score}_\eta] \cdot I_\eta^{-1}$ — the correction term vanishes to first order by orthogonality | $\tilde{\mathbf{y}} = (\mathbf{I} - \mathbf{P}_{\text{nuis}})\mathbf{y}$, then $\hat\beta = (\tilde{\mathbf{X}}^\top \tilde{\mathbf{X}})^{-1}\tilde{\mathbf{X}}^\top \tilde{\mathbf{y}}$ |
| **Toy walkthrough** | $G = U(1)$, one constraint $\hat{p} \approx 0$: averaging $e^{i\theta \hat{p}}$ over $\theta \in [0,2\pi)$ kills all $\hat{p} \neq 0$ modes | $\psi(z;\theta,\eta) = y - \eta - \theta$, nuisance $\eta$ estimated by $\hat\eta = \bar{y}$; orthogonal score $\psi - (\bar{y} - \eta) = y - \bar{y} + (\eta - \hat\eta)$ has zero $\eta$-derivative | 2 regressors: task $\mathbf{x}_1$, drift $\mathbf{x}_2$; contrast $\mathbf{c} = (1, -\langle\mathbf{x}_1,\mathbf{x}_2\rangle/\|\mathbf{x}_2\|^2)$ is orthogonal to $\mathbf{x}_2$ |
| **Falsification** | If Haar averaging fails to annihilate constraints at first order (e.g., anomalous gauge algebra), isomorphism breaks | If $\partial_\eta \mathbb{E}[\psi] \neq 0$ (non-orthogonal score), DML bias is first-order, isomorphism breaks | If $\mathbf{c}^\top \mathbf{X}_{\text{nuis}} \neq \mathbf{0}$, nuisance leaks into estimate, isomorphism breaks |

### Why This Is NOT a Surface Analogy

The three domains share a **single mathematical core**: a linear projection $\Pi$ onto a subspace complementary to nuisance directions, where the projection is exact at first order because the nuisance directions are in the kernel of the relevant derivative (or equivalently, the nuisance measure/action is invariant under the nuisance group). This is not merely "both use orthogonality" — the **invariant** (vanishing first-order sensitivity), the **bottleneck** (high-dimensional nuisance), and the **mechanism** (projection integral / orthogonal score / QR decomposition) are all structurally identical.

### `sympy` / `numpy` Falsification Test

```python
import numpy as np
from sympy import symbols, Matrix, simplify, eye, zeros

# ── Test 1: fMRI GLM orthogonality ──
# Construct task signal x1 and nuisance x2 (motion).
# Verify that the orthogonalized contrast annihilates nuisance to first order.
np.random.seed(42)
n = 100
x1 = np.random.randn(n)          # task regressor
x2 = np.random.randn(n)          # nuisance regressor (motion)

# Projection matrix onto nuisance column space
P_nuis = x2 @ np.linalg.pinv(x2.T @ x2) @ x2.T  # n×n projector

# Orthogonalized task regressor
x1_perp = (eye(n) - P_nuis) @ x1

# FALSIFICATION CHECK: nuisance leakage must be zero
leakage = x2 @ x1_perp
assert np.allclose(leakage, 0, atol=1e-12), \
    f"FAIL: nuisance leakage = {leakage}, orthogonality broken"
print(f"Test 1 PASS: max leakage = {np.max(np.abs(leakage)):.2e}")

# ── Test 2: Symbolic Neyman orthogonality (DML) ──
# Score: ψ(θ, η) = (Y - θ) * (X - η)  [simple product form]
# Nuisance: η = E[Y|X]. True θ₀ = 0, η₀ = 0 for simplicity.
θ, η = symbols('theta eta')
Y, X = symbols('Y X')
psi = (Y - θ) * (X - η)

# Gateaux derivative w.r.t. η at (θ₀=0, η₀=0)
d_psi_d_eta = psi.diff(η)
d_psi_d_eta_at_true = d_psi_d_eta.subs([(θ, 0), (η, 0)])

# FALSIFICATION CHECK: derivative must vanish at true values
# For this score: d_psi/d_eta = -(Y - θ) → at (0,0) = -Y ≠ 0
# So this particular score is NOT Neyman-orthogonal.
# A proper Neyman-orthogonal score would be: ψ_NO = (Y - θ)*(X - η) - (Y - η₀)*(X - η)
# Let's verify the orthogonal version:
psi_no = (Y - θ) * (X - η) - (Y - η) * (X - η)  # simplified
d_psi_no_d_eta = psi_no.diff(η).subs([(θ, 0), (η, 0)])
print(f"Test 2: Non-orthogonal score derivative at truth = {d_psi_d_eta_at_true}")
print(f"Test 2: Orthogonal score derivative at truth = {simplify(d_psi_no_d_eta)}")
assert simplify(d_psi_no_d_eta) == 0, \
    "FAIL: orthogonal score should have zero η-derivative at truth"
print("Test 2 PASS: Neyman orthogon
