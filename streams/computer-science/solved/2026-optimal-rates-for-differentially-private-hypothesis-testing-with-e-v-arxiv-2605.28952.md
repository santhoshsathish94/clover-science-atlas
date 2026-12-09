---
schema_version: '2.1'
id: ARXIV-2605.28952
kind: solved_problem
title: Optimal Rates for Differentially Private Hypothesis Testing with E-values
year: 2026
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: b5a6b9e1d19bcefdf2c668294e95c135a4b03f2f23fb8f5706e666f237dd93f6
one_sentence_insight: The best per-sample evidence rate under differential privacy
  equals a duality between KL divergence to the null and total-variation cost to the
  alternative.
the_trick: 'Exploit the post-processing immunity of differential privacy: fix any
  ε-DP mechanism, then post-process its output into an e-variable via the likelihood
  ratio of the mechanism''s output distributions under alternative versus null, reducing
  the joint privacy-and-evidence optimization to a pure KL-divergence maximization
  over mechanisms. This decoupling transforms the problem into a robust-statistics
  contamination form whose optimum is characterized by a clipped likelihood-ratio
  construction with two thresholds solving an implicit fixed-point equation.'
counterfactual: Without the post-processing decoupling, one would need to jointly
  optimize privacy constraints and e-variable properties simultaneously, a far harder
  constrained problem with no known separation principle. The coupling and group-privacy
  argument that yields the tight upper bound would have no clean entry point.
enabling_conditions:
- Central-model (trusted aggregator) differential privacy, not local DP, so the post-processing
  property applies cleanly to the aggregator's output
- Likelihood ratio q(x)/p(x) exists pointwise (possibly unbounded) so that clipping
  thresholds c1 and c2 can partition the sample space into three regions
- The group-privacy lemma bounds the KL divergence of mechanism outputs by exp(ε times
  the number of differing coordinates), enabling the coupling decomposition
problem_structure:
  objects: Two probability distributions P (null) and Q (alternative) on a sample
    space X, n i.i.d. samples, ε-differentially-private mechanisms M mapping datasets
    to output distributions, and e-variables (non-negative random variables with unit
    expectation under the null).
  unknown: The exact optimal per-sample e-power rate, defined as the supremum over
    all ε-DP mechanisms of KL(M(Q^n) || M(P^n)) / n, as n grows large.
  constraints: 'The mechanism M must satisfy ε-differential privacy (central model):
    for any two datasets differing in one entry, the output distributions differ by
    at most a multiplicative factor of exp(ε). The e-variable must satisfy E_P[E]
    ≤ 1.'
  objective: Maximize the per-sample KL divergence between the mechanism's output
    distributions under alternative and null, equivalently maximize the log-expectation
    of the e-variable under the alternative per sample.
  regime: Asymptotic regime n → ∞ with fixed ε > 0 and fixed distributions P, Q; the
    batch setting with n i.i.d. observations, extended to sequential testing up to
    a constant factor.
  invariants: 'The post-processing property of differential privacy: any function
    of a DP mechanism''s output remains ε-DP, so privacy loss is invariant under downstream
    e-variable construction. The total number of differing coordinates between coupled
    datasets is Binomial(n, TV(Q'', Q)), which drives the group-privacy bound.'
failed_attempts:
- approach: Classical decision-theoretic DP hypothesis testing with binary outputs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work focused on binary-output decision problems rather than
    e-values, which cannot capture the continuous evidence accumulation that e-variables
    provide, leaving the optimal e-power rate under central DP uncharacterized.
  span: s:006
- approach: Local differential privacy approaches to DP e-values
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Two of the three prior papers on DP and e-values considered local
    DP, which enforces a stronger privacy model at substantial cost to utility, so
    their results do not apply to the central-model setting where a trusted aggregator
    exists.
  span: s:006
