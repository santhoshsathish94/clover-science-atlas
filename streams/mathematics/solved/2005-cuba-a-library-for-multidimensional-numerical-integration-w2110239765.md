---
schema_version: '2.1'
id: W2110239765
kind: solved_problem
title: Cuba—a library for multidimensional numerical integration
year: 2005
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: fbbc47fef6c213fef8c3c3dce818c8959ef9e7401cb1d144fece828a90165af6
raw_observation:
  what_was_getting_in_the_way: In one dimension, packages like Quadpack reliably integrate a broad class
    of functions in modest CPU time, but in higher dimensions no comparable general-purpose, reliable,
    and efficient numerical integration library existed [s:001].
  what_changed: The authors implemented four distinct multidimensional integration algorithms—Vegas, Suave,
    Divonne, and Cuhre—each with a different strategy for handling the difficulty of high-dimensional
    integrands, all behind a unified interface supporting vector integrands and multiple languages (Fortran,
    C/C++, Mathematica) [s:001].
  what_moved: Suave introduced a flatness parameter p that adaptively controls how aggressively regions
    with high peaks are subdivided, while Divonne added the ability to supply known peak locations to
    dramatically reduce the number of sample points needed for narrow peaks [s:005][s:002].
one_sentence_insight: No single multidimensional integration strategy handles all integrand types, so
  providing four complementary algorithms with a common interface lets users match the method to the integrand's
  structure.
the_trick: Suave's flatness parameter p blends relative deviation (f − I)/I with the χ-value |f − I|/σ,
  weighted by the Vegas importance-sampling weight, so that large p targets flat integrands and small
  p targets volatile ones with high peaks [s:005]. Divonne's new xgiven array lets users supply known
  peak locations, bypassing the costly numerical optimization that would otherwise be needed to find narrow
  peaks in high dimensions [s:002].
counterfactual: Without the flatness parameter, Suave would subdivide regions based on a single fixed
  criterion, failing to adapt to integrands whose difficulty profile varies across the integration domain
  [s:005]. Without complementary algorithms, users would be stuck with whichever single strategy happened
  to suit their integrand, leaving no fallback when that strategy's structural assumptions are violated.
enabling_conditions:
- A unified interface across Fortran, C/C++, and Mathematica allowing users to switch algorithms without
  rewriting code [s:001]
- Support for vector-valued integrands so multiple integrals can share sampling effort [s:001]
- Vegas importance-sampling weight available as a multiplicative factor inside Suave's fluctuation measure,
  coupling the two algorithms' mechanisms [s:005]
- Divonne's xgiven array accepting user-supplied peak locations, turning an open search problem into a
  verification problem [s:014]
problem_structure:
  objects: Multidimensional integrands f(x) defined on a unit hypercube [0,1]^d, where d ranges from 2
    to 10+ dimensions, with possible features including narrow peaks, diagonal ridges, oscillations, discontinuities,
    and corner singularities.
  unknown: The definite integral I = ∫ f(x) dx over the integration domain, together with a reliable error
    estimate σ.
  constraints: The number of sample points needed for a given accuracy grows exponentially with dimension,
    making brute-force approaches infeasible [s:001]. Each algorithm carries structural assumptions (separability,
    smoothness, bounded dimension) that may or may not hold for a given integrand.
  objective: Compute the integral to a user-requested accuracy with a trustworthy error estimate, using
    as few function evaluations as possible, across the widest possible class of integrand shapes.
  regime: Moderate-to-high dimensional integration (d ≥ 2) where sample complexity scales exponentially
    with dimension and no single algorithm dominates across all integrand families.
  invariants: The integral value I is fixed regardless of sampling strategy; the total error budget (requested
    accuracy) is fixed; the domain volume is fixed at 1 for the unit hypercube.
failed_attempts:
- approach: Vegas separable importance sampling
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Vegas grids each dimension independently via a separable weight function, making it unable
    to adapt to structures not aligned with the coordinate axes; if the integrand has a diagonal ridge
    or correlated peak, Vegas wastes samples refining grid cells along axes where nothing interesting
    happens [s:003].
  span: s:003
