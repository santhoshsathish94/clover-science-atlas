---
schema_version: '2.1'
id: ARXIV-2103.01497
kind: solved_problem
title: Mean field limit of point vortices with environmental noises to deterministic
  2D Navier-Stokes equations
year: 2021
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 8b3c453262c0bd69ffb8538f62950f957c74409e82af564682e50897bea4f329
one_sentence_insight: Point vortices on the 2D torus driven by shared environmental
  noise, with amplitude scaled as 2√ν/‖θᴺ‖, converge to deterministic 2D Navier-Stokes
  weak solutions in the mean-field limit.
the_trick: 'A rescaled relative entropy functional h_N(F) = (1/N)∫F log F is shown
  to be non-increasing in time because both the drift and noise vector fields are
  divergence-free on the product torus, yielding a uniform-in-N entropy bound. This
  single bound is then used twice: to kill the off-diagonal cross-terms in the martingale''s
  quadratic variation (preventing the stochastic remainder from blowing up), and via
  Young''s inequality to bound the expected Hamiltonian, which prevents particle concentration
  and ensures the nonlinear interaction converges.'
counterfactual: Without the entropy estimate, the two-particle joint density can concentrate
  on the diagonal, making the nonlinear interaction term diverge and the martingale's
  off-diagonal contribution fail to vanish. No Fisher information estimate is available
  in the environmental-noise setting, so the entropy bound is the only handle on particle
  proximity.
enabling_conditions:
- Initial vorticity data has a density f₀ with finite relative entropy h₁(f₀) < ∞.
- Noise scaling satisfies ε_N² Q_N(x) → 0 for all x ≠ 0 on 𝕋², ensuring off-diagonal
  martingale terms vanish.
- Noise amplitudes satisfy the symmetry θ_k = θ_j whenever |k| = |j|, making the Itô
  correction isotropic (proportional to I₂).
- The drift and noise vector fields are divergence-free on 𝕋²ᴺ, guaranteeing the entropy
  is non-increasing.
problem_structure:
  objects: N point vortices on the 2D torus 𝕋² interacting via the singular Biot-Savart
    kernel K (|K(x)| ~ 1/(2π|x|)), perturbed by a shared space-time environmental
    noise field W(t,x). The macroscopic state is the empirical measure Sᴺₜ = (1/N)Σ
    δ_{Xᵢ}.
  unknown: Whether the empirical measure Sᴺₜ converges weakly, as N → ∞, to a weak
    solution of the deterministic 2D Navier-Stokes equations in vorticity form ∂ₜξ
    + (K*ξ)·∇ξ = νΔξ.
  constraints: The noise is environmental (same field evaluated at each particle's
    position), so martingale cross-terms are correlated across all N particles. The
    noise amplitude ε_N must be scaled so that ε_N² Q_N(0) = 2νI₂, producing exactly
    the viscosity term. No Fisher information estimate is available.
  objective: Prove weak convergence of Sᴺₜ to a deterministic viscous PDE solution
    in C([0,T]; H⁻ˢ(𝕋²)) for s > 1, with the stochastic martingale term vanishing
    in the limit.
  regime: Mean-field limit N → ∞ on the 2D torus, with noise amplitude ε_N → 0 at
    a rate calibrated to produce finite viscosity ν. The solution is weak (L²(0,T;
    H⁻¹)), which is below the uniqueness threshold.
  invariants: The rescaled relative entropy h_N(Fᴺₜ) ≤ h₁(f₀) is non-increasing in
    time. The expected Hamiltonian ℋ_N is uniformly bounded in N and t. The identity
    Σₖ θₖ² (σₖ⊗σₖ) = ½‖θᴺ‖²I₂ holds pointwise, encoding isotropy of the noise correction.
failed_attempts:
- approach: Standard mean-field limit with independent additive noise per particle
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: When each particle carries its own independent noise, the martingale
    term in the empirical measure equation has independent contributions whose quadratic
    variation scales as 1/N and vanishes by standard arguments. This argument breaks
    completely for environmental noise, where the same space-time field acts on all
    particles, creating correlated cross-terms in the martingale that do not decouple
    and whose quadratic variation involves the two-particle joint density, which could
    concentrate and blow up.
  span: s:006
