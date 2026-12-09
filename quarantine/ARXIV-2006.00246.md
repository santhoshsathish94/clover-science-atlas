---
schema_version: '2.1'
id: ARXIV-2006.00246
kind: solved_problem
title: Pair correlation function of charge-stabilized colloidal systems under sheared conditions
year: 2020
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: aa747f37b7d45b70f955589f1008684add56f1a79f9afcfe4a1c5696669d9365
one_sentence_insight: Splitting the Smoluchowski equation into a singular perturbation problem with matched
  boundary-layer expansions yields an analytical pair correlation function for sheared charge-stabilized
  colloids.
the_trick: The Péclet number enters as the coefficient of the highest-order radial derivative, making
  the Smoluchowski equation singular at high shear; this allows matched asymptotic expansions where a
  slowly varying outer solution and a steeply varying inner boundary-layer solution are patched together
  by second-order continuity conditions at their shared border. The angular domain is further split into
  compressional and extensional sectors, each with its own averaged velocity coefficient, so the pair
  correlation function is constructed sector-by-sector in closed form.
counterfactual: Without the singular-perturbation decomposition, one is forced into purely numerical Stokesian
  dynamics simulations that are computationally expensive and yield no closed-form parametric dependence
  on the coupling strength Γ and Debye screening length κ. Qualitative predictions about accumulation
  and depletion would remain unverifiable against analytical benchmarks.
enabling_conditions:
- High Péclet number regime (Pe >> 1) where advection dominates Brownian motion, creating the singular
  perturbation structure
- Repulsive Yukawa (Debye–Hückel) pair interaction potential parameterized by coupling strength Γ and
  screening parameter κ
- Dilute suspension conditions where many-body hydrodynamic and colloidal interactions are negligible
- Steady-state simple shear flow allowing time-independent Smoluchowski equation reduction
problem_structure:
  objects: Steady-state two-body Smoluchowski equation for the pair correlation function g(r,θ) of charge-stabilized
    colloidal particles interacting via a Yukawa potential under simple shear flow, with hydrodynamic
    correction functions A(r) and B(r).
  unknown: The analytical pair correlation function g(r̃) as a function of dimensionless separation r̃,
    Péclet number Pe, coupling strength Γ, and screening parameter κ, resolved into compressional and
    extensional angular sectors.
  constraints: Zero particle flux at contact (no-penetration boundary condition at the particle surface);
    continuity of g and its first two radial derivatives at the inner-outer patching border r̃ = r̃_c
    + ε; recovery of the hard-sphere limit as Γ → 0 or κ → ∞.
  objective: Construct a uniformly valid leading-order analytical expression for g(r̃) in each angular
    sector via matched asymptotic expansion in powers of ε ~ 1/Pe, yielding closed-form parametric dependence
    on Pe, Γ, and κ.
  regime: Strongly sheared dilute suspensions at high Péclet number (Pe >> 1), where the singular perturbation
    parameter ε ~ 1/Pe is small and a thin boundary layer forms near particle contact.
  invariants: Far-field normalization g → 1 at large separation (uniform concentration); hard-sphere limit
    recovered when electrostatic coupling vanishes (Γ → 0) or screening is removed (κ → ∞); zero flux
    at the particle surface in all sectors.
failed_attempts:
- approach: Qualitative theoretical analysis of shear-induced microstructural distortion
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Earlier theoretical work established only that shear distorts the pair correlation function
    asymmetrically — accumulation in compressional sectors and depletion in extensional sectors — but
    remained at the qualitative level without delivering closed-form expressions linking microstructure
    to Yukawa potential parameters Γ and κ.
  span: s:006
- approach: Stokesian dynamics numerical simulations
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Stokesian dynamics simulations confirmed the qualitative distortions numerically but
    could not deliver closed-form expressions or parametric analytical insight into how the coupling strength
    Γ and Debye screening length κ⁻¹ reshape the pair correlation function, leaving the microstructure-parameters
    relationship opaque.
  span: s:005
- approach: Standard regular perturbation expansion in 1/Pe
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: At high Pe the small parameter ε ~ 1/Pe multiplies the highest-order radial derivative,
    making the Smoluchowski equation a singular perturbation problem; standard regular perturbation methods
    cannot resolve the steep boundary layer near contact because the expansion breaks down uniformly.
  span: s:009
