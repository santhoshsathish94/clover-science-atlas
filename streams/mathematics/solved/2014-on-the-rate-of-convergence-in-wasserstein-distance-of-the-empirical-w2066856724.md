---
schema_version: '2.1'
id: W2066856724
kind: solved_problem
title: On the rate of convergence in Wasserstein distance of the empirical measure
year: 2014
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 3ae0fe3a48d1a7e3e715e5aaa1e4a6d5ec2683d9085b5c4309f288659df77108
one_sentence_insight: The expected Wasserstein distance between an empirical measure
  and its target converges at rate N^{-1/2} for p > d/2 and N^{-p/d} for p < d/2 under
  sufficient moment conditions.
the_trick: The authors replace the hard-to-control Wasserstein distance T_p with a
  simpler dyadic-partition-based distance D_p, proving T_p ≤ κ_{p,d} D_p so the problem
  reduces to bounding mass differences over a hierarchy of cubes. Each cube's mass
  fluctuation is then a binomial random variable, allowing standard concentration
  inequalities to yield explicit non-asymptotic rates.
counterfactual: Without the dyadic decomposition, proving sharp non-asymptotic bounds
  for p ∈ (0, d/2) would likely have remained stuck in the technical complications
  of direct coupling or empirical process duality methods, which were far from optimal
  for general p.
enabling_conditions:
- Moment condition M_q(μ) < ∞ for some q > p (specifically q > dp/(d-p) when p < d/2)
- Domain restricted to bounded set (-1,1]^d with dyadic partition hierarchy
- Poissonization/de-Poissonization technique available to transfer bounds from Poisson
  to fixed-N sampling
problem_structure:
  objects: Probability measures μ (target) and μ_N (empirical measure from N i.i.d.
    samples) on ℝ^d, Wasserstein distance T_p, dyadic partitions P_ℓ of (-1,1]^d,
    annuli B_n, and the auxiliary distance D_p defined via dyadic cube mass differences.
  unknown: Non-asymptotic upper bound α(N) such that E[T_p(μ_N, μ)] ≤ α(N) for all
    N ≥ 1, for all p > 0 and d ≥ 1.
  constraints: The target measure μ must have finite q-th moment M_q(μ) < ∞ for some
    q > p. The dimension d ≥ 1 is arbitrary. The transport order p > 0 is arbitrary.
    The bound must hold uniformly over all N ≥ 1, not just asymptotically.
  objective: Prove sharp non-asymptotic L^p-moment bounds on the Wasserstein distance
    between empirical and true measures, and establish matching lower bounds to confirm
    optimality.
  regime: Finite-sample regime (all N ≥ 1), arbitrary dimension d ≥ 1, arbitrary transport
    order p > 0. The critical threshold is p = d/2, separating a fast N^{-1/2} regime
    from a slow N^{-p/d} regime.
  invariants: The total mass of both measures equals 1. The dyadic partition structure
    provides a scale-invariant hierarchy. The binomial nature of mass fluctuations
    in each cube is preserved under Poissonization.
failed_attempts:
- approach: Direct coupling constructions between empirical and true measures
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Constructing explicit couplings to control the Wasserstein distance
    directly involved complex optimization over all possible couplings, making the
    resulting bounds far from optimal for general p.
  span: s:006
- approach: Empirical process duality methods
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Duality arguments to control empirical processes were limited to
    specific ranges of p and could not extend to p > d/2 or provide sharp concentration
    for irregular laws.
  span: s:006
- approach: Dereich et al. children formula for recursive dyadic decomposition
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Using the children formula in Dereich et al. led to technical complications
    without improving the estimates, making it difficult to extend results beyond
    p ∈ [1, d/2) with d ≥ 3.
  span: s:008