- approach: Fisher information estimate to control particle proximity (as in independent-noise
    case)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: In the independent-noise setting, a Fisher information bound was
    available to directly control how close particles get to each other, preventing
    diagonal concentration of the two-particle density. In the environmental-noise
    setting, no such Fisher information estimate exists, leaving the off-diagonal
    martingale terms and the nonlinear interaction uncontrolled without an alternative
    tool.
  span: s:028
operator_interface:
  requires:
  - A many-particle system whose empirical measure tracks a macroscopic field on a
    compact domain
  - A divergence-free drift and noise structure on the joint configuration space
  - Finite initial relative entropy of the joint density with respect to the reference
    measure
  - A noise amplitude scaling calibrated so the Itô correction reproduces the target
    dissipation coefficient
  produces:
  - Weak solutions of a deterministic viscous PDE in vorticity (or analogous) form
    as the particle number diverges
  - Uniform-in-N entropy bound preventing macroscopic concentration of the empirical
    measure
  - Tightness of the empirical measure sequence in a negative-order Sobolev space
  conflicts_with:
  - Noise structures lacking divergence-free symmetry on the joint configuration space
    (entropy bound fails)
  - Regimes requiring strong uniqueness of the limiting PDE solution (weak solutions
    in the produced regularity class are non-unique)
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'A many-particle stochastic system with correlated environmental
    noise, calibrated so that the noise amplitude scales inversely with the square
    root of particle count, converges in the mean-field limit to a deterministic dissipative
    PDE by exploiting a uniform entropy bound to suppress both the stochastic martingale
    and the singular interaction concentration.

    '
  before_state: 'N interacting particles on a compact domain, each driven by a singular
    pairwise interaction kernel plus a shared (correlated) space-time noise field,
    with empirical measure tracking the macroscopic state.

    '
  obstacle: 'The shared noise produces correlated martingale contributions across
    all N particles whose quadratic variation involves the two-particle joint density,
    which can concentrate on the diagonal and prevent the stochastic term from vanishing
    in the large-N limit; no Fisher information estimate is available to control particle
    proximity.

    '
  transformation: '(1) Calibrate the noise amplitude as epsilon_N = C / ||theta^N||
    so the Itô correction yields exactly the target viscosity coefficient. (2) Prove
    a uniform-in-N relative entropy bound h_N(F^N_t) <= h_1(f_0) using divergence-free
    structure of drift and noise on the joint space. (3) Use the entropy bound to
    control off-diagonal cross-terms in the martingale''s quadratic variation and
    to bound the expected interaction energy, preventing concentration. (4) Pass to
    the N-to-infinity limit via tightness in a negative Sobolev space.

    '
  invariant_exploited: 'Divergence-free structure of both the drift vector field and
    the noise vector fields on the joint configuration space T^{2N}, which makes the
    relative entropy (Boltzmann H-functional) monotonically non-increasing in time,
    providing a uniform-in-N a priori bound without requiring Fisher information.

    '
  cost_paid: 'The result is only a weak solution in L^2(0,T; H^{-1}), which is too
    rough for uniqueness; the entropy bound controls macroscopic concentration but
    cannot provide fine-scale particle repulsion estimates; the noise must satisfy
    a specific off-diagonal decay condition (epsilon_N^2 Q_N(x) -> 0 for x != 0).

    '
  preconditions:
  - Initial joint density has finite relative entropy with respect to the product
    reference measure
  - Drift and noise vector fields are divergence-free on the joint configuration space
  - Noise amplitude scaling satisfies the off-diagonal decay condition epsilon_N^2
    Q_N(x) -> 0 for all x != 0
  - Interaction kernel is singular but locally integrable (e.g., Biot-Savart type
    with |K(x)| ~ 1/|x|)
  failure_modes:
  - If the noise lacks divergence-free symmetry on the joint space, the entropy bound
    fails and the martingale may not vanish
  - If the noise scaling does not satisfy the off-diagonal decay condition, correlated
    cross-terms in the quadratic variation do not vanish
  - The limiting solution is weak and non-unique; the method cannot resolve selection
    among weak solutions
  - Without Fisher information control, fine-scale particle clustering (diagonal concentration
    of the two-particle density) is not ruled out at the microscopic level
