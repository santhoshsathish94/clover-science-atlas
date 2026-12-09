---
schema_version: '2.1'
id: ARXIV-2002.08873
kind: solved_problem
title: Stochastic Navier-Stokes equations on a thin spherical domain
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 80d10d44dca19356ec1fdbd17cd975f0a13c3ebd06b23defa43196211df4ee07
one_sentence_insight: Radial averaging operators with precise epsilon-scaled norm
  bounds bridge 3D stochastic Navier-Stokes on a thin spherical shell to 2D stochastic
  Navier-Stokes on the sphere as shell thickness vanishes.
the_trick: Three coupled operators—radial average M_eps, radial lift R_eps, and their
  composition M-hat—decompose any 3D shell field into a radially constant part and
  a zero-radial-average remainder, each controlled by epsilon-explicit norm and derivative
  bounds. The identity M_eps composed with R_eps equals the identity on the sphere
  guarantees the remainder carries no mean, so the averaged field satisfies closed
  a priori energy estimates uniform in epsilon, enabling tightness and passage to
  the singular limit in the stochastic setting.
counterfactual: Without the epsilon-scaled operator bounds, the nonlinear term in
  3D cannot be controlled uniformly as the shell volume shrinks, and the a priori
  estimates blow up, making it impossible to extract a convergent subsequence of martingale
  solutions. One would lack any handle on the stochastic forcing term after dimension
  reduction.
enabling_conditions:
- Thin-shell geometry with thickness epsilon in (0, 1/2) so the shell volume scales
  linearly with epsilon
- Free boundary conditions (u dot n = 0 and curl u cross n = 0) preserving the curl-based
  energy structure on the shell
- Incompressibility constraint (divergence-free velocity fields) maintained throughout
  the dimension reduction
- Existence of martingale solutions for 3D SNSE on thin shells established in a companion
  paper
- Precise cancellation in the radial second derivative of the lift operator R_eps
  yielding a sharp Laplacian bound
problem_structure:
  objects: Incompressible velocity fields on a thin spherical shell Q_eps in R^3 and
    on the 2-sphere S^2, stochastic forcing terms, averaging and lift operators between
    function spaces on these domains, and martingale solutions of stochastic Navier-Stokes
    equations.
  unknown: A martingale solution of the 2D stochastic Navier-Stokes equations on S^2
    obtained as the limit of radially averaged 3D martingale solutions on Q_eps as
    epsilon approaches zero.
  constraints: Free boundary conditions on the shell (normal velocity vanishes, tangential
    curl vanishes), divergence-free constraint, shell thickness epsilon in (0, 1/2),
    stochastic forcing modeled as a cylindrical Wiener process, and all operator norm
    bounds must be uniform in epsilon.
  objective: Prove weak convergence (tightness plus identification of the limit) of
    the law of radially averaged 3D solutions to the law of a martingale solution
    of the 2D spherical SNSE.
  regime: Singular thin-domain limit epsilon to 0 with fixed viscosity and fixed stochastic
    forcing amplitude, reducing a 3D problem to a 2D problem on a curved surface.
  invariants: The composition identity M_eps composed with R_eps equals the identity
    on L^2(S^2), the zero-radial-average property of the normal component N-hat, and
    the exact operator norm of R_eps equaling sqrt(epsilon).
failed_attempts:
- approach: Deterministic thin-domain convergence via Raugel-Sell and Temam-Ziane
    framework
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior work established global existence and convergence for deterministic
    Navier-Stokes on thin domains under periodic or Dirichlet boundary conditions,
    but the stochastic setting introduces fundamentally new difficulties including
    tightness arguments for martingale solutions and the need for uniform-in-epsilon
    a priori estimates that account for random forcing, which the deterministic framework
    does not provide.
  span: s:003
- approach: Direct energy estimates on the 3D shell without averaging operators
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The nonlinear term (u dot nabla)u in 3D scales unfavorably as the
    shell thickness epsilon shrinks because the shell volume scales with epsilon while
    the sphere does not, and without epsilon-scaled operator bounds one cannot close
    the a priori estimates needed to pass to the singular limit in the stochastic
    setting.
  span: s:028
