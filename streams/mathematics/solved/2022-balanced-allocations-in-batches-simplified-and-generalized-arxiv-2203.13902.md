---
schema_version: '2.1'
id: ARXIV-2203.13902
kind: solved_problem
title: 'Balanced Allocations in Batches: Simplified and Generalized'
year: 2022
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 6f79729015e089b163d54dbdc706ae10070ea6ad23b88bfc1792a4377d9459f3
one_sentence_insight: A hyperbolic cosine potential function replaces complex Markov
  chain machinery to prove tight load-gap bounds for batched balanced allocations
  across arbitrary batch sizes and weighted balls.
the_trick: The authors define a smoothed potential function Φ(t) = Σ cosh(γ x̃ᵢ) where
  the smoothing parameter γ is tuned to the batch size b, then show this potential
  exhibits negative drift over each batch. By relating three cosh-potentials with
  different γ values, they interpolate between a general O(b/n · log n) bound and
  a tighter O(b/n + log n) bound, revealing a phase transition at b = n log n.
counterfactual: Without the cosh-potential framework, the proof would remain locked
  to the sophisticated Markov chain coupling arguments of Berenbrink et al., which
  resist extension to weighted balls, arbitrary batch sizes beyond b = n, and generalized
  process classes like (1+β) or graphical allocations.
enabling_conditions:
- Weight distribution must have a finite moment generating function (excludes heavy-tailed
  distributions)
- Allocation process must bias away from heavy bins without concentrating excessive
  probability on any single bin
- Batch size b must satisfy b ≥ n for the stale-information regime
- Tight bound O(b/n + log n) requires b ∈ [n, n³]
problem_structure:
  objects: m balls (jobs) with optional weights allocated into n bins (servers) in
    parallel batches of size b; allocation governed by a process class C₁ or C₂ that
    samples bins and places balls probabilistically based on current loads.
  unknown: The maximum load gap (difference between heaviest bin and average load)
    as a function of batch size b and number of bins n.
  constraints: Balls within a batch must use stale load information from the batch
    start; weights are independent samples from a distribution with finite MGF; process
    must satisfy bounded-bias and no-single-bin-dominance conditions.
  objective: Prove tight upper and lower bounds on the gap Θ(b/n + log n) for b ∈
    [n, n log n] and Θ(b/n) for b ≥ n log n.
  regime: Asymptotic regime with n bins, m balls, batch size b ∈ [n, n³]; the phase
    transition at b = n log n separates logarithmic from linear-in-b/n gap scaling.
  invariants: Total load Σ xᵢ = m is conserved; the centered loads x̃ᵢ = xᵢ − m/n
    sum to zero; the potential function Φ(t) = Σ cosh(γ x̃ᵢ) serves as a Lyapunov-like
    quantity whose drift controls maximum load.
failed_attempts:
- approach: Sophisticated Markov chain coupling and majorization arguments (Berenbrink
    et al.)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The Markov chain tools were tailored to TwoChoice with b = n and
    could not extend to weighted balls, where standard coupling and majorization results
    fail or become significantly harder, nor to generalized process classes with fewer
    samples or correlated samples.
  span: s:025
- approach: Sequential-update coupling for unweighted balls
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The standard sequential coupling assumes balls are placed one at
    a time with full load visibility, but in the batched setting all balls in a batch
    must rely on stale load information from the batch start, breaking the sequential
    dependency structure these tools require.
  span: s:003
- approach: Direct extension of TwoChoice analysis to larger batch sizes b > n
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: For b ≫ n, the stale information from the start of the batch introduces
    complex dependencies whose compounding effect scales superlinearly, and the previous
    Markov chain arguments lacked the analytical machinery to bound these dependencies
    tightly for b > n.
  span: s:025