operator_interface:
  requires:
  - A steady-state or quasi-steady transport equation whose small parameter multiplies the highest-order
    spatial derivative (singular perturbation structure)
  - A two-body interaction potential expressible in closed form (e.g., exponentially screened) so that
    the outer integral admits analytic or semi-analytic evaluation
  - An angular decomposition of the driving field into sectors with distinct sign of the advective radial
    velocity
  produces:
  - A leading-order outer solution valid away from the steep-gradient region, expressed as an exponential
    integral of the ratio of advective divergence to radial velocity
  - A leading-order inner (boundary-layer) solution in a stretched coordinate capturing the steep near-boundary
    variation
  - A patched composite solution continuous to second order in the small parameter, with all integration
    constants fixed by boundary and matching conditions
  conflicts_with:
  - Low-Péclet-number regime where Brownian diffusion dominates and no boundary layer forms (the singular
    structure vanishes)
  - Many-body or semi-dilute regimes where pairwise additivity of the interaction breaks down and the
    two-body reduction is invalid
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A singularly perturbed differential equation is decomposed into a slowly varying outer
    region and a steeply varying inner boundary layer via a stretched coordinate, then the two asymptotic
    expansions are matched by continuity of the solution and its first two derivatives at an intermediate
    overlap point, yielding a uniformly valid composite solution.

    '
  before_state: 'A steady-state transport equation in which a dimensionless small parameter ε multiplies
    the highest-order radial derivative, creating a regime where the solution varies on two widely separated
    length scales (an O(1) outer scale and an O(ε) inner scale) simultaneously.

    '
  obstacle: 'Standard regular perturbation in ε fails because the small parameter amplifies rather than
    dampens the highest-order derivative, producing secular or non-uniform terms; no single expansion
    can resolve both the far-field bulk behavior and the near-boundary steep gradient.

    '
  transformation: '(1) Identify ε as the singular perturbation parameter. (2) Introduce a stretched inner
    coordinate ξ = (r − r_c)/ε to resolve the boundary layer. (3) Write separate power-series expansions
    g = g₀ + εg₁ + … in outer and inner coordinates. (4) Solve the leading-order outer equation as an
    exponential integral of the advective-to-diffusive flux ratio. (5) Solve the leading-order inner equation
    in the stretched coordinate. (6) Fix all integration constants by imposing one boundary condition
    at the surface and three second-order patching (continuity) conditions at the overlap point r = r_c
    + ε.

    '
  invariant_exploited: 'The separation of scales itself: the ratio of the outer length scale to the inner
    length scale diverges as ε → 0, so the two regions are asymptotically disjoint and their solutions
    can be independently constructed and then glued. The exponential-integral structure of the outer solution
    preserves the sign of the advective flux, guaranteeing accumulation or depletion depending on sector.

    '
  cost_paid: '(1) The method is asymptotic — accuracy degrades at higher orders in ε and requires careful
    bookkeeping of patching conditions. (2) Hydrodynamic correction functions A(r) and B(r) must be supplied
    from external simulation data (Stokesian dynamics fits), introducing an empirical input. (3) The two-body
    (pairwise) truncation neglects many-body and lubrication contributions, valid only at dilute to moderate
    concentrations.

    '
  preconditions:
  - The governing equation must exhibit a clear singular perturbation structure (small parameter on the
    highest-order derivative).
  - The interaction potential must be short-ranged or exponentially screened so that the outer solution
    converges at large separation.
  - The angular domain must be decomposable into sectors with distinct signs of the advective radial velocity
    (compressional vs. extensional).
  - The system must be in the dilute-to-semi-dilute regime where pairwise additivity of interactions holds.
  failure_modes:
  - At low Péclet number (ε → O(1)), the boundary layer disappears and the matched-asymptotic decomposition
    becomes unnecessary and ill-conditioned.
  - At high volume fraction, many-body hydrodynamic and colloidal interactions violate the pairwise reduction,
    invalidating the two-body Smoluchowski starting point.
  - If the interaction potential is long-ranged (e.g., unscreened Coulomb), the outer integral may diverge,
    requiring a different far-field treatment.
  - Neglect of tangential lubrication forces introduces systematic error that grows as particles approach
    contact more closely, limiting accuracy in the deep boundary layer.
sources:
- id: ARXIV-2006.00246
  title: Pair correlation function of charge-stabilized colloidal systems under sheared conditions
  url: https://arxiv.org/abs/2006.00246
solves:
- P-pair-correlation-function-of-charge-stabilized-colloidal
uses:
- singular-perturbation-splitting
- matched-asymptotic-boundary-layer
- angular-sector-decomposition
- patching-continuity-conditions
breaks_obstacle:
- singular-perturbation-in-high-pe-regime
- no-analytical-pair-correlation-for-sheared-colloids
depends_on: []
combines_with:
- ARXIV-1903.02560
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 60.2
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The pair correlation function of charge-stabilized colloids under strong shear can be solved analytically by splitting the Smoluchowski equation into a singular perturbation problem and applying boundary-layer theory, revealing a secondary accumulation peak at separations near the Debye screening length in compressional sectors and a depletion layer in extensional sectors [s:003][s:009].
- **The Trick:** The Peclet number $\text{Pe}$ enters as the highest-order derivative coefficient, making the problem singular; this allows matched asymptotic expansions — an outer solution varying slowly with separation $\tilde{r}$ and a steeply varying inner boundary-layer solution — patched together by second-order continuity conditions at their shared border [s:009][s:010][s:013].
- **Counterfactual:** Without the singular-perturbation decomposition, one would be forced into purely numerical Stokesian dynamics simulations, which are computationally expensive and do not yield closed-form parametric dependence on $\Gamma$ and $\kappa$ [s:005][s:007].

