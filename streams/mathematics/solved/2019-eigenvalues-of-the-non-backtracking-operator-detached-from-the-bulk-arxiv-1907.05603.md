---
schema_version: '2.1'
id: ARXIV-1907.05603
kind: solved_problem
title: Eigenvalues of the non-backtracking operator detached from the bulk
year: 2019
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: d8da0eccce3b8fd870e08035f68ee7088f2e464c790f8d36d5fd40164e834fdb
one_sentence_insight: A quadratic-eigenvalue-problem-specific Bauer-Fike theorem replaces
  the full linearization condition number with a square-root of the Hermitian block's
  condition number, proving that two real eigenvalues of the non-backtracking operator
  sit inside the spectral bulk.
the_trick: The linearization matrix H₀ has a block structure where the top-left block
  Â is Hermitian (hence unitarily diagonalizable with κ(P) = 1) and the off-diagonal
  block X is diagonal. A Bauer-Fike theorem tailored to this QEP structure bounds
  eigenvalue displacement by √(κ(P)·‖X − Y‖) instead of the classical κ(Q)·‖E‖, where
  Q diagonalizes the full non-Hermitian matrix. Because κ(P) = 1 for the Hermitian
  block, the bound collapses to √‖X − Y‖, a square-root improvement that keeps the
  perturbation error below the spectral gap separating insiders from the bulk.
counterfactual: Without the QEP-specific Bauer-Fike variant, the classical bound κ(Q)‖E‖
  can scale as O(√(1/p)) in the dilute regime, which swamps the signal from insiders
  sitting at distance o(√α) from the bulk edge. The existence of eigenvalues at 1
  and near α/β inside the bulk would then be unprovable.
enabling_conditions:
- Connection probabilities p, q = ω(log n)/n so that degrees concentrate around the
  mean α
- The top-left block Â of the linearization matrix is Hermitian (symmetric), giving
  κ(P) = 1 under unitary diagonalization
- The off-diagonal perturbation X − Y = αI − D has operator norm O(√α) by degree concentration
- The adjacency matrix has exactly two separated outlier eigenvalues at α and β with
  |p − q|/(p + q) bounded away from zero
problem_structure:
  objects: Non-backtracking operator B (2|E| × 2|E| non-Hermitian matrix) of a stochastic
    block model graph G(n, p, q), its linearization matrix H = [[A, I−D], [I, 0]],
    and the reference matrix Ĥ₀ = [[Â, (1−α)I], [I, 0]] obtained by replacing the
    degree matrix D with αI.
  unknown: The precise locations of all eigenvalues of B, specifically whether two
    real eigenvalues exist inside the spectral bulk at positions α/β + o(1) and 1,
    in addition to the two known outliers near α and β.
  constraints: The graph has two equal-sized blocks with connection probabilities
    p, q = ω(log n)/n and |p − q|/(p + q) bounded away from zero. The linearization
    matrix is non-Hermitian, so its eigenvector matrix can be severely ill-conditioned.
    Degree concentration (‖D − αI‖ = O(√α)) is required for the perturbation framework.
  objective: Prove that exactly four real outlier eigenvalues of B exist (two outside
    the bulk near α and β, two inside at α/β and 1) with all remaining eigenvalues
    within o(√α) of the spectral circle of radius √(α − 1).
  regime: Dilute-but-connected regime where p, q = ω(log n)/n (degrees grow with n
    but graph remains sparse), with α = mean degree growing as ω(log n).
  invariants: The Ihara-Bass determinant identity det(B − zI) = (z² − 1)^{|E|−|V|}
    det(z²I − zA + D − I) exactly links B's spectrum to the QEP. The Hermitian block
    Â is unitarily diagonalizable regardless of perturbation, preserving κ(P) = 1.
failed_attempts:
- approach: Classical Bauer-Fike theorem applied to the full 2n × 2n non-Hermitian
    linearization matrix H₀
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The classical Bauer-Fike bound κ(Q)‖E‖ requires the condition number
    of Q, the eigenvector matrix of the full non-Hermitian linearization. Since H₀
    is non-Hermitian, Q can be severely ill-conditioned—in prior work on Erdős-Rényi
    graphs the bound κ(Q) ≤ O(√(1/p)) was obtained, which blows up in sparse regimes
    and cannot resolve eigenvalues sitting deep inside the bulk at distance o(√α)
    from the spectral circle.
  span: s:039
- approach: Direct perturbation analysis in the dilute regime where p, q = Θ(1/n)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: In the dilute regime where degrees are not concentrated around the
    mean, the perturbation framework itself breaks down because the graph is far from
    roughly regular, invalidating the degree-concentration assumption that underpins
    the entire spectral analysis.
  span: s:023
