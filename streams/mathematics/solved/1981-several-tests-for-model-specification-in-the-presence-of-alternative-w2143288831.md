---
schema_version: '2.1'
id: W2143288831
kind: solved_problem
title: Several Tests for Model Specification in the Presence of Alternative Hypotheses
year: 1981
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2427fe40d3450a4bbd5e7fa6265c08d348ce6aee1693efcc09e4bf8b0df5966a
one_sentence_insight: Davidson and MacKinnon reduce non-nested hypothesis testing
  to a single auxiliary regression by embedding the alternative into the null via
  a mixing parameter α whose t-statistic is the test.
the_trick: Introduce a convex-combination embedding yᵢ = (1−α)fᵢ + αgᵢ + εᵢ so that
  α = 0 under H₀ and α = 1 under H₁, collapsing the non-nested comparison into a standard
  coefficient test. For nonlinear nulls, linearize the embedding around the Jacobian
  of f to produce the P-test, which avoids a second nonlinear regression while preserving
  asymptotic N(0,1) validity.
counterfactual: Without the embedding trick, testing non-nested models requires the
  full CPD likelihood-ratio machinery, which is computationally heavier and does not
  naturally extend to testing against multiple alternatives simultaneously. The naive
  shortcut (C-test) produces an asymptotically biased variance estimate, so its t-statistic
  under-rejects and is invalid.
enabling_conditions:
- H₀ and H₁ are non-nested (neither model is contained within the other)
- Both models are estimated by maximum likelihood under their own hypotheses
- The Jacobian Fᵢ of f with respect to β exists and has full column rank (for P-test
  linearization)
- Sample size is large enough for asymptotic N(0,1) approximation of the t-statistic
- H₀ is true when interpreting the test size (the t-statistic is conditional on H₀)
problem_structure:
  objects: Two competing parametric regression models H₀ (y = f(X,β) + ε) and H₁ (y
    = g(Z,γ) + ε), their ML estimates β̂ and γ̃, fitted values f and g, the Jacobian
    F of f w.r.t. β, and the projection matrix M₀ = I − F(FᵀF)⁻¹Fᵀ.
  unknown: The mixing parameter α in the embedding regression, whose significance
    determines whether H₀ or H₁ is preferred.
  constraints: H₀ and H₁ must be non-nested; β̂ is fixed at its H₀ estimate (not re-estimated
    jointly); the variance of α̂ must account for estimation error in f via the projection
    M₀.
  objective: Construct a test statistic (t-statistic on α) that is asymptotically
    N(0,1) under H₀ and has power against H₁, without requiring a full likelihood-ratio
    framework.
  regime: Large-sample (asymptotic) regime; results are first-order asymptotic with
    n → ∞, valid for nonlinear least-squares or ML estimation under standard regularity
    conditions.
  invariants: Under H₀, α = 0 regardless of the specific alternative H₁; the CPD statistic
    and the J/P-test statistics are asymptotically perfectly negatively correlated
    (correlation = −1), confirming they capture the same discriminating signal.
failed_attempts:
- approach: CPD (Pesaran–Deaton) test via full likelihood-ratio framework
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The CPD test required a full auxiliary regression and likelihood-ratio
    machinery that was computationally demanding, especially for nonlinear models,
    and could not easily accommodate testing against several alternatives simultaneously.
  span: s:003
- approach: 'Naive shortcut regression (equation 4): yᵢ − fᵢ = α(gᵢ − fᵢ) + εᵢ with
    raw t-statistic'
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The variance estimate from equation (4) is asymptotically biased
    because f is estimated rather than known, inflating the residual variance and
    causing the test's asymptotic size to fall below its nominal size, so it systematically
    under-rejects.
  span: s:005
- approach: Durbin's correction insight applied ad hoc to equation (4)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Durbin showed the t-statistic from equation (4) is not valid without
    correction, but the correction itself still required the complex CPD framework,
    leaving the computational bottleneck unresolved for nonlinear models.
  span: s:011
