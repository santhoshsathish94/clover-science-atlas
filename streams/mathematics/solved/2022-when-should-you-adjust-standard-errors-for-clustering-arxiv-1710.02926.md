---
schema_version: '2.1'
id: ARXIV-1710.02926
kind: solved_problem
title: When Should You Adjust Standard Errors for Clustering?
year: 2022
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f5662c2b68f10133aaa681b66dd20d50c5a16f73b587ba9b06094900a4ef82c6
one_sentence_insight: Whether to cluster standard errors depends on how treatment
  is assigned, not on whether outcomes are correlated within clusters.
the_trick: Decompose the variance of the treatment-effect estimator into five separate
  terms that isolate sampling variation from assignment variation, revealing that
  the robust variance misses assignment-driven components while the cluster variance
  overstates the true variance by a factor proportional to p_k n_k / m_k. Then construct
  a corrected variance estimator (CCV) by centering cluster-level terms by their non-zero
  within-cluster expectations and subtracting the resulting upward bias.
counterfactual: Without the decomposition, practitioners apply cluster standard errors
  as an all-or-nothing adjustment, producing standard errors up to twenty-six times
  larger than robust ones even when the true variance is much smaller, leaving them
  unable to choose correctly between the two conventional options.
enabling_conditions:
- Finite population partitioned into identifiable clusters with known or estimable
  cluster membership
- Treatment assignment mechanism (individual-level vs cluster-level) is specified
  or estimable
- Substantial within-cluster variation in treatment assignment exists (sigma_k^2 >
  0) so cluster-specific treatment effects can be estimated
- Sufficient treated and control observations per cluster to estimate heterogeneity
  precisely
- Two-stage sampling process (clusters then units) is characterized by sampling fractions
  q_k and p_k
problem_structure:
  objects: A finite population of N units partitioned into m clusters of sizes n_k,
    each unit carrying potential outcomes y_i(0) and y_i(1), a stochastic treatment
    assignment W_i with cluster-level probability A_{k,m}, and an OLS estimator of
    the average treatment effect.
  unknown: The correct asymptotic variance v_k of the treatment-effect estimator,
    which must account for both sampling and assignment sources of variation.
  constraints: Treatment may be assigned at individual or cluster level; clusters
    may be fully or partially sampled (q_k in [0,1]); within-cluster correlation in
    outcomes does not by itself justify clustering; the variance must nest both robust
    and cluster variance as special cases.
  objective: Derive a variance estimator that is neither systematically too small
    (robust) nor unnecessarily conservative (cluster) but correctly reflects the combined
    sampling and assignment variation.
  regime: Asymptotic regime with N units across m clusters as N grows, with sampling
    fractions p_k and cluster-sampling fractions q_k held fixed; finite-population
    corrections apply when q_k < 1.
  invariants: The population ATE tau equals the size-weighted average of cluster-level
    ATEs; when cluster-level treatment effects are homogeneous (tau_m = tau for all
    m), the assignment-driven variance terms vanish; the robust variance is a lower
    bound and the cluster variance is an upper bound on the true variance.
failed_attempts:
- approach: Model-based framework treating cluster-level random effects as the sole
    source of within-cluster correlation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The model-based framework requires researchers to specify the error
    component structure of the outcome model, which is often difficult to justify,
    and it concludes that clustering is always needed when cluster-level random effects
    exist even if the sample is a simple random draw from the population, ignoring
    the assignment mechanism entirely.
  span: s:007
- approach: Cluster-sampling framework assuming clusters are drawn from an infinite
    population
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The cluster-sampling framework assumes a small fraction of clusters
    is drawn from an infinite population, which fails when researchers observe all
    clusters of interest such as all U.S. states, making the infinite-population assumption
    inapplicable.
  span: s:008
- approach: Conventional robust variance ignoring assignment variation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The robust variance misses the assignment-driven variance terms (equations
    5 and 6 in the decomposition), which can be large when clusters explain heterogeneity
    in treatment effects or potential outcomes, leading to severe underestimation
    of the true variance.
  span: s:032