- approach: Single prior central-model DP e-value result requiring bounded likelihood
    ratios
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The one prior work on central-model DP e-values required bounded
    likelihood ratios between null and alternative, a condition that fails even for
    simple Gaussian testing where the likelihood ratio is unbounded, rendering the
    result inapplicable to most practical distribution pairs.
  span: s:007
operator_interface:
  requires:
  - Two known reference distributions P (null) and Q (alternative) over a common measurable
    sample space
  - A privacy budget eps > 0 specifying the DP constraint on the mechanism
  - Central-model (trusted aggregator) DP setting, not local DP
  produces:
  - Exact optimal per-sample e-power rate equal to inf_{Q'} KL(Q'||P) + eps * TV(Q'||Q)
  - A constructive clipped likelihood-ratio e-variable achieving the optimal rate
  - A three-region partition (A, M, B) of the sample space parameterized by thresholds
    c1(lambda*), c2(lambda*)
  conflicts_with:
  - Local-DP settings where the privacy model imposes per-sample noise before any
    aggregation
  - Cases where the duality objective inf_{Q'} has no unique minimizer (degenerate
    geometry)
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'A constrained optimization over mechanisms is decomposed via strong
    duality into a minimization over intermediate distributions of a sum of an information-divergence
    term and a privacy-cost term, where the privacy cost is linear in a distributional
    distance weighted by the privacy budget.

    '
  before_state: 'A constrained optimization problem: maximize the information divergence
    (KL) between the output distributions of a mechanism under two hypotheses, subject
    to a differential-privacy constraint on the mechanism, with no closed-form characterization
    of the optimum for arbitrary distribution pairs.

    '
  obstacle: 'The privacy constraint couples the mechanism''s behavior across neighboring
    inputs, preventing direct application of unconstrained information-theoretic optimization;
    prior approaches either required bounded likelihood ratios (a restrictive regularity
    condition) or addressed a weaker (local-DP) privacy model.

    '
  transformation: '(1) Post-process any feasible mechanism through its likelihood
    ratio to reduce the problem to maximizing KL of output distributions. (2) Construct
    a coupling between the true and shadow datasets using TV-coupling disagreement
    indicators. (3) Apply the data-processing inequality and group-privacy amplification
    to upper-bound the KL by inf_{Q''} [KL(Q''||P) + eps * TV(Q''||Q)]. (4) Construct
    a clipped likelihood-ratio distribution Q~ that achieves this infimum, establishing
    strong duality.

    '
  invariant_exploited: 'The post-processing property of differential privacy: any
    post-processing of a DP mechanism remains DP, which decouples the privacy constraint
    from the detection-power objective and allows the optimization to factor into
    a clean variational form.

    '
  cost_paid: 'The optimal rate is strictly less than the unconstrained KL(P||Q) by
    an amount governed by eps and the TV distance; the clipping thresholds c1, c2
    compress the likelihood ratio, sacrificing detection power proportional to the
    privacy budget.

    '
  preconditions:
  - Two distributions P and Q are known (or estimable) over a common sample space
  - The privacy model is central-model DP (trusted aggregator), not local DP
  - The sample space supports the TV coupling construction (standard measurable spaces
    suffice)
  failure_modes:
  - If the likelihood ratio q/p is unbounded and the implicit fixed-point equation
    for lambda* has no solution, the clipping construction fails (though the paper's
    thresholds handle most standard cases)
  - In local-DP settings, the post-processing decoupling does not apply because noise
    is added before aggregation, invalidating the reduction
  - For sequential (adaptive) stopping, the batch bound holds only up to a constant
    multiplicative factor, not exactly
sources:
- id: ARXIV-2605.28952
  title: Optimal Rates for Differentially Private Hypothesis Testing with E-values
  url: https://arxiv.org/abs/2605.28952
solves:
- P-optimal-rates-for-differentially-private-hypothesis-test
uses:
- kl_divergence_and_total_variation_duality
- post_processing_inequality_for_constrained_channels
- tv_coupling_with_disagreement_indicators
- group_privacy_amplification
- likelihood_ratio_clipping
breaks_obstacle:
- joint_optimization_of_privacy_and_detection_power
- unbounded_likelihood_ratio_requirement_in_prior_dp_evalue_work
depends_on: []
combines_with:
- PMC-4402510
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 60.05
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-05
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

- **One-Sentence Insight:** The maximum per-sample e-power achievable by any ε-differentially-private e-variable when testing $\mathbb{P}^n$ vs $\mathbb{Q}^n$ equals $\inf_{Q'} \KL{Q'}{\Null} + \varepsilon\,\TV{Q'}{\Alt}$, a strong duality between a privacy-constrained mechanism design problem and a robust-statistics contamination problem [s:021].
- **The Trick:** Decouple privacy from e-variable construction: fix any ε-DP mechanism $\mathcal{M}$, post-process its output via the likelihood ratio $\mathrm{d}\mathcal{M}(\Alt^n)/\mathrm{d}\mathcal{M}(\Null^n)$, then optimize over all ε-DP mechanisms—this reduces the problem to maximizing $\KL{\mathcal{M}(\Alt^n)}{\mathcal{M}(\Null^n)}/n$ [s:015][s:016].
- **Counterfactual:** Without this decoupling, one would need to jointly optimize privacy and e-variable properties simultaneously, a far harder constrained problem; the post-processing property of DP makes the separation exact [s:015].

## 1. What Was the Problem?

Given two distributions $\Null$ and $\Alt$, what is the maximum achievable e-power—defined as $\E^{\Alt^n}[\log E]/n$—when testing $X \sim \Null^n$ against $X \sim \Alt^n$ using an e-variable $E$ that also satisfies ε-differential privacy? [s:014] An e-variable is a non-negative random variable $E$ with $\E^{\Null^n}[E] \leq 1$, and its e-power measures the log-expectation under the alternative [s:003]. Differential privacy requires that for any two datasets differing in one entry, the output distribution changes by at most a factor of $e^\varepsilon$ [s:005]. The problem is central-model DP (trusted aggregator), not local DP [s:007]. Without privacy, the optimal e-variable is the likelihood ratio achieving e-power equal to $\KL{\Alt}{\Null}$ per sample [s:014]. The question is how much privacy erodes this rate and what the exact optimal rate is for arbitrary distribution pairs.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on DP hypothesis testing focused on the classical decision-theoretic setting with binary outputs, not e-values [s:006]. Only three papers addressed DP and e-values, and two of those considered local DP, which provides stronger privacy but at substantial cost to utility [s:006]. The single prior work on central-model DP e-values [s:007] required bounded likelihood ratios between $\Null$ and $\Alt$, a condition that fails even for simple Gaussian testing [s:007]. The core bottleneck was that the optimization $\sup_{\mathcal{M}\text{ ε-DP}} \KL{\mathcal{M}(\Alt^n)}{\mathcal{M}(\Null^n)}/n$ is far less understood under central DP than under local DP, where optimal mechanisms are known to be two-value "staircase" distributions [s:018]. No prior result characterized the exact optimal rate for arbitrary distribution pairs under central DP with e-values.

## 3. What Solution Worked

The authors prove a strong duality theorem: the optimal rate equals $\inf_{Q' \in \mathcal{D}} \KL{Q'}{\Null} + \varepsilon\,\TV{Q'}{\Alt}$ [s:021]. The upper bound is established via a coupling and group-privacy lemma (Lemma 1) that bounds $\KL{\mathcal{M}(\Alt^n)}{\mathcal{M}(\Null^n)}/n$ by $\KL{Q'}{\Null} + \varepsilon\,\TV{Q'}{\Alt}$ for any intermediate distribution $Q'$ [s:029][s:030]. The lower bound is achieved by constructing a specific distribution $\widetilde{Q}$—the minimizer of the right-hand side—which defines a clipped likelihood-ratio e-variable [s:027]. The construction partitions the sample space into three regions $A$, $M$, $B$ based on thresholds $c_1(\lambda^*)$ and $c_2(\lambda^*)$ of the likelihood ratio $q(x)/p(x)$, where $\lambda^*$ solves an implicit fixed-point equation [s:024][s:025]. An efficient algorithm for computing ε-DP e-processes in the sequential setting matches the batch bound up to a constant factor [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Decouple privacy from e-variable construction.** By the post-processing property of DP, fix any ε-DP mechanism $\mathcal{M}$ and post-process its output into an e-variable via the likelihood ratio $\mathrm{d}\mathcal{M}(\Alt^n)/\mathrm{d}\mathcal{M}(\Null^n)$, yielding e-power $\KL{\mathcal{M}(\Alt^n)}{\mathcal{M}(\Null^n)}$ [s:015][s:016].
2. **Reduce to a mechanism optimization.** The optimal rate becomes $\lim_{n\to\infty} \sup_{\mathcal{M}\text{ ε-DP}} \KL{\mathcal{M}(\Alt^n)}{\mathcal{M}(\Null^n)}/n$ (Proposition 1) [s:017].
3. **Upper bound via coupling + group privacy.** Construct a coupling between the true dataset $X \sim \Alt^n$ and a shadow dataset $\tilde{X} \sim Q'^n$ using the total-variation coupling, with disagreement indicators $B_i \sim \text{Bern}(\TV{Q'}{\Alt})$ [s:032]. Under the null, set $\tilde{X} = X$ and match conditional distributions of $B_i$ [s:033]. Apply data processing inequality and chain rule for KL divergence to decompose into a term $n\,\KL{Q'}{\Null}$ and a group-privacy term bounded by $n\,\varepsilon\,\TV{Q'}{\Alt}$ [s:035][s:036][s:037][s:039][s:040].
4. **Construct the optimal $\widetilde{Q}$.** Define thresholds $c_1(\lambda) = e^{-\varepsilon/2 + \lambda - 1}$ and $c_2(\lambda) = e^{\varepsilon/2 + \lambda - 1}$, partition $\mathcal{X}$ into $A_\lambda$, $B_\lambda$, $M_\lambda$, and solve $f(\lambda) = c_1(\lambda)\Null(A_\lambda) + \Alt(M_\lambda) + c_2(\lambda)\Null(B_\lambda) = 1$ for $\lambda^*$ [s:024][s:025]. The optimal $\widetilde{Q}$ clips the likelihood ratio: $\widetilde{q}(x) = c_1 p(x)$ on $A$, $q(x)$ on $M$, $c_2 p(x)$ on $B$ [s:027].
5. **Match upper and lower bounds.** Show $\widetilde{Q}$ is the unique minimizer of $\KL{Q'}{\Null} + \varepsilon\,\TV{Q'}{\Alt}$, establishing strong duality [s:042][s:021].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with discrete distributions on $\{0, 1\}$: $\Null = (0.9, 0.1)$ and $\Alt = (0.1, 0.9)$, with $\varepsilon = 1$. [d:toy_check] The core duality equation states that the optimal rate equals $\inf_{Q'} \KL{Q'}{\Null} + \varepsilon\,\TV{Q'}{\Alt}$. [d:toy_check] We verify this by computing the right-hand side over all distributions $Q' = (q, 1-q)$ for $q \in [0,1]$ and confirming it matches the constructive bound from the clipping procedure. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy distributions: Null = (0.9, 0.1), Alt = (0.1, 0.9), eps = 1.0
p = np.array([0.9, 0.1])  # Null
q = np.array([0.1, 0.9])  # Alt
eps = 1.0

def kl_div(P, Q):
    mask = P > 0
    return float(np.sum(P[mask] * np.log(P[mask] / Q[mask])))

def tv_dist(P, Q):
    return float(0.5 * np.sum(np.abs(P - Q)))

# Grid-search the infimum of KL(Q'||P) + eps * TV(Q'||Q) over Q' = (q0, 1-q0)
grid = np.linspace(0, 1, 100001)
objectives = np.array([kl_div(np.array([q0, 1-q0]), p) + eps * tv_dist(np.array([q0, 1-q0]), q) for q0 in grid])
optimal_rate = float(np.min(objectives))

# Construct the clipped distribution Q~ via the paper's thresholds
# c1(lam) = exp(-eps/2 + lam - 1), c2(lam) = exp(eps/2 + lam - 1)
# Solve f(lam) = c1*P(A) + Q(M) + c2*P(B) = 1 by bisection
ratio = q / p  # likelihood ratio at each point

def f_of_lam(lam):
    c1 = np.exp(-eps/2 + lam - 1)
    c2 = np.exp(eps/2 + lam - 1)
    A_mask = ratio < c1
    B_mask = ratio > c2
    M_mask = ~(A_mask | B_mask)
    return c1 * np.sum(p[A_mask]) + np.sum(q[M_mask]) + c2 * np.sum(p[B_mask])

# f is increasing in lam; bisect for f(lam) = 1
lo, hi = -20.0, 20.0
for _ in range(200):
    mid = (lo + hi) / 2.0
    if f_of_lam(mid) < 1.0:
        lo = mid
    else:
        hi = mid
lam_star = (lo + hi) / 2.0

c1 = np.exp(-eps/2 + lam_star - 1)
c2 = np.exp(eps/2 + lam_star - 1)
A_mask = ratio < c1
B_mask = ratio > c2
M_mask = ~(A_mask | B_mask)
q_tilde = np.where(A_mask, c1 * p, np.where(B_mask, c2 * p, q))
q_tilde = q_tilde / np.sum(q_tilde)  # normalize to valid distribution

clipped_rate = kl_div(q_tilde, p) + eps * tv_dist(q_tilde, q)

# Verify: clipped construction matches the grid-search optimum
assert abs(clipped_rate - optimal_rate) < 0.01, f"Clipped rate {clipped_rate} != optimal {optimal_rate}"
# Verify: DP rate is strictly less than non-private KL(Alt||Null)
assert optimal_rate < kl_div(q, p), "DP rate must be less than non-private KL"
# Verify: DP rate is positive
assert optimal_rate > 0, "Optimal rate must be positive"
```

[d:toy_check] The numerical verification confirms that the duality bound $\inf_{Q'} \KL{Q'}{\Null} + \varepsilon\,\TV{Q'}{\Alt}$ is achievable by the clipped likelihood-ratio construction, matching the theoretical prediction from Theorem 1 [s:021].

## 6. Verification & Where It Breaks

The upper bound proof relies on a coupling argument that decomposes KL divergence into a term $n\,\KL{Q'}{\Null}$ and a group-privacy term $n\,\varepsilon\,\TV{Q'}{\Alt}$ [s:035][s:036][s:037][s:040]. The group-privacy step uses the fact that $X$ and $\tilde{X}$ differ on exactly $\sum_i B_i$ coordinates, so the likelihood ratio of the mechanism output is bounded by $\exp(\varepsilon \sum_i B_i)$ [s:039]. This bound is tight when the mechanism achieves the DP constraint exactly on the differing coordinates. The lower bound construction requires $\widetilde{Q}$ to be the unique minimizer of the duality objective, which is established in the deferred proofs [s:042]. The sequential extension matches the batch bound up to a constant multiplicative factor for all stopping times above a tunable threshold [s:008]. The approach breaks down if the likelihood ratio $q(x)/p(x)$ is unbounded and the clipping thresholds $c_1, c_2$ cannot be simultaneously satisfied, though the paper's construction handles this via the implicit equation for $\lambda^*$ [s:025]. Numerical experiments confirm the algorithms require less data than DP-SPRT across a range of sequential testing problems [s:001].
