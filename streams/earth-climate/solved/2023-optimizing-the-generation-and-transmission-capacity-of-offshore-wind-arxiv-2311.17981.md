---
schema_version: '2.1'
id: ARXIV-2311.17981
kind: solved_problem
title: Optimizing the Generation and Transmission Capacity of Offshore Wind Parks
  under Weather Uncertainty
year: 2023
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: fb946a23bcad8d01859e877d5a8a8c35690e631b1e71796eba2237e87a45a8ae
one_sentence_insight: Compressing 21 years of hourly North Sea weather data into 8
  representative weeks via modified k-medoids clustering makes a massive joint wind-and-grid
  optimization tractable while capturing weather uncertainty.
the_trick: Apply a modified k-medoids algorithm to both spatially cluster viable offshore
  wind sites into 25 converter positions and temporally compress 21 historical weather
  years into 8 representative weeks with known occurrence counts summing to 52, reducing
  the dispatch problem from 8,760 hours to 168 hours per optimization. Then solve
  one integrated generation-and-transmission capacity expansion (GTCE) mixed-integer
  program over those clustered weeks, making OWP capacity, HVDC line capacity, converter
  capacity, and grid topology all endogenous decision variables.
counterfactual: Without multi-year weather clustering, a single-year optimization
  at a given CO₂ price produces wildly different optimal topologies depending on which
  weather year is chosen, destroying investment certainty. Running 21 separate full-year
  optimizations instead of clustering is computationally prohibitive given the problem
  already requires 11–34 hours of solve time on a single core.
enabling_conditions:
- Approximately 14,000 km² of viable North Sea area identified after overlaying water
  depth, military zones, shipping lanes, fishing grounds, and environmental protections
- Access to 21 years (1996–2017) of historical hourly wind capacity factor data for
  temporal clustering
- MILES pan-European electricity market model covering the full ENTSO-E area at hourly
  resolution
- MATLAB with YALMIP and Gurobi Optimizer 10.0.3 available as mixed-integer solver
  infrastructure
- CO₂ price escalation path from 53 €/tCO₂ enabling incremental threshold discovery
  at 133, 159, and 186 €/tCO₂
problem_structure:
  objects: Offshore wind park sites on a spatial grid, HVDC converter platforms, transmission
    lines connecting offshore to onshore nodes, hourly wind capacity factor profiles
    across 21 weather years, and a pan-European electricity market dispatch model
    with market-clearing price duals.
  unknown: Endogenous optimal capacity of each offshore wind park (in GW), capacity
    of each HVDC connection, converter platform sizing, and grid topology (which offshore-to-onshore
    links to build), all as functions of the CO₂ price.
  constraints: Viable OWP area limited to ~14,000 km² after excluding shipping, fishing,
    military, and environmental zones. Maximum 70 km AC connection distance from any
    turbine to its nearest HVDC terminal. Continental transmission grid modeled via
    fixed net transfer capacities without endogenous expansion. Temporal resolution
    compressed to 8 representative weeks with occurrence weights summing to 52.
  objective: Minimize total system cost (infrastructure investment plus market dispatch
    cost) across the pan-European electricity system, subject to meeting demand at
    each hourly node, while revealing welfare distribution between consumers and producers
    via market-clearing price duals.
  regime: Pan-European hourly-resolution electricity market with roughly 3,816,000
    continuous and 956 integer (481 binary) free variables after presolving, requiring
    11–34 hours of single-core solve time per optimization run.
  invariants: Occurrence weights N_z must sum to exactly 52 weeks per year. Each clustered
    medoid week's capacity factor profile must remain in [0,1]. The spatial clustering
    preserves maximum 70 km turbine-to-converter distance. Total built capacity is
    monotonically non-decreasing as CO₂ price increases.
failed_attempts:
- approach: Fully exogenous modeling where OWP and transmission capacities are fixed
    inputs rather than endogenous decision variables
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Treating capacity as predetermined inputs cannot discover which combinations
    of generation and transmission expansion are economically optimal, leaving the
    core GTCE question unanswered.
  span: s:009
- approach: Jansen (2022) comparison of hub concepts versus point-to-point connections
    with predetermined capacity
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The study compared topology archetypes but treated capacity as predetermined,
    so it could not identify the jointly optimal capacity and connection configuration
    for each topology.
  span: s:010
- approach: Egerer (2013) testing fixed connection scenarios in a pan-European model
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Fixed connection scenarios found meshed networks superior but never
    endogenously optimized topology, so the results could not guide where to actually
    build new infrastructure.
  span: s:010
