---
schema_version: '2.1'
id: ARXIV-0802.0007
kind: solved_problem
title: Implications of CTEQ global analysis for collider observables
year: 2008
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 69ae8864fa1180fe5b9bb89bf9db03d25df9f011c3b52f1fcc1ac37756f965e2
one_sentence_insight: A geometric correlation-angle formalism maps how precisely measured
  standard-candle cross sections constrain uncertainties in other collider observables
  via Hessian eigenvector gradients.
the_trick: Project the Hessian tolerance hypersphere onto a two-dimensional plane
  spanned by the gradient vectors of two observables, yielding a tolerance ellipse
  whose orientation angle cos φ directly quantifies whether measuring one observable
  shrinks the PDF uncertainty on the other. When |cos φ| ≈ 1 the observables are tightly
  linked and ratio uncertainties are suppressed; when cos φ ≈ 0 they are independent.
counterfactual: Without the correlation-angle projection, each LHC observable's PDF
  uncertainty would require a full independent global re-fit to propagate, which is
  infeasible during early LHC runs when luminosity is known only to 10–20%. Inter-observable
  constraint information would remain inaccessible.
enabling_conditions:
- Hessian eigenvector PDF sets providing symmetric ± displacements for finite-difference
  gradient computation
- Quadratic approximation of χ² within the tolerance hypersphere being valid for the
  observable pairs considered
- Availability of precise Tevatron W and Z cross-section data to anchor the standard-candle
  gradients
- ACOT/SACOT general-mass scheme correctly incorporating heavy-quark mass effects
  into PDF evolution
problem_structure:
  objects: Parton distribution functions parameterized at an initial scale μ₀, collider
    cross-section observables X(a⃗) as functions of N PDF parameters, Hessian eigenvector
    sets (± directions), gradient vectors ∇X and ∇Y in PDF parameter space, and tolerance
    hyperspheres of radius T.
  unknown: The inter-observable correlation angle cos φ between any two collider cross
    sections, and the resulting PDF uncertainty on ratios and derived observables.
  constraints: PDF parameters must remain within the tolerance hypersphere consistent
    with global DIS data at ~90% c.l.; the χ² surface is approximated as quadratic;
    gradients are computed via symmetric finite differences over 2N eigenvector sets.
  objective: Quantify how much a measurement of one observable reduces PDF uncertainty
    on another, and identify which observables serve as effective standard candles
    for constraining others.
  regime: Early LHC run era with 10–20% luminosity uncertainty; Tevatron precision
    data available; transition from zero-mass to general-mass factorization schemes.
  invariants: The tolerance hypersphere radius T and the eigenvector directions are
    fixed by the global fit; the central cross-section values and their first-order
    gradients in eigenvector space fully determine the tolerance ellipse geometry.
failed_attempts:
- approach: Zero-mass variable flavor number scheme (CTEQ6.1, CTEQ6.5)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Neglecting heavy-quark mass effects in partonic cross sections suppressed
    light-quark PDFs at small x (x ≲ 10⁻³), leading to systematically lower predicted
    W and Z cross sections that could not be reconciled with Tevatron data without
    a scheme change.
  span: s:022
- approach: Strangeness ansatz s(x) ∝ ū(x) + d̄(x)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Imposing a fixed proportionality between the strange sea and light
    antiquark seas artificially constrained the strangeness sector, an ansatz rendered
    unnecessary once dimuon DIS data (νA → μ⁺μ⁻X) directly probed the s → c transition
    and could independently constrain s(x).
  span: s:025
- approach: Hessian eigenvector method without inter-observable correlation analysis
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The standard Hessian method yielded per-observable PDF uncertainties
    but provided no framework to quantify how much measuring one observable would
    reduce uncertainty in a different observable, leaving inter-observable correlations
    entirely uncharacterized.
  span: s:006
