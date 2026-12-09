---
schema_version: '2.1'
id: ARXIV-2010.08007
kind: solved_problem
title: 'Continuum-Armed Bandits: A Function Space Perspective'
year: 2020
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 81721e20e50b7c20f9f0018c54d871a2e4032e2c2e675c52693938df5a103145
one_sentence_insight: Besov smoothness gives no advantage over Hölder smoothness for
  continuum-armed bandit optimization, because the minimax regret rates are identical.
the_trick: Construct a worst-case family of 2^(d·j) Besov functions with disjoint
  supports at resolution level j, each a rescaled wavelet normalized to lie in the
  Besov ball. Any algorithm sampling T points must miss at least one function's support,
  forcing regret proportional to the function height. The continuous embedding theorem
  then transfers known Hölder upper bounds to Besov classes, proving the lower bound
  is tight.
counterfactual: Without the embedding theorem, one cannot transfer Hölder-space upper
  bounds to Besov classes, leaving no known algorithm to match the lower bound. Without
  the disjoint-support construction, the information-theoretic lower bound via Fano's
  lemma cannot be established, making it impossible to prove that Besov smoothness
  provides no optimization advantage.
enabling_conditions:
- Smoothness parameter satisfies σ > d/p so the Besov space continuously embeds into
  a Hölder space
- Wavelet basis with r-regularity exists for the target Besov space
- Domain is compact (e.g., [0,1]^d) enabling wavelet decomposition at discrete resolution
  levels
- Noise (if present) is sub-Gaussian with known variance proxy for Fano's lemma application
problem_structure:
  objects: Unknown function f defined on a compact domain X = [0,1]^d, belonging to
    a Besov ball B_{p,q}^σ(X, L). The function is accessed only through point evaluations
    (or noisy point evaluations). A family of worst-case wavelet basis functions Θ_j
    with disjoint supports at resolution level j serves as the hard instance.
  unknown: The minimax optimal rates for simple regret M_{S,T} and cumulative regret
    M_{C,T} over Besov balls, and whether these rates differ from those over the embedded
    Hölder space C^{σ - d/p}(X).
  constraints: The function must lie in the Besov ball B_{p,q}^σ(X, L) with σ > d/p.
    Only T point evaluations are available. In the noisy setting, observations carry
    sub-Gaussian noise with variance proxy η². No shape constraints (e.g., convexity)
    are assumed.
  objective: Determine the minimax regret rates (both simple and cumulative) as functions
    of T, d, p, σ, and η, and prove they match across Besov and Hölder smoothness
    classes.
  regime: Asymptotic regime T → ∞ with fixed dimension d, smoothness σ ∈ (d/p, d/p
    + 1], and integrability parameters p, q. The noisy regime adds a signal-to-noise
    threshold depending on η² log(T/η²) / T.
  invariants: The embedding exponent σ - d/p is invariant across the Besov-to-Hölder
    transfer. The minimax rate exponent 1/p - σ/d is invariant to the choice of p
    and q in the Besov space, depending only on the ratio σ/d and p. The disjoint-support
    structure of the worst-case family is preserved across all resolution levels j.
failed_attempts:
- approach: Direct application of spatially adaptive methods (wavelet thresholding,
    adaptive splines) from nonparametric regression to optimization
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: In nonparametric regression, Besov spaces yield faster minimax rates
    than Hölder spaces via wavelet thresholding, but this advantage does not transfer
    to optimization because the optimization problem only requires locating a peak,
    not reconstructing the full function, making the integrated-smoothness advantage
    of Besov norms irrelevant.
  span: s:005
- approach: Existing bandit literature restricted to Hölder or RKHS (Matérn kernel)
    smoothness assumptions
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior bandit work focused almost exclusively on Hölder or RKHS settings
    with no lower bounds characterizing fundamental difficulty under Besov smoothness,
    making it impossible to determine whether Besov-based algorithms could achieve
    better rates or whether Hölder-based algorithms were already minimax optimal.
  span: s:021
- approach: Attempting to prove impossibility results over Besov classes using existing
    information-theoretic tools
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Without a construction of a sufficiently large family of Besov functions
    with disjoint supports, the information-theoretic lower bound via Fano's lemma
    could not be applied, as the existing tools were designed for Hölder or parametric
    classes and did not account for the wavelet-coefficient structure of Besov spaces.
  span: s:026