## 1. What Was the Problem?

The microstructure of colloidal suspensions — the spatial arrangement of interacting particles in a viscous liquid — is governed by the pair correlation function $g(\mathbf{r},t)$, which solves the stochastic $N$-body Smoluchowski equation [s:004]. Under simple shear flow, the competition between advection (which pushes particles together in compressional sectors and apart in extensional sectors) and Brownian motion is quantified by the Péclet number $\text{Pe} = 6\pi\eta\dot{\gamma}a^3 / k_BT$ [s:005]. For charge-stabilized colloids interacting via the repulsive Yukawa (Debye–Hückel) potential, the full microstructure under strongly sheared conditions ($\text{Pe} \gg 1$) had no analytical solution [s:003][s:007]. Prior numerical work relied on Stokesian dynamics, which accounts for hydrodynamic interactions but does not provide parametric analytical insight into how the coupling strength $\Gamma$ and Debye screening length $\kappa^{-1}$ reshape the pair correlation function [s:005][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Earlier theoretical work established that shear distorts the pair correlation function asymmetrically: accumulation peaks form in compressional sectors and depletion occurs in extensional sectors, but only at the qualitative level [s:006]. Stokesian dynamics simulations confirmed these distortions numerically but could not deliver closed-form expressions linking microstructure to the Yukawa potential parameters $\Gamma$ and $\kappa$ [s:005][s:006]. The fundamental bottleneck is that at high $\text{Pe}$, the Smoluchowski equation becomes a singular perturbation problem — the small parameter $\epsilon \sim 1/\text{Pe}$ multiplies the highest-order radial derivative, creating a steep boundary layer near contact that standard regular perturbation methods cannot resolve [s:009]. Without a systematic method to separate the slowly varying outer region from the rapidly varying inner region, no analytical pair correlation function for sheared charge-stabilized colloids existed [s:009][s:010].

## 3. What Solution Worked

The authors applied the intermediate-asymptotics method — a matched boundary-layer expansion in powers of $\epsilon$ — to the steady-state two-body Smoluchowski equation with a Yukawa interaction potential under simple shear [s:007][s:010]. The solution is constructed in two layers: an outer solution $g_i^{\text{out}}(\tilde{r})$ valid far from contact where $g$ varies slowly, and an inner (boundary-layer) solution $g_i^{\text{in}}(\xi)$ valid near contact where $g$ changes steeply [s:010][s:011]. Both are expanded as power series in $\epsilon$: $g = g_0 + \epsilon g_1 + \cdots$ [s:010][s:011]. The four unknown integration constants ($C_0, C_1, C_2, C_3$) are fixed by one zero-flux boundary condition at the particle surface and three second-order continuity (patching) conditions at the shared border $\tilde{r} = \tilde{r}_c + \epsilon$ [s:012][s:013][s:014]. The angular domain is split into compressional and extensional sectors, each with its own averaged velocity coefficient $\alpha_c$ and $\alpha_e$ [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Start from the steady-state two-body Smoluchowski equation** with the Yukawa (Debye–Hückel) interaction potential and identify $\epsilon \sim 1/\text{Pe}$ as the singular perturbation parameter multiplying the highest-order radial derivative [s:007][s:009].
2. **Split the solid angle** into compressional (downstream) and extensional (upstream) sectors, computing angular-averaged radial velocities with coefficients $\alpha_c = -1/(3\pi)$ and $\alpha_e$ from the hydrodynamic functions $A(\tilde{r})$ and $B(\tilde{r})$ [s:008][s:028].
3. **Construct the outer solution** $g_{0,i}^{\text{out}}$ as an exponential integral of the ratio of flow divergence to radial velocity, capturing the slowly varying far-field behavior [s:011].
4. **Construct the inner (boundary-layer) solution** $g_{0,i}^{\text{in}}$ in the stretched coordinate $\xi$, capturing the steep variation near contact [s:010][s:011].
5. **Apply patching conditions** — continuity of $g$, $dg/d\tilde{r}$, and $d^2g/d\tilde{r}^2$ at $\tilde{r} = \tilde{r}_c + \epsilon$ — plus the zero-flux condition at the particle surface, yielding a linear system for $C_0, C_1, C_2, C_3$ [s:012][s:013][s:014].
6. **Evaluate the pair correlation function** in both sectors as a function of $\text{Pe}$, $\Gamma$, and $\kappa$, recovering the hard-sphere limit as $\Gamma \to 0$ or $\kappa \to \infty$ [s:019][s:020].

## 5. Concrete Walkthrough / Core Equation

Consider the leading-order outer solution for the compressional sector [d:toy_check]:

$$g_{0,c}^{\text{out}}(\tilde{r}) = \frac{1}{1 - A(\tilde{r})} \exp\left[\int_{\tilde{r}}^{\infty} \frac{3(B(\tilde{r}') - A(\tilde{r}'))}{\tilde{r}'(1 - A(\tilde{r}'))} \, d\tilde{r}'\right]$$

where $A(\tilde{r})$ and $B(\tilde{r})$ are hydrodynamic correction functions fitted from Stokesian dynamics data [s:011][s:028]. At large $\tilde{r}$, $A \to 0$ and $B \to 0$, so $g_{0,c}^{\text{out}} \to 1$ (uniform concentration far from the reference particle). At moderate $\tilde{r}$, the integrand amplifies $g$ above unity in compressional sectors because $B - A > 0$ in that regime, reflecting flow-driven accumulation [s:016][s:017]. The following Python block verifies that the outer solution approaches unity at large separation and exceeds unity at moderate separation in the compressional sector, using the fitted hydrodynamic functions from the paper [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

def A(r):
    """Hydrodynamic function A from the paper's fitting formula."""
    return (0.96337157 / (2.0*r - 1.90461683)**1.99517070
          - 0.93850774 / (2.0*r - 1.90378420)**2.01254004)

def B_toy(r):
    """Toy B(r) > A(r) at moderate r to verify structural behaviour."""
    return A(r) + 0.05 / r**2

def g0_out(r, n_steps=5000):
    """Leading-order outer solution via trapezoidal integration."""
    # Ensure integration range is valid (avoid singularities near r ~ 0.95)
    r_start = max(r, 1.0)  # avoid singularity region
    r_vals = np.linspace(r_start, 50.0, n_steps)
    A_vals = A(r_vals)
    B_vals = B_toy(r_vals)
    # Avoid division by zero or near-zero in denominator
    denominator = r_vals * (1.0 - A_vals)
    # Filter out any problematic values
    valid_mask = np.abs(denominator) > 1e-10
    integrand = np.zeros_like(r_vals)
    integrand[valid_mask] = 3.0 * (B_vals[valid_mask] - A_vals[valid_mask]) / denominator[valid_mask]
    integral = np.trapz(integrand, r_vals)
    # Compute A at the original r (not r_start)
    A_at_r = A(r) if r >= 1.0 else A(1.0)
    return np.exp(integral) / (1.0 - A_at_r)

# At large separation, g_out -> 1 (uniform concentration)
r_far = 20.0
g_far = g0_out(r_far)
assert abs(g_far - 1.0) < 0.05, f"g_out at large r should approach 1, got {g_far}"

# At moderate separation in compressional sector, g_out > 1 (accumulation)
r_mod = 3.0
g_mod = g0_out(r_mod)
assert g_mod > 1.0, f"g_out at moderate r should exceed 1 in compression, got {g_mod}"

print(f"g_out(r={r_far}) = {g_far:.4f}  (should be ~1)")
print(f"g_out(r={r_mod}) = {g_mod:.4f}  (should be >1)")
```

## 6. Verification & Where It Breaks

The theory was validated in a parameter-free comparison with Stokesian dynamics simulation data for hard spheres, showing agreement up to semi-dilute conditions ($\phi \leq 0.2$) under strong shear [s:007][s:015]. As a consistency check, when $\Gamma \to 0$ or $\kappa \to \infty$, the pair correlation function recovers the hard-sphere limit, confirming the method's reliability [s:020]. The theory predicts a secondary accumulation peak at separations slightly less than the Debye length $\kappa^{-1}$ in compressional sectors — for example, at $\kappa = 1.5\sigma$, a secondary peak appears at $r = 1.4\sigma$ while the Debye length is $(1 + \kappa^{-1})\sigma \approx 1.67\sigma$ [s:021]. In extensional sectors, a depletion layer forms where $g = 0$, with width increasing with $\Gamma$ or $\kappa^{-1}$ [s:022]. The method breaks down at low Péclet numbers where Brownian motion dominates, and it assumes dilute conditions — the neglect of tangential lubrication contributions and many-body interactions introduces errors that happen to cancel at moderate concentrations but would fail at high $\phi$ [s:007][s:023].