operator_interface:
  requires:
  - A fitted parameter set with a well-defined tolerance hypersphere (Hessian eigenvector
    basis) in N-dimensional parameter space
  - Each target observable must be a differentiable function of the parameters, with
    computable gradients via finite-difference eigenvector displacements
  produces:
  - A pairwise correlation angle cos(phi) in [-1, 1] quantifying how tightly measuring
    observable X constrains uncertainty on observable Y
  - A tolerance ellipse in the 2D gradient plane giving the full joint uncertainty
    geometry for any observable pair
  - Suppressed uncertainty on ratios f = X/Y when cos(phi) is near ±1
  conflicts_with:
  - Observables with strongly nonlinear or non-monotonic dependence on eigenvector
    directions, where the quadratic chi-squared approximation breaks down
  - Parameter subspaces where the tolerance hypersphere is not well-approximated by
    a quadratic surface (e.g., strongly asymmetric or multi-modal posteriors)
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'Project a high-dimensional tolerance hypersphere in parameter space
    onto a 2D plane spanned by two observable gradient vectors, yielding a tolerance
    ellipse whose orientation angle encodes the degree of uncertainty correlation
    between the two observables.

    '
  before_state: 'An N-dimensional parameter space with a tolerance hypersphere defined
    by a Hessian eigenvector basis, and two scalar observables X and Y each depending
    on all N parameters, with per-observable uncertainties known but inter-observable
    correlations unknown.

    '
  obstacle: 'The full N-dimensional uncertainty ellipsoid cannot be visualized or
    exploited pairwise; without a low-dimensional projection, quantifying how much
    a measurement of one observable constrains another requires intractable full re-fits
    for each observable pair.

    '
  transformation: 'Compute gradient vectors ∇X and ∇Y in the N-dimensional eigenvector
    parameter space via finite-difference eigenvector PDFs, then orthogonally project
    the tolerance hypersphere onto the 2D plane spanned by these two gradients, producing
    a parametric tolerance ellipse with orientation angle cos(phi) = ⟨∇X, ∇Y⟩ / (‖∇X‖
    ‖∇Y‖).

    '
  invariant_exploited: 'The quadratic approximation of chi-squared near the best-fit
    point makes the tolerance surface an ellipsoid; the inner product of gradient
    vectors in this space is invariant under the eigenvector basis choice and directly
    determines the ellipse orientation, reducing an N-dimensional correlation structure
    to a single scalar angle.

    '
  cost_paid: 'Requires 2N eigenvector PDF evaluations per observable pair (finite-difference
    gradients); the quadratic approximation introduces error when the true chi-squared
    surface deviates from ellipsoidal; the projection discards all information about
    correlations mediated through parameters orthogonal to the two-gradient plane.

    '
  preconditions:
  - A well-converged global fit yielding a positive-definite Hessian with a complete
    set of eigenvectors spanning the relevant parameter subspace
  - Each observable must be approximately linear (or at least monotonic) in the eigenvector
    directions within the tolerance hypersphere radius
  - The chi-squared tolerance surface must be well-approximated by a quadratic (ellipsoidal)
    form
  failure_modes:
  - Non-monotonic or strongly nonlinear observable dependence on eigenvector directions
    causes the finite-difference gradient to misrepresent the true local sensitivity,
    corrupting cos(phi)
  - When the tolerance hypersphere is not ellipsoidal (e.g., due to strongly non-Gaussian
    likelihoods), the projected ellipse is only an approximation and may underestimate
    or overestimate correlations
  - If two observables have nearly parallel or nearly orthogonal gradients, the projection
    becomes numerically ill-conditioned or the correlation angle becomes uninformative,
    respectively
sources:
- id: ARXIV-0802.0007
  title: Implications of CTEQ global analysis for collider observables
  url: https://doi.org/10.1103/physrevd.78.013004
solves:
- P-implications-of-cteq-global-analysis-for-collider-observ
uses:
- nuisance-parameter-marginalization
breaks_obstacle:
- high-dimensional-parameter-uncertainty-propagation
- inter-observable-correlation-blindness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d4363b11ec4e
  domain_engineer:
    role: eng-04
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 57.12
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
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

- **One-Sentence Insight:** The CTEQ6.6 global PDF analysis introduces a correlation-angle formalism that quantifies how precisely measured "standard candle" cross sections (like $W$ and $Z$ production) constrain uncertainties in other collider observables, enabling $t\bar{t}$ production to serve as a standard candle for gluon-dominated LHC processes [s:002].
- **The Trick:** By projecting the Hessian tolerance hypersphere onto a 2D plane of gradient vectors $\vec{\nabla}X$ and $\vec{\nabla}Y$, one obtains a "tolerance ellipse" whose orientation angle $\cos\varphi$ directly measures whether measuring observable $X$ will shrink the PDF uncertainty on observable $Y$ [s:013].
- **Counterfactual:** Without this correlation analysis, each LHC observable's PDF uncertainty would have to be propagated independently through a full global re-fit, which is infeasible during early LHC runs when luminosity is known only to $10\text{–}20\%$ [s:003].