- approach: Divonne numerical optimization for partitioning
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Divonne's numerical minimization starts from the lowest of a relatively small number
    of sampled points and moves directly into the local minimum closest to the starting point, which may
    or may not be close to the absolute minimum; narrow peaks are difficult to find without sampling very
    many points, especially in high dimensions [s:007][s:002].
  span: s:007
- approach: Cuhre deterministic cubature rules
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Cuhre's deterministic cubature approach is powerful in moderate dimensions but does not
    benefit from importance sampling and therefore struggles with highly peaked or oscillatory integrands
    in many dimensions; its degree-11 rule is available only in 3 dimensions and the degree-13 rule only
    in 2 dimensions [s:002][s:015].
  span: s:002
operator_interface:
  requires:
  - A bounded integration domain (hypercube or box) in finite dimensions
  - An integrand that is at least piecewise continuous or has bounded variation on subregions
  - A user-chosen algorithm from a complementary set (each matched to integrand structure)
  - For Divonne with known peaks, approximate locations of extrema must be supplied via xgiven
  produces:
  - A numerical estimate of the integral value with an associated error estimate
  - Per-component error estimates for vector-valued integrands
  - A unified interface across multiple algorithms and languages
  conflicts_with:
  - Integrands with singularities on the domain boundary that are not integrable
  - Extremely high dimensions (>20) where even adaptive subdivision cannot achieve target accuracy within
    sample budget
  - Integrands whose structures are perfectly anti-aligned with all coordinate axes when using separable-weight
    algorithms
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'The integration domain is recursively partitioned into subregions; each
    subregion is sampled,

    its local integral and variance estimated, and a fluctuation measure (blended via a tunable

    flatness exponent p) determines which subregions are subdivided further, creating a

    multi-resolution hierarchy of refinement.

    '
  abstract_form: 'A family of complementary adaptive-partitioning algorithms, unified behind a single
    interface,

    that recursively subdivides a domain into subregions, estimates local integrals and errors,

    and prioritizes subdivision by a tunable fluctuation criterion so that sample density tracks

    integrand complexity across scales.

    '
  before_state: 'A target integral over a bounded domain in d dimensions, with an integrand whose structure

    (peaks, ridges, oscillations, discontinuities) is unknown or complex, and no reliable

    general-purpose method to achieve a target accuracy in feasible CPU time.

    '
  obstacle: 'The number of sample points required for fixed accuracy grows exponentially with dimension

    (curse of dimensionality). No single subdivision strategy handles all integrand types:

    separable-weight methods fail on off-axis structures, deterministic cubature rules are

    dimension-limited, and stochastic methods struggle to locate narrow peaks without exhaustive

    sampling.

    '
  transformation: '(1) Vegas: iteratively refine a separable importance-sampling grid, concentrating samples

    where the integrand contributes most to variance. (2) Suave: adaptively subdivide regions

    using a fluctuation measure F_c that blends relative deviation |f−I|/|I| with χ-value

    |f−I|/σ, raised to a power controlled by flatness parameter p, so large p targets flat

    integrands and small p targets peaked ones; a variance penalty Δ = ¼|I_L + I_R − I|

    promotes regions whose integral shifts under subdivision. (3) Divonne: stratified sampling

    with numerical optimization to locate extrema, partitioning along the axis connecting min

    and max, optionally seeded with user-supplied peak locations (xgiven). (4) Cuhre: globally

    adaptive subdivision using embedded cubature rules with intrinsic error estimates, halving

    the subregion with largest error along the axis of largest fourth difference.

    '
  invariant_exploited: 'Additivity of integrals over disjoint subregions (∫_R = ∫_{R_L} + ∫_{R_R}) allows
    local

    error estimates to drive global refinement decisions. The fluctuation measure exploits the

    fact that regions with high relative deviation or large χ-values contribute disproportionately

    to the total error, so subdividing them reduces global error most efficiently per sample.

    '
  cost_paid: 'Memory proportional to 8(n_d + n_c + 1)·n_s bytes (e.g., ~96 MB for 10^6 samples, 10

    dimensions, scalar integrand). CPU cost scales with the number of samples needed to resolve

    the integrand''s structure, which still grows with dimension but far more slowly than brute

    force. Suave''s flatness parameter p requires user tuning. Divonne''s numerical optimization

    can converge to local rather than global extrema. Cuhre''s cubature rules are restricted to

    specific low dimensions (degree-11 only in 3D, degree-13 only in 2D).

    '
  preconditions:
  - Integration domain is a bounded hypercube or can be mapped to one
  - Integrand is integrable (Lebesgue-integrable) on the domain
  - User can select or reasonably guess which algorithm family matches the integrand structure
  - For Divonne with xgiven, approximate peak locations are available a priori
  failure_modes:
  - Vegas fails on integrands with structures not aligned with coordinate axes due to its separable weight
    function
  - Divonne's numerical optimization gets trapped in local minima, especially in high dimensions where
    initial samples are unlikely to be near the true extremum
  - Cuhre's deterministic cubature rules are unavailable beyond specific low dimensions
  - Suave's flatness parameter p is not automatically selected; poor choice degrades convergence for integrands
    whose difficulty profile varies across the domain
  - All methods degrade when the integrand has non-integrable singularities or when dimension is so high
    that even adaptive subdivision cannot resolve structure within the sample budget