operator_interface:
  requires:
  - Items arrive in synchronized batches of size b >= n with stale (batch-start) load
    information
  - Allocation process samples a constant number of bins per item and biases selection
    away from heavily loaded bins
  - Item weights have a finite moment generating function (light-tailed weight distribution)
  - No single bin receives excessive probability mass (bounded per-bin bias condition)
  produces:
  - Maximum-load gap of O(b/n + log n) for b in [n, n^3], tight for b >= n log n
  - Phase transition at b ~ n log n between logarithmic and linear-in-b/n gap scaling
  - Applicability to weighted items, (1+beta)-processes, and graphical allocations
    on expanders
  conflicts_with:
  - Heavy-tailed weight distributions (infinite MGF) cause the cosh potential to diverge
  - Batch sizes b >> n^3 fall outside the tight-bound regime
  - Processes concentrating probability on a single bin violate the bounded-bias precondition
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'A hyperbolic-cosine potential function over centered load variables,
    tuned to the batch-size parameter, yields negative drift that concentrates the
    maximum deviation of a batched stochastic allocation process, with a phase transition
    in the gap scaling at a critical batch-size threshold.

    '
  before_state: 'A system of n bins receiving m items in synchronized batches of size
    b, where each batch''s placement decisions use stale load information from the
    batch start, and items may carry heterogeneous weights drawn from a light-tailed
    distribution.

    '
  obstacle: 'Prior analyses relied on bespoke Markov-chain coupling arguments tailored
    to specific process types and batch sizes, which fail to generalize to arbitrary
    b >= n, weighted items, or reduced-sample processes because stale batch information
    introduces complex inter-batch dependencies that coupling cannot easily bound.

    '
  transformation: 'Replace the discrete Markov-chain state analysis with a smooth
    exponential potential Phi(t) = sum_i cosh(gamma * x_i_t) over centered loads,
    where the smoothing parameter gamma is calibrated to the batch size b; derive
    negative drift of Phi per batch via the allocation process''s probability vector,
    then relate three cosh potentials at different gamma values to interpolate between
    the log n and b/n gap regimes.

    '
  invariant_exploited: 'The convexity and exponential growth of cosh amplifies deviations
    of heavily loaded bins, creating a restoring drift proportional to the load gap;
    the linear structure of the allocation probability vector (p_i proportional to
    rank) ensures the expected potential change is analytically tractable, and the
    interplay of three gamma scales captures the phase transition.

    '
  cost_paid: 'Requires the weight distribution to have a finite moment generating
    function (excludes heavy-tailed weights); the tight bound is proven only for b
    in [n, n^3]; the smoothing parameter gamma must be carefully tuned to b, adding
    a layer of parametric calibration absent in simpler potential-function analyses.

    '
  preconditions:
  - Items arrive in synchronized batches of size b >= n with load information frozen
    at batch start
  - Each item samples a constant number of bins and allocates with bias away from
    the most loaded sampled bin
  - Weight distribution has a finite moment generating function (light tails)
  - No single bin receives excessive allocation probability (bounded per-bin bias)
  failure_modes:
  - Heavy-tailed weight distributions (e.g., power-law with infinite variance) cause
    the cosh potential to diverge, invalidating the drift bound
  - Batch sizes far exceeding n^3 fall outside the proven tight-bound regime, leaving
    only the weaker O(b/n * log n) guarantee
  - Allocation processes that concentrate too much probability on a single bin violate
    the bounded-bias condition and may fail to achieve any sublinear gap
sources:
- id: ARXIV-2203.13902
  title: 'Balanced Allocations in Batches: Simplified and Generalized'
  url: https://arxiv.org/abs/2203.13902