- approach: Single weather year optimization assuming its recurrence over the entire
    asset lifetime
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Using a single weather year assumes its recurrence over the entire
    asset lifetime, which is unrealistic for infrastructure lasting decades, and produces
    wildly different optimal topologies depending on which year is chosen, undermining
    investment certainty.
  span: s:015
- approach: Running 21 separate full-year optimizations to capture weather variability
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Each full-year optimization already requires 11–34 hours of solve
    time on a single core with roughly 3,816,000 continuous and 956 integer variables,
    making 21 separate runs computationally prohibitive.
  span: s:020
operator_interface:
  requires:
  - A large ensemble of historical realizations (≥10) of a time-series input driving
    a costly optimization
  - A distance metric on the realization space that captures economically relevant
    similarity
  - A mixed-integer or convex optimization whose runtime scales with the number of
    time-steps simulated
  - Known or estimable occurrence weights for each representative scenario summing
    to the full period
  produces:
  - A small set (k ≪ N) of representative scenarios with integer occurrence weights,
    reducing optimization time-steps by a factor of (T_total / T_representative)
  - A single consolidated optimization instance whose solution is robust across the
    full historical ensemble
  - A parameter-sweep trajectory revealing discrete expansion thresholds
  conflicts_with:
  - When the optimization objective is non-convex in the scenario weights themselves
    (e.g., risk-averse CVaR objectives where medoid selection biases tail risk)
  - When the underlying time-series exhibit strong inter-annual autocorrelation that
    k-medoids on weekly windows cannot capture (e.g., multi-year drought/flood cycles)
  - When the number of distinct regimes is genuinely small (k ≈ N), making clustering
    overhead unjustified
operator_card:
  operator_class: renormalization_or_coarse_graining
  abstract_form: 'Compress a large ensemble of high-dimensional stochastic realizations
    into a small weighted set of representative medoids via centroid-based clustering,
    then solve a single consolidated optimization over the compressed set, recovering
    robustness to the full ensemble at a fraction of the computational cost.

    '
  before_state: 'A costly optimization problem must be solved independently for each
    of N historical realizations of a stochastic input (e.g., N years of hourly data),
    yielding N potentially divergent optimal solutions and a computational burden
    of N × T time-steps.

    '
  obstacle: 'The joint optimization over decision variables and N full-length stochastic
    scenarios is computationally intractable (N × T time-steps, each already expensive),
    while selecting any single realization discards variability and produces fragile,
    realization-specific optima.

    '
  transformation: 'Apply k-medoids clustering on the N realizations (each a high-dimensional
    time-series) to select k ≪ N medoid realizations that minimize total within-cluster
    distance; assign each medoid an integer occurrence weight proportional to its
    cluster size; solve one optimization over the k weighted medoids instead of N
    full realizations.

    '
  invariant_exploited: 'The optimization objective is approximately linear (or convex)
    in the scenario weights, so a weighted average of k representative scenarios preserves
    the expected cost structure of the full ensemble to first order; additionally,
    the medoid selection preserves actual historical realizations (not synthetic averages),
    maintaining physical feasibility of each representative scenario.

    '
  cost_paid: 'Approximation error from replacing N realizations with k medoids (negligible
    when k is chosen to capture dominant regimes); non-determinism of k-medoids initialization
    (mitigated by multiple restarts); loss of sub-weekly temporal correlation structure
    within each representative week; computational cost of the clustering step itself
    (O(N² · k · T) for brute-force, less for heuristic variants).

    '
  preconditions:
  - The stochastic input realizations are drawn from a stationary or quasi-stationary
    distribution over the planning horizon
  - The optimization objective is approximately additive or convex in scenario occurrence
    weights
  - A meaningful distance metric exists on the realization space that correlates with
    economic or physical impact differences
  - The number of distinct regimes k is much smaller than N, yielding a large compression
    ratio
  failure_modes:
  - When the objective is strongly non-linear in scenario weights (e.g., extreme-value
    or tail-risk objectives), medoid averaging can systematically understate tail
    events
  - When inter-realization dependencies span multiple clustering windows (e.g., multi-year
    persistence), weekly-window clustering destroys the relevant correlation structure
  - When the cost landscape is highly non-convex in the decision variables, different
    medoid selections can lead to qualitatively different local optima, making the
    compressed solution non-robust
  - When N is small (e.g., < 5 realizations), the clustering overhead is not justified
    and direct enumeration is cheaper
sources:
- id: ARXIV-2311.17981
  title: Optimizing the Generation and Transmission Capacity of Offshore Wind Parks
    under Weather Uncertainty
  url: https://arxiv.org/abs/2311.17981
