---
schema_version: '2.1'
id: ARXIV-2301.06878
kind: solved_problem
title: Phenomenological analysis of simple ion channel block in large populations
  of uncoupled cardiomyocytes
year: 2023
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 723a1a7d3defd2b64b1668fa448435ba6851927e3d6b5bc6cd22e14c775bba6b
one_sentence_insight: Action potential duration alone cannot predict how an individual
  cardiomyocyte will respond to an ion-channel blocking drug, because cells with near-identical
  baseline APD produce a wide range of different drug-induced APD changes.
the_trick: A three-parameter phenomenological model (McKean equations) admits a closed-form
  asymptotic expression for APD that can be analytically inverted, so that each cell's
  two model parameters (α, γ) are uniquely determined from just two measured quantities
  — baseline APD and drug-induced ΔAPD. Drug action is represented as a simple multiplicative
  scaling of one conductance parameter, reducing the entire drug-response characterisation
  to solving a decoupled pair of nonlinear algebraic equations per cell.
counterfactual: Without this inversion, one would need prohibitively complex ionic
  models (45 ODEs, 177 parameters) or infeasible high-throughput patch-clamping of
  hundreds of cells to characterise individual cell electrophysiology. Purely data-driven
  approaches fail because biomarkers like APD₅₀, APD₃₀, and triangulation index are
  strongly correlated and measurements carry significant uncertainty.
enabling_conditions:
- The McKean model is the simplest phenomenological model admitting exact closed-form
  APD solutions via piecewise-linear kinetics.
- Singular perturbation asymptotics (ε → 0⁺) decompose the system into fast and slow
  subsystems yielding an analytically invertible APD formula.
- Drug action on I_Ca(L) by nifedipine is well-approximated as a linear multiplicative
  conductance scaling at small concentrations.
- The Jacobian determinant of the inversion map is strictly positive over the restricted
  excitability domain, guaranteeing unique parameter recovery.
- Two measured quantities per cell (baseline APD and ΔAPD) suffice to determine two
  unknowns (α, γ).
problem_structure:
  objects: A population of N uncoupled cardiomyocytes, each characterised by a planar
    fast-slow dynamical system (McKean model) with parameters (α, γ) and driven by
    periodic stimulation at basic cycle length B. Drug action is a multiplicative
    conductance scaling factor β applied to α.
  unknown: 'The per-cell parameter pair (α_i, γ_i) for each of N cells, uniquely determined
    from two experimentally measured scalars: baseline APD and drug-induced ΔAPD.'
  constraints: 'Parameters must lie in the excitability domain Ω_ex = {(α,γ) : γ >
    −1, γ < α/(1−α), 0 < α < 1}. Post-drug excitability requires α < 1/β. The multiplicative
    drug model is valid only at small drug concentrations. The Jacobian of the inversion
    must remain strictly positive.'
  objective: Unique and invertible mapping from two measured APD observables (baseline
    and post-drug) to two mechanistic model parameters per cell, enabling population-level
    drug-response characterisation without full ionic models.
  regime: Singular perturbation regime (ε → 0⁺) of a planar piecewise-linear fast-slow
    system under periodic stimulation, with small-concentration linearised drug block.
  invariants: The closed-form APD expression A(α, γ, B) is invariant under the fast-slow
    decomposition. The excitability domain Ω_ex is preserved under parameter variation.
    The Jacobian determinant sign is invariant over the admissible subdomain, ensuring
    bijectivity of the inversion map.
failed_attempts:
- approach: Detailed ionic current models (e.g., Shannon 2004 rabbit ventricular model
    with 45 ODEs and 177 parameters)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These models contain 177 parameters, many poorly constrained or redundant
    because they were inherited from studies across at least 9 different species and
    6 different temperatures, making them prohibitively complicated for parameterising
    hundreds of individual cells.
  span: s:014