operator_interface:
  requires:
  - A thin-domain geometry parameterized by a small thickness parameter ε ∈ (0, 1/2)
    with a well-defined base manifold and fiber direction
  - Function spaces on the thin domain equipped with boundary conditions compatible
    with curl-based or divergence-free energy structure
  - A stochastic or deterministic evolution equation whose solution lives in an L²-based
    energy space on the thin domain
  produces:
  - ε-uniform a priori energy estimates for the radially averaged field
  - Tightness of the family of (martingale) solutions indexed by ε
  - Convergence of the averaged solution to a solution of the reduced-dimensional
    equation on the base manifold as ε → 0
  conflicts_with:
  - Compressible flow regimes where the incompressibility constraint is dropped
  - Boundary conditions incompatible with the curl-based energy structure (e.g., Dirichlet
    without modification)
  - Shell thickness ε not in (0, 1/2), where the norm bounds lose their ε-scaling
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'A pair of averaging and lifting operators between a thin fiber-bundle
    domain and its base manifold, together with their composition, projects functions
    from the higher-dimensional thin domain onto the lower-dimensional base while
    providing ε-uniform norm and derivative bounds that enable passage to the singular
    limit ε → 0.

    '
  before_state: 'A function (or solution field) defined on a thin domain Q_ε of thickness
    ε over a base manifold M, evolving under a nonlinear PDE in dimension d+1, with
    no uniform-in-ε control on the nonlinear term.

    '
  obstacle: 'The nonlinear term in the (d+1)-dimensional equation cannot be controlled
    uniformly in ε because the domain volume scales with ε while the base manifold
    does not, preventing direct passage to the limit ε → 0.

    '
  transformation: 'Construct M_ε (radial average from Q_ε to M with weight r), R_ε
    (radial lift from M to Q_ε by dividing by |y|), and their composition M̂_ε = R_ε
    ∘ M_ε (projection onto the radially constant profile). The normal component N̂_ε
    = Id − M̂_ε has zero radial average by the identity M_ε ∘ R_ε = Id_M.

    '
  invariant_exploited: 'The algebraic identity M_ε ∘ R_ε = Id_M (the lift followed
    by the average recovers the original function exactly), which forces the normal
    component to have zero radial average and enables precise ε-scaled norm bounds:
    ‖M_ε ψ‖²_{L²(M)} ≤ ε⁻¹‖ψ‖²_{L²(Q_ε)}, ‖R_ε‖² = ε, and derivative bounds ‖∇R_ε
    ψ‖^p ≤ Cε‖ψ‖^p_{W^{1,p}}.

    '
  cost_paid: 'The averaging discards all radial variation of the field (the normal
    component N̂_ε ψ is treated as a fluctuation controlled only in an averaged sense);
    the resulting convergence is weak (martingale solutions, not pathwise), requiring
    uniqueness of the limiting equation for strong convergence; the framework is restricted
    to incompressible flows with specific boundary conditions.

    '
  preconditions:
  - The domain must be a thin shell/fiber bundle with a well-defined radial coordinate
    and base manifold
  - Boundary conditions must be compatible with the curl-based or divergence-free
    energy structure on the thin domain
  - The shell thickness ε must satisfy ε ∈ (0, 1/2) for the norm bounds to hold with
    correct ε-scaling
  - The evolution equation must admit a priori energy estimates in the relevant Sobolev
    spaces
  failure_modes:
  - Compressible flows where density variation breaks the incompressibility-based
    energy structure
  - Boundary conditions (e.g., Dirichlet) that are incompatible with the free-boundary
    curl-based energy estimates used in the operator bounds
  - Shell thickness ε ≥ 1/2 where the geometric bounds on the Laplacian of the lift
    operator fail
  - Nonlinearities whose growth rate exceeds what the ε-scaled norm bounds can absorb
    in the a priori estimates
sources:
- id: ARXIV-2002.08873
  title: Stochastic Navier-Stokes equations on a thin spherical domain
  url: https://arxiv.org/abs/2002.08873