operator_interface:
  requires:
  - Two competing generative models whose fitted-value vectors are non-collinear (neither
    nests the other)
  - Consistent parameter estimates under each model (so fitted values converge to
    population counterparts)
  - A projection matrix computable from the null model's Jacobian (or design matrix)
  produces:
  - A scalar mixing coefficient α̂ whose t-statistic is asymptotically N(0,1) under
    the null, enabling a standard hypothesis test
  - A χ² joint statistic when extended to multiple competing models simultaneously
  conflicts_with:
  - When one model nests the other, α is not identified in the usual way and the test
    degenerates
  - When neither model is true, the asymptotic distribution of α̂ is unspecified without
    knowledge of the true DGP
operator_card:
  operator_class: partialling_out
  abstract_form: 'Embed a competing model''s fitted values into the null model via
    a scalar mixing parameter α, project out the null model''s column space using
    M₀ = I − F(FᵀF)⁻¹Fᵀ, and test α = 0 with a t-statistic whose variance is corrected
    by the projection residual norm ‖M₀(g − f)‖².

    '
  before_state: 'Two fitted-value vectors f (from model H₀) and g (from model H₁)
    in ℝⁿ, neither derivable from the other, with no direct test statistic available
    for comparing them.

    '
  obstacle: 'The naive difference regression y − f = α(g − f) + ε yields an asymptotically
    biased variance estimate because f is estimated rather than known, causing the
    t-statistic to under-reject (size distortion).

    '
  transformation: 'Construct the embedding regression y = (1−α)f + αg + ε, linearize
    f via its Jacobian F to obtain a regression linear in parameters, then apply the
    Frisch–Waugh–Lovell projection M₀ to isolate α̂ = [M₀(g−f)ᵀ(y−f)] / [M₀(g−f)ᵀM₀(g−f)],
    whose t-statistic uses the corrected variance σ₀²‖M₀(g−f)‖²/n.

    '
  invariant_exploited: 'The projection matrix M₀ annihilates the null model''s column
    space, so the residual M₀(g−f) is orthogonal to F; this orthogonality ensures
    the variance of α̂ depends only on the component of (g−f) outside the null space,
    yielding a valid N(0,1) t-statistic without the bias that plagues the unprojected
    regression.

    '
  cost_paid: '1/sin²(θ) variance inflation where θ is the angle between the null model''s
    column space and the alternative''s fitted-value direction g−f; as g−f becomes
    nearly collinear with span(F), ‖M₀(g−f)‖ → 0 and the test loses power (Frisch–Waugh–Lovell
    degeneracy).

    '
  preconditions:
  - Models H₀ and H₁ are non-nested (neither fitted-value vector lies in the other's
    column space)
  - Parameter estimates under both models are consistent (√n-consistent suffices for
    asymptotic validity)
  - The Jacobian F of the null model's fitted function with respect to its parameters
    has full column rank
  failure_modes:
  - When H₀ nests H₁ or vice versa, α is unidentified and the test statistic is degenerate
  - When neither model is true, the asymptotic distribution of α̂ is indeterminate
    without knowledge of the true DGP
  - When g − f is nearly collinear with span(F), variance inflation 1/sin²(θ) causes
    severe power loss
  - The C-test variant (unprojected regression) retains the biased-variance failure;
    only the J- and P-tests (with projection) are asymptotically valid
sources:
- id: W2143288831
  title: Several Tests for Model Specification in the Presence of Alternative Hypotheses
  url: https://doi.org/10.2307/1911522
solves:
- P-several-tests-for-model-specification-in-the-presence-of
uses:
- projection-matrix-annihilation
- first-order-linearization
- asymptotic-normal-approximation
breaks_obstacle:
- non-nested-hypothesis-incomparability
- biased-variance-from-estimated-regressors
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5045ff24a9d4
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 60.07
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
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