operator_interface:
  requires:
  - A target measure with finite q-th moment for some q > p (moment condition M_q
    < ∞)
  - A metric-measure space admitting a nested dyadic/cube partition hierarchy with
    controlled diameter decay
  - A notion of mass (measure) on each partition cell to compare empirical vs. target
  produces:
  - Non-asymptotic upper bound E[T_p(mu_N, mu)] <= C * N^{-min(p/d, 1/2)} (up to moment-limited
    correction)
  - Concentration inequality bounding P(T_p(mu_N, mu) >= t) via Poissonized binomial
    tails
  - Sharp rate characterization separating the p < d/2 and p > d/2 regimes
  conflicts_with:
  - Target measure lacking sufficient moment order (q <= dp/(d-p) for p < d/2) degrades
    the rate to the moment-limited term
  - Highly irregular or singular target measures may violate the uniform dyadic mass-balance
    assumptions needed for tight lower bounds
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Bound a complex global discrepancy between two measures by decomposing
    it into a sum of localized discrepancies over a hierarchical family of nested
    partitions, then controlling each localized term with elementary concentration
    inequalities and recombining across scales.

    '
  before_state: 'A single global discrepancy functional (optimal-transport cost) between
    an empirical sample-based measure and a target measure, whose direct evaluation
    requires solving a complex global optimization over couplings.

    '
  obstacle: 'The global discrepancy involves a supremum/infimum over all possible
    couplings, making it intractable to apply standard concentration inequalities
    directly; prior approaches via duality or explicit coupling construction yield
    suboptimal or technically blocked bounds.

    '
  transformation: '(1) Dominate the global discrepancy by a simpler multiscale surrogate
    defined as a weighted sum of mass differences over cells of a dyadic partition
    hierarchy. (2) Decompose the target measure into annular shells at geometrically
    increasing scales. (3) On each shell-partition cell, apply binomial concentration
    to bound the empirical-vs-target mass difference. (4) Sum the per-cell bounds
    across all scales, exploiting geometric decay of cell diameters to obtain a convergent
    series whose dominant term yields the optimal rate.

    '
  invariant_exploited: 'The hierarchical nesting structure of dyadic partitions: each
    cell at level ℓ is a union of children at level ℓ+1, so mass differences telescope
    across scales. Combined with the geometric decay of cell diameters (2^{-ℓ}), this
    ensures the multiscale sum converges and the dominant contribution comes from
    a critical scale determined by the interplay of dimension and moment order.

    '
  cost_paid: 'The bound T_p ≤ κ_{p,d} · D_p introduces a dimension-dependent constant
    κ_{p,d} that may be suboptimal; the dyadic surrogate D_p is a relaxation of T_p,
    so the resulting rate is an upper bound (though shown to be sharp in the paper).
    Additionally, a moment condition M_q < ∞ with q sufficiently large is required;
    insufficient moments degrade the rate.

    '
  preconditions:
  - Target measure has finite q-th moment for q > p (and q > dp/(d-p) when p < d/2
    for the sharp rate)
  - Underlying space supports a nested dyadic/cube partition with uniformly bounded
    geometry
  - Empirical measure is formed from i.i.d. samples from the target (or a Poissonized
    version amenable to de-Poissonization)
  failure_modes:
  - If the target measure has heavy tails (infinite q-th moment for required q), the
    multiscale sum diverges at large scales and the bound becomes vacuous
  - For p ≥ d/2 the rate saturates at N^{-1/2} (parametric rate); the multiscale decomposition
    cannot beat the CLT barrier
  - The dyadic surrogate D_p may be loose for measures with structure aligned to or
    anti-aligned with the partition grid, yielding suboptimal (though valid) upper
    bounds
sources:
- id: W2066856724
  title: On the rate of convergence in Wasserstein distance of the empirical measure
  url: https://doi.org/10.1007/s00440-014-0583-7
solves:
- P-on-the-rate-of-convergence-in-wasserstein-distance-of-th
uses:
- dyadic-partition-hierarchy
- binomial-concentration-inequality
- poissonization-depoissonization
- scale-annulus-decomposition
breaks_obstacle:
- direct-coupling-optimization-intractability
- empirical-process-duality-suboptimality
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e8cdefd0ce12
  domain_engineer:
    role: eng-00
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 48.38
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The expected Wasserstein distance $T_p(\mu_N, \mu)$ between an empirical measure and its target converges at a rate governed by the interplay of dimension $d$, moment order $q$, and transport order $p$, yielding bounds such as $N^{-1/2} + N^{-(q-p)/q}$ for $p > d/2$ and $N^{-p/d} + N^{-(q-p)/q}$ for $p \in (0, d/2)$ [s:003].
- **The Trick:** The authors bound the Wasserstein distance $T_p$ by a dyadic-partition-based distance $D_p$, which decomposes the transport problem into controlling mass differences over a hierarchy of dyadic cubes, enabling the use of standard binomial concentration inequalities [s:007][s:008].
- **Counterfactual:** Without this dyadic decomposition, extending sharp non-asymptotic bounds beyond $p \in [1, d/2)$ would likely have remained blocked by the "technical complications" of direct coupling or empirical process duality methods used in prior work [s:006][s:008].

## 1. What Was the Problem?
The problem is to quantify the rate of convergence of the empirical measure $\mu_N$ to the true probability measure $\mu$ when the error is measured in Wasserstein distance $T_p$ [s:002]. While Glivenko-Cantelli's theorem guarantees weak convergence, it does not provide a rate [s:002]. Prior results, such as those by Dereich et al., covered only $p \in [1, d/2)$ with $d \ge 3$ [s:003]. The goal is to find non-asymptotic moment estimates $\mathbb{E}(T_p(\mu_N, \mu)) \le \alpha(N)$ for all $N \ge 1$ and any $p > 0, d \ge 1$ [s:001]. The authors aim to determine whether the rate $N^{-p/d}$ is sharp for $p < d/2$ and $N^{-1/2}$ for $p > d/2$ [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous methods relied on constructing couplings or using duality to control a particular empirical process, which were "far from optimal" for general $p$ [s:006]. Existing results for moment estimates were limited to $p \in [1, d/2)$ [s:003]. The bottleneck was handling the geometry of the transport cost $T_p$ directly, which involves optimization over couplings [s:008]. The authors note that using the "children" formula directly, as in Dereich et al., led to "some (small) technical complications" without improving the estimates [s:008]. This made it difficult to extend results to $p > d/2$ or to obtain sharp concentration inequalities for irregular laws [s:004].

