---
schema_version: '2.1'
id: ARXIV-2410.14904
kind: solved_problem
title: Switchback Price Experiments with Forward-Looking Demand
year: 2024
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 91d9d56a2562d7076d1b4e31c64365557ea73f0d94c9f51c94d0e861bcb9e463
one_sentence_insight: Forward-looking buyers who strategically delay purchases multiplicatively
  bias naive demand-gradient estimators from two-price switchback experiments, and
  a third price point is necessary to cancel the distortion.
the_trick: Add a third price level (p − 2ε) to the switchback experiment so that two
  adjacent demand gaps Δ₁ and Δ₂ can be formed. The linear combination (2Δ₁ − Δ₂)/ε
  algebraically cancels the first-order forward-looking distortion factor, recovering
  the true demand gradient without knowing buyer patience.
counterfactual: Without the third price, the observed sales gap conflates the true
  demand gradient with unknown buyer patience, making the gradient unidentifiable
  from two-price data alone. A seller acting on the biased estimate could reverse
  the sign of the implied revenue gradient and decrease prices when an increase would
  improve revenue.
enabling_conditions:
- Seller can post three distinct price levels in the switchback design
- Buyers form rational expectations about the known randomization distribution of
  prices
- Price discount step ε is small enough for the local linear (Taylor) approximation
  to hold
- Experiment horizon δ is short enough that intertemporal substitution effects remain
  first-order
problem_structure:
  objects: A demand function D(p) mapping posted prices to purchase rates; a discrete-time
    price randomization process with three levels (p, p−ε, p−2ε) and known probabilities;
    forward-looking buyers with patience parameter γ who compare immediate utility
    against discounted future utility.
  unknown: The true demand gradient D′(p) at the original price, which is confounded
    with buyer patience γ in two-price observations.
  constraints: Buyer patience γ is heterogeneous, unknown, and may be arbitrarily
    correlated with buyer valuations. Same-day versus delayed sales may be indistinguishable.
    Demand may be time-varying. The experiment operates in discrete time intervals
    with known randomization probabilities.
  objective: Construct an estimator of D′(p) that is unbiased in the limit ε → 0,
    δ → 0, without requiring knowledge of γ or its distribution.
  regime: 'Local differential regime: ε → 0 (infinitesimal price perturbation) and
    δ → 0 (short experiment horizon), with stationary or time-varying demand and heterogeneous
    buyer patience.'
  invariants: The multiplicative bias factor (1 + γ/(1−γ)q) is identical across adjacent
    price gaps to first order in ε, enabling its cancellation via a linear combination
    of two gaps.
failed_attempts:
- approach: Static strategic-equilibrium methods from two-sided markets and matching
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior work on strategic behavior in experiments considers static
    equilibria with cross-sectional data, exploiting structural relationships between
    global treatment and control to reduce bias; these methods do not address the
    dynamic intertemporal interference that arises when buyers anticipate future price
    changes across time periods.
  span: s:006
- approach: Two-price switchback experiment with naive difference-in-means estimator
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: When buyer patience γ is unknown, the true demand gradient cannot
    be recovered from two-price data because a given observed sales gap is equally
    consistent with a steep demand curve and low patience or a flat demand curve and
    high patience; no rescaling or correction can disentangle these two unknowns from
    two-price observations alone.
  span: s:014