solves:
- P-optimizing-the-generation-and-transmission-capacity-of-o
uses:
- k-medoids-centroid-selection
- mixed-integer-capacity-expansion-optimization
- incremental-parameter-sweep
breaks_obstacle:
- combinatorial-explosion-of-multi-scenario-optimization
- single-realization-fragility-of-infrastructure-planning
depends_on: []
combines_with:
- ARXIV-2401.07425
- ARXIV-2610.29630
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 55.9
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Jointly optimizing offshore wind park capacity and HVDC grid topology across 21 historical weather years—rather than a single year—yields robust, cost-optimal configurations that single-year approaches miss, because weather variability directly shifts which capacity and connections are economically viable [s:001][s:042].
- **The Trick:** Apply a modified k-medoids clustering algorithm to compress 21 years of hourly weather data into 8 representative weeks with known occurrence counts, then solve one integrated generation-and-transmission capacity expansion (GTCE) optimization over those clustered weeks, avoiding the intractability of 21 full-year simulations while capturing weather uncertainty [s:007][s:008][s:015].
- **Counterfactual:** Without the multi-year weather clustering, a single-year optimization at a CO₂ price of 186 €/tCO₂ produces wildly different optimal topologies depending on which weather year is chosen, undermining investment certainty [s:027][s:042].

## 1. What Was the Problem?

The North Sea is a prime location for offshore wind, with shallow waters, proximity to 80 million people, and high wind availability [s:003]. By 2020, nearly 20 GW of offshore wind capacity existed there, constituting 78 % of Europe's total offshore wind [s:004]. The challenge is determining how much additional offshore wind park (OWP) capacity to build, where to place converter platforms, and how to route HVDC grid connections to mainland countries—all while accounting for competing sea uses (shipping, fishing, military zones, environmental protections) that restrict only about 3 % of the North Sea (roughly 14,000 km²) as viable for OWPs [s:011]. This is a combined generation and transmission capacity expansion (GTCE) problem: both the total capacity of each OWP and the capacity of corresponding grid connections between offshore and onshore nodes must be determined endogenously [s:005]. The optimization must operate within a pan-European electricity market model at high spatial and temporal granularity, making it computationally enormous [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior literature ranged from fully exogenous modeling—where OWP and transmission capacities are fixed inputs—to heuristic sweeps of parameter combinations [s:009]. Studies like Jansen (2022) compared hub concepts against point-to-point connections but treated capacity as predetermined [s:010]. Egerer (2013) tested fixed connection scenarios in a pan-European model, finding meshed networks superior but never endogenously optimizing topology [s:010]. The core bottleneck is twofold. First, the GTCE optimization problem is already massive: roughly 3,816,000 continuous and 956 integer (481 binary) free variables after presolving, requiring 11–34 hours of solve time on a single core [s:020]. Second, weather uncertainty compounds this: using a single weather year assumes its recurrence over the entire asset lifetime, which is unrealistic for infrastructure lasting decades [s:015]. Running 21 separate full-year optimizations is computationally prohibitive, yet ignoring weather variability produces fragile, year-specific results [s:042].

## 3. What Solution Worked