sources:
- id: ARXIV-2103.01497
  title: Mean field limit of point vortices with environmental noises to deterministic
    2D Navier-Stokes equations
  url: https://arxiv.org/abs/2103.01497
solves:
- P-mean-field-limit-of-point-vortices-with-environmental-no
uses:
- entropy_monotonicity_under_divergence_free_flow
- noise_scaling_to_dissipation_calibration
- empirical_measure_tightness_via_moment_bounds
breaks_obstacle:
- correlated_noise_martingale_nonvanishing_in_mean_field_limit
- singular_interaction_concentration_in_many_particle_limit
depends_on: []
combines_with:
- ARXIV-2002.08873
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 48.76
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
- **One-Sentence Insight:** Point vortices on the 2D torus perturbed by a common environmental noise, when the noise amplitude is scaled as $\varepsilon_N = 2\sqrt{\nu}/\|\theta^N\|_{\ell^2}$, converge in the mean-field limit to weak solutions of the deterministic 2D Navier-Stokes equations in vorticity form [s:003][s:013].
- **The Trick:** A uniform-in-$N$ entropy bound $h_N(F^N_t) \leq h_1(f_0)$ controls both the vanishing of the stochastic martingale term and the convergence of the nonlinear interaction, by bounding the two-particle density concentration via a logarithmic inequality [s:026][s:040].
- **Counterfactual:** Without the entropy estimate, one cannot prevent the two-particle joint density $F^{N,2}_t$ from concentrating, which would make the martingale term fail to vanish in the scaling limit [s:007][s:008].

## 1. What Was the Problem?
Consider $N$ point vortices on the torus $\mathbb{T}^2 = [-1/2, 1/2]^2$, each interacting via the singular Biot-Savart kernel $K$ (where $|K(x)| \sim 1/(2\pi|x|)$ near the origin) and simultaneously perturbed by a shared environmental noise $W(t,x)$ — the same space-time field evaluated at each particle's position [s:009][s:017]. The empirical measure $S^N_t = \frac{1}{N}\sum_{i=1}^N \delta_{X^{N,i}_t}$ tracks the macroscopic vorticity field [s:012]. The question is whether, as $N \to \infty$, this empirical measure converges to a solution of the deterministic 2D Navier-Stokes equations in vorticity form: $\partial_t \xi + (K*\xi)\cdot\nabla\xi = \nu\Delta\xi$ [s:013]. The noise must vanish in the limit, but because it is environmental (shared across all particles), the martingale term in the empirical measure equation does not trivially disappear as it would for independent noise [s:006][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous work on mean-field limits of stochastic point vortices to deterministic 2D Navier-Stokes equations handled only additive noise that was independent for each particle [s:006]. In that setting, the martingale term in the empirical measure equation converges to zero by standard arguments [s:007]. For environmental noise — where the same space-dependent noise acts on all particles, differing only by position — the martingale involves correlated contributions from all $N$ particles, making the standard vanishing argument fail [s:006][s:007]. The open problem was explicitly stated in prior work at page 1425 of [FourHauMis], asking for generalization to environmental noise [s:006]. The difficulty is that the cross-terms in the martingale's quadratic variation involve the two-particle joint density, which could concentrate and blow up, and there is no Fisher information estimate available in this setting (unlike the independent-noise case) [s:028].