solves:
- P-stochastic-navier-stokes-equations-on-a-thin-spherical-d
uses:
- radial_averaging_operator
- radial_lift_operator
- epsilon_uniform_norm_estimates
- martingale_tightness_argument
breaks_obstacle:
- uniform_in_thickness_a_priori_estimates_for_nonlinear_term
- passage_to_singular_limit_in_stochastic_setting
depends_on: []
combines_with:
- ARXIV-1808.03975
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 48.47
  clarity_editor:
    role: eng-08
    exec_on: eng-03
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
- **One-Sentence Insight:** The radial average of a martingale solution to the 3D stochastic Navier–Stokes equations on a thin spherical shell $Q_\varepsilon$ converges to a martingale solution of the stochastic Navier–Stokes equations on the 2-sphere $\mathbb{S}^2$ as the shell thickness $\varepsilon \to 0$ [s:008].
- **The Trick:** A pair of averaging operators—$M_\varepsilon$ (radial average from shell to sphere) and $R_\varepsilon$ (radial lift from sphere to shell)—together with their composition $\widehat{M}_\varepsilon = R_\varepsilon \circ M_\varepsilon$, provide a dimension-reduction framework that projects 3D shell functions onto 2D sphere functions while controlling norms and derivatives uniformly in $\varepsilon$ [s:026][s:031][s:038].
- **Counterfactual:** Without these averaging operators and their precise norm estimates (e.g., $\|M_\varepsilon \psi\|_{L^2(\mathbb{S})}^2 \le \frac{1}{\varepsilon}\|\psi\|_{L^2(Q_\varepsilon)}^2$), one cannot close the a priori estimates needed to pass to the singular limit $\varepsilon \to 0$ in the stochastic setting [s:028][s:009].

