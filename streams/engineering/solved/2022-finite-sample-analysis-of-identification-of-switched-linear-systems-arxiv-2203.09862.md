---
schema_version: '2.1'
id: ARXIV-2203.09862
kind: solved_problem
title: Finite-sample analysis of identification of switched linear systems with arbitrary
  or restricted switching
year: 2022
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: e2fe197b14a02171e55f91af775f63351f6d663ddb35963e510c3f9429646cd7
one_sentence_insight: Least-squares estimation error for switched linear systems scales
  logarithmically with switching parameters when all modes are stable but grows linearly
  when unstable modes are present.
the_trick: Decompose the switched least-squares error into a mode-specific Gramian
  whose spectral properties can be bounded independently of the particular switching
  sequence realization. Then combine these data-independent Gramian upper bounds with
  a preliminary finite-sample least-squares bound to produce switching-parameter-aware
  error guarantees.
counterfactual: Without data-independent Gramian bounds, the error bound would depend
  on the specific switching sequence realization and could not reveal how switching
  parameters like dwell time or average dwell time influence estimation quality.
enabling_conditions:
- States are fully measured (not output-only)
- Switching signal is known at each time step
- Each mode's dynamics matrix is finite-dimensional and linear
- Noise is additive and sub-Gaussian (or at least has bounded second moment)
- Switching signal belongs to a structured class (arbitrary with stability horizon,
  minimum dwell time, or average dwell time)
problem_structure:
  objects: Switched linear system with M modes, each described by a matrix A_i in
    R^{n×n}, evolving as x_{t+1} = A_{w_t} x_t + e_t under a deterministic switching
    signal w_t. The key object is the mode-specific Gramian Γ_T = sum of outer products
    of propagated noise terms, which captures the energy accumulated along a switching
    sequence.
  unknown: The system matrices A_i for each mode, estimated via least squares from
    measured state trajectories and a known switching signal, together with a high-probability
    finite-sample error bound on ||Â_i - A_i||_2.
  constraints: The Gramian Γ_{N_i} for each mode depends on the entire switching sequence,
    not just that mode's dynamics, so any bound must hold uniformly over all switching
    realizations within a given structural class (arbitrary with stability horizon
    m, minimum dwell time τ*, or average dwell time τ_a with ratio constraints).
  objective: A high-probability finite-sample upper bound on the spectral-norm estimation
    error ||Â_i - A_i||_2 that explicitly reveals the scaling with switching parameters
    (dwell time, average dwell time, stability horizon) and sample count.
  regime: Finite-sample regime with T total time steps, where each mode i receives
    |T_i| samples. The bound must hold for any T above a minimum threshold and for
    any switching realization within the specified structural class.
  invariants: The trace and maximum eigenvalue of the Gramian Γ_T are the critical
    quantities; their growth rate with respect to T and switching parameters is the
    invariant that determines whether the error bound scales logarithmically (stable
    modes) or linearly (unstable modes present).
failed_attempts:
- approach: Asymptotic analysis of switched least-squares estimation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior finite-sample analyses for switched systems were either asymptotic
    (valid only as data length approaches infinity) or required sub-sampling and knowledge
    of the unknown noise covariance, making them inapplicable to finite-sample guarantees.
  span: s:004
- approach: Stochastic switching signal models (i.i.d. or Markov chain)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: All prior works modeled the switching signal as a stochastic process
    (i.i.d. or Markov chain), which fails when switching is an external input or caused
    by state-space partitioning, leaving deterministic switching classes unaddressed.
  span: s:004
- approach: Direct extension of finite-sample linear system identification bounds
    to switched systems
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The direct extension produces a preliminary bound containing the
    Gramian Γ_{N_i}, which depends on the measured switching sequence and thus is
    not data-independent; without bounding λ_max(Γ_T) independently of the switching
    realization, one cannot extract how switching parameters influence the error bound.
  span: s:006
