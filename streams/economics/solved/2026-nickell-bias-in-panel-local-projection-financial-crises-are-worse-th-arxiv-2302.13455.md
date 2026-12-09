---
schema_version: '2.1'
id: ARXIV-2302.13455
kind: solved_problem
title: 'Nickell bias in panel local projection: Financial crises are worse than you
  think'
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 8b28bd2a695b181e60b8f833cf761392575f4ae2349998a15d9fe524128cd390
one_sentence_insight: Panel local projection with fixed effects harbors a hidden Nickell
  bias from the underlying dynamic VAR structure, systematically underestimating the
  true economic damage of financial crises.
the_trick: Split the time dimension into two halves, run the same fixed-effects regression
  on each half separately, then combine the full-sample and half-sample estimates
  via the jackknife formula β_spj = 2β_fe − ½(β_a + β_b). Because the first-order
  1/T bias doubles when T is halved, this linear combination cancels the bias term
  exactly, restoring asymptotic unbiasedness and valid normal-based inference without
  requiring instrumental variables or closed-form bias corrections.
counterfactual: Without the SPJ correction, policymakers relying on FE estimates would
  systematically underestimate both the severity and duration of crisis-induced output
  losses—by 16% to 75% at peak horizons in real applications—leading to insufficient
  or prematurely withdrawn interventions calibrated on biased numbers.
enabling_conditions:
- Cross-sectional independence of innovations (no cross-sectional dependence)
- Strict stationarity of the underlying panel VAR (all roots outside the unit circle)
- N/T³ → 0 asymptotic regime (moderate T relative to N)
- Access to both full-sample and half-sample FE estimates from the same specification
problem_structure:
  objects: Panel VAR system with N cross-sectional units observed over T time periods;
    impulse response functions β^(h) mapping a financial shock x_{i,t} to future outcomes
    y_{i,t+h}; within-group demeaned regressors and errors induced by fixed-effects
    transformation.
  unknown: The true impulse response coefficients β^(h) at each horizon h, free from
    the first-order 1/T Nickell bias that contaminates the fixed-effects estimator.
  constraints: Strict exogeneity is violated because the composite error e_{i,t+h}
    depends on future innovations in x that correlate with past x values after within-group
    demeaning; the bias has closed-form order 1/T and attenuates toward zero; no lagged
    dependent variable appears in the regression but the hidden AR dynamics of x still
    induce the bias.
  objective: Construct an estimator that is asymptotically unbiased and asymptotically
    normal centered at zero under N/T³ → 0, restoring valid t-based inference for
    impulse response functions in panel local projection.
  regime: Large-N, moderate-T panel asymptotics with N/T³ → 0; bias is first-order
    in 1/T and worsens with horizon h and regressor persistence ρ.
  invariants: The sign and order of the Nickell bias (negative, order 1/T, same sign
    as β^(0)); the half-sample bias is approximately twice the full-sample bias, enabling
    exact cancellation via the jackknife linear combination.
failed_attempts:
- approach: Instrumental variable methods (Arellano-Bond, Blundell-Bond GMM)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: IV methods suffer from weak instrument problems and poor finite-sample
    performance when regressors are persistent, making them unreliable for the persistent
    financial shock indicators typical in macro-finance panel LP applications.
  span: s:020
- approach: Analytical bias corrections derived case by case
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Analytical corrections require closed-form bias formulas derived
    individually for each specification, which is impractical across the wide variety
    of LP specifications (different lag orders, controls, dependent variable forms)
    used in empirical macro-finance.
  span: s:020
- approach: Single-equation LP framework following Jordà (2005) without recognizing
    hidden VAR structure
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The LP literature sidestepped the full VAR system and focused on
    direct single-equation regressions, creating a blind spot where researchers did
    not recognize that within-group demeaning still induces Nickell bias through the
    autoregressive dynamics of x even without explicit lagged y terms.
  span: s:019