operator_interface:
  requires:
  - A scalar response function observed at three distinct levels of a single control
    variable, equally spaced by step size ε
  - The confounding distortion enters the observed response as a multiplicative factor
    that is linear in the unknown nuisance parameter and the step size
  - The response function is locally smooth (differentiable) so that finite differences
    converge to derivatives as ε → 0
  - The nuisance parameter is constant (or at least identically distributed) across
    the three observation levels
  produces:
  - An unbiased estimate of the first derivative of the response function at the center
    level, free of the unknown nuisance parameter, in the limit ε → 0
  conflicts_with:
  - When fewer than three distinct control levels are available, identification is
    impossible
  - When the nuisance parameter varies non-uniformly across observation levels in
    a way not captured by the linear-in-ε structure
  - When the response function is non-differentiable or has discontinuities at the
    scale of ε
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'A linear combination of finite differences at three equally spaced
    levels cancels a multiplicative nuisance factor, recovering the true first derivative
    of the underlying response function without knowledge of the nuisance parameter.

    '
  before_state: 'A scalar response function observed at three equally spaced control
    levels, where each observed difference is multiplicatively inflated by an unknown
    factor (1 + c·k·ε) for k = 1, 2 at adjacent levels, with c an unknown constant
    nuisance parameter.

    '
  obstacle: 'Two observations yield one equation in two unknowns (the true derivative
    and the nuisance parameter), making both unidentifiable; no rescaling or correction
    from two data points can disentangle them.

    '
  transformation: 'Form the linear combination (2·Δ₁ − Δ₂)/ε where Δ₁ and Δ₂ are adjacent-level
    demand gaps at the three prices; the first-order nuisance contributions cancel
    algebraically, leaving the true derivative in the limit ε → 0.

    '
  invariant_exploited: 'The nuisance distortion enters each adjacent gap as a term
    linear in the step index k (specifically proportional to k·q·ε), so the combination
    2·(k=1 term) − (k=2 term) annihilates the nuisance while preserving the signal
    term.

    '
  cost_paid: 'One additional experimental arm (a third control level) is required,
    increasing experimental cost by ~50% relative to the two-level design; the estimator
    is exact only in the limit ε → 0, so finite ε introduces O(ε) residual bias from
    higher-order Taylor terms.

    '
  preconditions:
  - Three distinct, equally spaced levels of the control variable must be available
    in the experimental design
  - The confounding bias must enter multiplicatively with a factor that is linear
    in the step index and the step size ε
  - The underlying response function must be differentiable at the center level
  - The nuisance parameter must be constant across the three observation levels (or
    at least identically distributed)
  failure_modes:
  - If only two control levels are available, the nuisance parameter and the true
    derivative remain jointly unidentifiable
  - If the nuisance distortion is nonlinear in ε (e.g., quadratic), the linear combination
    does not fully cancel it, leaving residual bias of higher order
  - If the response function has a kink or discontinuity within the ε-neighborhood,
    finite differences do not converge to a well-defined derivative
  - If the nuisance parameter varies across levels in a way not proportional to the
    step index, the cancellation is incomplete
sources:
- id: ARXIV-2410.14904
  title: Switchback Price Experiments with Forward-Looking Demand
  url: https://arxiv.org/abs/2410.14904
solves:
- P-switchback-price-experiments-with-forward-looking-demand
uses:
- finite-difference-derivative-estimation
- linear-combination-bias-cancellation
- randomized-experimental-design
breaks_obstacle:
- non-identification-from-two-observations
- multiplicative-confounding-by-unknown-nuisance-parameter
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 57.73
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-09
    box: BoxC
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Forward-looking buyers who strategically delay purchases in anticipation of future discounts multiplicatively bias naive demand-gradient estimators from two-price switchback experiments, and this bias cannot be removed without a third price point [s:011][s:014].
- **The Trick:** Add a third price $p-2\epsilon$ to the experiment; the difference $\Delta_2 - \Delta_1$ between adjacent price-level demand gaps isolates the first-order forward-looking distortion, yielding an unbiased estimator $\hat{d} = (2\Delta_1 - \Delta_2)/\epsilon$ [s:015][s:036].
- **Counterfactual:** Without the three-price design, a seller using a standard two-price switchback experiment would observe a biased gradient that could reverse the sign of the implied revenue gradient, leading them to decrease prices when an increase would improve revenue [s:016][s:009].

## 1. What Was the Problem?
Online platforms routinely run switchback experiments—alternating prices over time—to estimate the demand gradient at an original price and adjust it to improve revenue [s:007][s:009]. The standard design randomizes between an original price $p$ and a discounted price $p - \epsilon$ across time intervals [s:009]. The goal is to estimate the demand gradient $D'(p)$ so the seller can move prices in a revenue-maximizing direction [s:008].

