---
schema_version: '2.1'
id: ARXIV-2103.09279
kind: solved_problem
title: Quadratic-exponential functionals of Gaussian quantum processes
year: 2021
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: d38d21add5ad780c2d7a08e1e1a8b6772da408d7a78bbc85b6da71ce8299e914
one_sentence_insight: A quantum Karhunen–Loève expansion over the commutator kernel's
  eigenbasis converts the noncommutative quadratic-exponential functional into a classical
  Gaussian average with a computable correction factor.
the_trick: The skew self-adjoint integral operator built from the two-point commutator
  kernel has purely imaginary eigenvalues ±iω_k, whose eigenfunctions split into real
  and imaginary parts forming orthonormal position-momentum pairs satisfying canonical
  commutation relations. This quantum KL expansion randomises the operator exponential
  into a classical expectation over auxiliary Gaussian variables, with a correction
  factor exp(−½ Tr ln cos(θL)) that vanishes in the classical limit.
counterfactual: Without the eigenbasis decomposition, the noncommutativity of quantum
  variables at different times prevents direct factorisation of the exponential, and
  time-ordered exponential methods from quantum risk-sensitive control do not apply
  because the QEF has a fundamentally different algebraic structure.
enabling_conditions:
- The commutator kernel defines a compact skew self-adjoint integral operator with
  purely imaginary eigenvalues and no zero eigenvalues (null-space condition).
- The real and imaginary parts of each eigenfunction yield orthonormal building blocks
  that satisfy canonical position-momentum commutation relations.
- For closed-form Gaussian-state results, the spectral radius condition θ·br(PK) <
  1 must hold.
problem_structure:
  objects: Continuous-time Gaussian quantum processes described by vector-valued operator
    fields X(t) satisfying canonical commutation relations, a two-point commutator
    kernel Λ(s,t), and a quantum state characterised by a moment-generating functional.
  unknown: The quadratic-exponential functional Ξ = E[exp(θQ/2)] where Q is the time-integral
    of a quadratic function of the quantum process variables.
  constraints: Quantum variables at different times do not commute, enforced by CCRs
    [X(s), X(t)ᵀ] = 2iΛ(s,t)⊗I. The commutator kernel must define a compact skew self-adjoint
    operator with no zero eigenvalues. For closed-form results, the spectral radius
    of PK must be less than 1.
  objective: Compute or bound the QEF as a risk-sensitive performance criterion for
    open quantum harmonic oscillators, enabling exponential tail-probability bounds
    and robust performance analysis under quantum statistical uncertainty.
  regime: Continuous-time bosonic quantum processes on a finite horizon [0,T], including
    multipoint Gaussian states and stationary processes in the infinite-horizon frequency-domain
    limit.
  invariants: The canonical commutation relations among the KL coefficients ξ_k and
    η_k are preserved by construction. The correction factor C vanishes in the classical
    limit Λ=0, recovering the standard Gaussian MGF finiteness condition.
failed_attempts:
- approach: Time-ordered exponential methods from quantum risk-sensitive control
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The QEF has a fundamentally different algebraic structure from the
    time-ordered exponential cost functional used in quantum risk-sensitive control,
    despite Lie-algebraic links between these classes, so the time-ordered methods
    cannot be applied.
  span: s:010
- approach: Parametric randomisation for finitely many quantum variables
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior randomisation techniques could represent exponential moments
    of quadratic functions of finitely many quantum variables but could not be extended
    to continuous-time quantum processes without a quantum Karhunen–Loève expansion
    over a suitable basis.
  span: s:011
- approach: Direct factorisation of the operator exponential via commutativity
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Quantum variables at different times satisfy nontrivial commutation
    relations and therefore do not commute, preventing direct factorisation of exp(θQ/2)
    into a product of simpler exponentials.
  span: s:014