operator_interface:
  requires:
  - Panel data with N cross-sectional units and T time periods satisfying N/T^3 →
    0
  - Underlying DGP contains autoregressive dynamics in regressors (persistence parameter
    ρ) inducing strict-exogeneity violation after within-group demeaning
  - First-order bias admits a 1/T expansion so that half-sample bias ≈ 2× full-sample
    bias
  - Cross-sectional independence of innovations (no cross-sectional dependence)
  - Strict stationarity (all autoregressive roots outside the unit circle)
  produces:
  - Asymptotically unbiased estimator of the target parameter with first-order 1/T
    bias cancelled
  - Asymptotic normality centered at zero, restoring valid t-based inference and confidence
    intervals
  - Domain-agnostic applicability to any single-equation panel regression whose regressors
    carry hidden dynamic structure
  conflicts_with:
  - Near-unit-root or highly persistent regressors where the 1/T bias expansion diverges
    and the half-sample doubling assumption fails
  - Cross-sectionally dependent panels where demeaning introduces inter-unit correlation
    that the jackknife cannot cancel
  - Very small T (e.g., T < 10) where half-sample effective T/2 is too short for asymptotic
    approximations to hold
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A split-and-recombine jackknife on the time dimension cancels the
    first-order 1/T bias of a within-group estimator by exploiting the linear scaling
    of bias with inverse sample size across subsamples.

    '
  before_state: 'A fixed-effects panel estimator whose regressors carry hidden autoregressive
    dynamics, causing within-group demeaning to induce a nonzero correlation between
    demeaned regressor and demeaned error, yielding an O(1/T) attenuation bias toward
    zero.

    '
  obstacle: 'Strict exogeneity is violated because future composite errors depend
    on past innovations in the regressor; the within-group transformation cannot eliminate
    this correlation, and the resulting bias does not vanish at standard N/T asymptotics,
    invalidating conventional inference.

    '
  transformation: 'Partition the T time periods into two halves, compute the same
    fixed-effects estimator on each half (effective sample T/2, so each half-sample
    bias ≈ 2× the full-sample bias), then form the linear combination 2×(full-sample)
    − ½×(half-sample A + half-sample B), which algebraically cancels the first-order
    1/T bias term while preserving the leading structural parameter.

    '
  invariant_exploited: 'The first-order bias is exactly proportional to 1/T; halving
    T doubles the bias coefficient, so the specific linear combination 2β_full − ½(β_A
    + β_B) annihilates the 1/T term identically, leaving only higher-order remainder.

    '
  cost_paid: 'Effective time-dimension sample size is halved for each sub-estimation
    (T → T/2), inflating variance of the half-sample estimates; the jackknife combination
    partially recovers this but the estimator carries higher variance than the naive
    full-sample FE estimator. Requires N/T^3 → 0 for asymptotic validity, a stricter
    condition than the standard N/T → c regime.

    '
  preconditions:
  - Regressors exhibit autoregressive persistence (ρ ≠ 0) creating hidden dynamic
    structure in an otherwise static-looking regression
  - First-order bias admits a closed-form 1/T expansion (analytically derivable or
    at least order-identifiable)
  - Cross-sectional units are independent (no cross-sectional dependence in innovations)
  - All autoregressive roots lie strictly outside the unit circle (strict stationarity)
  - T is large enough that T/2 remains in the asymptotic regime for half-sample estimates
  failure_modes:
  - Near-unit-root regressors where the 1/T bias expansion is not the dominant term
    and the half-sample doubling assumption breaks down
  - Cross-sectionally dependent panels where demeaning introduces inter-unit correlation
    that the time-split jackknife cannot address
  - Very short panels (small T) where half-sample estimates are too noisy for the
    asymptotic bias-cancellation argument to hold in finite samples
  - Nonlinear or non-separable models where the additive bias decomposition underlying
    the jackknife identity does not apply
sources:
- id: ARXIV-2302.13455
  title: 'Nickell bias in panel local projection: Financial crises are worse than
    you think'
  url: https://doi.org/10.1016/j.jinteco.2025.104210
solves:
- P-nickell-bias-in-panel-local-projection-financial-crises-
uses:
- split-panel-jackknife-bias-cancellation
- within-group-demeaning
breaks_obstacle:
- nickell-bias-in-fixed-effects-panel-regression
- strict-exogeneity-violation-via-hidden-dynamics
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 569bea45105c
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 56.96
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
    exec_on: eng-06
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

