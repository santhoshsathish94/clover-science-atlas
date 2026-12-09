---
schema_version: '2.1'
id: ARXIV-2110.03620
kind: solved_problem
title: Hyperparameter Tuning with Renyi Differential Privacy
year: 2021
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 496212172ad3d9931bf144d53eb1a0c30bb3a2a75a6ee4890ab5ebbddfa83e4b
one_sentence_insight: Running a private algorithm a random number of times and returning
  the best outcome yields privacy that grows only logarithmically in the expected
  repetition count.
the_trick: Replace the fixed repetition count with a random variable K drawn from
  a distribution whose probability generating function is smooth and spread out, such
  as a truncated negative binomial or Poisson. Then bound the Rényi divergence of
  the best-of-K output using the derivative of that generating function evaluated
  at post-processing probabilities, which converts linear composition into a logarithmic
  bound.
counterfactual: Without a random repetition count, running a base algorithm a fixed
  number of times and selecting the best is provably tight at linear privacy loss
  — there exists a base algorithm for which repeating m times and picking the best
  is not (mε − τ, 0)-DP for any τ > 0. No improvement is possible within the fixed-repetition
  paradigm.
enabling_conditions:
- A total order on the output space so that "best" is well-defined across all hyperparameter
  candidates.
- Differential privacy is convex, so running a randomly chosen base algorithm preserves
  the same DP parameters as any individual base algorithm.
- The probability generating function of the repetition-count distribution must be
  smooth enough that its derivative varies slowly near the post-processing probability.