- approach: High-throughput patch-clamping of ionic currents in large cell populations
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Patch-clamping more than 100 cells is currently not feasible, and
    clamping myocytes already loaded with voltage-fluorescent dyes is an even bigger
    technical challenge, leaving the needed per-cell ionic current data unobservable.
  span: s:013
- approach: Rejection sampling using detailed ionic models
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Rejection sampling remains computationally expensive and does not
    yield invertible, interpretable parameter-to-APD relationships, so it cannot provide
    the unique per-cell parameter recovery needed for population-level drug-response
    prediction.
  span: s:013
- approach: Purely data-driven approaches (regression, neural networks) on APD biomarkers
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Biomarkers like APD₅₀, APD₃₀, and triangulation index are strongly
    correlated with each other, and measurements of rise time carry significant uncertainty,
    making it impossible to disentangle the independent electrophysiological properties
    that drive drug response.
  span: s:016
operator_interface:
  requires:
  - A low-dimensional (≤3 parameter) phenomenological model admitting a closed-form
    asymptotic expression for the measured observable
  - At least two independent measurements of the same observable under distinct parameter
    perturbations (e.g., baseline and perturbed state) per unit
  - A singular-perturbation limit (fast/slow separation) in which the model's observable
    admits an explicit analytic formula
  - The perturbation must act as a single-parameter multiplicative scaling on one
    model coefficient, keeping the system in the same excitability regime
  produces:
  - Unique per-unit parameter pairs (α_i, γ_i) recovered by solving decoupled 2×2
    nonlinear systems, guaranteed by a strictly positive Jacobian over the admissible
    domain
  - A calibrated population-level parameter distribution from which dose-response
    curves and excitability margins can be predicted without further per-unit measurement
  conflicts_with:
  - Perturbations that act on multiple independent conductance parameters simultaneously
    (e.g., bidirectional effects requiring two distinct scaling factors)
  - Drug concentrations high enough that the multiplicative linearisation of conductance
    scaling is no longer valid
  - Units whose baseline parameters place them outside the excitability domain after
    perturbation (α ≥ 1/β), making the post-perturbation state non-excitable and the
    inversion undefined
operator_card:
  operator_class: change_of_representation
  abstract_form: 'A high-dimensional forward model is replaced by a low-dimensional
    phenomenological surrogate admitting a closed-form asymptotic observable; the
    observable is then analytically inverted with respect to the surrogate parameters
    using multiple measurements under distinct perturbations, yielding a bijective
    change of representation from (observable-space) to (parameter-space).

    '
  before_state: 'A population of N units, each governed by a high-dimensional dynamical
    system (O(10²) parameters), for which only a single scalar observable is measured
    per unit, making the parameter-to-observable map non-invertible and the parameter
    space intractably large.

    '
  obstacle: 'The observable (a scalar summary statistic) is a many-to-one function
    of the full parameter vector, so no unique parameter recovery is possible from
    one measurement; meanwhile, direct exploration of the high-dimensional parameter
    space is computationally infeasible and no analytic inverse exists.

    '
  transformation: '(1) Replace the high-dimensional system with a minimal surrogate
    whose asymptotic observable admits a closed-form expression in a small number
    of parameters. (2) Apply a controlled perturbation that scales exactly one surrogate
    parameter multiplicatively. (3) Measure the observable before and after perturbation,
    yielding two scalar equations in two unknowns per unit. (4) Invert the closed-form
    expression to recover the two surrogate parameters uniquely per unit, reducing
    the problem to N independent 2×2 nonlinear solves.

    '
  invariant_exploited: 'The singular-perturbation (fast-slow) limit factorises the
    dynamics into decoupled fast and slow subsystems, collapsing the full phase-space
    trajectory into a single scalar transcendental equation for the observable; this
    equation is monotone in each parameter within the admissible domain, guaranteeing
    a strictly positive Jacobian determinant and hence unique invertibility.

    '
  cost_paid: 'The surrogate model sacrifices mechanistic detail (ion-channel specificity,
    multi-current interactions) for analytic tractability; the multiplicative perturbation
    model is a linearisation valid only at small perturbation amplitude; two global
    protocol parameters must be calibrated from population-level statistics rather
    than derived from first principles; units near the excitability boundary after
    perturbation fall outside the invertible domain.

    '
  preconditions:
  - The system must possess a clear timescale separation enabling a singular-perturbation
    reduction to a planar fast-slow system
  - The perturbation must be representable as a single-parameter multiplicative scaling
    that preserves the system's qualitative regime (e.g., excitability)
  - At least two independent scalar measurements of the observable per unit under
    distinct parameter settings must be available
  - The closed-form asymptotic observable must be monotone (or at least injective)
    in each surrogate parameter over the admissible domain
  failure_modes:
  - If the perturbation acts on multiple independent parameters simultaneously, the
    two-equation system is underdetermined and unique inversion fails
  - If the perturbation is too large, the multiplicative linearisation of the parameter
    scaling breaks down and the forward model becomes inaccurate
  - If a unit's parameters lie outside the admissible domain after perturbation (e.g.,
    the system becomes non-excitable), the post-perturbation observable is undefined
    and inversion cannot proceed
  - If the timescale separation is insufficient, the asymptotic closed-form expression
    loses accuracy and the recovered parameters become biased
  dimension_preserving: true
  bijective: true