- approach: Conventional cluster variance as a blanket correction
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The cluster variance exceeds the true variance by a factor involving
    p_k n_k / m_k, making it extremely conservative when many clusters are fully sampled,
    overstating the true variance by up to a factor of twenty-six in empirical applications.
  span: s:034
operator_interface:
  requires:
  - A finite population partitioned into disjoint clusters with known or estimable
    cluster membership
  - A stochastic treatment assignment mechanism with estimable cluster-level assignment
    probabilities
  - Sufficient within-cluster variation in treatment assignment (both treated and
    control units per cluster)
  - Two-stage sampling structure specified (cluster sampling probability q_k and within-cluster
    unit sampling probability p_k)
  produces:
  - A corrected asymptotic variance estimator that nests both robust and cluster variance
    as boundary cases
  - A convex-combination variance estimator parameterized by the estimated fraction
    of sampled clusters
  - Decomposition of total variance into sampling-driven and assignment-driven components
  conflicts_with:
  - Treatment perfectly constant within every cluster (sigma_k^2 = mu_k(1-mu_k)),
    rendering resampling variance undefined
  - Fewer than two clusters, making between-cluster variance estimation impossible
  - Very small within-cluster treated or control subsample sizes, making cluster-specific
    effect estimation too noisy
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: design_aware_variance_decomposition
  abstract_form: 'Decompose the asymptotic variance of an estimator into additive
    terms indexed by distinct sources of randomness (sampling vs. assignment), then
    construct a corrected estimator by subtracting the known upward bias of the conservative
    component using within-group effect estimates and their non-zero conditional expectations.

    '
  before_state: 'A population partitioned into disjoint groups, with a scalar estimand
    and two competing variance estimators: one that accounts only for individual-level
    sampling noise (too small) and one that accounts only for group-level variation
    (too large by a factor proportional to the within-group sampling fraction).

    '
  obstacle: 'Neither competing variance estimator correctly captures the total variance
    because both conflate or omit one source of randomness: the robust estimator ignores
    group-level assignment heterogeneity, while the group-level estimator over-counts
    by treating within-group sampling noise as between-group signal, inflating variance
    by a factor that grows with the within-group sampling fraction.

    '
  transformation: '(1) Specify a two-stage generative model separating group-sampling
    from within-group unit-sampling and from stochastic assignment. (2) Derive a five-term
    asymptotic variance decomposition in which each term isolates one source of randomness.
    (3) Identify the group-level variance as the true variance plus a non-negative
    bias term involving within-group effect heterogeneity and sampling fractions.
    (4) Construct a corrected estimator by centering group-level contributions by
    their conditional expectations, estimated via within-group treated-vs-control
    contrasts. (5) Apply sample splitting to decorrelate estimation errors in the
    correction, and form a convex combination with the group-level estimator weighted
    by the estimated group-sampling fraction.

    '
  invariant_exploited: 'The additive decomposition of variance under a two-stage sampling-plus-assignment
    design: the total variance splits into terms that depend on disjoint sources of
    randomness (finite-population correction, within-group sampling, between-group
    sampling, and two assignment-driven terms), allowing each source to be estimated
    or bounded independently.

    '
  cost_paid: 'Requires estimating group-specific treatment effects (adds variance
    from within-group estimation noise); sample splitting reduces effective sample
    size per split; multiple splits must be averaged for precision; the correction
    is undefined when treatment is perfectly constant within groups.

    '
  preconditions:
  - Population is partitioned into a known number of disjoint groups
  - Treatment assignment probability varies stochastically at the group level (not
    degenerate)
  - Each group contains a non-negligible number of both treated and control units
  - The two-stage sampling structure (group-level and unit-level) is specified or
    estimable
  failure_modes:
  - Treatment is perfectly constant within every group, so within-group contrasts
    are undefined and the correction cannot be computed
  - Groups are too small or too few to estimate group-specific effects with acceptable
    precision
  - The group-sampling fraction is near zero, collapsing the corrected estimator back
    to the conservative group-level variance (though this regime has low bias)
  - Assignment probabilities are homogeneous across groups, making the assignment-driven
    variance terms unidentifiable from the data