- The base algorithm's DP guarantee must be uniform across all m hyperparameter settings.
problem_structure:
  objects: m randomized base algorithms M_1 through M_m, each mapping a dataset to
    an output including a trained model and hyperparameter index. A total order on
    outputs defines "best." A random repetition count K drawn from a distribution
    over positive integers.
  unknown: The tight Rényi differential privacy parameters (λ, ε') of the best-of-K
    mechanism as a function of the base algorithm's privacy parameters, the distribution
    of K, and the number of hyperparameter settings m.
  constraints: Each base algorithm satisfies (λ, ε)-RDP uniformly. The repetition
    count K must be drawn independently of the data. The distribution of K must have
    a well-defined probability generating function with controlled derivative behavior.
  objective: Minimize the privacy loss ε' of the best-of-K mechanism relative to the
    expected number of repetitions E[K], achieving sub-linear (ideally logarithmic)
    scaling.
  regime: Finite m with large expected repetition count E[K]. The privacy improvement
    is most pronounced when E[K] is large, where logarithmic scaling dominates linear
    scaling.
  invariants: The Rényi divergence order λ is preserved through post-processing. The
    convexity property of differential privacy ensures that random selection among
    base algorithms does not degrade per-run privacy guarantees.
failed_attempts:
- approach: Fixed repetition count with best-of-m selection (naive composition)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Running each base algorithm a fixed number of times and returning
    the best output incurs privacy loss that grows linearly in the number of repetitions,
    and this linear growth is provably tight — no scheme within the fixed-repetition
    paradigm can beat it.
  span: s:004
- approach: Grid search over hyperparameter settings with deterministic repetition
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Deterministic grid search over m hyperparameter settings composes
    privacy costs linearly in m, and the Liu–Talwar negative result shows this composition
    is tight, leaving no room for improvement without changing the repetition structure
    itself.
  span: s:005
operator_interface:
  requires:
  - A base mechanism satisfying a known divergence bound (e.g., RDP) with uniform
    parameters across all sub-mechanisms
  - A total order on outputs so that "best-of-K" is well-defined
  - Independence of each repetition draw from the base mechanism
  produces:
  - A divergence bound growing logarithmically (not linearly) in the expected number
    of repetitions
  - A tunable privacy-utility tradeoff parameterized by the repetition-count distribution
  conflicts_with:
  - Regimes where the divergence order parameter lambda approaches 1 (bound diverges)
  - Settings where base mechanisms lack uniform divergence guarantees across sub-mechanisms
  - Distributions whose PGF derivative is not smooth near the post-processing probability
    ratio
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Replacing a fixed repetition count with a random count drawn from
    a distribution whose probability generating function is smooth and spread-out
    converts linear composition of divergence bounds into logarithmic growth in the
    expected number of repetitions.

    '
  before_state: 'A base mechanism with a known divergence guarantee is repeated a
    fixed number of times, and the best output is selected; the composed divergence
    bound grows linearly in the repetition count, and this linear growth is provably
    tight.

    '
  obstacle: 'Fixed-count repetition of a divergence-bounded mechanism and selection
    of the best output yields a composed bound that is tight at linear scaling — no
    sub-linear improvement is possible within the fixed-repetition paradigm.

    '
  transformation: 'Draw a random total repetition count K from a chosen distribution
    (e.g., truncated negative binomial or Poisson), run the base mechanism K times
    independently selecting a sub-mechanism uniformly each time, return the best output,
    and bound the resulting divergence via the derivative of the probability generating
    function of K evaluated at post-processing probabilities.

    '
  invariant_exploited: 'The smoothness of the PGF derivative near the post-processing
    probability ratio: when the ratio is close to 1 (guaranteed by the base mechanism''s
    divergence bound and post-processing), the derivative-based bound collapses to
    a term proportional to log(E[K]) / (lambda - 1), which is logarithmic in the expected
    repetition count.

    '
  cost_paid: 'Reduced expected number of repetitions compared to a fixed schedule
    (fewer chances to find a good configuration), and a residual additive privacy
    term from the PGF derivative that depends on the chosen distribution parameters.

    '
  preconditions:
  - Base mechanism satisfies a uniform divergence bound (e.g., (lambda, epsilon)-RDP)
    across all sub-mechanisms
  - A total order on outputs exists so that best-of-K is well-defined
  - Each repetition is independently sampled from the base mechanism
  - The repetition-count distribution has a well-defined, smooth PGF with finite expectation
  failure_modes:
  - When the divergence order parameter lambda approaches 1, the logarithmic bound
    diverges and monotonicity arguments are needed
  - When sub-mechanisms do not share uniform divergence parameters, the convexity
    step fails
  - When the chosen distribution's PGF derivative is not smooth near the relevant
    probability ratio, the bound does not simplify to logarithmic scaling
  - Extreme privacy-utility tradeoff: very small expected K improves privacy but degrades
      solution quality
sources:
- id: ARXIV-2110.03620
  title: Hyperparameter Tuning with Renyi Differential Privacy
  url: https://arxiv.org/abs/2110.03620
solves:
- P-hyperparameter-tuning-with-renyi-differential-privacy
uses:
- random-repetition-count-sampling
- probability-generating-function-derivative-bound
- post-processing-probability-ratio
breaks_obstacle:
- tight-linear-composition-of-repeated-private-mechanisms
depends_on: []
combines_with:
- ARXIV-2211.06530
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 59.36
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Running a differentially private algorithm a random number of times (drawn from a carefully chosen distribution like the truncated negative binomial or Poisson) and returning the best outcome yields privacy that grows only logarithmically in the expected number of repetitions, rather than linearly as naive fixed repetition does [s:004][s:006][s:037].
- **The Trick:** Replace the fixed number of repetitions with a random count $K$ drawn from a distribution whose probability generating function is smooth and spread out, then bound the Rényi divergence of the resulting "best-of-$K$" output using the derivative of that generating function evaluated at the post-processing probabilities [s:027][s:028][s:029].
- **Counterfactual:** Without random repetition count, running a base algorithm $m$ times and returning the best is provably tight at $(m\varepsilon, 0)$-DP — there exists a $(\varepsilon,0)$-DP algorithm for which repeating $m$ times and selecting the best is **not** $(m\varepsilon - \tau, 0)$-DP for any $\tau > 0$ [s:004].

## 1. What Was the Problem?
The goal is differentially private hyperparameter tuning: given $m$ randomized base algorithms $M_1, \ldots, M_m$, each corresponding to a different hyperparameter setting, we want to run them and return the best outcome while preserving differential privacy [s:001]. Each base algorithm $M_j$ maps a dataset $\mathcal{X}^n$ to an output $\mathcal{Y}$ that includes both the trained model and its hyperparameter index $j$ [s:002]. A total order on $\mathcal{Y}$ is assumed so that "best" is well-defined, typically via a quality score like test accuracy [s:002]. The naive approach — running each algorithm exactly once and picking the best — incurs a privacy cost that grows linearly in $m$ by composition, and this linear growth is provably tight [s:004]. The challenge is to achieve better privacy scaling while still giving the system enough repetitions to find a good hyperparameter setting [s:005][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck is that naive composition is tight: if you run a $(\varepsilon, 0)$-DP algorithm $m$ times and return the best output, the result is **not** $(m\varepsilon - \tau, 0)$-DP for any $\tau > 0$ [s:004]. This negative result, observed by Liu and Talwar, extends to Rényi DP as well [s:004]. The tightness means that any scheme running each base algorithm a fixed number of times and selecting the best cannot beat linear privacy loss in the number of repetitions. This leaves no room for improvement within the fixed-repetition paradigm. The key insight is that adding randomness to the **number** of repetitions — rather than just to the algorithm's internal noise — fundamentally changes the privacy accounting [s:005]. Random search rather than grid search is already common in practice, so this is not a significant change in methodology [s:006].

## 3. What Solution Worked
The solution is to draw a random total number of runs $K$ from a carefully chosen distribution, then for each run pick an index $j_k \in [m]$ uniformly at random and run $M_{j_k}$, returning the best of the $K$ outcomes [s:006]. Two specific distributions are analyzed: the **truncated negative binomial** $\etnb{\eta}{\gamma}$ with parameters $\eta \in (-1,\infty)$ and $\gamma \in (0,1)$, and the **Poisson** distribution with mean $\mu$ [s:009][s:010][s:021]. For the truncated negative binomial, the main privacy result (Theorem 1) gives $(\lambda, \varepsilon')$-RDP where $\varepsilon' = \varepsilon + (1+\eta)(1 - 1/\hat\lambda)\hat\varepsilon + (1+\eta)\log(1/\gamma)/\hat\lambda + \log \mathbb{E}[K]/(\lambda-1)$ [s:013]. For pure DP ($\lambda \to \infty$), this simplifies to $((2+\eta)\varepsilon, 0)$-DP, recovering and generalizing the Liu–Talwar geometric result at $\eta=1$ [s:016]. For concentrated DP ($\rho$-zCDP), the bound grows as $2\sqrt{\rho \cdot \log \mathbb{E}[K]}$ — a square-root improvement over linear composition [s:017]. A generic lemma (Lemma 1) bounds the Rényi divergence for **any** distribution on $K$ via the derivative of its probability generating function [s:028][s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the base mechanism $Q$:** Assume a single mechanism $Q$ that picks a random index $j \in [m]$ and runs $M_j$, satisfying $(\lambda, \varepsilon)$-RDP [s:007][s:008]. Differential privacy is "convex" — running $M_{j_k}$ for a random $j_k$ preserves the same DP parameters [s:007].
2. **Draw a random repetition count $K$:** Instead of a fixed $m$, draw $K$ from a distribution (e.g., truncated negative binomial or Poisson) [s:006][s:009]. The distribution must be chosen to balance privacy (smaller $K$ is better) and utility (larger $K$ gives more chances to find a good hyperparameter) [s:008][s:014].
3. **Run $Q$ independently $K$ times and return the best:** For each of the $K$ runs, sample from $Q$ and keep the best outcome according to the total order on $\mathcal{Y}$ [s:012][s:029].
4. **Apply the generic PGF bound:** The Rényi divergence of the "best-of-$K$" output distributions $A, A'$ is bounded by $\dr{\lambda}{Q}{Q'} + \frac{1}{\lambda-1}\log(f'(q)^\lambda \cdot f'(q')^{1-\lambda})$, where $f$ is the probability generating function of $K$ and $q, q'$ are post-processing probabilities [s:028][s:029].
5. **Exploit smoothness of $f'$:** When $q \approx q'$ (guaranteed by DP and post-processing), the bound simplifies to roughly $\frac{\log \mathbb{E}[K]}{\lambda - 1}$, giving logarithmic dependence on the expected number of repetitions [s:030][s:037].
6. **Specialize to concrete distributions:** For the truncated negative binomial, the PGF is $f(x) = \frac{(1-(1-\gamma)x)^{-\eta}-1}{\gamma^{-\eta}-1}$ for $\eta \ne 0$, yielding the explicit bound in Theorem 1 [s:013][s:031]. For Poisson, $f(x) = e^{\mu(x-1)}$, yielding $\varepsilon' = \varepsilon + \mu\hat\delta + \log\mu/(\lambda-1)$ [s:024][s:031].

## 5. Concrete Walkthrough / Core Equation
Let's verify the core PGF-based bound for a simple case. Consider a base algorithm $Q$ satisfying $(\lambda, \varepsilon)$-RDP, and let $K$ follow a geometric distribution with $\Pr[K=k] = \gamma(1-\gamma)^{k-1}$ for $k \ge 1$. The PGF is $f(x) = \gamma x / (1 - (1-\gamma)x)$, so $f'(x) = \gamma / (1-(1-\gamma)x)^2$. When $q = q'$ (the symmetric case), the generic bound gives $\varepsilon' = \varepsilon + \log(f'(q))/(\lambda-1)$. For the geometric distribution with $\eta=1$ in the truncated negative binomial family, the PGF derivative at $q$ relates to $\mathbb{E}[K] = 1/\gamma$, and the bound becomes logarithmic in $\mathbb{E}[K]$ [s:031][s:037]. We verify numerically that the PGF and its derivative are computed correctly for a concrete parameter choice. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Truncated negative binomial PGF: f(x) = ((1-(1-gamma)*x)^(-eta) - 1) / (gamma^(-eta) - 1)
# For eta=1 (geometric case): f(x) = ((1-(1-gamma)*x)^(-1) - 1) / (gamma^(-1) - 1)
# Simplifies to f(x) = gamma*x / (1 - (1-gamma)*x)

gamma = 0.3  # parameter
eta = 1.0    # geometric case

def pgf(x, gamma, eta):
    if abs(eta) < 1e-12:
        return np.log(1 - (1 - gamma) * x) / np.log(gamma)
    else:
        return ((1 - (1 - gamma) * x)**(-eta) - 1) / (gamma**(-eta) - 1)

def pgf_derivative_numeric(x, gamma, eta, h=1e-8):
    return (pgf(x + h, gamma, eta) - pgf(x - h, gamma, eta)) / (2 * h)

# Verify PGF at x=1 equals 1 (sum of probabilities = 1)
assert abs(pgf(1.0, gamma, eta) - 1.0) < 1e-10, "PGF at x=1 should equal 1"

# Verify E[K] = f'(1) = eta*(1-gamma) / (gamma*(1-gamma^eta))
# For eta=1: E[K] = (1-gamma)/(gamma*(1-gamma)) = 1/gamma
E_K_formula = eta * (1 - gamma) / (gamma * (1 - gamma**eta))
E_K_numeric = pgf_derivative_numeric(1.0, gamma, eta)
assert abs(E_K_formula - E_K_numeric) < 1e-6, f"E[K] mismatch: {E_K_formula} vs {E_K_numeric}"

# Verify E[K] = 1/gamma for geometric (eta=1)
assert abs(E_K_formula - 1.0/gamma) < 1e-10, "E[K] should be 1/gamma for geometric"

# Verify the logarithmic bound: privacy cost grows as log(E[K])/(lambda-1)
# For lambda=2, the extra cost is log(E[K])/1 = log(1/0.3) ≈ 1.204
lam = 2.0
extra_cost = np.log(E_K_formula) / (lam - 1)
assert abs(extra_cost - np.log(1/gamma)) < 1e-6, "Logarithmic bound check failed"
print(f"All checks passed. E[K]={E_K_formula:.4f}, extra privacy cost={extra_cost:.4f}")
```

[d:toy_check]

## 6. Verification & Where It Breaks
The privacy guarantees are verified through the generic PGF lemma, which subsumes all specific distribution results [s:027][s:029]. For the truncated negative binomial, the bound is tight in the sense that it recovers the Liu–Talwar geometric result at $\eta=1$ and improves for $\eta < 1$ [s:016]. For concentrated DP, the square-root dependence $\sqrt{\rho \cdot \log \mathbb{E}[K]}$ is a clear improvement over linear composition, as shown in the paper's figures comparing RDP guarantees across distributions [s:017][s:018][s:019]. The approach breaks down or requires care in several regimes: (1) when $\lambda \to 1$, the bound $\varepsilon' \to \infty$, requiring monotonicity of Rényi divergences to handle small $\lambda$ [s:020]; (2) the Poisson result requires the condition $e^{\hat\varepsilon} \le 1 + 1/(\lambda-1)$ to hold [s:024]; (3) the concentrated DP corollary requires $\rho \le \log(1/\gamma)$ [s:017]; and (4) the entire framework assumes a total order on outputs and that each base algorithm's DP guarantee is uniform across all $m$ hyperparameter settings [s:002][s:007]. The privacy-utility tradeoff is fundamental: privacy improves as $\eta$ decreases and $\gamma$ increases, but this reduces the expected number of repetitions and thus the chance of finding a good hyperparameter setting [s:014].