sources:
- id: ARXIV-2301.06878
  title: Phenomenological analysis of simple ion channel block in large populations
    of uncoupled cardiomyocytes
  url: https://arxiv.org/abs/2301.06878
solves:
- P-phenomenological-analysis-of-simple-ion-channel-block-in
uses:
- singular-perturbation-asymptotic-reduction
- closed-form-inversion-of-nonlinear-observable
- multiplicative-parameter-scaling-as-perturbation
breaks_obstacle:
- high-dimensional-parameter-space-infeasibility
- non-invertibility-of-phenotype-to-parameter-map
- non-identifiability-from-single-observable
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 62.58
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Action potential duration alone cannot predict how an individual cardiomyocyte will respond to an ion-channel blocking drug, because cells with near-identical baseline APD produce a wide range of different drug-induced APD changes [s:012].
- **The Trick:** A three-parameter phenomenological model (McKean equations) admits a closed-form asymptotic expression for APD that can be analytically inverted, so that each cell's two model parameters $(\alpha, \gamma)$ are uniquely determined from just two measured quantities — baseline APD and drug-induced $\Delta$APD [s:006][s:042].
- **Counterfactual:** Without this inversion, one would need prohibitively complex ionic models (45 ODEs, 177 parameters) or infeasible high-throughput patch-clamping of hundreds of cells to characterise individual cell electrophysiology [s:014][s:013].