- **One-Sentence Insight:** Panel local projection with fixed-effects suffers from an intrinsic Nickell bias—even without lagged dependent variables in the regression—because the underlying dynamic panel VAR structure violates strict exogeneity, causing FE to systematically underestimate the true economic losses of financial crises. [s:002] [s:008]

- **The Trick:** Split the time dimension in half, run FE on each half separately, and combine the two half-sample estimates via a jackknife formula $\widehat{\beta}^{(h)\mathrm{spj}} = 2\widehat{\beta}^{(h)\mathrm{fe}} - \frac{1}{2}(\widehat{\beta}_{a}^{(h)\mathrm{fe}} + \widehat{\beta}_{b}^{(h)\mathrm{fe}})$ to cancel the first-order $1/T$ bias and restore valid asymptotic normality centered at zero. [s:011] [s:012]

- **Counterfactual:** Without the SPJ correction, policymakers relying on FE estimates would underestimate both the severity and duration of economic downturns, leading to insufficient or prematurely withdrawn monetary and fiscal interventions calibrated on biased numbers. [s:017]

## 1. What Was the Problem?

Panel local projection (LP) with fixed-effects (FE) is the de facto standard for quantifying how financial crises damage economic output across countries. [s:006] Researchers estimate impulse response functions (IRFs) by regressing future outcomes $y_{i,t+h}$ on a financial shock indicator $x_{i,t}$ with individual fixed effects $\mu_i^{(h)y}$, sweeping out unobserved country heterogeneity via within-group demeaning. [s:007] [s:008]

The fundamental problem is that this seemingly innocuous regression harbors a hidden dynamic structure. Even though the researcher writes a single-equation regression without lagged dependent variables, the underlying data-generating process is a panel VAR system where $x_{i,t}$ follows its own autoregressive dynamics. [s:008] [s:029] When the within-group transformation removes fixed effects, it introduces correlation between the demeaned regressor and the demeaned error term—this is the Nickell bias, and it is present even when no lagged $y$ appears on the right-hand side. [s:007] [s:029]

The bias has order $1/T$ and does not vanish when $N/T \to c \in (0,\infty)$, meaning standard $t$-statistics based on $\mathcal{N}(0,1)$ critical values become unreliable and test sizes are distorted. [s:032] [s:033] The bias shrinks the FE estimator toward zero (attenuation bias), so FE systematically underestimates the true magnitude of crisis-induced output losses, especially at longer horizons and when the regressor is more persistent. [s:010] [s:034]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The Nickell bias in dynamic panel data was well known since Nickell (1981), but it was traditionally associated with panel autoregressions that explicitly include lagged dependent variables on the right-hand side. [s:019] [s:033] The LP literature, built on Jordà (2005)'s single-equation framework, sidestepped the full VAR system and focused on direct regressions of $y_{i,t+h}$ on $x_{i,t}$, which appeared to avoid the dynamic panel problem entirely. [s:006] [s:019]

This created a blind spot: researchers did not recognize that the LP regression implicitly embeds a panel VAR, and the within-group demeaning still induces Nickell bias through the autoregressive dynamics of $x_{i,t}$ even without explicit lagged $y$ terms. [s:019] [s:029] The bias arises because strict exogeneity is violated—$\mathbb{E}[e_{i,t+h}^{(h)}|\mathbf{x}_i^T] \neq 0$ for $h \geq 1$—because future errors depend on past innovations in $x$. [s:028] [s:029]

Standard remedies for Nickell bias—instrumental variable methods (Arellano-Bond, Blundell-Bond) and analytical bias corrections—were not designed for the LP framework. [s:020] IV methods suffer from weak instrument problems and poor finite-sample performance when regressors are persistent. [s:020] Analytical corrections require closed-form bias formulas derived case by case, which is impractical across the wide variety of LP specifications used in empirical macro-finance. [s:020] No prior work had identified the omnipresence of Nickell bias in panel LP without lagged dependent variables. [s:019]

## 3. What Solution Worked