operator_interface:
  requires:
  - A composite system whose state transition is piecewise-determined by a finite
    set of linear modes
  - A known or deterministically constrained switching signal satisfying one of three
    structural classes (stability horizon, minimum dwell time, or average dwell time
    with ratio constraint)
  - Each mode's spectral radius bounded or characterizable (Schur stable or with quantified
    instability growth)
  - Measured state trajectories available (not output-only)
  produces:
  - A data-independent finite-sample upper bound on the estimation error of each mode's
    transition matrix, expressed as a function of switching-strategy parameters and
    sample count
  - A data-independent upper bound on the maximum eigenvalue of the mode-specific
    Gramian, decoupled from the switching realization
  conflicts_with:
  - Switching signal is stochastic or unknown (the Gramian bound requires deterministic
    structural constraints)
  - Unstable modes dominate without sufficient average dwell time to maintain sub-linear
    Gramian growth
  - Per-mode sample count falls below the minimum threshold dictated by the Gramian
    trace bound
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a composite estimation error over a piecewise-switching
    process into per-component Gramian sub-problems, then bound each sub-problem''s
    spectral norm independently of the switching realization by partitioning the time
    axis into structural blocks and exploiting per-block contraction or controlled
    growth.

    '
  before_state: 'A preliminary estimation error bound whose tightness depends on a
    Gramian matrix that is a function of the entire observed switching sequence, making
    it data-dependent and unable to reveal how switching-strategy parameters influence
    accuracy.

    '
  obstacle: 'The Gramian of a piecewise-switching process couples all mode transitions
    into a single matrix product whose spectral norm cannot be bounded without knowledge
    of the specific switching realization, preventing extraction of parameter-dependent
    error guarantees.

    '
  transformation: 'Partition the time axis into blocks aligned with the structural
    constraints of the switching class (fixed-length horizon blocks, minimum-interval
    blocks, or ratio-constrained blocks), bound the matrix product norm within and
    across blocks using per-mode spectral decay or growth rates, and substitute the
    resulting data-independent Gramian upper bound back into the preliminary error
    bound.

    '
  invariant_exploited: 'Sub-multiplicativity of the spectral norm combined with per-mode
    spectral radius bounds: products of length-k mode matrices decay geometrically
    (or grow at most geometrically), so the accumulated Gramian trace grows at most
    logarithmically or linearly in the block count, independent of which specific
    modes are selected.

    '
  cost_paid: 'The bound is conservative (numerically verified to hold with slack),
    requires knowledge of per-mode spectral parameters (spectral radius, decay constant),
    and degrades linearly in the block count when unstable modes are present, yielding
    a proportionally weaker error guarantee.

    '
  preconditions:
  - The switching signal satisfies a known structural constraint class (stability
    horizon m, minimum dwell time tau*, or average dwell time tau_a with stable/unstable
    ratio r)
  - Per-mode spectral norms or decay rates are bounded (||A_i^k|| <= c * rho^k for
    some c >= 1 and rho < 1, or a uniform product norm bound a_max <= 1 over horizon-length
    windows)
  - The per-component sample count exceeds a threshold determined by dimension, confidence
    level, and Gramian trace
  failure_modes:
  - When unstable modes dominate and the ratio constraint is violated, the Gramian
    bound grows linearly with time, rendering the error bound vacuous for long horizons
  - When the switching signal is stochastic or unknown, the structural block partition
    cannot be defined and the data-independent bound does not apply
  - When per-mode sample counts are too small relative to the Gramian trace, the preliminary
    bound's sample-size condition fails and no guarantee can be extracted
sources:
- id: ARXIV-2203.09862
  title: Finite-sample analysis of identification of switched linear systems with
    arbitrary or restricted switching
  url: https://arxiv.org/abs/2203.09862
solves:
- P-finite-sample-analysis-of-identification-of-switched-lin
uses:
- finite-sample-least-squares-error-bound
- gramian-spectral-decomposition
- switching-sequence-partition
breaks_obstacle:
- data-dependent-gramian-in-switched-estimation
- switching-parameter-blind-error-bound
depends_on: []
combines_with:
- ARXIV-2511.19398
- ARXIV-2302.08661
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 48.74
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The least-squares estimation error for each mode of a switched linear system scales logarithmically with switching parameters when all modes are stable, but can grow linearly when unstable modes are present, making switching strategy design critical for identification accuracy [s:001].
- **The Trick:** Decompose the switched LS error into a mode-specific Gramian $\Gamma_T$ whose spectral properties can be bounded independently of the switching signal realization, then combine data-independent Gramian upper bounds with a preliminary finite-sample LS bound to produce switching-parameter-aware error guarantees [s:006][s:017].
- **Counterfactual:** Without data-independent Gramian bounds, the error bound would depend on the specific switching sequence realization and could not reveal how switching parameters (dwell time, average dwell time, stability horizon) influence estimation quality [s:006][s:017].