## 1. What Was the Problem?

The LHC required precise theoretical predictions for a wide range of collider observables—$W$, $Z$, $t\bar{t}$, and Higgs production—each with quantified PDF uncertainties [s:003]. The central problem was that early LHC data would have large systematic errors and poorly known luminosity ($10\text{–}20\%$), making it impossible to tightly constrain PDF degrees of freedom directly from LHC data alone [s:003]. Experiments planned to use "standard candle" cross sections ($W$ and $Z$) for real-time luminosity monitoring, but understanding how those measurements would constrain *other* observables (like single-top or Higgs production) required a systematic method to map PDF-induced correlations between diverse collider processes [s:002]. Additionally, the transition from zero-mass to general-mass factorization schemes (ACOT/SACOT) significantly altered predicted cross sections—increasing $W$ and $Z$ production by $6\text{–}7\%$—demanding a careful re-evaluation of all predictions [s:024].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous CTEQ analyses (CTEQ6.1, CTEQ6.5) used the zero-mass variable flavor number scheme, which neglected heavy-quark mass effects in partonic cross sections [s:022]. This omission suppressed light-quark PDFs at small $x$ ($x\lesssim 10^{-3}$), leading to systematically lower predicted cross sections for $W$ and $Z$ production [s:024]. The strangeness sector was also artificially constrained by imposing $s(x) \propto \bar{u}(x) + \bar{d}(x)$, an ansatz rendered unnecessary by dimuon DIS data ($\nu A \to \mu^{+}\mu^{-}X$) probing $sW \to c$ [s:025]. Critically, no prior framework existed to systematically quantify *how much* a measurement of one observable (say $W$ cross section) would reduce uncertainty in a different observable (say Higgs production)—the Hessian eigenvector method gave per-observable errors but not inter-observable correlation information [s:006].

## 3. What Solution Worked