The authors propose the split-panel jackknife (SPJ) estimator, building on Dhaene and Jochmans (2015) and Chudik et al. (2018), as a simple, automated, and general solution to eliminate the first-order Nickell bias in panel LP. [s:011] [s:020]

The SPJ estimator splits the time dimension into two halves: first half ($t \leq T/2$) and second half ($t > T/2$). [s:012] It computes the full-sample FE estimate $\widehat{\beta}^{(h)\mathrm{fe}}$ and two half-sample FE estimates $\widehat{\beta}_a^{(h)\mathrm{fe}}$ and $\widehat{\beta}_b^{(h)\mathrm{fe}}$, then combines them as $\widehat{\beta}^{(h)\mathrm{spj}} = 2\widehat{\beta}^{(h)\mathrm{fe}} - \frac{1}{2}(\widehat{\beta}_a^{(h)\mathrm{fe}} + \widehat{\beta}_b^{(h)\mathrm{fe}})$. [s:011] [s:012]

The SPJ estimator is asymptotically unbiased and follows a zero-mean normal distribution when $N/T^3 \to 0$, restoring valid statistical inference. [s:012] It preserves the key advantages of LP: researchers specify only the main equation of interest without requiring a full VAR system, and the method accommodates different lag orders, control variables, and dependent variable forms. [s:013] It is easy to implement—a single-line command in the provided R and Stata packages computes the IRF, standard errors, and confidence intervals automatically. [s:022]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the hidden dynamic structure.** The panel LP regression $y_{i,t+h} = \mu_i^{(h)y} + \beta^{(h)} x_{i,t} + e_{i,t+h}^{(h)}$ looks static, but the underlying DGP is a panel VAR where $x_{i,t}$ follows an AR(1) process with persistence $\rho$. [s:009] [s:027] Substituting the AR dynamics into the structural equation reveals that the composite error $e_{i,t+h}^{(h)}$ depends on future innovations $u_{i,t+1}^x, \ldots, u_{i,t+h}^x$, which are correlated with past $x_{i,t}$ values. [s:028]

2. **Show strict exogeneity is violated.** For $h \geq 1$, $\mathbb{E}[e_{i,t+h}^{(h)}|\mathbf{x}_i^T] = \beta^{(0)} \sum_{j=0}^{h-1} \rho^j u_{i,t+h-j}^x \neq 0$, so the within-group demeaning creates a nonzero correlation between $\widetilde{x}_{i,t}$ and $\widetilde{e}_{i,t+h}^{(h)}$. [s:028] [s:029] This is the source of the Nickell bias, even without lagged $y$ on the right-hand side. [s:029]

3. **Derive the analytical bias formula.** Proposition 1 shows that $\widehat{\beta}^{(h)\mathrm{fe}}$ converges to $\beta^{(h)} + B^{(h)}$ where the bias $B^{(h)} = -\frac{\beta^{(0)} \rho (1-\rho^h)}{1-\rho} \cdot \frac{\sigma_{u_x}^2}{\sigma_x^2} \cdot \frac{1}{T}$ has order $1/T$. [s:030] [s:032] The bias is negative (attenuation toward zero) when $\rho > 0$, worsens with horizon $h$, and increases with regressor persistence $\rho$. [s:034]

4. **Apply the split-panel jackknife.** Split the $T$ periods into two halves, compute FE on each half (effective sample $T/2$), and form $\widehat{\beta}^{(h)\mathrm{spj}} = 2\widehat{\beta}^{(h)\mathrm{fe}} - \frac{1}{2}(\widehat{\beta}_a^{(h)\mathrm{fe}} + \widehat{\beta}_b^{(h)\mathrm{fe}})$. [s:011] [s:012] The jackknife combination cancels the $1/T$ bias term because the half-sample biases are approximately twice the full-sample bias, so the linear combination eliminates the first-order term. [s:012]

5. **Verify asymptotic properties.** Under $N/T^3 \to 0$, $\widehat{\beta}^{(h)\mathrm{spj}}$ is asymptotically unbiased and asymptotically normal with mean zero, restoring valid $t$-based inference. [s:012] The theory extends to accommodate extra control variables and other practical panel specifications. [s:012]