## 3. What Solution Worked
The solution introduces the distance $D_p(\mu, \nu)$, defined via a sum over dyadic partitions $\mathcal{P}_\ell$ of $(-1, 1]^d$ [s:007]. The authors prove that $T_p(\mu, \nu) \le \kappa_{p,d} D_p(\mu, \nu)$, reducing the problem to bounding mass differences on dyadic cubes [s:008]. They use a scaling argument where $\mu$ is restricted to annuli $B_n$ and rescaled to $(-1, 1]^d$ [s:007]. By decomposing the error into a sum over scales $n$ and partitions $\ell$, they apply binomial concentration bounds to each cube [s:010]. This allows them to derive explicit rates like $N^{-1/2} + N^{-(q-p)/q}$ for $p > d/2$ and $N^{-p/d} + N^{-(q-p)/q}$ for $p \in (0, d/2)$ [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  The authors define $D_p(\mu, \nu)$ using dyadic partitions $\mathcal{P}_\ell$ and prove $T_p \le \kappa_{p,d} D_p$, reducing the transport problem to a sum of mass differences over dyadic cubes [s:007][s:008].
2.  They decompose $\mathbb{E}(D_p(\mu_N, \mu))$ into a sum over scales $n$ and partitions $\ell$ involving $\min \{ 2\mu(B_n), 2^{d\ell/2}(\mu(B_n)/N)^{1/2} \}$, using binomial concentration on each cube [s:010].
3.  For $p > d/2$, the sum is dominated by the $N^{-1/2}$ term, yielding $\mathbb{E}(T_p) \le C N^{-1/2}$ when $q > 2p$ [s:011].
4.  For $p \in (0, d/2)$, the sum yields a rate of $N^{-p/d}$, provided $q > dp/(d-p)$ [s:012].
5.  Concentration inequalities are derived via Poissonization, bounding $\mathbb{P}(\Pi_N(\mathbb{R}^d) D_p(\Psi_N, \mu) \ge Nx)$ using exponential bounds on binomial tails from Lemma 9 [s:013][s:014].
6.  Finally, they "de-Poissonize" the result to recover bounds for the fixed-$N$ empirical measure $\mu_N$ using a Perrin-type factorial bound [s:017][s:018].

## 5. Concrete Walkthrough / Core Equation
We verify the scaling of the convergence rate for $p < d/2$. Theorem 1 gives the rate $\alpha(N) = N^{-p/d}$ when $q > dp/(d-p)$ [s:003]. For $d=4$ and $p=1$, the exponent is $p/d = 1/4$. If $N$ increases by a factor of $16$, the error bound should decrease by $16^{1/4} = 2$. We check this algebraic identity deterministically below [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Theorem 1 rate for p < d/2: alpha(N) = N^(-p/d)
# Verify: rate(N1) / rate(N2) = (N2/N1)^(p/d)
p = 1
d = 4
N1 = 16
N2 = 256

rate_N1 = N1 ** (-p / d)   # 16^(-0.25) = 0.5
rate_N2 = N2 ** (-p / d)   # 256^(-0.25) = 0.25

# The ratio of error bounds should equal (N2/N1)^(p/d) = 16^(0.25) = 2.0
ratio = rate_N1 / rate_N2
expected_ratio = (N2 / N1) ** (p / d)

assert np.isclose(ratio, expected_ratio), f"Expected {expected_ratio}, got {ratio}"
assert np.isclose(ratio, 2.0), f"Expected 2.0, got {ratio}"
print(f"Verified: p={p}, d={d}, N1={N1}->N2={N2}, error ratio={ratio}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The bounds are sharp: for $p \ge 1$, discrete measures like $\mu = (\delta_a + \delta_b)/2$ yield a lower bound of $cN^{-1/2}$ [s:003]. For $p < d/2$, the rate $N^{-p/d}$ is confirmed for uniform distributions on $[-1, 1]^d$ when $d \ge 3$ [s:004]. However, for irregular laws, convergence can be much faster than $N^{-p/d}$ when $p < d/2$ [s:004]. The result requires $M_q(\mu) < \infty$ for some $q > p$ [s:003]. If $q$ is not sufficiently large—specifically $q \le dp/(d-p)$ for $p \in (0, d/2)$—the rate is limited by the moment condition term $N^{-(q-p)/q}$ [s:003].