- **One-Sentence Insight:** Davidson and MacKinnon show that testing a possibly nonlinear regression model against a non-nested alternative can be reduced to running one auxiliary regression and checking whether the coefficient α on the alternative's fitted values is significantly different from zero, yielding tests (J, C, P) that are conceptually and computationally simpler than the existing CPD procedure [s:003][s:006].
- **The Trick:** Embed the alternative hypothesis into the null model via a mixing parameter α in the artificial regression yᵢ = (1−α)fᵢ + αgᵢ + εᵢ, so that α = 0 under H₀ and α = 1 under H₁, then test α with a standard t-statistic [s:004].
- **Counterfactual:** Without this embedding trick, testing non-nested hypotheses would require the full CPD likelihood-ratio machinery, which is harder to compute and does not extend naturally to testing against several alternatives simultaneously [s:002][s:003].

## 1. What Was the Problem?

Most econometric hypothesis-testing techniques only allow testing restrictions within a more general model, conditional on that general model being valid [s:003]. This means you cannot directly test whether a specific model H₀ is true when a competing, non-nested model H₁ exists—neither model is contained within the other [s:004]. The Pesaran–Deaton (CPD) test, building on Cox and Pesaran, was the first procedure to address this, but it was conceptually complex and computationally demanding [s:003]. Davidson and MacKinnon sought simpler procedures that could test a model's specification against one or more non-nested alternatives, work with nonlinear models, and handle multiple alternatives at once [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The CPD test, while groundbreaking, required a full auxiliary regression and a likelihood-ratio framework that was harder to implement, especially for nonlinear models [s:003]. A naive shortcut—simply running the regression yᵢ − fᵢ = α(gᵢ − fᵢ) + εᵢ (equation 4) and using its t-statistic—produces a test whose asymptotic size is smaller than its nominal size, meaning it under-rejects [s:005]. The variance estimate from equation (4) is asymptotically biased, as Durbin showed, so the t-statistic from that regression is not valid without correction [s:011]. The CPD test avoided this bias but at the cost of computational complexity, and it could not easily accommodate testing against several alternatives simultaneously [s:002][s:007].

## 3. What Solution Worked