operator_interface:
  requires:
  - A reference matrix with a Hermitian block (unitarily diagonalizable, κ(P)=1) embedded
    in a larger non-Hermitian linearization
  - A perturbation whose norm is provably small relative to the spectral gap separating
    signal eigenvalues from the bulk
  - Degree-like concentration so that the perturbation norm scales as O(√α) rather
    than O(α)
  produces:
  - Tight O(√perturbation) eigenvalue displacement bounds (square-root improvement
    over classical Bauer-Fike)
  - Rigorous isolation of signal eigenvalues inside or outside the spectral bulk with
    multiplicity preservation
  conflicts_with:
  - Dilute regime where degrees are not concentrated (perturbation norm is not O(√α))
  - Reference matrix whose Hermitian block is not unitarily diagonalizable (κ(P) ≫
    1)
operator_card:
  operator_class: spectral_or_eigen_relaxation
  abstract_form: 'A quadratic-eigenvalue-problem-specific Bauer-Fike theorem replaces
    the full linearization condition number κ(Q) with √κ(P) of only the Hermitian
    block, yielding a square-root-tighter eigenvalue displacement bound that resolves
    signal eigenvalues buried inside the spectral bulk.

    '
  before_state: 'A non-Hermitian linearization matrix H whose spectrum encodes structural
    information, with a reference matrix H₀ whose spectrum is explicitly computable
    via a Hermitian block, and a perturbed matrix H differing from H₀ by a small-norm
    perturbation.

    '
  obstacle: 'The classical Bauer-Fike theorem bounds eigenvalue displacement by κ(Q)·‖E‖,
    where Q diagonalizes the full non-Hermitian linearization; κ(Q) can blow up (e.g.,
    O(√(1/p))) in sparse regimes, making the bound too loose to resolve eigenvalues
    at distance o(√α) from the bulk edge.

    '
  transformation: 'Exploit the QEP structure of H₀ (Hermitian block Â diagonalized
    by unitary P with κ(P)=1, diagonal coupling block X) to derive a new Bauer-Fike
    bound √(κ(P)·‖X−Y‖) = √‖X−Y‖, a square-root improvement over the classical κ(Q)·‖E‖
    bound.

    '
  invariant_exploited: 'The Hermitian block Â is unitarily diagonalizable (κ(P)=1),
    so the condition number of the full linearization is never needed; only the norm
    of the perturbation to the diagonal coupling block matters, and its square root
    is the effective displacement scale.

    '
  cost_paid: 'Requires the reference matrix to have an explicit QEP decomposition
    with a Hermitian block; requires degree-like concentration to ensure ‖X−Y‖ = O(√α);
    does not extend to non-Hermitian reference blocks or to regimes without concentration.

    '
  preconditions:
  - The linearization matrix must decompose into a Hermitian block and a diagonal
    coupling block (QEP structure)
  - The Hermitian block must be unitarily diagonalizable (always true for symmetric/Hermitian
    matrices)
  - The perturbation to the coupling block must have norm O(√α) with α controlling
    the spectral scale
  - The signal eigenvalues of the reference matrix must be separated from the bulk
    by more than the perturbation scale
  failure_modes:
  - In the dilute regime (degrees not concentrated), ‖X−Y‖ is not O(√α) and the tight
    bound degenerates
  - If the Hermitian block is replaced by a non-Hermitian block, κ(P) is no longer
    1 and the square-root improvement vanishes
  - If the spectral gap between signal eigenvalues and the bulk is smaller than O(α^{1/4}),
    multiplicity preservation cannot be guaranteed
sources:
- id: ARXIV-1907.05603
  title: Eigenvalues of the non-backtracking operator detached from the bulk
  url: https://arxiv.org/abs/1907.05603
solves:
- P-eigenvalues-of-the-non-backtracking-operator-detached-fr
uses:
- ihara-bass-spectral-lifting
- qep-specific-bauer-fike-perturbation
- hermitian-block-unitary-diagonalization
- degree-concentration-perturbation
breaks_obstacle:
- non-hermitian-linearization-ill-conditioning
- loose-classical-bauer-fike-bound-in-sparse-regime
depends_on: []
combines_with:
- ARXIV-1907.00847
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 56.79
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** For a stochastic block model with connection probabilities $p,q = \omega(\log n)/n$, the non-backtracking operator's spectrum contains two real eigenvalues isolated *inside* the bulk at positions $\alpha/\beta + o(1)$ and $1$, answering a question posed in prior work about their existence [s:002][s:015].
- **The Trick:** A modified Bauer-Fike theorem tailored for quadratic eigenvalue problems (QEPs) replaces the classical condition number $\kappa(Q)$ of the full linearization matrix with $\sqrt{\kappa(P)}$, where $P$ diagonalizes only the Hermitian block $\hat{A}$—yielding a dramatically tighter perturbation bound that makes the insider eigenvalues provable [s:035][s:039].
- **Counterfactual:** Without this QEP-specific Bauer-Fike variant, the classical bound $\kappa(Q)\|X-Y\|$ would be too loose (potentially $O(\sqrt{1/p})$ in the dilute regime), and the existence of eigenvalues at $1$ and near $\alpha/\beta$ inside the bulk would not follow [s:019][s:039].