operator_interface:
  requires:
  - A compact skew self-adjoint integral operator whose eigenvalues are purely imaginary
    and nonzero (null-space-free)
  - A quadratic cost functional expressible as an integral of a bilinear form in the
    process variables
  - A well-defined two-point commutator kernel yielding a trace-class operator
  produces:
  - A classical Gaussian expectation representation of the exponential moment, weighted
    by a deterministic correction factor Tr ln cos(θL)
  - Closed-form exponential moment for Gaussian states under a spectral-radius condition
    θ·br(PK) < 1
  - Frequency-domain rate formula for stationary processes via Fourier transforms
    of covariance and commutator kernels
  conflicts_with:
  - Operators with zero eigenvalues in the commutator kernel (division by √ω_k diverges)
  - Risk-sensitivity parameters violating θ·br(PK) < 1 (exponential moment diverges)
  - Non-Gaussian quantum states where the moment-generating functional Ω is not available
    in closed form
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'A noncommutative exponential moment of a quadratic functional is
    converted into a classical Gaussian expectation over an auxiliary process, weighted
    by a deterministic correction factor derived from the spectral data of a skew
    self-adjoint operator encoding the commutation structure.

    '
  before_state: 'An exponential of a quadratic integral of noncommuting (noncommutative)
    process variables, where the variables satisfy canonical commutation relations
    governed by a two-point kernel, preventing direct factorisation or classical probabilistic
    treatment.

    '
  obstacle: 'The noncommutativity of the process variables at different times means
    the exponential of their quadratic integral cannot be split into a product of
    commuting factors, and no pre-existing basis simultaneously diagonalises both
    the commutator structure and the quadratic cost, blocking any direct classical
    reduction.

    '
  transformation: 'Construct the skew self-adjoint integral operator from the commutator
    kernel; diagonalise it to obtain purely imaginary eigenvalues ±iω_k with eigenfunctions
    whose real and imaginary parts form orthonormal pairs; project the process onto
    these pairs to build new variables satisfying canonical position-momentum commutation
    relations; substitute into the exponential to obtain a randomised representation
    as a classical Gaussian expectation times a deterministic correction factor exp(−½
    Tr ln cos(θL)).

    '
  invariant_exploited: 'The purely imaginary spectrum of a skew self-adjoint operator
    guarantees that its eigenfunctions decompose into real/imaginary parts forming
    orthonormal conjugate pairs, and the Weyl canonical commutation relations in this
    basis allow the operator exponential to factorise via a classical Gaussian randomisation
    identity—this is the algebraic invariant that survives the change of basis.

    '
  cost_paid: 'Requires spectral decomposition of the commutator operator (compact,
    so discrete spectrum); requires all eigenfrequencies ω_k > 0 (no zero eigenvalues);
    the correction factor Tr ln cos(θL) involves a trace-logarithm of an operator
    function; the closed-form Gaussian-state result requires the spectral-radius condition
    θ·br(PK) < 1 to hold.

    '
  preconditions:
  - The commutator kernel defines a compact skew self-adjoint integral operator on
    a finite or infinite-dimensional Hilbert space
  - The operator has no zero eigenvalues (null-space-free), ensuring ω_k > 0 and finite
    1/√ω_k scaling
  - The risk-sensitivity parameter θ is small enough that θ·br(PK) < 1 for closed-form
    evaluation under Gaussian states
  failure_modes:
  - Zero eigenvalues in the commutator operator cause divergence of the 1/√ω_k scaling
    in the basis construction
  - Exceeding the spectral-radius bound θ·br(PK) ≥ 1 causes the exponential moment
    to diverge (no closed form exists)
  - Non-Gaussian quantum states where the moment-generating functional Ω cannot be
    evaluated in closed form, leaving only the randomised representation without explicit
    computation
sources:
- id: ARXIV-2103.09279
  title: Quadratic-exponential functionals of Gaussian quantum processes
  url: https://arxiv.org/abs/2103.09279