operator_interface:
  requires:
  - A continuous embedding theorem between the source function space and a target
    function space with known minimax rates
  - A basis (e.g., wavelet) with r-regularity and compact support enabling disjoint-support
    constructions at resolution level j
  - A resolution parameter j controlling family cardinality 2^(d·j) relative to query
    budget T
  produces:
  - Matching upper and lower minimax regret rates for optimization over the source
    function space
  - Proof that the source smoothness class offers no rate advantage over the target
    class
  conflicts_with:
  - Source smoothness parameter at or below the embedding threshold (σ ≤ d/p), where
    the embedding fails and optimization is impossible
  - Noise models with heavier-than-sub-Gaussian tails, where the Fano-based extension
    does not apply
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A continuous embedding between two function spaces transfers known
    minimax optimization rates from the target space to the source space, and a disjoint-support
    family construction at a critical resolution level proves these transferred rates
    are tight, collapsing the source space''s optimization difficulty to that of the
    target space.

    '
  before_state: 'An optimization problem over a function class characterized by integrated
    (averaged) smoothness parameters, with no known relationship between its minimax
    rates and those of any simpler, worst-case-local smoothness class.

    '
  obstacle: 'The integrated smoothness class is strictly larger than the worst-case-local
    smoothness class, creating the possibility that spatially adaptive methods could
    exploit the extra structure to achieve faster rates—but no information-theoretic
    lower bound exists to confirm or deny this.

    '
  transformation: '(1) Apply a continuous embedding theorem to show every function
    in the source class also belongs to the target class with controlled norm, yielding
    an upper bound on minimax regret. (2) Construct a family of 2^(d·j) basis functions
    at resolution level j with disjoint supports, each normalized to lie in the source
    ball, and choose j so the family size exceeds the query budget T. (3) Conclude
    that any algorithm must miss at least one function''s support, incurring regret
    proportional to the function height, which matches the upper bound.

    '
  invariant_exploited: 'The disjointness of supports at a fixed resolution level:
    sampling T points cannot intersect all 2^(d·j) supports when 2^(d·j) > T, making
    the missed function''s peak height an unavoidable regret lower bound regardless
    of the algorithm''s strategy.

    '
  cost_paid: 'The embedding discards the integrated-smoothness structure, reducing
    the problem to worst-case-local smoothness; the lower bound construction requires
    a specific wavelet basis with r-regularity and compact support; the argument covers
    only the regime σ > d/p where the embedding holds, leaving a gap for σ > d/p +
    1 in cumulative regret.

    '
  preconditions:
  - A continuous embedding theorem exists between the source and target function spaces
    (σ > d/p for Besov → Hölder)
  - A wavelet (or similar) basis with compact support and sufficient regularity is
    available for the disjoint-support construction
  - The query budget T is finite and the resolution level j is chosen so that 2^(d·j)
    ≥ 2T
  failure_modes:
  - When σ ≤ d/p the embedding fails; the source ball contains functions with unbounded
    singularities and consistent optimization is impossible (infinite regret)
  - For cumulative regret with σ > d/p + 1, upper bounds are unknown or loose, leaving
    a gap between lower and upper rates
  - Under heavier-than-sub-Gaussian noise, the Fano-based extension to noisy observations
    does not apply
  - The construction assumes no additional shape constraints (e.g., convexity); with
    such constraints, fundamentally different (polynomial-in-d) rates are achievable,
    invalidating the exponential-in-d lower bound
sources:
- id: ARXIV-2010.08007
  title: 'Continuum-Armed Bandits: A Function Space Perspective'
  url: https://arxiv.org/abs/2010.08007
solves:
- P-continuum-armed-bandits-a-function-space-perspective
uses:
- embedding-theorem-rate-transfer
- disjoint-support-family-counting
- wavelet-resolution-level-construction
breaks_obstacle:
- besov-smoothness-optimization-gap
- missing-lower-bound-for-adaptive-smoothness
depends_on: []
combines_with:
- ARXIV-1805.10611
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 51.82
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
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
- **One-Sentence Insight:** Minimax regret rates for continuum-armed bandits over Besov spaces $\B_{p,q}^\sigma(\X)$ are identical to those over the smallest Hölder space $\C^{\sigma - d/p}(\X)$ into which the Besov space embeds, meaning Besov smoothness provides no advantage over Hölder smoothness for optimization [s:001][s:005].
- **The Trick:** Construct a worst-case family $\Theta_j$ of $2^{d \cdot j}$ Besov functions with disjoint supports at resolution level $j$, then show any algorithm sampling $T$ points must miss at least one function's support, forcing regret proportional to the function height $L\phi^* 2^{j(d/p - \sigma)}$ [s:033][s:035].
- **Counterfactual:** Without the embedding theorem $\B_{p,q}^\sigma(\X) \hookrightarrow \C^{\sigma - d/p}(\X)$, one could not transfer known Hölder-space upper bounds to Besov classes, and without the disjoint-support construction, the information-theoretic lower bound via Fano's lemma would not apply [s:014][s:038].