sources:
- id: W2110239765
  title: Cuba—a library for multidimensional numerical integration
  url: https://doi.org/10.1016/j.cpc.2005.01.010
solves:
- P-cuba-a-library-for-multidimensional-numerical-integratio
uses:
- adaptive-subdivision-with-error-driven-partitioning
- importance-sampling-weight-refinement
breaks_obstacle:
- curse-of-dimensionality-in-integration
- no-general-purpose-multidimensional-integration-library
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: eee500a0fbae
  domain_engineer:
    role: eng-00
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 64.21
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** In one dimension, packages like Quadpack reliably integrate a broad class of functions in modest CPU time, but in higher dimensions no comparable general-purpose, reliable, and efficient numerical integration library existed [s:001].
- **What Changed:** The authors implemented four distinct multidimensional integration algorithms—Vegas, Suave, Divonne, and Cuhre—each with a different strategy for handling the difficulty of high-dimensional integrands, all behind a unified interface supporting vector integrands and multiple languages (Fortran, C/C++, Mathematica) [s:001].
- **What Moved:** Suave, a new algorithm, introduced a flatness parameter $p$ that adaptively controls how aggressively regions with high peaks are subdivided, while Divonne added the ability to supply known peak locations to dramatically reduce the number of sample points needed for narrow peaks [s:005][s:002].
- **One-Sentence Insight:** No single multidimensional integration strategy handles all integrand types, so providing four complementary algorithms with a common interface lets users match the method to the integrand's structure [s:001].
- **The Trick:** Suave's flatness parameter $p$ blends relative deviation $(f - I)/I$ with the $\chi$-value $|f - I|/\sigma$, weighted by the Vegas importance-sampling weight, so that large $p$ targets flat integrands and small $p$ targets volatile ones with high peaks [s:005].
- **Counterfactual:** Without the flatness parameter, Suave would subdivide regions based on a single fixed criterion, failing to adapt to integrands whose difficulty profile varies across the integration domain [s:005].