The solution combined three advances: (1) the ACOT general-mass scheme with SACOT and ACOT-$\chi$ improvements, which properly incorporates heavy-quark mass effects and increases light-quark PDFs at small $x$ [s:021]; (2) relaxation of the strangeness ansatz by adding two new free parameters for $s(x)$, constrained by dimuon data [s:025]; and (3) a novel correlation-angle formalism that extends the Hessian method to compute $\cos\varphi$ between any two observables via their gradient vectors in PDF parameter space [s:013]. The tolerance ellipse parametrization—$\delta X = \Delta X \cos(\theta - \varphi)$, $\delta Y = \Delta Y \cos\theta$—provides a complete geometric picture: when $|\cos\varphi| \approx 1$, measuring $X$ tightly constrains $Y$; when $\cos\varphi \approx 0$, the observables are independent [s:016]. This yields CTEQ6.6, which the authors recommend as the preferred PDF set for future phenomenology [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the Hessian parameter space:** Each observable $X(\vec{a})$ depends on $N$ PDF parameters at initial scale $\mu_0$; the tolerance hypersphere of radius $T$ (consistent with data at ~90% c.l.) defines maximal allowed displacements $\Delta\vec{a}$ [s:010].
2. **Compute gradients via eigenvector PDFs:** For each of the $2N$ eigenvector sets ($\pm$ directions), evaluate $X_i^{(+)}$ and $X_i^{(-)}$ to approximate $\partial_i X \approx (X_i^{(+)} - X_i^{(-)})/(2T)$ [s:011].
3. **Construct the tolerance ellipse:** Project the hypersphere onto the 2D gradient plane to get Lissajous parametric equations with orientation angle $\cos\varphi = \sum_i \partial_i X \cdot \partial_i Y / (\sqrt{\sum_i (\partial_i X)^2} \cdot \sqrt{\sum_i (\partial_i Y)^2})$ [s:014].
4. **Apply to collider observables:** Compute $\cos\varphi$ for pairs of cross sections (e.g., $W$ vs $t\bar{t}$, $Z$ vs Higgs) at $|\cos\varphi| > 0.7$ to identify useful correlations for constraining PDF uncertainties [s:035].
5. **Exploit correlations for uncertainty reduction:** For a ratio $f = X/Y$, the PDF uncertainty $\Delta f/f_0 \approx |\Delta X/X_0 - \Delta Y/Y_0|$ is suppressed when $X$ and $Y$ are strongly correlated ($\cos\varphi \approx 1$) [s:019].
6. **Validate with $t\bar{t}$ as standard candle:** Show that $t\bar{t}$ cross section (gluon-dominated) correlates strongly with single-top and Higgs production, making precise $t\bar{t}$ measurement a powerful PDF constraint tool for LHC [s:002].

## 5. Concrete Walkthrough / Core Equation

Consider the correlation uncertainty formula for a ratio $f = X/Y$. When $\cos\varphi = 1$ (perfectly correlated), the PDF uncertainty on the ratio is suppressed: $\Delta f / f_0 \approx |\Delta X / X_0 - \Delta Y / Y_0|$. We verify this algebraically using the tolerance ellipse parametric equations from Eq. (7) [s:013]–[s:014]. At $\cos\varphi = 1$, the ellipse degenerates to a line $\delta Y / \Delta Y = \delta X / \Delta X$, so $\delta f / f_0 = |\delta X / X_0 - \delta Y / Y_0|$ follows directly from the chain rule applied to $f = X/Y$ [s:019]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Tolerance ellipse parametric equations (Eq. 7 from paper)
# delta_X = delta_X_max * cos(theta - phi)
# delta_Y = delta_Y_max * cos(theta)
# where phi = arccos(cos_varphi)

# Test: perfectly correlated case (cos_phi = 1, phi = 0)
cos_phi = 1.0
phi = np.arccos(cos_phi)
delta_X_max = 0.05  # 5% uncertainty on X
delta_Y_max = 0.03  # 3% uncertainty on Y
X0, Y0 = 100.0, 50.0  # central values

# Sample theta values
thetas = np.linspace(0, 2*np.pi, 1000)
delta_X = delta_X_max * np.cos(thetas - phi)
delta_Y = delta_Y_max * np.cos(thetas)

# For f = X/Y, compute delta_f/f0 via chain rule
# df/f0 = |dX/X0 - dY/Y0|
df_over_f0_chain = np.abs(delta_X / X0 - delta_Y / Y0)

# Direct computation: f = X/Y, so delta_f/f0 = |delta_X/X0 - delta_Y/Y0|
# At cos_phi=1, delta_Y/delta_Y_max = delta_X/delta_X_max (degenerate ellipse)
# So delta_Y = (delta_Y_max/delta_X_max) * delta_X
ratio = delta_Y_max / delta_X_max
delta_Y_direct = ratio * delta_X
df_over_f0_direct = np.abs(delta_X / X0 - delta_Y_direct / Y0)

# Verify they match
assert np.allclose(df_over_f0_chain, df_over_f0_direct, atol=1e-14), \
    "Chain rule formula fails for perfectly correlated case"

# Verify suppression: max(df/f0) should be small when correlated
max_df = np.max(df_over_f0_chain)
assert max_df < 0.002, f"Uncertainty not suppressed: {max_df}"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The correlation formalism is verified by the consistency of predicted $W$ and $Z$ cross sections with Tevatron measurements and by the internal coherence of the Hessian eigenvector framework [s:005]. The $6\text{–}7\%$ increase in $W$, $Z$ production from the general-mass scheme is a concrete, testable prediction confirmed by the CTEQ6.6 vs CTEQ6.1 comparison [s:024]. However, the method has clear limitations: the correlation angle $\cos\varphi$ is derived under a quadratic approximation for $\chi^2$ within the tolerance hypersphere and uses a symmetric finite-difference formula that may fail if $X$ is not monotonic in the eigenvector directions [s:020]. The approach also assumes Gaussian-like behavior of the tolerance ellipse, which breaks down for strongly nonlinear dependencies or when the tolerance hypersphere is not well-approximated by a quadratic surface [s:020]. Additionally, the strangeness parametrization at very small $x$ ($x \lesssim 10^{-2}$) remains entirely unconstrained by data, introducing irreducible uncertainty in processes sensitive to the strange sea at low $x$ [s:026].