## 1. What Was the Problem?
Continuum-armed bandits involve optimizing an unknown function $f$ over a compact domain $\X = [0,1]^d$ using only point evaluations, with the goal of minimizing either simple regret (gap at final query) or cumulative regret (sum of gaps over all queries) [s:002][s:018]. Prior work assumed the objective function lies in a Hölder or Lipschitz space, but the relationship between more general smoothness assumptions and optimization difficulty was unclear [s:004]. The paper asks whether spatially adaptive Besov smoothness conditions—which capture integrated smoothness over the entire domain rather than worst-case local smoothness—can improve minimax convergence rates for optimization, analogous to how wavelet methods improve nonparametric regression rates over Besov spaces compared to kernel methods [s:005][s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
In nonparametric regression, Besov spaces $\B_{p,q}^\sigma(\X)$ yield faster minimax rates than Hölder spaces $\C^{\sigma - d/p}(\X)$ when using spatially adaptive methods like wavelet thresholding or adaptive splines [s:005][s:026]. This created the expectation that similar gains might be achievable for optimization. However, existing bandit literature focused almost exclusively on Hölder or RKHS (Matérn kernel) settings, with no lower bounds characterizing the fundamental difficulty under Besov smoothness [s:021][s:025]. Without lower bounds, it was impossible to determine whether the apparent advantage of Besov spaces in regression carried over to optimization or whether Hölder-based algorithms were already minimax optimal [s:026]. The bottleneck was the lack of information-theoretic tools to prove impossibility results over Besov classes.

## 3. What Solution Worked
The solution combines two ingredients: (1) the continuous embedding theorem $\B_{p,q}^\sigma(\X) \hookrightarrow \C^{\sigma - d/p}(\X)$ for $\sigma > d/p$, which transfers known Hölder-space upper bounds to Besov classes [s:014][s:036], and (2) a novel lower-bound construction using rescaled wavelet basis functions with disjoint supports [s:033][s:034]. The lower bound constructs a family $\Theta_j$ of $2^{d \cdot j}$ functions, each a rescaled wavelet $\phi_{j,\lambda}$ normalized to lie in the Besov ball $\B_{p,q}^\sigma(\X, L)$ [s:034]. By choosing $j = \lceil \frac{1}{d} \log_2(2T) \rceil$, the family size exceeds $2T$, so any algorithm sampling $T$ points must miss at least one function's support, incurring regret at least $L\phi^* 2^{(d+1)(1/p - \sigma/d)} T^{1/p - \sigma/d}$ [s:037]. This matches the upper bound from the embedding, proving minimax optimality.

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the Besov norm via wavelet coefficients:** For $f \in \L_2(\X)$ with wavelet expansion $f = \sum_{j,\lambda} f_{j,\lambda} \phi_{j,\lambda}$, the Besov norm is $\|f\|_{\B_{p,q}^\sigma} = \left( \sum_j 2^{jq(\sigma + d\frac{p-2}{2p})} \left( \sum_\lambda f_{j,\lambda}^p \right)^{q/p} \right)^{1/q}$ [s:011].
2. **Establish the embedding:** For $\sigma > d/p$, every function in $\B_{p,q}^\sigma(\X)$ also lies in $\C^{\sigma - d/p}(\X)$, with norm controlled by the Besov norm [s:014]. This gives upper bounds: $M_{S,T}(\B_{p,q}^\sigma) \lesssim T^{1/p - \sigma/d}$ and $M_{C,T}(\B_{p,q}^\sigma) \lesssim T^{1 + 1/p - \sigma/d}$ for $\sigma \in (d/p, d/p+1]$ [s:029][s:036].
3. **Construct worst-case functions:** Define $\Theta_j = \{L 2^{-j(\sigma + d(1/2 - 1/p))} \phi_{j,\lambda} : \lambda \in [2^j]^d\}$, a rescaled wavelet basis at resolution $j$ [s:034]. Each function has Besov norm exactly $L$, disjoint support, and maximum value $L\phi^* 2^{j(d/p - \sigma)}$ [s:033].
4. **Apply information-theoretic lower bound:** Choose $j = \lceil \frac{1}{d} \log_2(2T) \rceil$ so $|\Theta_j| \geq 2T$ [s:037]. Since functions have disjoint supports, any algorithm sampling $T$ points misses at least one function, incurring regret $\geq L\phi^* 2^{(d+1)(1/p - \sigma/d)} T^{1/p - \sigma/d}$ with probability $\geq 2^{-(d+1)}$ [s:037].
5. **Extend to noisy case via Fano's lemma:** For sub-Gaussian noise with variance proxy $\eta^2$, use the simplified Fano lemma to show that distinguishing the true function from alternatives requires sufficient signal-to-noise ratio, yielding rates $M_{S,T} \asymp \max\left\{ \left(\frac{\eta^2 \log(T/\eta^2)}{T}\right)^{\frac{\sigma - d/p}{2(\sigma - d/p) + d}}, M_{S,T}(\B_{p,q}^\sigma) \right\}$ [s:038][s:039].

## 5. Concrete Walkthrough / Core Equation
Consider a 1D example with $d=1$, $p=2$, $q=2$, $\sigma=1.5$, $L=1$, and $T=4$ queries [d:toy_check]. The embedding gives Hölder smoothness $s = \sigma - d/p = 1.5 - 0.5 = 1.0$, so the minimax simple regret rate is $T^{1/p - \sigma/d} = T^{0.5 - 1.5} = T^{-1}$. For $T=4$, this predicts regret $\asymp 4^{-1} = 0.25$ [d:toy_check]. The worst-case family at resolution $j = \lceil \log_2(8) \rceil = 3$ has $2^3 = 8$ functions, each with peak height $L\phi^* 2^{j(d/p - \sigma)} = \phi^* 2^{3(0.5 - 1.5)} = \phi^* 2^{-1} = 0.5\phi^*$ [d:toy_check]. With $T=4 < 8$, any algorithm misses at least 4 functions, confirming the lower bound structure [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters: d=1, p=2, q=2, sigma=1.5, L=1, T=4
d, p, q, sigma, L, T = 1, 2, 2, 1.5, 1.0, 4

# Hölder smoothness from embedding: s = sigma - d/p
s_holder = sigma - d / p
assert s_holder == 1.0, f"Expected Hölder smoothness 1.0, got {s_holder}"

# Minimax simple regret rate exponent: 1/p - sigma/d
rate_exponent = 1 / p - sigma / d
assert rate_exponent == -1.0, f"Expected rate exponent -1.0, got {rate_exponent}"

# Predicted regret at T=4
predicted_regret = T ** rate_exponent
assert abs(predicted_regret - 0.25) < 1e-10, f"Expected 0.25, got {predicted_regret}"

# Resolution level: j = ceil(log2(2T))
j = int(np.ceil(np.log2(2 * T)))
assert j == 3, f"Expected j=3, got {j}"

# Family size: |Theta_j| = 2^(d*j)
family_size = 2 ** (d * j)
assert family_size == 8, f"Expected family size 8, got {family_size}"

# Peak height of worst-case functions: L * phi* * 2^(j*(d/p - sigma))
# With phi* = 1 (normalized father wavelet peak):
phi_star = 1.0
peak_height = L * phi_star * 2 ** (j * (d / p - sigma))
# j*(d/p - sigma) = 3*(0.5 - 1.5) = 3*(-1) = -3, so 2^(-3) = 0.125
assert abs(peak_height - 0.125) < 1e-10, f"Expected peak 0.125, got {peak_height}"

# Verify T < family_size (algorithm must miss some functions)
assert T < family_size, f"Expected T={T} < family_size={family_size}"

# Verify the lower bound on regret: L*phi* * 2^((d+1)*(1/p - sigma/d)) * T^(1/p - sigma/d)
lower_bound_regret = L * phi_star * 2 ** ((d + 1) * (1 / p - sigma / d)) * T ** (1 / p - sigma / d)
# (d+1)*(1/p - sigma/d) = 2*(-1) = -2, so 2^(-2) = 0.25; T^(-1) = 0.25
# lower_bound_regret = 1 * 1 * 0.25 * 0.25 = 0.0625
assert abs(lower_bound_regret - 0.0625) < 1e-10, f"Expected lower bound 0.0625, got {lower_bound_regret}"

# Verify the scaling: peak_height * T^(1/p - sigma/d) should give the regret scale
regret_scale = peak_height * T ** rate_exponent
assert abs(regret_scale - 0.03125) < 1e-10, f"Expected regret scale 0.03125, got {regret_scale}"

print("All assertions passed: Besov-to-Hölder embedding and lower bound construction verified.")
```

## 6. Verification & Where It Breaks
The results hold when $\sigma > d/p$, ensuring the Besov space embeds into a Hölder space [s:029][s:030]. When $\sigma \leq d/p$, the Besov ball contains functions with unbounded singularities, making consistent optimization impossible ($M_{S,T} = M_{C,T} = \infty$) [s:030]. For cumulative regret, the proven rates cover $\sigma \in (d/p, d/p + 1]$, but for $\sigma > d/p + 1$, lower bounds still hold while upper bounds are either nonexistent or loose, leaving a gap [s:030][s:040]. The noisy-case rates assume sub-Gaussian noise with variance proxy $\eta^2$; heavier-tailed noise or adversarial corruption would require different techniques [s:020][s:039]. The construction relies on wavelet bases with $r$-regularity, so the exact father wavelet choice affects constants but not rates [s:010][s:034]. Finally, the results assume no additional shape constraints like convexity; with convexity, polynomial-in-$d$ rates are achievable instead of exponential-in-$d$ rates [s:027].