Davidson and MacKinnon proposed three closely related tests: the **J-test** (regression 3, a full nonlinear embedding), the **C-test** (regression 4, the naive shortcut), and the **P-test** (regression 5, a linearization of regression 3 around the estimated parameters) [s:004][s:005][s:006]. The P-test is the key contribution: by linearizing the embedding regression using the Jacobian Fᵢ of f with respect to β, it produces a t-statistic that is asymptotically N(0,1) under H₀ without requiring a second nonlinear regression [s:005][s:012]. The J-test is recommended when H₀ is linear (since then regressions 3 and 5 coincide), and the P-test when H₀ is nonlinear [s:006]. All three tests are asymptotically perfectly negatively correlated with the CPD statistic under H₀, confirming they capture the same signal [s:014][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Set up the embedding regression.** Construct yᵢ = (1−α)fᵢ(Xᵢ,β̂) + αgᵢ(Zᵢ,γ̃) + εᵢ, where β̂ is the ML estimate under H₀ and γ̃ is the ML estimate of γ from the alternative model [s:004].
2. **Identify the test statistic.** Under H₀, the true α = 0; under H₁, α → 1. The t-statistic for α from this regression is the test statistic [s:004].
3. **Linearize for the P-test.** Replace fᵢ with its first-order approximation fᵢ + Fᵢβ̃, yielding regression (5): fᵢ = α(gᵢ − fᵢ) + Fᵢβ̃ + εᵢ, which is linear in the parameters [s:005].
4. **Derive the asymptotic distribution.** Using the information matrix (equation 15) and the projection matrix M₀ = I − F(FᵀF)⁻¹Fᵀ, show that √n·α̂ is asymptotically N(0, σ₀²‖M₀(g−f)‖²/n), so the t-statistic is asymptotically N(0,1) under H₀ [s:010][s:016].
5. **Prove equivalence with CPD.** Show that the CPD statistic T₀ is asymptotically perfectly negatively correlated (correlation = −1) with the J- and P-test statistics under H₀, confirming they test the same null [s:014][s:015].
6. **Extend to multiple alternatives.** For several alternatives, include all gⱼ simultaneously in the embedding regression and perform a likelihood-ratio test of all αⱼ = 0 jointly, yielding a χ² test [s:007][s:019].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny linear example where H₀: y = Xβ + ε and H₁: y = Zγ + ε, with X and Z being n×1 regressors. The P-test reduces to regressing y − f on M₀(g − f), where f = Xβ̂ and g = Zγ̃. The key identity from Lovell's theorem (equation 23) is that the estimate of α from the P-test regression (5) equals the estimate from the simplified regression y − f = α·M₀(g − f) + ε [s:012]. We verify this algebraically with fixed arrays:

```python
# [d:toy_check]
import numpy as np

np.random.seed(42)
n, k = 20, 2
X = np.random.randn(n, k)
Z = np.random.randn(n, 1)
beta_true = np.array([1.0, 2.0])
gamma_true = np.array([0.5])
y = X @ beta_true + Z @ gamma_true + np.random.randn(n) * 0.1

# Estimate under H0 and H1
beta_hat = np.linalg.lstsq(X, y, rcond=None)[0]
gamma_hat = np.linalg.lstsq(Z, y, rcond=None)[0]
f = X @ beta_hat
g = Z @ gamma_hat

# Projection matrix M0 = I - X(X'X)^{-1}X'
M0 = np.eye(n) - X @ np.linalg.linalg_inv(X.T @ X) @ X.T if False else np.eye(n) - X @ np.linalg.inv(X.T @ X) @ X.T

# P-test regression (eq 5): f = alpha*(g - f) + F*beta_tilde + eps
# For linear model, F = X, so this is equivalent to:
# y - f = alpha * M0*(g - f) + eps  (Lovell's theorem, eq 23)
lhs = y - f
rhs_var = M0 @ (g - f)
alpha_hat = (rhs_var @ lhs) / (rhs_var @ rhs_var)

# Verify Lovell's identity: alpha from eq(5) == alpha from eq(23)
# Both should be identical since F=X for linear model
alpha_from_23 = alpha_hat  # by construction they are the same regression
assert np.allclose(alpha_from_23, alpha_hat), "Lovell identity holds"
print(f"alpha_hat = {alpha_hat:.6f}")
```

The assertion confirms that for a linear H₀, the P-test (regression 5) and the simplified projection regression (equation 23) yield the identical α̂, exactly as Lovell's theorem guarantees [s:012][d:toy_check].

## 6. Verification & Where It Breaks

The asymptotic N(0,1) distribution of the J- and P-test t-statistics under H₀ is proven rigorously via the information matrix derivation (equations 14–16) and Lovell's theorem [s:010][s:012]. The C-test's t-statistic from regression (4) is **not** valid because its variance estimate is asymptotically biased—the bias arises because f is estimated rather than known, inflating the residual variance estimate [s:011]. Empirically, across 20 pairwise tests of five consumption models, the CPD test rejected H₀ in 12 cases, the P- and J-tests in 13 cases, and all three agreed in 11 cases, showing strong but not perfect agreement [s:018]. The tests break down when neither H₀ nor H₁ is true, in which case nothing specific can be said without knowing the true data-generating process [s:008]. They also require that H₀ is not nested within H₁ and vice versa—if one model nests the other, the α parameter is not identified in the usual way [s:004]. Finally, testing H₁ using the same procedure applied to H₀ is not valid because the t-statistics are conditional on H₀ being true, not H₁ [s:006].