## 3. What Solution Worked
The key innovation is a two-pronged use of a rescaled relative entropy functional $h_N(F) = \frac{1}{N}\int F\log F\,dX$ [s:024]. First, a uniform entropy bound $h_N(F^N_t) \leq h_1(f_0)$ is proved for all $t > 0$, exploiting the divergence-free structure of both the drift and noise vector fields on $\mathbb{T}^{2N}$ [s:026][s:027]. Second, this entropy bound is used in two places: (a) to control the off-diagonal cross-terms in the martingale's quadratic variation, showing they vanish as $N\to\infty$ under the scaling condition $\varepsilon_N^2 Q_N(x) \to 0$ for $x \neq 0$ [s:039][s:040], and (b) via Young's inequality, to derive a uniform bound on the expected Hamiltonian $\mathcal{H}_N$, which prevents particle concentration and ensures the nonlinear interaction converges [s:008][s:042]. The noise scaling $\varepsilon_N = 2\sqrt{\nu}/\|\theta^N\|_{\ell^2}$ is chosen so that $\varepsilon_N^2 Q_N(0) = 2\nu I_2$ for all $N$, producing exactly the viscosity term $\nu\Delta\phi$ in the Itô correction [s:012][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Set up the particle system with scaled environmental noise.** Each vortex $X^{N,i}_t$ evolves under Biot-Savart interaction plus $\varepsilon_N \sum_k \theta^N_k \sigma_k(X^{N,i}_t)\,dW^k_t$, where $\varepsilon_N = 2\sqrt{\nu}/\|\theta^N\|_{\ell^2}$ [s:011].
2. **Derive the empirical measure equation.** Apply Itô's formula to $\langle S^N_t, \phi\rangle$; the Itô correction $\frac{\varepsilon_N^2}{2}\sum_k(\theta^N_k)^2\text{Tr}[(\sigma_k\otimes\sigma_k)\nabla^2\phi]$ collapses to $\nu\Delta\phi$ by the identity $\sum_k(\theta^N_k)^2(\sigma_k\otimes\sigma_k)(x) = \frac{1}{2}\|\theta^N\|^2_{\ell^2}I_2$ [s:021][s:023].
3. **Prove uniform entropy bound.** The Fokker-Planck equation for $F^N_t$ has divergence-free drift and noise fields, so $\partial_t h_N(F^N_t) \leq 0$, giving $h_N(F^N_t) \leq h_1(f_0)$ for all $t$ [s:026][s:027].
4. **Show the martingale vanishes.** Split the quadratic variation into diagonal ($I_1$) and off-diagonal ($I_2$) terms. $I_1$ vanishes because $\varepsilon_N^2\|\theta^N\|^2_{\ell^2} = 4\nu$ is constant while the $1/N$ prefactor kills it [s:038]. $I_2$ is bounded using the entropy estimate: the two-particle density $F^{N,2}_t$ satisfies $\int F^{N,2}_t\log F^{N,2}_t \leq N(h_1(f_0)+e^{-1})$, and the condition $\varepsilon_N^2 Q_N(x_1-x_2)\to 0$ for $x_1\neq x_2$ forces $I_2\to 0$ [s:039][s:040].
5. **Establish tightness.** A fourth-moment estimate on time increments $\mathbb{E}[\|S^N_t - S^N_s\|^4_{H^{-\beta}}] \leq C|t-s|^2$ for $\beta > 5$ gives tightness in $C([0,T]; H^{-s}(\mathbb{T}^2))$ for $s > 1$ [s:030][s:031][s:033].
6. **Pass to the limit.** By Prokhorov and Skorokhod, extract a subsequence converging a.s. in $C([0,T]; H^{-s})$. The nonlinear term converges using the uniform Hamiltonian bound (preventing concentration), and the martingale vanishes, yielding the deterministic Navier-Stokes weak form [s:034][s:036][s:042].

## 5. Concrete Walkthrough / Core Equation
Let us verify the key identity that makes the viscosity emerge from the noise scaling. Consider modes $k \in \mathbb{Z}^2_0$ with $\sigma_k(x) = \frac{k^\perp}{|k|}e_k(x)$, where $e_k(x) = \sqrt{2}\cos(2\pi k\cdot x)$ for $k \in \mathbb{Z}^2_+$ and $e_k(x) = \sqrt{2}\sin(2\pi k\cdot x)$ for $k \in \mathbb{Z}^2_-$ [s:018]. The identity $\sum_k (\theta^N_k)^2 (\sigma_k\otimes\sigma_k)(x) = \frac{1}{2}\|\theta^N\|^2_{\ell^2} I_2$ [s:021] ensures the Itô correction produces exactly $\nu\Delta\phi$. We verify this numerically using the correct sign convention for $e_k$ and a symmetric mode set satisfying $\theta_k = \theta_j$ whenever $|k|=|j|$ [s:010]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Define Z^2_+ and Z^2_- per [s:018]:
# Z^2_+ = {k in Z^2_0 : k1>0 or (k1==0 and k2>0)}
# Z^2_- = -Z^2_+
def in_Z2_plus(k):
    k1, k2 = k
    return k1 > 0 or (k1 == 0 and k2 > 0)

def in_Z2_minus(k):
    return in_Z2_plus((-k[0], -k[1]))

def e_k(k, x):
    """e_k per [s:018]: sqrt(2)*cos(2pi k.x) for k in Z^2_+, sqrt(2)*sin(2pi k.x) for k in Z^2_-."""
    k1, k2 = k
    if in_Z2_plus(k):
        return np.sqrt(2) * np.cos(2 * np.pi * (k1 * x[0] + k2 * x[1]))
    else:
        return np.sqrt(2) * np.sin(2 * np.pi * (k1 * x[0] + k2 * x[1]))

def sigma_k(k, x):
    """sigma_k(x) = (k_perp / |k|) * e_k(x) per [s:018]."""
    k1, k2 = k
    kperp = np.array([k2, -k1], dtype=float)
    norm_k = np.sqrt(k1**2 + k2**2)
    return (kperp / norm_k) * e_k(k, x)

# Symmetric mode set: for every k, include -k (satisfying theta_k = theta_j when |k|=|j|)
modes = [(1,0), (-1,0), (0,1), (0,-1), (1,1), (-1,-1), (1,-1), (-1,1)]
theta_sq = {k: 1.0 for k in modes}

# Test at multiple points to confirm the identity holds everywhere
for x_test in [np.array([0.1, 0.2]), np.array([0.3, -0.15]), np.array([0.0, 0.0])]:
    result = np.zeros((2, 2))
    for k in modes:
        s = sigma_k(k, x_test)
        result += theta_sq[k] * np.outer(s, s)

    theta_norm_sq = sum(theta_sq.values())
    expected = 0.5 * theta_norm_sq * np.eye(2)

    assert np.allclose(result, expected, atol=1e-10), \
        f"Identity failed at x={x_test}: {result} vs {expected}"

print("Identity verified: sum_k theta_k^2 (sigma_k outer sigma_k) = (1/2)||theta||^2 I_2")
```

The identity holds because the trigonometric functions $e_k$ form an orthonormal system and the $k^\perp\otimes k^\perp$ structure, combined with the symmetry $\theta_k = \theta_j$ whenever $|k|=|j|$, produces an isotropic $2\times 2$ matrix proportional to $I_2$ [s:021][s:022]. This is precisely what converts the noise-driven Itô correction into the Laplacian $\nu\Delta\phi$, turning a stochastic particle system into a deterministic viscous PDE in the limit [s:023].

## 6. Verification & Where It Breaks
The main theorem requires two conditions: (a) the initial data has a density $f_0$ with finite entropy, and (b) the noise scaling satisfies $\varepsilon_N^2 Q_N(x) \to 0$ for all $x \neq 0$ on $\mathbb{T}^2$ [s:013]. A concrete example satisfying (b) is $\theta^N_k = |k|^{-1}\mathbf{1}_{\{|k|\leq N\}}$, giving $\varepsilon_N^2 \sim 4\nu/\log N \to 0$ while $Q_N(x)$ converges for $x\neq 0$ [s:015]. The result is a weak solution in $L^2(0,T;H^{-1}(\mathbb{T}^2))$, which is too rough for uniqueness — Cheskidov and Luo showed that weak solutions in this velocity regularity class are not unique [s:014]. The entropy bound is the critical tool, but unlike the independent-noise case, no Fisher information estimate is available, so the proof cannot directly control particle proximity [s:028]. The Hamiltonian bound $\sup_N \sup_t \mathbb{E}[\mathcal{H}_N(X^N_t)] < \infty$ substitutes by preventing macroscopic concentration, but the lack of fine-scale repulsion estimates remains a limitation [s:042][s:008].