## 1. What Was the Problem?

The non-backtracking operator $B$ of a graph is a $2|E| \times 2|E|$ non-Hermitian matrix whose spectrum encodes community structure [s:003][s:004]. For a stochastic block model $G(n,p,q)$ with two equal-sized blocks and connection probabilities $p,q = \omega(\log n)/n$, prior numerical observations showed that beyond the two "outlier" eigenvalues near $\alpha$ and $\beta$ (the mean degree and mean difference degree), there exist real eigenvalues *inside* the spectral bulk—specifically near $\alpha/\beta$ and at $1$ [s:005][s:006]. The question posed in prior work was whether these "bulk insiders" exist rigorously [s:002][s:006]. The Ihara-Bass formula connects $B$'s spectrum to a quadratic eigenvalue problem via the matrix $H = \begin{bmatrix} A & I-D \\ I & 0 \end{bmatrix}$, where $D$ is the degree matrix [s:011]. The challenge is that $H$ is non-Hermitian and its spectrum cannot be read off directly from $A$'s spectrum without sharp perturbation control [s:028].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The standard approach to relate $H$'s spectrum to $A$'s spectrum uses the classical Bauer-Fike theorem, which bounds eigenvalue displacement by $\kappa(Q)\|E\|$, where $Q$ is the diagonalization matrix of the full $2n \times 2n$ linearization $H_0$ [s:029][s:039]. However, $H_0$ is non-Hermitian, so $Q$ can be severely ill-conditioned—in prior work on Erdős-Rényi graphs, the bound $\kappa(Q) \leq O(\sqrt{1/p})$ was obtained, which blows up in sparse regimes [s:039]. This loose bound cannot resolve eigenvalues that sit deep inside the bulk at distance $o(\sqrt{\alpha})$ from the spectral circle, because the perturbation error swamps the signal [s:019][s:039]. Additionally, in the dilute regime where degrees are not concentrated, the perturbation framework itself breaks down because the graph is far from "roughly regular" [s:023].

## 3. What Solution Worked

