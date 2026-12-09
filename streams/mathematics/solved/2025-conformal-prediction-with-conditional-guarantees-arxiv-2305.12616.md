---
schema_version: '2.1'
id: ARXIV-2305.12616
kind: solved_problem
title: Conformal prediction with conditional guarantees
year: 2025
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d5fca4ad5962b87548df21f7a3ca1b7f4c1e9b5026481dac14f813621a1c405a
one_sentence_insight: Exact finite-sample conditional coverage is impossible in general, but restricting
  covariate shifts to a finite-dimensional linear span recovers exact simultaneous coverage via augmented
  quantile regression.
the_trick: Reinterpret the split conformal threshold as an intercept-only quantile regression minimizing
  the pinball loss over an augmented dataset that includes a candidate test score. Then generalize the
  scalar intercept θ to a function f(X) = Φ(X)ᵀβ fit by the same quantile regression over the basis Φ
  used in the coverage target, so the prediction boundary adapts locally to each covariate region while
  preserving exact coverage under all shifts in that class.
counterfactual: Without reinterpreting conformal prediction as quantile regression, one would need to
  search over all measurable functions f to achieve full conditional coverage, which prior work proved
  impossible in finite samples. The method would collapse to either exact coverage for rigid non-overlapping
  groups or only asymptotic guarantees for richer function classes.
enabling_conditions:
- Exchangeability of the test point with the calibration set
- The function class F used in the coverage target must match the function class used to fit the quantile
  regression estimate
- F must be finite-dimensional (linear span of a known basis Φ) for exact coverage; infinite-dimensional
  classes yield exact coverage-error estimates instead
- The quantile regression solver must be invariant under re-orderings of input data (e.g., interior point
  methods)
problem_structure:
  objects: 'Calibration scores S_i = S(X_i, Y_i) from a split dataset, a test score S(X_{n+1}, y), a finite-dimensional
    basis Φ: X → ℝᵈ, and a pinball (quantile) loss ℓ_α.'
  unknown: 'A locally adaptive prediction threshold function f(X) = Φ(X)ᵀβ such that the prediction set
    Ĉ(X_{n+1}) = {y : S(X_{n+1}, y) ≤ f(X_{n+1})} achieves exact coverage under all covariate shifts in
    F.'
  constraints: No assumptions on the data-generating mechanism; finite-sample validity required; coverage
    must hold simultaneously for all f ∈ F (a finite-dimensional linear class); exchangeability of test
    and calibration points.
  objective: Prove that the augmented quantile regression estimate achieves E_f[1{Y_{n+1} ∈ Ĉ(X_{n+1})}]
    ≥ 1 − α for all f ∈ F, with equality for the randomized variant.
  regime: Finite-sample, nonparametric regime with no distributional assumptions; exact guarantees hold
    when F is finite-dimensional, approximate (with exact error bounds) when F is infinite-dimensional.
  invariants: The rank of S_{n+1} among the n+1 augmented scores is uniformly distributed under exchangeability,
    which is the conserved quantity that drives the coverage proof regardless of the basis Φ or the score
    function S.
failed_attempts:
- approach: Nonparametric conformal methods modifying calibration or prediction rule (Barber et al. 2020)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These methods obtained at most weak asymptotic guarantees relying on slow, non-parametric
    convergence rates, and could be computationally infeasible and severely conservative, yielding wide
    intervals with coverage far above the target level.
  span: s:011
- approach: Mondrian conformal prediction (Vovk et al. 2003)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Mondrian conformal prediction provides exact finite-sample coverage but does not allow
    groups in G to overlap, making it unable to handle rich or intersecting subgroup structures needed
    in practice.
  span: s:012
- approach: Linear quantile regression over subgroup-inclusion indicators (Jung et al. 2023)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: This method is practical and allows overlapping groups, but can severely undercover even
    at large sample sizes because the indicator-based basis does not align with the coverage target function
    class.
  span: s:012
- approach: Exact conditional coverage over all measurable functions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior work proved that satisfying exact conditional coverage, finite-sample validity,
    and distribution-free assumptions simultaneously is impossible, making the unrestricted problem fundamentally
    unsolvable.
  span: s:004