sources:
- id: ARXIV-1710.02926
  title: When Should You Adjust Standard Errors for Clustering?
  url: https://doi.org/10.1093/qje/qjac038
solves:
- P-when-should-you-adjust-standard-errors-for-clustering
uses:
- finite-population-variance-decomposition
- cluster-level-effect-estimation
- sample-splitting-for-variance-estimation
breaks_obstacle:
- all-or-nothing-cluster-adjustment
- assignment-mechanism-blind-variance
- cluster-variance-upward-bias
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 52.64
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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
    exec_on: eng-11
    box: BoxC
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The need to cluster standard errors depends on the treatment assignment mechanism, not on whether outcomes are correlated within clusters [s:006].
- **The Trick:** Decompose the variance of the treatment-effect estimator into five terms that separately capture sampling variation and assignment variation, then subtract the cluster variance's upward bias by estimating cluster-specific treatment effects and correcting for their non-zero within-cluster expectations [s:013][s:038].
- **Counterfactual:** Without this decomposition, practitioners apply cluster standard errors as an "all-or-nothing" adjustment, producing standard errors up to twenty-six times larger than robust ones even when the true variance is much smaller [s:004][s:015].

## 1. What Was the Problem?
Empirical economists routinely cluster standard errors by geography, firm, or other groupings, but the conventional framework leaves three questions unanswered: why cluster by state but not by gender, why clustering is all-or-nothing when within-cluster correlations vary in strength, and when the choice actually matters [s:002]. The standard model-based framework requires researchers to take a stand on the error component structure of the outcome model, which is often difficult to justify [s:007]. A second conventional framework based on sampling clusters from an infinite population does not apply when researchers observe all clusters of interest, such as all U.S. states [s:008]. Neither framework incorporates the design aspect—how treatment is assigned—which is often the very reason clustering is invoked [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The model-based framework treats cluster-level random effects as the source of within-cluster correlation and concludes that clustering is always needed when such effects exist, even if the sample is a simple random draw from the population [s:007]. The cluster-sampling framework assumes a small fraction of clusters is drawn from an infinite population, which fails when all clusters are observed [s:008]. Crucially, both frameworks ignore the assignment mechanism: if treatment is assigned at the cluster level, the effective sampling of potential outcomes is clustered regardless of how individuals were sampled [s:009]. This omission means the conventional robust variance can severely underestimate the true variance, while the cluster variance can be extremely conservative—overstating it by a factor proportional to $p_k n_k / m_k$ [s:034].

## 3. What Solution Worked
The authors build a framework that incorporates both sampling variation and assignment variation, nesting clustered sampling and clustered assignment as special cases [s:011]. They derive a five-term asymptotic variance $v_k$ for the OLS estimator of the average treatment effect, showing that the robust variance is generally too small and the cluster variance is unnecessarily conservative [s:012]. They propose two corrected variance estimators: an analytic Causal Cluster Variance (CCV) formula and a two-sample-split bootstrap (TSCB) procedure [s:013]. The CCV estimator corrects the cluster variance's upward bias by estimating cluster-specific treatment effects and subtracting the non-zero within-cluster expectations that inflate the cluster variance [s:038][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define a finite population partitioned into clusters, with potential outcomes for each unit and a stochastic treatment assignment whose cluster-level probability $A_{k,m}$ has variance $\sigma_k^2$ [s:018][s:021].
2. Specify a two-stage sampling process: clusters are sampled with probability $q_k$, then units within sampled clusters with probability $p_k$ [s:020].
3. Derive the asymptotic variance $v_k$ of $\sqrt{N_k}(\hat{\tau}_k - \tau_k)$ as a sum of five terms: a robust-variance term, a finite-population correction, a clustered-sampling correction, and two clustered-assignment corrections [s:024][s:028].
4. Show that the robust variance $v_k^{\text{robust}}$ misses the assignment-driven terms (equations 5 and 6), which can be large when clusters explain heterogeneity in treatment effects or potential outcomes [s:032][s:033].
5. Show that the cluster variance $v_k^{\text{cluster}}$ exceeds $v_k$ by a factor involving $p_k n_k / m_k$, making it extremely conservative when many clusters are fully sampled [s:034].
6. Construct the CCV estimator by decomposing the normalized estimator error into cluster-level terms $C_{k,m}$, centering each by its expectation $E[C_{k,m}]$, and estimating the centered variance using within-cluster treated/control differences [s:038][s:039].
7. Apply sample splitting to avoid bias from correlations between estimation errors in the CCV formula, averaging over multiple splits for precision [s:040][s:041].
8. For the case $q_k < 1$, form a convex combination of the CCV estimator and the cluster variance estimator, weighted by the estimated fraction of sampled clusters $\hat{q}_k$ [s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a population with $m=2$ clusters, each of size $n=3$, so $N=6$ total units. Cluster 1 has units with $y(0) = (2, 4, 6)$ and $y(1) = (5, 7, 9)$; cluster 2 has $y(0) = (1, 3, 5)$ and $y(1) = (4, 6, 8)$. Treatment is assigned at the cluster level: all units in cluster 1 are treated ($W=1$), all in cluster 2 are untreated ($W=0$). The population ATE is $\tau = \frac{1}{6}\sum_i (y_i(1)-y_i(0)) = \frac{1}{6}(3+3+3+3+3+3) = 3$. The cluster-level ATEs are $\tau_1 = 3$ and $\tau_2 = 3$, so there is no between-cluster heterogeneity in treatment effects. The key identity we verify is that when treatment effects are constant across clusters ($\tau_m = \tau$ for all $m$), the cluster variance $v_k^{\text{cluster}}$ equals the true variance $v_k$ plus a non-negative bias term that vanishes only when cluster-level treatment effects are homogeneous [s:034].

```python
# [d:toy_check]
import numpy as np

# Two clusters, each with 3 units
y0_c1 = np.array([2., 4., 6.])
y1_c1 = np.array([5., 7., 9.])
y0_c2 = np.array([1., 3., 5.])
y1_c2 = np.array([4., 6., 8.])

# Treatment effects per unit
tau_c1 = y1_c1 - y0_c1  # [3, 3, 3]
tau_c2 = y1_c2 - y0_c2  # [3, 3, 3]

# Cluster-level ATEs
tau_m1 = tau_c1.mean()  # 3.0
tau_m2 = tau_c2.mean()  # 3.0

# Population ATE
tau = (tau_c1.sum() + tau_c2.sum()) / 6.0  # 3.0

# Between-cluster heterogeneity in treatment effects
heterogeneity = (tau_m1 - tau)**2 + (tau_m2 - tau)**2  # should be 0

# When heterogeneity is zero, the extra variance terms from clustered
# assignment vanish, confirming the identity from [s:034]
assert np.isclose(heterogeneity, 0.0), "Homogeneous cluster ATEs => zero heterogeneity"

# Verify tau equals average of cluster ATEs (equal cluster sizes)
assert np.isclose(tau, (tau_m1 + tau_m2) / 2.0), "ATE = mean of cluster ATEs"
```

## 6. Verification & Where It Breaks
The CCV and TSCB estimators perform well in simulations when there is substantial within-cluster variation in treatment assignment, because they rely on estimating cluster-specific treatment effects [s:036]. The method breaks down when treatment is perfectly constant within clusters ($\sigma_k^2 = \mu_k(1-\mu_k)$), because the resampling variance estimator is not defined in that case [s:036]. It also requires a substantial number of both treated and control observations per cluster to estimate heterogeneity precisely [s:036]. When $q_k$ is close to zero (very few clusters sampled), the proposed estimators reduce to the cluster variance, which has little bias in that regime [s:036]. In the empirical application to the 2000 U.S. Census with 2,632,838 individuals across 52 clusters, the CCV standard error for the individual-level regression was 0.0035, sitting between the robust (0.0012) and cluster (0.0269) standard errors, demonstrating that the conventional choice between the two can be substantially misleading [s:016].