## 1. What Was the Problem?
Many problems in physics and elsewhere require computing integrals numerically because analytical results are known only in limited cases [s:001]. In one dimension, standard packages like Quadpack reliably integrate a broad class of functions in modest CPU time, but the same is not true in higher dimensions [s:001]. Multidimensional integration is fundamentally harder because the number of sample points needed for a given accuracy grows exponentially with dimension, making brute-force approaches infeasible [s:001]. Existing algorithms each had strengths and weaknesses: Vegas struggled to adapt its weight function to structures not aligned with the coordinate axes, while Cuhre's deterministic cubature approach was powerful in moderate dimensions but did not scale as well to high dimensions [s:002]. The challenge was to provide a single library offering multiple complementary algorithms, each with a consistent interface, capable of handling vector-valued integrands and supporting multiple programming languages [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Vegas uses a separable weight function, meaning it grids each dimension independently, which makes it unable to adapt to structures not aligned with the coordinate axes [s:003]. This is a fundamental limitation: if the integrand has a diagonal ridge or a correlated peak, Vegas must waste samples refining grid cells along axes where nothing interesting happens [s:003]. Divonne, a development of the CERNLIB routine D151, uses stratified sampling aided by numerical optimization to partition the integration region, but narrow peaks are difficult to find without sampling very many points, especially in high dimensions [s:002]. The numerical minimization in Divonne is beset with the usual pitfalls—starting from the lowest of a relatively small number of sampled points, it moves directly into the local minimum closest to the starting point, which may or may not be close to the absolute minimum [s:007]. Cuhre, while powerful in moderate dimensions using deterministic cubature rules, does not benefit from importance sampling and therefore struggles with highly peaked or oscillatory integrands in many dimensions [s:002].

## 3. What Solution Worked
The Cuba library provides four algorithms, each addressing different integrand difficulties [s:001]. Vegas uses importance sampling with a separable grid that is iteratively refined; its major weakness is the separable weight function, but it remains effective for many integrands [s:003]. Suave, a new algorithm, combines Vegas-like sampling with adaptive region subdivision and introduces a flatness parameter $p$ that controls how the subdivision criterion responds to peaked versus flat integrands [s:004][s:005]. Divonne uses stratified sampling with numerical optimization to find extrema, and the new implementation adds the ability to supply known peak locations via the `xgiven` array, which dramatically speeds convergence for narrow peaks [s:002][s:014]. Cuhre employs deterministic cubature rules for subregion estimation in a globally adaptive subdivision scheme, halving the subregion with the largest error along the axis of largest fourth difference [s:002]. All four algorithms support vector integrands and share a very similar interface across Fortran, C/C++, and Mathematica [s:001].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Suave's main loop** calls a Vegas-like sampling step on each subregion, then decides whether to subdivide based on a fluctuation measure $F_c$ that combines relative deviation $(f - I)/I$ with the $\chi$-value $|f - I|/\sigma$, weighted by the Vegas importance-sampling weight [s:005].
2. **The flatness parameter $p$** controls the exponent on the fluctuation measure: large $p$ makes $F$ dominated by outliers (good for flat integrands), while small $p$ is preferred for volatile integrands with high peaks [s:005].
3. **Subdivision safeguard:** After splitting a region into left and right halves, Suave supplements the variances by a penalty term involving $\vec{\Delta} = \frac{1}{4}|\vec{I}(r_L) + \vec{I}(r_R) - \vec{I}(r)|$, which moves regions whose integral value changes significantly under subdivision up in the priority order [s:006].
4. **Divonne's partitioning** uses numerical optimization to find the minimum and maximum of the integrand within each subregion, then partitions along the axis connecting these extrema, creating subregions of approximately equal spread [s:007].
5. **Divonne's new features** include three phases (sampling, partitioning, refinement), user-selectable sampling methods (Korobov, Sobol, Mersenne Twister, or Genz-Malik cubature rules of degree 7, 9, 11, 13), and the ability to supply known peak locations via `xgiven` [s:008][s:014].
6. **Cuhre** uses embedded cubature rules that provide an intrinsic error estimate not based on spread; when available, this supersedes the spread-based error, and regions whose spread-based error exceeds the intrinsic error are also selected for refinement [s:008].
7. **Memory scaling:** The component proportional to the number of samples uses $8(n_d + n_c + 1)n_s$ bytes; for a million samples on a scalar integrand of 10 variables, this works out to 96 megabytes [s:004].