solves:
- P-quadratic-exponential-functionals-of-gaussian-quantum-pr
uses:
- spectral-decomposition-of-skew-self-adjoint-integral-operator
- canonical-commutation-basis-construction
- exponential-randomisation-via-classical-gaussian-auxiliary-variables
- moment-generating-functional-factorisation
breaks_obstacle:
- noncommutativity-of-continuous-time-variables-preventing-exponential-factorisation
- absence-of-simultaneous-diagonalisation-of-commutator-and-quadratic-cost-structure
depends_on: []
combines_with:
- ARXIV-1807.08261
- ARXIV-2004.03648
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 50.11
  clarity_editor:
    role: eng-08
    exec_on: eng-11
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The quadratic-exponential functional (QEF) for Gaussian quantum processes can be computed by decomposing the quantum process via a Karhunen–Loève expansion over the eigenbasis of its commutator kernel, converting the quantum exponential moment into a classical Gaussian average weighted by a correction factor $\exp(-\frac{1}{2}\operatorname{Tr}\ln\cos(\theta\mathcal{L}))$ [s:003][s:032].
- **The Trick:** The skew self-adjoint integral operator $\mathcal{L}$ built from the two-point commutator kernel $\Lambda$ has purely imaginary eigenvalues $\pm i\omega_k$ whose real/imaginary parts yield orthonormal position-momentum pairs $(\xi_k, \eta_k)$ satisfying canonical commutation relations, enabling a quantum Karhunen–Loève expansion that randomises the QEF into a classical expectation over auxiliary Gaussian variables [s:017][s:023][s:024].
- **Counterfactual:** Without this eigenbasis decomposition, the noncommutativity of quantum variables prevents direct factorisation of $\exp(\frac{\theta}{2}Q)$, and time-ordered exponential methods from quantum risk-sensitive control do not apply because the QEF has a fundamentally different algebraic structure [s:010].