The author introduces a Bauer-Fike theorem specifically designed for quadratic eigenvalue problems [s:030][s:035]. The key insight is that $H_0 = \begin{bmatrix} \hat{A} & X \\ I & 0 \end{bmatrix}$ has a QEP structure where $\hat{A}$ is Hermitian (so diagonalizable by a unitary $P$ with $\kappa(P)=1$) and $X$ is diagonal [s:034][s:039]. The new theorem bounds eigenvalue displacement by $\sqrt{\kappa(P)}\sqrt{\|X-Y + \mu(\hat{A}-\hat{B})\|}$, which when $\hat{A}=\hat{B}$ reduces to $\sqrt{\kappa(P)\|X-Y\|}$—a square-root improvement over the classical bound [s:035][s:038]. Applied to the SBM where $H$ differs from $H_0$ only in the degree matrix perturbation $D - \alpha I$, this yields perturbation bounds of order $\sqrt{\alpha}$, sharp enough to isolate eigenvalues at $\alpha/\beta$ and $1$ inside the bulk [s:019][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the non-backtracking spectrum via $H$:** The Ihara-Bass formula gives $\det(B - zI) = (z^2-1)^{|E|-|V|}\det(z^2 I - zA + D - I)$, so the non-trivial spectrum of $B$ equals the eigenvalues of $H = \begin{bmatrix} A & I-D \\ I & 0 \end{bmatrix}$ [s:011].
2. **Construct the reference matrix $H_0$:** Replace $D$ by $\alpha I$ (the mean degree) to get $\hat{H}_0 = \begin{bmatrix} A & (1-\alpha)I \\ I & 0 \end{bmatrix}$, whose eigenvalues are explicitly $\frac{\lambda_k \pm \sqrt{\lambda_k^2 + 4(\alpha-1)}}{2}$ for each eigenvalue $\lambda_k$ of $A$ [s:026][s:028].
3. **Establish adjacency spectrum concentration:** Under assumption (A), with high probability $\lambda_1(A) \approx \alpha$, $\lambda_2(A) \approx \beta$, and all other eigenvalues are $O(\sqrt{\alpha})$ [s:042].
4. **Compute reference insider eigenvalues:** For $\lambda_1 \approx \alpha$, the quadratic $z^2 - \alpha z - (1-\alpha) = 0$ gives roots near $\alpha$ and $-(1-\alpha)/\alpha \approx 0$; for $\lambda_2 \approx \beta$, the roots are near $\beta$ and $-\alpha/\beta$—but the relevant insider is at $\alpha/\beta$ from the reciprocal structure [s:015][s:017].
5. **Apply the QEP Bauer-Fike theorem:** The perturbation $X - Y = (I-D) - (1-\alpha)I = \alpha I - D$ has $\|\alpha I - D\| = O(\sqrt{\alpha})$ by degree concentration, and $\kappa(P)=1$ since $A$ is symmetric, giving eigenvalue displacement $O(\alpha^{1/4})$—tight enough to resolve insiders at distance $o(\sqrt{\alpha})$ from the bulk edge [s:035][s:038][s:039].
6. **Conclude the full spectral description:** Four real outliers emerge (two outside at $\alpha + O(\alpha^{3/4})$ and $\beta + O(\alpha^{3/4})$, two inside at $\alpha/\beta + o(1)$ and $1$), with all remaining eigenvalues within $o(\sqrt{\alpha})$ of the circle of radius $\sqrt{\alpha-1}$ [s:015].

## 5. Concrete Walkthrough / Core Equation

Let us verify the core algebraic relation from Lemma 1: for a $2 \times 2$ Hermitian matrix $\hat{A}$ with eigenvalues $\lambda_1, \lambda_2$ and $\eta = 1-\alpha$, the eigenvalues of $\hat{H}_0 = \begin{bmatrix} \hat{A} & \eta I \\ I & 0 \end{bmatrix}$ satisfy $z^2 - z\lambda_k - \eta = 0$ for each $k$ [s:026]. We construct a toy example with $\hat{A} = \text{diag}(5, 2)$ and $\eta = -3$ (corresponding to $\alpha = 4$), then verify numerically that the eigenvalues of $\hat{H}_0$ match the quadratic formula predictions. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy: A_hat = diag(5, 2), eta = -3 (i.e., alpha=4, so I-D replaced by eta*I)
A_hat = np.diag([5.0, 2.0])
eta = -3.0  # represents (1 - alpha) where alpha = 4

# Build H0 = [[A_hat, eta*I], [I, 0]]
n = 2
H0 = np.zeros((2*n, 2*n))
H0[:n, :n] = A_hat
H0[:n, n:] = eta * np.eye(n)
H0[n:, :n] = np.eye(n)
H0[n:, n:] = np.zeros((n, n))

# Compute eigenvalues of H0
eig_H0 = np.linalg.eigvals(H0)

# Predicted eigenvalues from quadratic formula: z^2 - lambda_k * z - eta = 0
# For lambda_1 = 5: z = (5 +- sqrt(25 + 4*(-3)))/2 = (5 +- sqrt(13))/2
# For lambda_2 = 2: z = (2 +- sqrt(4 + 4*(-3)))/2 = (2 +- sqrt(-8))/2 = 1 +- i*sqrt(2)
lam1, lam2 = 5.0, 2.0
disc1 = np.sqrt(lam1**2 + 4*eta)  # sqrt(13), real
disc2 = 1j * np.sqrt(-(lam2**2 + 4*eta))  # i*sqrt(8), complex (discriminant is negative)
pred1 = (lam1 + disc1) / 2
pred2 = (lam1 - disc1) / 2
pred3 = (lam2 + disc2) / 2
pred4 = (lam2 - disc2) / 2

predicted = np.array([pred1, pred2, pred3, pred4])

# Match each actual eigenvalue to its closest predicted eigenvalue
for p in predicted:
    idx = np.argmin(np.abs(eig_H0 - p))
    assert np.allclose(eig_H0[idx], p, atol=1e-12), f"No match for {p}, got {eig_H0[idx]}"

print("Toy check passed: eigenvalues of H_0 match quadratic formula predictions.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The proof relies critically on assumption (A): $p, q = \omega(\log n)/n$ with $|p-q|/(p+q)$ bounded away from zero [s:008]. This ensures degrees concentrate around $\alpha$ (making $\|D - \alpha I\| = O(\sqrt{\alpha})$) and that the adjacency matrix has exactly two separated outliers at $\alpha$ and $\beta$ [s:009][s:042]. The method **breaks in the dilute regime** where $p, q = \Theta(1/n)$ because degrees are no longer concentrated—the key bottleneck is the lack of degree profile concentration, which invalidates the perturbation analysis entirely [s:022][s:023]. The QEP Bauer-Fike theorem itself is general and applies to any QEP with a QEP-diagonalizable reference matrix, but its utility requires the perturbation $\|X - Y\|$ to be small relative to the spectral gap separating insiders from the bulk [s:035][s:039]. The multiplicity-preservation clause (via the complex argument principle) ensures that isolated eigenvalues remain isolated under perturbation, which is essential for proving that exactly two insiders survive [s:035][s:037].