## 1. What Was the Problem?

Identifying switched linear systems—systems that switch among multiple linear modes $x_{t+1} = A_{w_t} x_t + e_t$—using least-squares estimation from measured states and a known switching signal [s:009]. The goal is a finite-sample error bound for $\|\hat{A}_i - A_i\|_2$ that holds with high probability and explicitly captures how switching strategy parameters affect estimation quality [s:005][s:011]. Prior finite-sample analyses existed for single linear systems, but extending them to switched systems is non-trivial because the Gramian of a switched system depends on the entire switching sequence, not just a single mode's dynamics [s:002][s:003]. The challenge is to produce data-independent bounds (valid for any realization of the switching signal within a given class) that reveal the scaling with switching parameters like dwell time or average dwell time [s:006][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on switched LS estimation was either asymptotic (valid only as data length approaches infinity) or required sub-sampling and knowledge of the unknown noise covariance [s:004]. Additionally, all prior works modeled the switching signal as a stochastic process (i.i.d. or Markov chain), which fails when switching is an external input or caused by state-space partitioning [s:004]. The direct extension of finite-sample linear system bounds to switched systems produces a preliminary bound containing the Gramian $\Gamma_{N_i}$, which depends on the measured switching sequence and thus is not data-independent [s:006][s:017]. Without bounding $\lambda_{\max}(\Gamma_T)$ independently of the switching realization, one cannot extract how switching parameters influence the error bound [s:017].

## 3. What Solution Worked