operator_interface:
  requires:
  - '{''A finite-dimensional linear basis Φ'': ''X → ℝ^d spanning the target class F of covariate-shift
    functions''}'
  - Exchangeability of the test point with the calibration set (or known covariate-shift density ratio
    in F)
  - A scalar score function S(X, y) whose conditional distribution given X is the object to calibrate
  produces:
  - Exact finite-sample coverage E_f[1{Y ∈ Ĉ(X)}] ≥ 1 − α for all f ∈ F (finite-dimensional case)
  - Exact finite-sample estimate of coverage error for infinite-dimensional F
  - Locally-adaptive prediction set Ĉ(X) whose width varies with X through the fitted function f̂(X)
  conflicts_with:
  - When F is infinite-dimensional, exact coverage is unattainable (only coverage-error estimation is
    guaranteed)
  - When the score distribution S | X is discrete and randomization is not applied, coverage is conservative
    rather than exact
operator_card:
  operator_class: residual_or_identity_reparameterization
  abstract_form: 'Generalize a scalar calibration parameter (intercept) to a finite-dimensional function
    class by reparameterizing a quantile-regression objective, so that a single fit simultaneously satisfies
    coverage constraints over all shifts in that class.

    '
  before_state: 'A scalar threshold θ calibrated to achieve marginal (average) coverage over an exchangeable
    dataset, with no ability to adapt locally to covariate regions; conditional coverage is provably unachievable
    in finite samples over unrestricted function classes.

    '
  obstacle: 'Exact finite-sample conditional coverage over all measurable covariate-shift functions is
    provably impossible; prior methods either restrict to non-overlapping groups (losing generality) or
    offer only asymptotic guarantees with slow non-parametric rates.

    '
  transformation: 'Reinterpret the scalar threshold as the intercept-only minimizer of the pinball loss
    over an augmented dataset (calibration scores plus a candidate test score), then replace the scalar
    intercept θ with f(X) = Φ(X)ᵀβ and fit β by the same pinball-loss minimization over the augmented
    set, yielding a locally-adaptive threshold function whose coverage guarantee holds exactly for all
    f in the span of Φ.

    '
  invariant_exploited: 'Exchangeability of the test point with calibration data ensures the rank of the
    test score among n+1 scores is uniformly distributed, which—combined with the piecewise-linearity
    of the pinball loss in the candidate score—yields an exact finite-sample coverage identity for every
    function in the finite-dimensional basis span.

    '
  cost_paid: 'The function class F must be finite-dimensional (or one must accept coverage-error estimation
    rather than exact coverage); computational cost scales with the dimension d of Φ and requires solving
    a linear quantile regression on the augmented set, mitigated by exploiting piecewise-linearity of
    the pinball loss in the score variable.

    '
  preconditions:
  - The target coverage class F is a finite-dimensional linear span Φ: X → ℝ^d with known basis functions
  - The test point is exchangeable with the calibration set (or the covariate-shift density ratio lies
    in F)
  - A scalar score function S(X, y) is available whose conditional quantile is the calibration target
  failure_modes:
  - When F is infinite-dimensional (e.g., RKHS), exact coverage is impossible and only a finite-sample
    coverage-error estimate is provided
  - When the score distribution S | X is discrete and randomization is omitted, the guarantee degrades
    to conservative (over-)coverage
  - Computational tractability degrades when d is very high, requiring efficient solvers that exploit
    piecewise-linearity of the pinball loss
sources:
- id: ARXIV-2305.12616
  title: Conformal prediction with conditional guarantees
  url: https://doi.org/10.1093/jrsssb/qkaf008
solves:
- P-conformal-prediction-with-conditional-guarantees
uses:
- quantile-regression-reparameterization-of-calibration-threshold
breaks_obstacle:
- impossibility-of-exact-conditional-coverage-in-finite-samples
depends_on:
- id: ARXIV-2107.07511
  span: s:033
  reason: '[s:033] explicitly builds on split conformal prediction, reinterpreting its scalar threshold
    as an intercept-only quantile regression minimizer of the pinball loss, which is the foundational
    step this operator generalizes.'