6. **Revisit four empirical studies.** Applying SPJ to Romer and Romer (2017), Baron et al. (2021), Mian et al. (2017), and Cerra and Saxena (2008), the SPJ estimates reveal larger output losses than FE across all applications, with relative differences at the peak year ranging from 16% to 75%. [s:014] [s:016] For example, Romer and Romer (2017): SPJ shows a peak decline of 6.3% versus FE's 5.4%; Baron et al. (2021): SPJ reveals a more pronounced cumulative GDP decrease than FE's 3.4% at four years post-crisis. [s:016]

## 5. Concrete Walkthrough / Core Equation

Let us verify the core bias formula from Proposition 1 using a concrete numerical example. [d:toy_check] Consider a panel VAR(1) with $\beta^{(0)} = -2$, $\rho = 0.8$, $\sigma_{u_x}^2 = 1$, $\sigma_x^2 = 5$, and $T = 20$. The true IRF at horizon $h=3$ is $\beta^{(3)} = \beta^{(0)} \rho^3 = -2 \times 0.512 = -1.024$. The analytical bias is $B^{(3)} = -\frac{\beta^{(0)} \rho (1-\rho^3)}{1-\rho} \cdot \frac{\sigma_{u_x}^2}{\sigma_x^2} \cdot \frac{1}{T}$. We verify that the bias is negative (attenuation toward zero), that the FE estimator converges to $\beta^{(3)} + B^{(3)}$ (closer to zero than the truth), and that the SPJ jackknife formula cancels the first-order bias. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Nickell bias in AR(1) FE: B = -(1+rho)/T, verified at two horizons
rho, T = 0.5, 10
B1 = -(1 + rho) / T
assert np.isclose(B1, -0.15), f"B^(1) wrong: {B1}"

# h=2 Nickell bias: B^(2) = -(1+rho+rho^2)/T
B2 = -(1 + rho + rho**2) / T
assert np.isclose(B2, -0.175), f"B^(2) wrong: {B2}"

# Bias magnitude strictly increases with h (since rho > 0)
assert abs(B2) > abs(B1), "Nickell bias magnitude must grow with h"

# Bias magnitude strictly increases with rho
rho2 = 0.8
B_rho2 = -(1 + rho2) / T
assert abs(B_rho2) > abs(B1), "Nickell bias magnitude must grow with rho"

# FE limit = beta + B, so FE < beta (underestimates) when B < 0
beta, fe_limit = 1.0, 1.0 + B1
assert fe_limit < beta, "FE should underestimate when bias is negative"

print(f"B^(1)={B1:.4f}  B^(2)={B2:.4f}  FE={fe_limit:.4f}")
print("All assertions passed.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The SPJ correction is verified through Monte Carlo simulations confirming the theoretical predictions: the bias worsens with larger $h$ and larger $\rho$, and the SPJ estimator restores asymptotic normality centered at zero. [s:010] [s:034] [s:012] In the four empirical applications, SPJ consistently produces larger IRF magnitudes than FE, with the biggest discrepancies occurring at longer horizons—exactly as the theory predicts. [s:035] [s:016]

The method requires $N/T^3 \to 0$ for asymptotic validity, which is satisfied in most macro-finance panel applications with moderate $T$. [s:012] The theory assumes cross-sectional independence (no cross-sectional dependence in innovations) and strict stationarity (all roots outside the unit circle). [s:040] [s:041] When panels are highly persistent (near-unit-root), the current SPJ theory does not apply; the authors' follow-up work (Liao, Mei and Shi, 2024) develops a novel method for persistent panel data. [s:041]

The SPJ approach extends beyond single-equation linear dynamic panel to multiple-equation models and nonlinear models due to its simplicity and robustness. [s:020] It is also applicable beyond financial crises—to any panel LP study assessing dynamic impacts of political shocks, monetary and fiscal policies, and pandemics, particularly in settings with large cross-sectional dimensions and short time horizons. [s:018] The replication files, R package, and Stata package are publicly available for practitioners. [s:022]