The critical complication is that buyers are **forward-looking**: they observe or anticipate the experimental price variation and strategically delay purchases when they expect a future discount [s:008][s:012]. This intertemporal substitution inflates observed demand at the discounted price and deflates demand at the original price, because customers wait for lower prices [s:009]. The result is a systematic bias in the naive difference-in-means estimator of the demand gradient [s:011][s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work on strategic behavior in experiments—such as equilibrium effects in two-sided markets or matching—considers **static** strategic equilibria where data is cross-sectional rather than intertemporal [s:006]. These methods exploit structural relationships between global treatment, global control, and the experimental system to characterize and reduce bias [s:006]. They do not address the dynamic, intertemporal interference that arises when buyers anticipate future price changes across time periods [s:007][s:021].

The fundamental obstacle with two-price experiments is **non-identification**: when buyer patience $\gamma$ is unknown, the true demand gradient cannot be recovered from two-price data [s:014]. A given observed sales gap can be explained equally well by a steep demand curve with low patience or a flat demand curve with high patience [s:014][s:034]. No rescaling or correction can disentangle these two unknowns from two-price observations alone [s:014].

## 3. What Solution Worked
The paper introduces a **three-price switchback experiment** with prices $p$, $p - \epsilon$, and $p - 2\epsilon$, where each discounted price is posted with probability $q$ and the original price with probability $1 - 2q$ [s:015][s:035]. The key estimator is:

$$\hat{d} = \frac{2\Delta_1 - \Delta_2}{\epsilon}$$

where $\Delta_1$ is the same-day demand difference between $p - \epsilon$ and $p - 2\epsilon$, and $\Delta_2$ is the difference between $p$ and $p - \epsilon$ [s:015][s:036]. As $\epsilon \to 0$ and $\delta \to 0$, this estimator converges to the true demand gradient $D'(p)$, completely removing the bias from forward-looking behavior [s:015][s:036].

This result holds under heterogeneous and unknown patience levels that may be arbitrarily correlated with buyer values, time-varying demand, and even when the seller cannot distinguish same-day from delayed sales [s:015][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Forward-looking behavior shifts the purchase threshold.** A buyer arriving at price $p$ compares buying now (utility $v - p$) against waiting for the next discount (expected discounted utility $\frac{q\gamma}{1-\gamma(1-q)}(v - p + \epsilon)$). The buyer purchases at $p$ only if $v \geq p + \frac{\gamma}{1-\gamma}q\epsilon$, an upward shift from the true price [s:028].

2. **The naive two-price estimator is multiplicatively biased.** The observed same-day demand at $p$ is $D(p + \frac{\gamma}{1-\gamma}q\epsilon)$ rather than $D(p)$, so the naive estimator $\hat{d}_N(p) = (N^{(0)} - N^{(1)})/\epsilon$ converges to $(1 + \frac{\gamma}{1-\gamma}q)D'(p)$—inflated by a factor depending on patience $\gamma$ and discount probability $q$ [s:029][s:030].

3. **Two prices cannot identify $D'(p)$ when $\gamma$ is unknown.** The observed sales gap depends on both $D'(p)$ and $\gamma$ in a single equation; different $(D', \gamma)$ pairs produce identical data, making the gradient unidentifiable [s:014][s:033][s:034].

4. **Three prices create a second equation that cancels the bias.** At prices $p - \epsilon$ and $p - 2\epsilon$, the effective thresholds are $p - \epsilon + \frac{\gamma}{1-\gamma}q\epsilon$ and $p - 2\epsilon$ respectively [s:035]. Taylor expansion shows $\Delta_1/\epsilon \to (1 + \frac{\gamma}{1-\gamma}q)D'(p)$ and $\Delta_2/\epsilon \to (1 + \frac{\gamma}{1-\gamma}2q)D'(p)$ [s:036].

5. **The linear combination $2\Delta_1 - \Delta_2$ cancels the distortion.** Since $\Delta_2 - \Delta_1$ captures exactly the first-order forward-looking distortion in $\Delta_1$, subtracting it yields $(2\Delta_1 - \Delta_2)/\epsilon \to D'(p)$, recovering the true gradient without knowing $\gamma$ [s:036][s:015].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider a linear demand function $D(p) = 1 - p$ (so $D'(p) = -1$), with true original price $p = 0.6$, discount $\epsilon = 0.1$, discount probability $q = 0.3$, and buyer patience $\gamma = 0.5$. We verify that the naive two-price estimator is biased by the factor $(1 + \frac{\gamma}{1-\gamma}q)$, and that the three-price estimator recovers $D'(p)$ exactly.

```python
# [d:toy_check]
import numpy as np

# Parameters
p = 0.6
epsilon = 0.1
q = 0.3
gamma = 0.5

# Linear demand: D(x) = 1 - x, so D'(p) = -1
def D(x):
    return 1.0 - x

# True demand gradient
true_gradient = -1.0

# --- Two-price experiment (same-day sales) ---
# Threshold at original price p: p + (gamma/(1-gamma))*q*epsilon
shift = (gamma / (1 - gamma)) * q * epsilon
N0 = D(p + shift)       # same-day sales at price p (distorted)
N1 = D(p - epsilon)     # same-day sales at price p - epsilon (no further discount to wait for)

# Naive estimator
naive_est = (N0 - N1) / epsilon
bias_factor = 1 + (gamma / (1 - gamma)) * q
expected_naive = bias_factor * true_gradient

print(f"Naive estimator: {naive_est:.6f}")
print(f"Expected biased value: {expected_naive:.6f}")
assert np.isclose(naive_est, expected_naive), "Naive estimator should equal bias_factor * D'(p)"

# --- Three-price experiment ---
# Thresholds: p_orig -> p + (gamma/(1-gamma))*3q*epsilon
#             p-eps -> p - eps + (gamma/(1-gamma))*q*epsilon
#             p-2eps -> p - 2eps (no lower price)
shift_orig = (gamma / (1 - gamma)) * 3 * q * epsilon
shift_mid = (gamma / (1 - gamma)) * q * epsilon

N0_3 = D(p + shift_orig)          # same-day sales at p
N1_3 = D(p - epsilon + shift_mid) # same-day sales at p - epsilon
N2_3 = D(p - 2 * epsilon)         # same-day sales at p - 2epsilon

Delta1 = N1_3 - N2_3  # difference between p-eps and p-2eps
Delta2 = N0_3 - N1_3  # difference between p and p-eps

# Three-price debiased estimator
debiased_est = (2 * Delta1 - Delta2) / epsilon

print(f"Delta1/epsilon: {Delta1/epsilon:.6f}")
print(f"Delta2/epsilon: {Delta2/epsilon:.6f}")
print(f"Debiased estimator: {debiased_est:.6f}")
print(f"True gradient: {true_gradient:.6f}")
assert np.isclose(debiased_est, true_gradient), "Three-price estimator should recover true D'(p)"
```

## 6. Verification & Where It Breaks
The three-price debiasing result holds in the limit as $\epsilon \to 0$ and $\delta \to 0$ (experiment horizon length), and extends to heterogeneous patience levels correlated with values, time-varying demand, and settings where same-day vs. delayed sales are not distinguished [s:015][s:042]. The warm-up derivation assumes stationary demand, homogeneous buyers, and an infinite horizon, but the general model in the paper removes all these restrictions [s:026][s:042].

The approach breaks down if the seller cannot post three distinct price levels, or if buyers' strategic behavior extends beyond the experimental price set (e.g., anticipating future experiments or external price changes not captured by the model) [s:012]. Additionally, the result relies on the assumption that buyers form rational expectations about the known randomization of prices; if buyers hold incorrect beliefs about the price distribution, the threshold calculations would change [s:012]. The bias can be severe enough to reverse the sign of the implied revenue gradient, making debiasing critical for any seller using experimental estimates to guide pricing decisions [s:016].