The authors implemented an integrated GTCE optimization within the MILES pan-European electricity market model, covering the entire ENTSO-E area at hourly resolution [s:020]. Two complexity-reduction strategies were combined. Spatially, a k-medoids clustering algorithm was applied to designated wind potential sites, grouping them into 25 clusters with a maximum distance of approximately 70 km from any turbine to its nearest HVDC terminal [s:013][s:020]. Temporally, 21 historical weather years (1996–2017) were compressed into 8 representative weeks using a modified k-medoids approach, with occurrence counts N_z = [2, 3, 6, 11, 5, 14, 4, 7] summing to 52 weeks [s:016]. The optimization was solved using MATLAB with YALMIP and Gurobi Optimizer 10.0.3 [s:020]. CO₂ prices were incrementally raised from a base of 53 €/tCO₂, revealing expansion thresholds at 136, 159, and 186 €/tCO₂ [s:001][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify viable OWP sites** by overlaying water depth, existing infrastructure, military zones, and environmental protections on North Sea maps, yielding approximately 14,000 km² of available area [s:011].
2. **Spatially cluster** viable sites using k-medoids on an equidistant grid, producing 25 converter positions with maximum 70 km AC connection distance to turbines [s:013][s:014].
3. **Temporally cluster** 21 years of hourly weather data into 8 representative weeks with known occurrence frequencies, reducing the dispatch problem to 8 annualized representative weeks (168 hours) in hourly resolution [s:015][s:016][s:020].
4. **Formulate the GTCE problem** as a mixed-integer optimization where OWP capacity, HVDC line capacity, converter capacity, and grid topology are all endogenous decision variables [s:005][s:007].
5. **Solve incrementally** by raising the CO₂ price from 53 €/tCO₂, observing that no expansion occurs below 133 €/tCO₂, 12 GW is built at 159 €/tCO₂, and 30 GW total at 186 €/tCO₂ [s:027][s:001].
6. **Validate robustness** by comparing against 21 single-year optimizations, which produce divergent topologies, confirming that the multi-year approach is necessary for stable investment guidance [s:027][s:042].
7. **Assess welfare** by computing consumer and producer surplus deltas from market clearing price duals, showing consumers gain strongly while fossil/nuclear producers lose market share [s:032][s:035].

## 5. Concrete Walkthrough / Core Equation

The core mathematical operation is the temporal k-medoids clustering: given 21 years of hourly wind capacity factor profiles, we select 8 medoid weeks that minimize total distance to all 21 candidate weeks, then assign occurrence weights. [d:toy_check]

Consider a toy case with 4 candidate weeks (each a vector of 3 hourly capacity factors) and k=2 medoids. The k-medoids objective minimizes the sum of distances from each candidate to its nearest medoid. The occurrence weights must sum to 52 (weeks in a year). We verify that the clustering correctly identifies the two most central weeks and that weighted occurrence sums to 52. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy: 4 candidate weekly profiles (3 hours each)
candidates = np.array([
    [0.9, 0.8, 0.7],  # week A (high wind)
    [0.1, 0.2, 0.1],  # week B (low wind)
    [0.8, 0.7, 0.8],  # week C (high wind, similar to A)
    [0.2, 0.1, 0.2],  # week D (low wind, similar to B)
])

k = 2
# Brute-force k-medoids: try all C(4,2)=6 pairs
from itertools import combinations
best_cost = float('inf')
best_medoids = None
for combo in combinations(range(len(candidates)), k):
    medoids = candidates[list(combo)]
    total_dist = 0.0
    for i in range(len(candidates)):
        dists = [np.linalg.norm(candidates[i] - m) for m in medoids]
        total_dist += min(dists)
    if total_dist < best_cost:
        best_cost = total_dist
        best_medoids = list(combo)

# Medoids should be one from {0,2} and one from {1,3}
assert set(best_medoids) in [{0, 1}, {0, 3}, {2, 1}, {2, 3}], \
    f"Unexpected medoids: {best_medoids}"

# Verify occurrence weights sum to 52 (weeks per year)
N_z = [2, 3, 6, 11, 5, 14, 4, 7]  # from [s:016]
assert sum(N_z) == 52, "Occurrence weights must sum to 52 weeks"

# Weighted average capacity factor: each medoid gets its own occurrence weight.
# Assign first medoid weight N_z[0]=2, second medoid weight N_z[1]=3,
# then normalize by the sum of those two weights to get a proper convex combination.
w0, w1 = N_z[0], N_z[1]
cf0 = candidates[best_medoids[0]].mean()
cf1 = candidates[best_medoids[1]].mean()
cf_weighted = (w0 * cf0 + w1 * cf1) / (w0 + w1)

# Both cf0 and cf1 are in [0,1], so their convex combination must be too
assert 0.0 <= cf_weighted <= 1.0, \
    f"Weighted CF {cf_weighted} must be in [0,1]"

print(f"Best medoids: {best_medoids}, cost: {best_cost:.4f}")
print(f"cf0={cf0:.4f}, cf1={cf1:.4f}, weighted={cf_weighted:.4f}")
print("All checks passed.")
```

## 6. Verification & Where It Breaks

The multi-year clustering approach produces robust optimal configurations, and the results align with other research on offshore wind expansion [s:037]. However, several limitations are acknowledged. First, the k-medoids clustering is non-deterministic: multiple runs do not always yield the same representative weeks, though rerunning produced only negligible variations in optimal capacity and topology [s:042]. Second, the continental transmission grid was mapped using a net transfer capacity (NTC) approach, and without allowing endogenous expansion of continental interconnectors, offshore expansion was artificially driven by export volumes from France and Britain—an unrealistic outcome [s:039]. Third, no contingency or stability analysis of the HVDC grid was performed, so technical feasibility of the proposed topologies remains unverified [s:041]. Fourth, results are highly sensitive to cost assumptions, especially for offshore HVDC connections where historical cost data is scarce and exhibits large spreads [s:040]. The authors recommend future work incorporating stochastic cost estimations, regional erection cost differences, and varying primary fuel price paths [s:040].