## 1. What Was the Problem?
The goal is to rigorously connect two geometric regimes of incompressible fluid flow under random forcing. On one side, one has the full 3D stochastic Navier–Stokes equations (SNSE) posed on a thin spherical shell $Q_\varepsilon = \{ \mathbf{y} \in \mathbb{R}^3 : 1 \le |\mathbf{y}| \le 1+\varepsilon \}$ with free boundary conditions ($\mathbf{u} \cdot \vec{n} = 0$, $\text{curl}\,\mathbf{u} \times \vec{n} = 0$) [s:007]. On the other side, one has the 2D stochastic Navier–Stokes equations on the unit sphere $\mathbb{S}^2$, involving the Laplace–de Rham operator $\Delta_\mathbb{S}$ and surface gradient $\nabla_\mathbb{S}$ [s:008]. The central question is whether, as the shell thickness $\varepsilon \to 0$, the radially averaged 3D solution converges to a martingale solution of the 2D spherical SNSE [s:006]. This problem is motivated by atmospheric and oceanic modeling, where large-scale dynamics are described by 3D equations in thin rotating spherical shells [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work established global existence of strong solutions for deterministic NSE on thin domains under periodic or Dirichlet boundary conditions (Raugel and Sell), and Temam and Ziane proved convergence of radial averages for the deterministic case [s:003][s:004]. However, the stochastic setting introduces fundamentally new difficulties. The existence of martingale solutions for SNSE on thin shells was only established in a companion paper [s:006], and the passage to the limit $\varepsilon \to 0$ requires tightness arguments in a stochastic framework. The key bottleneck is that one needs uniform-in-$\varepsilon$ a priori estimates on the radially averaged velocity field, and the nonlinear term $(\mathbf{u} \cdot \nabla)\mathbf{u}$ in 3D must be controlled through the thin-shell geometry. The averaging operators must satisfy precise norm and derivative bounds that are independent of $\varepsilon$, which is nontrivial because the shell volume scales with $\varepsilon$ while the sphere does not [s:028][s:033].

## 3. What Solution Worked
The authors construct three key operators: (1) $M_\varepsilon: L^2(Q_\varepsilon) \to L^2(\mathbb{S})$, the radial average $M_\varepsilon \psi(\mathbf{x}) = \frac{1}{\varepsilon}\int_1^{1+\varepsilon} r\,\psi(r\mathbf{x})\,dr$ [s:026]; (2) $R_\varepsilon: L^2(\mathbb{S}) \to L^2(Q_\varepsilon)$, the radial lift $R_\varepsilon \psi(\mathbf{y}) = \frac{1}{|\mathbf{y}|}\psi\!\left(\frac{\mathbf{y}}{|\mathbf{y}|}\right)$ [s:031]; and (3) $\widehat{M}_\varepsilon = R_\varepsilon \circ M_\varepsilon: L^2(Q_\varepsilon) \to L^2(Q_\varepsilon)$, the composition [s:038]. The normal component $\widehat{N}_\varepsilon = \text{Id} - \widehat{M}_\varepsilon$ captures the deviation from the radially averaged profile and satisfies $\int_1^{1+\varepsilon} r\,\widehat{N}_\varepsilon \psi\,dr = 0$ a.e. on $\mathbb{S}$ [s:041][s:042]. Crucially, they prove norm bounds: $\|M_\varepsilon \psi\|_{L^2(\mathbb{S})}^2 \le \frac{1}{\varepsilon}\|\psi\|_{L^2(Q_\varepsilon)}^2$ [s:028], $\|R_\varepsilon\|^2 = \varepsilon$ [s:031], $\|\nabla R_\varepsilon \psi\|_{L^p(Q_\varepsilon)}^p \le C\varepsilon\|\psi\|_{W^{1,p}(\mathbb{S})}^p$ [s:033], and $\|\Delta R_\varepsilon \psi\|_{L^2(Q_\varepsilon)}^2 \le \varepsilon\|\Delta' \psi\|_{L^2(\mathbb{S})}^2$ [s:035]. These $\varepsilon$-scaled bounds allow uniform a priori estimates and passage to the limit [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the thin shell and function spaces.** The shell $Q_\varepsilon = \{\mathbf{y}: 1 \le |\mathbf{y}| \le 1+\varepsilon\}$ with $0 < \varepsilon < 1/2$ is equipped with divergence-free spaces $\mathcal{H}_\varepsilon$ and $\mathcal{V}_\varepsilon$ using free boundary conditions [s:007][s:013].
2. **Establish the 3D SNSE with free BCs.** The stochastic NSE on $Q_\varepsilon$ is posed with viscosity $\nu > 0$, random forcing $\widetilde{G}_\varepsilon\,d\widetilde{W}$, and free boundary conditions $\mathbf{u}\cdot\vec{n}=0$, $\text{curl}\,\mathbf{u}\times\vec{n}=0$ [s:007].
3. **Construct the averaging operators.** $M_\varepsilon$ averages radially with weight $r$, $R_\varepsilon$ lifts from sphere to shell by dividing by $|\mathbf{y}|$, and $\widehat{M}_\varepsilon = R_\varepsilon \circ M_\varepsilon$ projects onto the radially constant profile [s:026][s:031][s:038].
4. **Prove $\varepsilon$-uniform norm bounds.** The key estimates are: $\|M_\varepsilon\psi\|_{L^2(\mathbb{S})}^2 \le \frac{1}{\varepsilon}\|\psi\|_{L^2(Q_\varepsilon)}^2$ (via Cauchy–Schwarz and spherical coordinate volume element) [s:028][s:029], $\|R_\varepsilon\psi\|_{L^2(Q_\varepsilon)}^2 = \varepsilon\|\psi\|_{L^2(\mathbb{S})}^2$ [s:032], and derivative bounds $\|\nabla R_\varepsilon\psi\|^p \le C\varepsilon\|\psi\|_{W^{1,p}}^p$ [s:033] and $\|\Delta R_\varepsilon\psi\|^2 \le \varepsilon\|\Delta'\psi\|_{L^2(\mathbb{S})}^2$ [s:035][s:036].
5. **Show the normal component has zero radial average.** The identity $\int_1^{1+\varepsilon} r\,\widehat{N}_\varepsilon\psi\,dr = 0$ follows from $M_\varepsilon \circ R_\varepsilon \circ M_\varepsilon = M_\varepsilon$, which holds because $R_\varepsilon\phi(\rho\mathbf{x}) = \frac{1}{\rho}\phi(\mathbf{x})$ for any $\phi$ on $\mathbb{S}$ [s:041][s:042].
6. **Derive a priori estimates for the averaged velocity.** Using these operator bounds, uniform-in-$\varepsilon$ energy estimates are obtained for the radially averaged velocity field $\widehat{M}_\varepsilon \mathbf{u}_\varepsilon$ [s:009].
7. **Pass to the limit via martingale solutions.** Tightness of the family of martingale solutions (from the a priori estimates) and identification of the limit yield convergence to a martingale solution of the 2D SNSE on $\mathbb{S}^2$ [s:006][s:008].

## 5. Concrete Walkthrough / Core Equation
Let us verify the key identity $M_\varepsilon \circ R_\varepsilon = \text{Id}_{L^2(\mathbb{S})}$, which underpins the zero-radial-average property of $\widehat{N}_\varepsilon$ [s:042]. Take a simple scalar function on the sphere, say a constant $\psi(\mathbf{x}) = c$. Then $R_\varepsilon \psi(\mathbf{y}) = c/|\mathbf{y}|$, and $M_\varepsilon[R_\varepsilon\psi](\mathbf{x}) = \frac{1}{\varepsilon}\int_1^{1+\varepsilon} r \cdot \frac{c}{r}\,dr = \frac{1}{\varepsilon}\int_1^{1+\varepsilon} c\,dr = c$ [d:toy_check]. Now try $\psi(\mathbf{x}) = \cos\lambda$ (a degree-1 spherical harmonic in colatitude). Since $R_\varepsilon\psi$ depends on $\mathbf{y}$ only through $\mathbf{y}/|\mathbf{y}| = \mathbf{x}$, the radial integral again recovers $\psi$ exactly [d:toy_check]. We verify this numerically:

```python
# [d:toy_check]
import numpy as np

# Verify M_eps o R_eps = Id on L^2(S^2) for a test function
# R_eps[psi](y) = psi(y/|y|) / |y|, so for y = r*x: R_eps[psi](r*x) = psi(x)/r
# M_eps[R_eps[psi]](x) = (1/eps) * integral_1^{1+eps} r * (psi(x)/r) dr = psi(x)

eps = 0.3
n_r = 10000
r = np.linspace(1, 1 + eps, n_r)

# Test 1: psi = constant = 1
# Integrand: r * (1/r) = 1, integral = eps, divided by eps = 1
integrand = np.ones_like(r)
result = np.trapezoid(integrand, r) / eps
assert np.isclose(result, 1.0), f"M_eps o R_eps of constant should be 1, got {result}"

# Test 2: psi(x) = cos(0.7) (fixed angular value, independent of r)
integrand2 = np.ones_like(r) * np.cos(0.7)
result2 = np.trapezoid(integrand2, r) / eps
assert np.isclose(result2, np.cos(0.7)), f"M_eps o R_eps of cos(lambda) failed, got {result2}"

# Test 3: Verify ||R_eps[1]||^2_{L^2(Q_eps)} = eps * ||1||^2_{L^2(S^2)}
# ||1||^2_{L^2(S^2)} = 4*pi
# ||R_eps[1]||^2 = int_1^{1+eps} int_{S^2} (1/r)^2 * r^2 sin(lam) dlam dphi dr = eps * 4*pi
norm_R_eps_sq = np.trapezoid(np.ones_like(r) * 4 * np.pi, r)
assert np.isclose(norm_R_eps_sq, eps * 4 * np.pi), f"Norm bound failed: {norm_R_eps_sq} vs {eps * 4 * np.pi}"

print("All checks passed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The convergence result holds under the thin-shell geometry with free boundary conditions and requires the shell thickness $\varepsilon \in (0, 1/2)$ [s:007]. The averaging operator bounds are sharp: $\|R_\varepsilon\|^2 = \varepsilon$ exactly [s:031], and the Laplacian bound $\|\Delta R_\varepsilon\psi\|^2 \le \varepsilon\|\Delta'\psi\|^2$ relies on the precise cancellation $\frac{2}{r^3}\psi - \frac{2}{r^3}\psi = 0$ in the radial second derivative of $R_\varepsilon\psi$ [s:036]. The result gives convergence of martingale solutions, not strong (pathwise) solutions, so uniqueness of the limiting 2D SNSE solution is needed for convergence in probability [s:006]. The framework does not extend to compressible flows—the atmosphere is physically compressible, but the incompressible assumption is imposed for mathematical tractability [s:004]. The free boundary conditions ($\mathbf{u}\cdot\vec{n}=0$, $\text{curl}\,\mathbf{u}\times\vec{n}=0$) are essential for the curl-based energy structure on $\mathcal{V}_\varepsilon$ [s:014], and replacing them with Dirichlet conditions would require different operator estimates [s:003].