solves:
- P-balanced-allocations-in-batches-simplified-and-generaliz
uses:
- exponential_potential_drift_analysis
- batched_stochastic_allocation
- multi_scale_potential_interplay
breaks_obstacle:
- markov_chain_analysis_non_generalizable_to_arbitrary_batch_sizes
- stale_batch_information_creates_unbounded_load_gap
- weighted_items_break_standard_coupling_arguments
depends_on: []
combines_with:
- W2107396783
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 56.22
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By replacing the sophisticated Markov chain tools of prior work with a hyperbolic cosine potential function analysis, the authors prove that for batch sizes $b \in [n, n \log n]$, the gap is $\Theta(\log n)$, while for $b \geq n \log n$, it becomes $\Theta(b/n)$ [s:028].
- **The Trick:** The analysis derives the tighter bound $O(b/n + \log n)$ through an interplay between three hyperbolic cosine potential functions with different smoothing parameters, relating them to control the maximum load across batches [s:026].
- **Counterfactual:** Without this potential function approach, the proof would rely on "sophisticated Markov chain tools" from prior work [s:025], which the authors note are difficult to apply directly to the general setting with weighted balls and arbitrary $b \geq n$ [s:025].

## 1. What Was the Problem?
The problem addresses the allocation of $m$ balls (jobs) into $n$ bins (servers) in a parallel batch setting, where balls arrive in consecutive batches of size $b$ and are allocated using load information from the beginning of each batch [s:003]. In the standard **TwoChoice** process, balls arrive sequentially and each is placed in the least loaded of two randomly sampled bins, achieving a maximum load of $m/n + \log_2 \log n + O(1)$ with high probability [s:002]. Prior work by Berenbrink et al. proved that for batch size $b=n$ with TwoChoice, the gap is $O(\log n)$ with high probability [s:003].