## 1. What Was the Problem?
High-throughput optical measurements of nearly 500 uncoupled rabbit ventricular cardiomyocytes revealed unexpectedly large cell-to-cell variability in action potential duration at 90% repolarization (APD₉₀) [s:011]. At a stimulation rate of 2 Hz, the inter-quartile range of APD₉₀ was 40 to 50 ms with a median value of 250 ms — considerably larger than regional or inter-heart differences [s:011]. Critically, after application of nifedipine (1 μM) to block the I_Ca(L) current, cells with near-identical baseline APD₉₀ produced a wide range of different $\Delta$APD₉₀ values [s:012]. This demonstrated starkly that APD alone does not characterise or uniquely determine the electrophysiological drug response of myocytes, undermining a foundational assumption in anti-arrhythmic drug design [s:012][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Detailed ionic current models such as the Shannon 2004 rabbit ventricular model consist of 45 ordinary differential equations and include 177 model parameters, many of which are poorly constrained or even redundant because they were inherited from studies across at least 9 different species and 6 different temperatures [s:014]. These models are prohibitively complicated for parameterising hundreds of individual cells [s:014]. Meanwhile, high-throughput patch-clamping of ionic currents in large numbers of cells (more than 100) is currently not feasible, and clamping myocytes already loaded with voltage-fluorescent dyes is an even bigger technical challenge [s:013]. A rejection sampling procedure using detailed ionic models was attempted but remains computationally expensive and does not yield invertible, interpretable parameter-to-APD relationships [s:013]. Purely data-driven approaches (regression, neural networks) are limited because biomarkers like APD₅₀, APD₃₀, and triangulation index are strongly correlated with each other, and measurements of rise time carry significant uncertainty [s:016].

## 3. What Solution Worked
The authors employed the McKean 1970 phenomenological model — a planar fast-slow system with piecewise-linear kinetics and only three intrinsic parameters ($\alpha$, $\gamma$, $\epsilon$) — as a conceptual stand-in for the full ionic model [s:015][s:017]. Drug action was represented as a multiplicative factor $\beta$ applied to the effective ion conductance parameter $\alpha$, so that $\bar{\alpha} = \beta\alpha$ after drug application [s:006][s:037]. Using singular perturbation asymptotics ($\epsilon \to 0^+$), a closed-form asymptotic expression for APD as a function of $(\alpha, \gamma, B)$ was derived analytically [s:030]. This expression was then inverted: given experimentally measured pairs of (baseline APD, drug-induced $\Delta$APD) for each cell, the two model parameters $(\alpha_i, \gamma_i)$ were uniquely determined by solving a decoupled system of $N$ independent pairs of nonlinear algebraic equations [s:035][s:042]. Two free protocol-related quantities ($B$ and $\beta$) were calibrated to experiment using an adaptive-domain procedure based on an original assumption of optimal excitability [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model selection:** The McKean equations — a planar system with piecewise-linear kinetics — were chosen because they are arguably the simplest phenomenological model admitting exact closed-form solutions for the action potential waveform [s:015][s:017].
2. **Phase-space analysis:** In the singular limit $\epsilon \to 0^+$, the system decomposes into fast and slow subsystems. The critical set has three branches: a systolic (upper) branch, a repelling threshold branch, and a diastolic (lower) branch, with a single stable global equilibrium at $(0,0)$ [s:019][s:020][s:022].
3. **Excitability condition:** Excitability requires the stable attractor to lie between the fold points, constraining parameters to the region $\Omega_{\text{ex}} = \{(\alpha,\gamma): \gamma > -1, \; \gamma < \alpha/(1-\alpha), \; 0 < \alpha < 1\}$ [s:023].
4. **Closed-form APD derivation:** Under periodic stimulation at basic cycle length $B$, the asymptotic APD is $\mathcal{A}(\alpha,\gamma,B) = \frac{1}{\tilde{\gamma}}\log\!\left(\frac{\exp(\tilde{\gamma}B)}{\tilde{\alpha}\tilde{\gamma}+(1-\tilde{\alpha}\tilde{\gamma})\exp(\tilde{\gamma}B)}\right)$ where $\tilde{\alpha}=1-\alpha$ and $\tilde{\gamma}=1+\gamma$ [s:030].
5. **Drug action as conductance scaling:** Nifedipine's effect is modelled as $\bar{\alpha}=\beta\alpha$, a linearisation of conductance-block at small drug concentration [s:037][s:038].
6. **Per-cell parameter inversion:** For each cell $i$, two equations — one for baseline APD and one for post-drug APD — are solved to yield $(\alpha_i, \gamma_i)$ uniquely, guaranteed by a strictly positive Jacobian determinant over the restricted excitability domain $\Omega^\gamma_{\text{ex}}$ where $\alpha < 1/\beta$ [s:039][s:041][s:042].
7. **Calibration:** The two protocol parameters $B$ and $\beta$ are calibrated by requiring the centre of mass of the inferred parameter set to lie within the admissible domain, using an adaptive-domain optimisation [s:040][s:006].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider a single cardiomyocyte with model parameters $\alpha = 0.3$, $\gamma = 0.2$, stimulated at basic cycle length $B = 0.5$ (in model time units). The closed-form APD formula gives a specific value. Now apply a drug with scaling factor $\beta = 1.5$, so $\bar{\alpha} = 0.45$. The post-drug APD is computed with the same formula but using $\bar{\alpha}$. The difference $\Delta\mathcal{A}$ must be negative (drug shortens APD for a conductance-blocking drug like nifedipine). We verify the core relation: given $(\mathcal{A}, \Delta\mathcal{A})$, inverting the two equations recovers $(\alpha, \gamma)$.

```python
# [d:toy_check]
import numpy as np

def apd(alpha, gamma, B):
    """Closed-form asymptotic APD from McKean model (eq. APD.B)."""
    a_tilde = 1.0 - alpha
    g_tilde = 1.0 + gamma
    return (1.0 / g_tilde) * np.log(
        np.exp(g_tilde * B) / (a_tilde * g_tilde + (1.0 - a_tilde * g_tilde) * np.exp(g_tilde * B))
    )

# Ground-truth parameters
alpha_true, gamma_true, B = 0.3, 0.2, 0.5
beta = 1.5  # drug scaling factor

# Compute measured APD and drug-induced change
APD_before = apd(alpha_true, gamma_true, B)
APD_after = apd(beta * alpha_true, gamma_true, B)
delta_APD = APD_after - APD_before

# Invert: recover (alpha, gamma) from (APD_before, delta_APD)
# using Newton's method with numerical Jacobian (no scipy needed)
def equations(params):
    a, g = params
    f1 = apd(a, g, B) - APD_before
    f2 = apd(beta * a, g, B) - (APD_before + delta_APD)
    return np.array([f1, f2])

def jacobian_numeric(params, h=1e-8):
    """Numerical Jacobian via central differences."""
    J = np.zeros((2, 2))
    for j in range(2):
        dp = np.array(params, dtype=float)
        dp[j] += h
        dm = np.array(params, dtype=float)
        dm[j] -= h
        J[:, j] = (equations(dp) - equations(dm)) / (2 * h)
    return J

# Newton iteration from a reasonable initial guess
params = np.array([0.5, 0.0])
for _ in range(50):
    F = equations(params)
    if np.linalg.norm(F) < 1e-14:
        break
    J = jacobian_numeric(params)
    step = np.linalg.solve(J, -F)
    params = params + step

alpha_rec, gamma_rec = params

# Verify recovery
assert abs(alpha_rec - alpha_true) < 1e-8, f"alpha mismatch: {alpha_rec} vs {alpha_true}"
assert abs(gamma_rec - gamma_true) < 1e-8, f"gamma mismatch: {gamma_rec} vs {gamma_true}"
assert delta_APD < 0, "Drug should shorten APD for conductance blocker"
```

## 6. Verification & Where It Breaks
The method was validated against experimental data from Lachaud et al. (2022) involving nearly 500 rabbit ventricular myocytes treated with 1 μM nifedipine [s:034]. The predicted dose-response curves were in agreement with additional experimental data [s:007]. The Jacobian determinant $J(\alpha,\gamma)$ was verified numerically to be strictly positive over the entire admissible domain $\Omega^\gamma_{\text{ex}}$, guaranteeing unique parameter recovery [s:042]. However, the approach breaks down for drugs with more complex multi-channel mechanisms: dofetilide, for instance, prolongs APD in some cells while shortening it in others, requiring two distinct conductance parameters — but the McKean model has only one such parameter ($\alpha$), making it insufficient for that drug [s:036]. The multiplicative drug model $\bar{\alpha}=\beta\alpha$ is also a linearisation valid only for sufficiently small drug concentrations [s:037]. Finally, the domain restriction $\alpha < 1/\beta$ means that cells with $\alpha$ too large become non-excitable after drug application, and the method cannot recover parameters for such cells [s:039].