combines_with:
- ARXIV-2301.09633
provenance:
  memory_snapshot_sha: bab1aa934ec6
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 57.5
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
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Exact finite-sample conditional coverage is impossible in general, but by restricting the class of covariate shifts $\mathcal{F}$ to a finite-dimensional linear span, one can recover exact coverage over *all* shifts in that class simultaneously via augmented quantile regression [s:002][s:037].
- **The Trick:** Reinterpret split conformal prediction as an intercept-only quantile regression, then generalize the intercept $\theta$ to a function $f(X) = \Phi(X)^\top\beta$ fit by augmented quantile regression over the same basis $\Phi$ used in the coverage target, so the prediction set adapts locally to each covariate region [s:036][s:037].
- **Counterfactual:** Without this re-interpretation, one would need to solve an intractable search over all measurable functions $f$ to achieve full conditional coverage, which prior work proved impossible in finite samples [s:004][s:007].

## 1. What Was the Problem?
The goal is to construct prediction sets $\hat{C}(X_{n+1})$ that contain $Y_{n+1}$ with probability $1-\alpha$, making no assumptions on the data-generating mechanism, being valid in finite samples, *and* satisfying conditional coverage $\mathbb{P}(Y_{n+1}\in\hat{C}(X_{n+1})\mid X_{n+1}=x)=1-\alpha$ [s:004]. Prior work proved that satisfying all three goals simultaneously is impossible [s:004]. Standard conformal prediction relaxes the third goal to marginal coverage $\mathbb{P}(Y_{n+1}\in\hat{C}(X_{n+1}))=1-\alpha$, which permits substantial coverage variation across subpopulations [s:006]. In high-stakes applications—drug binding affinity prediction, legally protected demographic groups—marginal validity alone can be untrustworthy because certain subgroups may be severely undercovered [s:006]. The paper defines a spectrum of problems interpolating between marginal and conditional validity by restricting the class of covariate shifts $\mathcal{F}$ over which coverage must hold [s:002][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior methods that modified the split conformal calibration step or the initial prediction rule obtained at most weak asymptotic guarantees relying on slow, non-parametric convergence rates [s:011]. The method of Barber et al. (2020) can be computationally infeasible and severely conservative, yielding wide intervals with coverage far above the target level [s:012]. Mondrian conformal prediction (Vovk et al., 2003) provides exact finite-sample coverage but does not allow groups in $\mathcal{G}$ to overlap [s:012]. Jung et al. (2023) proposed linear quantile regression over subgroup-inclusion indicators, which is practical and allows overlapping groups, but can severely undercover even at large sample sizes [s:012][s:019]. The fundamental bottleneck is that exact conditional coverage over *all* measurable functions is provably impossible in finite samples, so prior work could only offer either exact coverage for restricted non-overlapping groups or asymptotic guarantees for richer classes [s:004][s:012].

## 3. What Solution Worked
The paper reinterprets split conformal prediction as an intercept-only quantile regression and then generalizes the scalar intercept $\theta$ to a function $f(X)=\Phi(X)^\top\beta$ over a finite-dimensional linear basis $\Phi:\mathcal{X}\to\mathbb{R}^d$ [s:033][s:037]. The augmented quantile regression estimate $\hat{g}_S$ is fit using the same function class $\mathcal{F}$ that appears in the coverage target, which is crucial for the theoretical guarantees [s:038]. Theorem 2 shows that for any non-negative $f\in\mathcal{F}$ with $\mathbb{E}_P[f(X)]>0$, the prediction set achieves exact coverage under covariate shift by $f$ [s:041]. For infinite-dimensional classes (e.g., RKHS), exact coverage is impossible, but the method provides an exact finite-sample estimate of the coverage error [s:025]. A randomized variant achieves exact coverage without continuity assumptions on $S\mid X$ [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Start with split conformal as quantile regression:** The split conformal threshold $S^*$ is the $(\lceil(n+1)(1-\alpha)\rceil/n)$-quantile of calibration scores, which equals the minimizer of the pinball loss $\ell_\alpha$ over an augmented dataset including a guess for $S_{n+1}$ [s:031][s:033][s:034].
2. **Generalize the intercept to a function class:** Replace the scalar $\theta$ with $f(X)=\Phi(X)^\top\beta$ and fit $\hat{g}_S$ by minimizing the pinball loss over $\beta\in\mathbb{R}^d$ on the augmented calibration set $\{S_i\}_{i=1}^n\cup\{S(X_{n+1},y)\}$ [s:036][s:037].
3. **Define the prediction set:** $\hat{C}(X_{n+1})$ includes all $y$ such that $S(X_{n+1},y)\leq\hat{g}_S(X_{n+1})$, i.e., the score is below the locally-adaptive quantile estimate at $X_{n+1}$ [s:035][s:038].
4. **Prove coverage via exchangeability:** Because $(X_{n+1},Y_{n+1})$ is exchangeable with the calibration set, the rank of $S_{n+1}$ among the $n+1$ scores is uniform, which yields $\mathbb{E}_f[\mathbbm{1}\{Y_{n+1}\in\hat{C}(X_{n+1})\}]\geq 1-\alpha$ for all $f\in\mathcal{F}$ [s:032][s:041].
5. **Handle computational tractability:** A naive computation of $\hat{C}(X_{n+1})$ requires solving the quantile regression for all $S\in\mathbb{R}$; Section 4 of the paper gives an efficient algorithm exploiting the piecewise-linearity of the pinball loss in $S$ [s:039].
6. **Randomize for exactness without continuity:** Randomizing the prediction set yields $\mathbb{E}[f(X_{n+1})(\mathbbm{1}\{Y_{n+1}\in\hat{C}(X_{n+1})\}-(1-\alpha))]=0$ for all $f\in\mathcal{F}$, removing the need for continuity of $S\mid X$ [s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example with $n=3$ calibration points and a constant function class $\mathcal{F}=\{\theta:\theta\in\mathbb{R}\}$ (intercept-only, recovering split conformal). Let the calibration scores be $S_1=2.0$, $S_2=4.0$, $S_3=5.0$, and suppose we test a candidate $y$ with score $S(X_{n+1},y)=3.5$. The augmented dataset is $\{2.0, 4.0, 5.0, 3.5\}$. With $\alpha=0.1$, the target quantile level is $\lceil(3+1)\cdot(1-0.1)\rceil/3 = \lceil 3.6\rceil/3 = 4/3$, which corresponds to the $(4/4)$-quantile of the augmented set (i.e., the maximum). The pinball loss minimizer over the augmented set at level $\tau=0.9$ gives $\hat{\theta}_S = 5.0$. Since $S(X_{n+1},y)=3.5\leq 5.0$, the prediction set includes $y$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def pinball_loss(theta, s, tau):
    return np.mean(np.maximum(tau * (s - theta), (tau - 1) * (s - theta)))

S_cal = np.array([2.0, 4.0, 5.0])
S_test = 3.5
S_aug = np.concatenate([S_cal, [S_test]])
tau = 0.9

# Grid search for quantile regression minimizer
thetas = np.linspace(0, 10, 10001)
losses = [pinball_loss(t, S_aug, tau) for t in thetas]
theta_hat = thetas[np.argmin(losses)]

# Verify: theta_hat should be close to the 0.9-quantile of augmented set
assert np.isclose(theta_hat, 5.0, atol=0.01), f"Quantile regression failed: {theta_hat}"
assert S_test <= theta_hat, "Prediction set should include y"
```

## 6. Verification & Where It Breaks
The method's coverage guarantee holds exactly for all $f\in\mathcal{F}$ when $\mathcal{F}$ is finite-dimensional, as proven in Theorem 2 [s:041]. For infinite-dimensional $\mathcal{F}$ (e.g., RKHS with kernel $K(x,y)=\exp(-12.5|x-y|^2)$ and $\lambda=0.005$), exact coverage is impossible, but the method provides an exact finite-sample estimate of the coverage error that precisely matches empirically observed values [s:024][s:025]. The unrandomized version guarantees conservative coverage, while the randomized variant offers exact coverage regardless of sample size [s:019]. The method breaks down computationally when $\mathcal{F}$ is very high-dimensional because the augmented quantile regression must be solved efficiently; Section 4 addresses this via algorithms exploiting piecewise-linearity [s:039]. The approach also requires that $\hat{g}_S$ be computed by an algorithm invariant under re-orderings of input data, which is satisfied by standard interior point solvers [s:039].