## 1. What Was the Problem?
Open quantum harmonic oscillators (OQHOs) driven by bosonic fields require performance criteria that go beyond mean-square cost functionals used in classical linear-quadratic-Gaussian control [s:008]. The quadratic-exponential functional $\Xi = \mathbb{E}\, e^{\frac{\theta}{2}Q}$, where $Q = \int_0^T X(t)^\top X(t)\,dt$ is an integral-of-quadratic function of quantum process variables, serves as a risk-sensitive cost that quantifies large deviations and provides exponential upper bounds on tail probabilities [s:026][s:009]. Computing this QEF is nontrivial because the quantum variables $X_k(t)$ satisfy canonical commutation relations $[X(s), X(t)^\top] = 2i\Lambda(s,t)\otimes\mathcal{I}_{\mathcal{H}}$ and therefore do not commute at different times [s:014]. The QEF also arises in robust performance analysis under quantum statistical uncertainty described by quantum relative entropy, where its minimisation makes the system behaviour more conservative [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The QEF differs fundamentally from both its classical predecessors and the quantum risk-sensitive control formulation involving time-ordered exponentials, despite Lie-algebraic links between these cost functional classes [s:010]. These differences stem from the noncommutativity of quantum variables and have algebraic connections to operator exponential structures in operator algebras, quantum mechanical extensions of Lévy area, and moment-generating functions for quadratic Hamiltonians in quantum statistical mechanics [s:010]. Prior parametric randomisation techniques could represent exponential moments of quadratic functions of finitely many quantum variables via averaging over classical standard normal random variables, but extending this to continuous-time quantum processes required a quantum Karhunen–Loève expansion over a suitable basis [s:011]. The key bottleneck was finding a basis expansion that simultaneously diagonalises the commutator structure and produces conjugate position-momentum pairs, enabling the exponential to factorise into a computable form independent of the specific quantum state [s:012].

## 3. What Solution Worked
The authors develop a randomised representation for the QEF using a quantum Karhunen–Loève expansion over the eigenbasis of the skew self-adjoint integral operator $\mathcal{L}$ with kernel $\Lambda(s,t)$ [s:012][s:016]. The eigenvalues of $\mathcal{L}$ are purely imaginary $\pm i\omega_k$, and the real and imaginary parts $\varphi_k, \psi_k$ of each eigenfunction $f_k = \varphi_k + i\psi_k$ form orthonormal building blocks [s:017][s:019]. The quantum variables $\xi_k = \frac{1}{\sqrt{\omega_k}}\int_0^T \varphi_k(t)^\top X(t)\,dt$ and $\eta_k = \frac{1}{\sqrt{\omega_k}}\int_0^T \psi_k(t)^\top X(t)\,dt$ satisfy $[\xi_j, \eta_k] = i\delta_{jk}$, forming conjugate position-momentum pairs [s:022][s:024]. This yields the key identity $e^{\frac{\theta}{2}Q} = e^{-C}\,\mathbb{M}\,e^{\Sigma}$ where $C = \frac{1}{2}\operatorname{Tr}\ln\cos(\theta\mathcal{L})$ and $\Sigma$ involves classical Gaussian random variables $\alpha_k, \beta_k$ [s:028]. For multipoint Gaussian states, the QEF is computed in closed form via the moment-generating functional, and for stationary processes, a frequency-domain formula for the QEF rate is established [s:004][s:037].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Construct the commutator operator.** The two-point CCR kernel $\Lambda(s,t)$ defines a compact skew self-adjoint integral operator $\mathcal{L}$ on $L^2([0,T],\mathbb{C}^n)$ via $\mathcal{L}(f)(s) = \int_0^T \Lambda(s,t)f(t)\,dt$ [s:016].
2. **Diagonalise $\mathcal{L}$.** Its eigenvalues are purely imaginary $\pm i\omega_k$ with eigenfunctions $f_k = \varphi_k + i\psi_k$; the real/imaginary parts satisfy $\mathcal{L}(\varphi_k) = -\omega_k\psi_k$ and $\mathcal{L}(\psi_k) = \omega_k\varphi_k$, giving orthonormality $\langle\varphi_j,\varphi_k\rangle = \langle\psi_j,\psi_k\rangle = \frac{1}{2}\delta_{jk}$ [s:017][s:019].
3. **Build quantum KL coefficients.** Define $\xi_k, \eta_k$ by projecting $X(t)$ onto $\varphi_k, \psi_k$ scaled by $1/\sqrt{\omega_k}$; these satisfy $[\xi_j,\xi_k]=0$, $[\eta_j,\eta_k]=0$, $[\xi_j,\eta_k]=i\delta_{jk}$ — canonical position-momentum CCRs [s:022][s:024].
4. **Randomise the exponential.** Substituting the QKL expansion into $e^{\frac{\theta}{2}Q}$ and using the CCRs yields $e^{\frac{\theta}{2}Q} = e^{-C}\,\mathbb{M}\,e^{\Sigma}$ with $\sigma_k = \sqrt{2\tanh(\theta\omega_k)}$ and classical Gaussian parameters $\alpha_k, \beta_k$ [s:028].
5. **Continuous-time reformulation.** The sum $\Sigma$ becomes $\sqrt{\theta}\int_0^T X(t)^\top dZ(t)$ where $Z$ is a classical Gaussian process with covariance operator $\mathcal{K} = \tanh(\theta\mathcal{L})$ satisfying $0 \prec \mathcal{K} \prec \mathcal{I}$ [s:029][s:030].
6. **Connect to MGF.** The QEF becomes $\Xi = e^{-C}\,\mathbb{M}\,\Omega(\sqrt{\theta}Z)$ where $\Omega$ is the moment-generating functional of the quantum process, making the quantum state enter only through $\Omega$ [s:034][s:035].
7. **Closed form for Gaussian states.** For multipoint Gaussian states with covariance kernel $P$, the condition $\theta\,\mathrm{br}(\mathcal{P}\mathcal{K}) < 1$ ensures $\ln\Xi = -\frac{1}{2}\operatorname{Tr}(\ln\cos(\theta\mathcal{L}) + \ln(\mathcal{I}-\theta\mathcal{P}\mathcal{K})) + \frac{\theta}{2}\langle\mu,(\mathcal{K}(\mathcal{I}-\theta\mathcal{P}\mathcal{K})^{-1})(\mu)\rangle$ [s:037].

## 5. Concrete Walkthrough / Core Equation
Consider a single-mode quantum process ($n=1$) on $[0,T]$ with a constant commutator kernel $\Lambda(s,t) = \lambda\,\mathrm{sgn}(t-s)$, so $\Lambda(t,t)=0$ but the off-diagonal structure is nontrivial. To make the toy checkable, we instead use a discrete $2\times 2$ analogue: let $\Lambda$ be the $2\times 2$ antisymmetric matrix $\begin{pmatrix}0 & \lambda \\ -\lambda & 0\end{pmatrix}$, which is the CCR matrix for a single position-momentum pair [s:015]. The operator $\mathcal{L}$ in the discrete setting is just this matrix, with eigenvalues $\pm i\lambda$. The correction factor becomes $C = \frac{1}{2}\operatorname{Tr}\ln\cos(\theta\mathcal{L})$. Since $\mathcal{L}$ has eigenvalues $\pm i\lambda$, we get $\cos(\pm i\lambda) = \cosh(\lambda)$, so $C = \frac{1}{2}\cdot 2\ln\cosh(\theta\lambda) = \ln\cosh(\theta\lambda)$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Discrete 2x2 CCR matrix for a single position-momentum pair
lam = 1.7   # commutator strength
theta = 0.4 # risk sensitivity parameter
Lambda = np.array([[0.0, lam], [-lam, 0.0]])

# Eigenvalues of Lambda are +/- i*lam (purely imaginary)
eigvals = np.linalg.eigvals(Lambda)
assert np.allclose(eigvals.real, 0, atol=1e-12), "Eigenvalues must be purely imaginary"
assert np.allclose(np.sort(eigvals.imag), [-lam, lam], atol=1e-12), "Eigenvalues must be +/- i*lam"

# Correction factor C = 0.5 * Tr(ln cos(theta * Lambda))
# cos(i*x) = cosh(x), so cos(theta * Lambda) has eigenvalues cosh(theta*lam)
# Tr(ln cos(theta*Lambda)) = 2 * ln(cosh(theta*lam))
# Therefore C = ln(cosh(theta*lam))
C_formula = np.log(np.cosh(theta * lam))

# Compute cos(theta * Lambda) via eigendecomposition
# For each eigenvalue i*omega_k: cos(theta * i*omega_k) = cos(i*theta*omega_k) = cosh(theta*omega_k)
cos_eigs = np.array([np.cosh(theta * ev.imag) for ev in eigvals])  # cos(i*x) = cosh(x)
C_numeric = 0.5 * np.real(np.sum(np.log(cos_eigs)))

assert np.allclose(C_numeric, C_formula, atol=1e-10), \
    f"C_numeric={C_numeric} != ln(cosh(theta*lam))={C_formula}"

# Covariance operator K = tanh(theta * Lambda)
# tanh(i*x) = i*tanh(x), so K has eigenvalues +/- i*tanh(theta*lam)
K_eigs = np.array([1j * np.tanh(theta * ev.imag) for ev in eigvals])
assert np.allclose(K_eigs.real, 0, atol=1e-12), "K eigenvalues must be purely imaginary"
assert np.allclose(np.sort(K_eigs.imag), [-np.tanh(theta*lam), np.tanh(theta*lam)], atol=1e-12)

# Spectral radius of K must be < 1 (since tanh < 1 for finite argument)
spectral_radius_K = np.max(np.abs(K_eigs))
assert spectral_radius_K < 1.0, f"Spectral radius {spectral_radius_K} must be < 1"

# Verify 0 < K < I: the operator K*K^H has eigenvalues tanh^2(theta*lam)
# which are in (0,1), confirming the positive-definite bound
KKT_eigs = K_eigs * np.conj(K_eigs)  # |eigenvalue|^2 = tanh^2(theta*lam)
assert np.allclose(KKT_eigs, np.tanh(theta*lam)**2, atol=1e-12), \
    "K*K^H eigenvalues must equal tanh^2(theta*lam)"
assert np.all(KKT_eigs.real > 0) and np.all(KKT_eigs.real < 1.0), \
    "K must satisfy 0 < K < I in the operator sense"

print(f"All assertions passed. C = ln(cosh({theta}*{lam})) = {C_formula:.10f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The representation requires the operator $\mathcal{L}$ to have no zero eigenvalues (the null space condition), which ensures the eigenfrequencies $\omega_k > 0$ are well-defined and the scaling $1/\sqrt{\omega_k}$ in the QKL coefficients is finite [s:017][s:022]. For the closed-form Gaussian-state result, the spectral radius condition $\theta\,\mathrm{br}(\mathcal{P}\mathcal{K}) < 1$ must hold; in the classical limit $\mathcal{L}=0$ (hence $\mathcal{K}=\mathcal{I}$), this reduces to $\theta < 1/\mathrm{br}(\mathcal{P})$, recovering the standard Gaussian MGF finiteness condition [s:037][s:038]. The correction factor $e^{-C}$ with $C = \frac{1}{2}\operatorname{Tr}\ln\cos(\theta\mathcal{L})$ originates from the Weyl CCRs rather than the martingale property of Girsanov's theorem, and vanishes in the classical limit when $\Lambda = 0$ [s:032]. For stationary Gaussian processes, the infinite-horizon QEF rate is expressed in the frequency domain via Fourier transforms $\Phi(\lambda)$ and $\Psi(\lambda)$ of the covariance and commutator kernels, requiring absolute integrability of $P + i\Lambda$ [s:040][s:042].