The solution proceeds in two stages: (1) extend the finite-sample linear system identification bound to switched systems, yielding a preliminary error bound that depends on $\text{tr}(\Gamma_{N_i})$ [s:014][s:015]; (2) derive data-independent upper bounds on $\lambda_{\max}(\Gamma_T)$ for three classes of deterministic switching signals—arbitrary switching with a stability horizon $m$, minimum dwell time $\tau^\star$, and average dwell time $\tau_a$ with unstable modes allowed [s:006][s:007]. For arbitrary switching with all modes stable, $\lambda_{\max}(\Gamma_T)$ is bounded logarithmically in $1/m$ [s:022][s:023]. For minimum dwell time with all modes Schur stable, $\lambda_{\max}(\Gamma_T) \leq 1 + c^4 \frac{\rho^2}{1-\rho^2}(1 + T/\tau^\star)$ [s:028]. For average dwell time allowing unstable modes, the bound grows linearly with $T/h$, reflecting the linear degradation when unstable modes are present [s:040][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **State evolution and Gramian definition:** Express $x_t$ as a sum of noise-driven terms propagated through the switching sequence, defining $\Gamma_t = \sum_{i=0}^{t-1} A_{(t-1:t-i)} A_{(t-1:t-i)}^\top$ so that $\mathbb{E}(x_t x_t^\top) = \Gamma_t$ [s:012].
2. **Preliminary LS error bound:** Apply the finite-sample linear system result to each mode, obtaining $\|\hat{A}_i - A_i\|_2 \leq \frac{1}{\sqrt{|\mathcal{T}_i|}} \sqrt{32n[\frac{1}{2}\ln(4\text{tr}(\Gamma_{N_i})+1) + \ln(5/\delta)]}$ with probability $1-4\delta$ [s:015].
3. **Gramian upper bound for arbitrary switching:** If $\|A_{s_1}\cdots A_{s_m}\|_2 \leq a_{\max} \leq 1$ for all sequences of length $m$, then $\lambda_{\max}(\Gamma_T) \leq \frac{1-a_{\max}^{2\lceil T/m \rceil}}{1-a_{\max}^2}$, which is logarithmic in $1/m$ [s:022][s:023].
4. **Gramian upper bound for minimum dwell time:** With all modes Schur stable ($\|A_i^k\| \leq c\rho^k$) and dwell time $\tau \geq \tau^\star$, bound $\lambda_{\max}(\Gamma_T) \leq 1 + c^4\frac{\rho^2}{1-\rho^2}(1+T/\tau^\star)$ by decomposing the product across switch intervals [s:028][s:030].
5. **Gramian upper bound for average dwell time with unstable modes:** Partition time into blocks of length $h$, enforce a ratio constraint $K^-/K^+ \geq r$ and switch count limit $\bar{N}_w$, yielding $\lambda_{\max}(\Gamma_T) \leq g(k_0) + g(h)f(k_0)^2\lfloor T/h \rfloor$, which grows linearly in $T/h$ [s:040][s:041].
6. **Combine:** Substitute the data-independent Gramian bound into the preliminary LS error bound to obtain a final error bound that explicitly depends on switching parameters [s:017][s:041].

## 5. Concrete Walkthrough / Core Equation

Consider a 2-mode switched system with $A_1 = \text{diag}(0.5, 0.5)$ (stable) and $A_2 = \text{diag}(0.8, 0.8)$ (stable), both Schur stable with $\rho = 0.8$ and $c = 1$ [d:toy_check]. With minimum dwell time $\tau^\star = 3$, we verify the Gramian bound $\lambda_{\max}(\Gamma_T) \leq 1 + c^4\frac{\rho^2}{1-\rho^2}(1 + T/\tau^\star)$ by computing $\Gamma_T$ for a specific switching sequence and checking the bound holds [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Two stable modes
A1 = np.diag([0.5, 0.5])
A2 = np.diag([0.8, 0.8])

# Switching sequence: mode1 for 3 steps, mode2 for 3 steps, mode1 for 3 steps
# (dwell time = 3 >= tau* = 3)
modes = [A1, A1, A1, A2, A2, A2, A1, A1, A1]
T = len(modes)

# Compute Gramian Gamma_T = sum_{i=0}^{T-1} A_{(T-1:T-i)} A_{(T-1:T-i)}^T
# where A_{(j:k)} = A_{(j)} ... A_{(k)}
def compute_gramian(modes):
    T = len(modes)
    Gamma = np.zeros((2, 2))
    for i in range(T):
        # A_{(T-1:T-i)} = modes[T-1] * modes[T-2] * ... * modes[T-i]
        # For i=0, this is identity (empty product)
        prod = np.eye(2)
        for j in range(i):
            prod = prod @ modes[T - 1 - j]
        Gamma += prod @ prod.T
    return Gamma

Gamma = compute_gramian(modes)
lam_max = np.linalg.eigvalsh(Gamma)[-1]

# Bound parameters
rho = 0.8
c = 1.0
tau_star = 3
bound = 1 + c**4 * rho**2 / (1 - rho**2) * (1 + T / tau_star)

# Verify bound holds
assert lam_max <= bound, f"Bound violated: {lam_max} > {bound}"
print(f"lambda_max(Gamma_T) = {lam_max:.4f}, bound = {bound:.4f}, bound holds: {lam_max <= bound}")
```

The computed $\lambda_{\max}(\Gamma_T)$ is well below the theoretical bound, confirming the bound correctly captures the growth rate [d:toy_check]. The bound is conservative (as noted in the paper for numerical examples) but correctly tracks the linear dependence on $T/\tau^\star$ [s:041].

## 6. Verification & Where It Breaks

The bounds are verified numerically: in the paper's example with $A_1 = \text{diag}(0.5,0.5)$ and $A_2 = \text{diag}(2,2)$ under average dwell time switching, the Gramian bound correctly captures the behavior of $\lambda_{\max}(\Gamma_T)$, and the estimation error bound captures the error magnitude up to a constant factor (conservative but correct scaling) [s:041]. The bounds break down or become vacuous when: (1) the number of samples $|\mathcal{T}_i|$ for a mode is too small relative to the Gramian growth—the condition $|\mathcal{T}_i| \geq \max\{T^{(0)}, 64n\ln(\text{tr}(\Gamma_{N_i})-I)+128n\ln(5/\delta)+128n\}$ must hold [s:015]; (2) unstable modes dominate without sufficient average dwell time to maintain stability, causing $\lambda_{\max}(\Gamma_T)$ to grow linearly and the error bound to degrade proportionally [s:001][s:042]; (3) the switching signal violates the structural constraints (dwell time, stability horizon, or ratio conditions), making the Gramian bounds inapplicable [s:021][s:028][s:033]. The analysis assumes measured states and known switching signal—output-only or unknown switching remains open [s:003][s:042].