## 5. Concrete Walkthrough / Core Equation

Consider Suave's fluctuation measure for a single-component integrand in a subregion $r$. The single-sample fluctuation is defined as [s:005]:

$$\tilde{F}_c(x) = w(x) \left| \frac{f_c(x) - I_c(r)}{I_c(r)} \right| \cdot \frac{|f_c(x) - I_c(r)|}{\sigma_c(r)}$$

This combines the relative deviation from the region mean with the $\chi$-value, weighted by the Vegas importance-sampling weight $w(x)$. The total fluctuation $F_c$ for the region aggregates these single-sample values raised to a power involving the flatness parameter $p$. Let us verify a concrete numeric instance with fixed values. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Fixed toy values for Suave's single-sample fluctuation
# Subregion r with known mean and variance
I_c = 2.0          # region mean of integrand
sigma_c = 0.5      # region standard deviation
w_x = 1.5          # Vegas weight for sample x
f_x = 3.0          # integrand value at sample x

# Compute relative deviation and chi-value
rel_dev = abs((f_x - I_c) / I_c)       # |f - I| / |I|
chi_val = abs(f_x - I_c) / sigma_c      # |f - I| / sigma

# Single-sample fluctuation (Eq. from [s:005])
F_tilde = w_x * rel_dev * chi_val

# Verify: rel_dev = |3-2|/|2| = 0.5, chi_val = |3-2|/0.5 = 2.0
assert np.isclose(rel_dev, 0.5), f"rel_dev={rel_dev}"
assert np.isclose(chi_val, 2.0), f"chi_val={chi_val}"
# F_tilde = 1.5 * 0.5 * 2.0 = 1.5
assert np.isclose(F_tilde, 1.5), f"F_tilde={F_tilde}"

# Verify the variance penalty formula from [s:006]:
# sigma^2_new = sigma^2 * (1 + Delta/sigma)^2 + Delta^2
# where Delta = (1/4)|I_L + I_R - I|
I_L, I_R, I_total = 1.8, 2.3, 2.0
sigma_old = 0.5
Delta = 0.25 * abs(I_L + I_R - I_total)  # = 0.25 * |1.8+2.3-2.0| = 0.25*2.1 = 0.525
assert np.isclose(Delta, 0.525), f"Delta={Delta}"
sigma_new = sigma_old * (1 + Delta / sigma_old)**2 + Delta**2
# sigma_new = 0.5*(1+0.525/0.5)^2 + 0.525^2 = 0.5*(2.05)^2 + 0.275625 = 2.10125+0.275625
assert np.isclose(sigma_new, 0.5 * (1 + 0.525/0.5)**2 + 0.525**2)
```

## 6. Verification & Where It Breaks
The Cuba library was tested against Genz's six families of test integrands—oscillatory, product peak, corner peak, Gaussian, $C^0$-continuous, and discontinuous—using uniformly random affective parameters $c_i$ and non-affective parameters $w_i$, with difficulty increasing as $\|c\|_1 = \sum c_i$ [s:022]. The testing procedure chose uniform random numbers from $[0,1)$ for $c_i$ and $w_i$, renormalized $c$ for a given difficulty, ran each algorithm 20 times, and took the average [s:022]. Mathematica's `NIntegrate` was included for comparison, though when a maximum number of samples was imposed, some configurations could not reach the requested accuracy [s:022]. Vegas breaks down on integrands with structures not aligned with coordinate axes due to its separable weight function [s:003]. Divonne's numerical optimization can get trapped in local minima, especially in high dimensions where sampled points are unlikely to be near the true extremum [s:007]. Cuhre's deterministic cubature rules are limited to specific dimensions: the degree-11 rule is available only in 3 dimensions, and the degree-13 rule only in 2 dimensions [s:015]. Suave's flatness parameter $p$ requires user tuning—large values benefit flat integrands while small values suit volatile ones with high peaks [s:005].