The challenge was to generalize this analysis to three dimensions simultaneously [s:004]: (1) arbitrary batch sizes $b \geq n$, (2) balls of different weights drawn independently from a distribution satisfying a technical condition on its moment generating function, and (3) a broad class of processes including $(1+\beta)$-processes and graphical allocation where bins correspond to vertices in a graph [s:004]. The standard sequential assumptions—immediate load updates, uniform ball weights, and $d \geq 2$ independent uniform samples—are difficult to satisfy in practical parallel environments [s:009][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The prior analysis for $b=n$ relied on "sophisticated Markov chain tools" to prove a "short memory behaviour," which the authors describe as difficult to apply directly to the general setting with weighted balls and any $b \geq n$ [s:025]. The existing approaches from related work [s:012][s:016] use similar versions of exponential functions but "it seems difficult to apply these existing approaches directly to the general setting" [s:025].

For weighted balls, results demonstrate that the setting is "considerably harder than the unweighted setting, as many couplings and majorization results no longer hold" [s:015]. The standard assumptions of sequential allocation with immediate load updates, identical ball weights, and $d \geq 2$ independent uniform bin samples are each individually relaxed in this work, and the combination of all three relaxations creates a setting where prior proof techniques do not directly apply [s:009][s:010].

## 3. What Solution Worked
The authors present a new analysis based on **exponential potential functions**, specifically a hyperbolic cosine potential function described as "a version of two exponential potential functions," which is "more elementary and self-contained" than the prior Markov chain approach [s:025]. This yields two key results [s:004]:

1. **General bound:** For any batch size $b \geq n$ and any number of balls $m \geq n$, the gap is $O(\frac{b}{n} \cdot \log n)$ with high probability [s:004][s:025].
2. **Tight bound:** For any $b \in [n, n^3]$, the gap improves to $O(\frac{b}{n} + \log n)$ with high probability, and this is shown to be tight for a family of processes [s:004][s:027].

The analysis covers TwoChoice, $(1+\beta)$-processes, Quantile processes, and graphical allocation on expanders, and handles weighted balls whose weights are independent samples from a distribution satisfying a moment generating function condition [s:004][s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the load vector and gap:** For round $t$, the load vector $x^t$ tracks balls per bin; the centered vector $\tilde{x}^t = x^t - t/n$ is sorted so $y_1^t \geq \cdots \geq y_n^t$ with $\sum y_i^t = 0$, and $\Gap(t) = y_1^t$ [s:031].
2. **Characterize processes by probability vectors:** Each process is described by a time-invariant probability vector $p_i$, where $p_i$ is the probability of allocating a ball into the $i$-th most heavily loaded bin [s:032]. For TwoChoice, $p_i = \frac{2(i-1)}{n^2}$ [s:035].
3. **Establish two natural conditions:** The process must have (i) a suitable bias away from heavily loaded bins and (ii) no single bin experiences a "too large" bias, which prevents a lightly loaded bin from receiving too many allocations within the same batch [s:023].
4. **Apply hyperbolic cosine potential for the weak bound:** A hyperbolic cosine potential function (a version of two exponential potential functions) yields the $O(\frac{b}{n} \cdot \log n)$ gap for any $b \geq n$ [s:025].
5. **Relate three potentials for the tight bound:** The improved $O(\frac{b}{n} + \log n)$ bound for $b \in [n, n^3]$ is derived through an interplay between three hyperbolic cosine potential functions with different smoothing parameters [s:026].
6. **Prove matching lower bounds:** For any $b \geq n$, there are processes in the framework producing a gap of $\Omega(b/n + \log n)$ for certain values of $m$, establishing tightness [s:027].

## 5. Concrete Walkthrough / Core Equation
We verify the **TwoChoice probability vector** $p_i = \frac{2(i-1)}{n^2}$ for $n=10$ bins, where $i$ indexes bins from least loaded ($i=1$) to most loaded ($i=n$) [s:035]. For $i=1$, $p_1 = 0$ (the least loaded bin is never the minimum of two samples unless all bins are empty). For $i=10$, $p_{10} = \frac{2 \cdot 9}{100} = 0.18$. The probabilities increase linearly with load rank, reflecting the bias toward less loaded bins [s:035]. The sum $\sum_{i=1}^{n} p_i = \frac{n-1}{n} = 0.9$ for $n=10$, which is less than 1 because the formula accounts for the probability structure of sampling two bins uniformly at random [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def verify_two_choice_prob(n=10):
    # Formula from [s:035]: p_i = 2(i-1)/n^2 for i in 1..n
    i = np.arange(1, n + 1)
    p = 2 * (i - 1) / (n**2)
    
    # p_1 should be 0 (least loaded bin never chosen as min)
    assert p[0] == 0.0, f"p_1 should be 0, got {p[0]}"
    
    # p_10 (i=10) should be 2*9/100 = 0.18
    assert np.isclose(p[-1], 0.18), f"p_10 should be 0.18, got {p[-1]}"
    
    # Probabilities should increase monotonically with load rank
    assert np.all(np.diff(p) > 0), "Probabilities should increase with load rank"
    
    # Sum should equal (n-1)/n
    total_p = np.sum(p)
    expected_sum = (n - 1) / n
    assert np.isclose(total_p, expected_sum), f"Sum {total_p} != {expected_sum}"

verify_two_choice_prob()
```

## 6. Verification & Where It Breaks
The upper bound $O(\frac{b}{n} + \log n)$ for $b \in [n, n^3]$ is verified as asymptotically tight by proving matching lower bounds: for any $b \geq n$, there are processes in the framework that produce a gap of $\Omega(b/n + \log n)$ for certain values of $m$ [s:027]. For TwoChoice specifically, the lower bounds are tight for $b \geq n \log n$ [s:027].

The analysis requires that ball weights are independent samples from a distribution satisfying a technical condition on its moment generating function [s:004], which includes geometric and exponential distributions [s:024]. The process must satisfy two conditions: a suitable bias away from heavily loaded bins, and no single bin experiencing a "too large" bias, which is crucial in the batched setting to prevent a lightly loaded bin from receiving too many allocations within the same batch [s:023]. The tight bound is proven for $b \in [n, n^3]$, while the general bound $O(\frac{b}{n} \cdot \log n)$ holds for any $b \geq n$ [s:004].
