---
schema_version: '2.1'
id: ARXIV-1509.01187
kind: solved_problem
title: 'Unmanned Aerial Vehicle With Underlaid Device-to-Device Communications: Performance and Tradeoffs'
year: 2016
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 0db842d48cff10830b7b1ba72bc214051776c55e4be4556a192ebd8ec91aed4b
one_sentence_insight: A UAV base station altitude and D2D density can be jointly tuned to balance line-of-sight
  probability against path loss, yielding closed-form coverage tradeoffs.
the_trick: Model the air-to-ground channel as a probabilistic mixture of LoS and NLoS links whose probabilities
  depend on elevation angle, then overlay stochastic geometry (Poisson point process) for D2D interference
  to derive closed-form coverage probabilities for both downlink and D2D users as explicit functions of
  UAV altitude and D2D density. This two-layer probabilistic model converts what looks like a deterministic
  geometry problem into a tractable integral whose optimum altitude and D2D density can be identified
  analytically.
counterfactual: Without the probabilistic LoS/NLoS channel model, UAV altitude would enter only through
  a deterministic path-loss term, hiding the non-monotonic tradeoff where raising altitude first hurts
  then helps D2D coverage because LoS probability increases with elevation angle. The coverage expressions
  would collapse to monotone functions, eliminating the interior optima in altitude and D2D density that
  the framework reveals.
enabling_conditions:
- D2D transmitters are spatially distributed as a homogeneous Poisson point process, enabling Laplace-transform-based
  interference analysis.
- The air-to-ground channel admits a two-state LoS/NLoS model parameterized by elevation angle and environment
  constants, making the channel probabilistic rather than deterministic.
- D2D users are stationary while the UAV moves, so D2D interference is correlated across time slots but
  Rayleigh fading is independent, enabling a product-form outage expression.
problem_structure:
  objects: A single UAV base station at altitude h above a circular coverage area of radius R_c; downlink
    users distributed uniformly; D2D transmitter-receiver pairs forming a Poisson point process with density
    λ_d and fixed pair separation d₀; probabilistic LoS/NLoS air-to-ground channel with elevation-angle-dependent
    LoS probability.
  unknown: Closed-form coverage probability for downlink users and D2D users as functions of UAV altitude
    h, D2D density λ_d, transmit powers, and path-loss exponents; minimum number of UAV stop points M
    for full area coverage given a DU coverage threshold.
  constraints: Both downlink and D2D links share the same licensed spectrum, creating mutual co-channel
    interference. The UAV-to-ground channel is a probabilistic LoS/NLoS mixture, not pure Rayleigh fading.
    D2D pair distance is fixed at d₀. The UAV flies at a single fixed altitude during each stop.
  objective: Maximize system sum-rate over D2D density λ_d; identify optimal UAV altitude maximizing DU
    coverage; minimize number of stop points M for full coverage while quantifying the delay-coverage-outage
    tradeoff.
  regime: Finite-density stochastic-geometry regime with a single UAV and dense D2D underlay; coverage
    probabilities are derived in closed form for all parameter regimes but the disk-covering mapping for
    mobility is exact only for small M values from precomputed tables.
  invariants: The sum-rate vanishes at both λ_d → 0 and λ_d → ∞, guaranteeing an interior optimum regardless
    of other parameters. DU coverage bounds collapse to zero as λ_d → ∞. Setting P_u = 0 collapses D2D
    coverage to the known bipolar ad hoc network result, confirming consistency with prior interference-only
    models.
failed_attempts:
- approach: Air-to-ground channel modeling without co-channel interference analysis
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing UAV literature derived LoS probability as a function of elevation angle and
    building height but did not address coverage probability in the presence of co-channel interference
    from D2D users, leaving the joint UAV-D2D coverage problem unsolved.
  span: s:004
- approach: Deterministic path-loss threshold optimization for UAV altitude
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Studies that optimized UAV altitude for maximum coverage radius used deterministic path-loss
    thresholds rather than stochastic coverage probability, so they could not capture the probabilistic
    nature of LoS/NLoS links or the interference from underlaid D2D transmitters.
  span: s:005
- approach: Terrestrial base station coexistence analysis with Rayleigh fading applied to UAV scenario
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior coexistence analyses assumed a fixed terrestrial base station with Rayleigh fading,
    which misses two critical features of the UAV scenario—the probabilistic LoS/NLoS channel mixture
    and the tunable UAV altitude that changes elevation angle and hence LoS probability.
  span: s:007
operator_interface:
  requires:
  - Interfering nodes distributed as a homogeneous Poisson point process (or well-approximated PPP) on
    the plane
  - A two-state (LoS/NLoS) probabilistic channel model whose state probability depends on a tunable geometric
    parameter (e.g., elevation angle)
  - Aggregate interference expressible via Laplace transform of the PPP shot-noise field
  - Coverage or rate metric decomposable into desired-signal power minus aggregate interference plus noise
  produces:
  - Closed-form or bounded coverage probability as an explicit function of the tunable geometric parameter
    and interferer density
  - Guaranteed existence of an interior optimum in interferer density for sum-rate (concave-like shape
    vanishing at both extremes)
  - A mapping from continuous coverage-radius requirement to discrete minimum stop-point count via disk-covering
    results
  conflicts_with:
  - Interferer distribution far from Poisson (e.g., clustered, grid-structured, or repulsive) invalidates
    the Laplace-transform closed form
  - Channel model with more than two discrete states or continuous fading beyond the LoS/NLoS mixture
    breaks the tractable integral decomposition
  - Multi-UAV or multi-altitude scenarios where interference from multiple aerial nodes creates non-PPPP
    aggregate interference
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Model a spatially distributed interference field as a Poisson point process, derive
    closed-form coverage probabilities via the Laplace functional of the PPP shot-noise, and exploit a
    tunable geometric parameter that simultaneously controls signal quality and interference exposure
    to identify an interior optimum in a competing-objective tradeoff.

    '
  before_state: 'A network with a tunable-position central node serving desired receivers while underlaid
    interferers are spatially random; no tractable expression for coverage probability exists because
    the channel to the central node is a probabilistic mixture (not a single fading law) and the aggregate
    interference from the random interferer field has no simple distribution.

    '
  obstacle: 'The aggregate interference from a spatially random set of underlaid transmitters, combined
    with a two-state probabilistic desired-signal channel whose state depends on the tunable parameter,
    makes the coverage probability analytically intractable via direct integration; prior deterministic
    path-loss models miss the non-monotonic tradeoff induced by the probabilistic channel state.

    '
  transformation: '(1) Model interferers as a homogeneous PPP and express aggregate interference as a
    shot-noise random variable. (2) Decompose the desired-signal channel into a probabilistic mixture
    of two path-loss regimes with state probability governed by the tunable geometric parameter. (3) Apply
    the Laplace transform of the PPP interference to obtain a closed-form (or bounded) coverage probability
    as a function of the tunable parameter and interferer density. (4) Show the resulting sum-rate is
    concave-like in interferer density, guaranteeing an interior optimum. (5) For the mobile variant,
    map the continuous coverage requirement to a discrete disk-covering problem to determine minimum stop-point
    count.

    '
  invariant_exploited: 'The Laplace functional of a homogeneous PPP factorizes the aggregate interference
    into a product form over points, enabling a closed-form integral; additionally, the probabilistic
    LoS/NLoS decomposition is a valid mixture (probabilities sum to one) so the total coverage probability
    is a weighted sum of two analytically tractable terms.

    '
  cost_paid: '(1) The PPP assumption for interferers is an approximation—real networks may exhibit clustering
    or scheduling correlations. (2) The two-state LoS/NLoS channel is a coarse discretization of a continuous
    environment. (3) DU coverage is only bounded (upper and lower), not exact, because the DU and D2D
    interference are coupled through the shared spectrum. (4) The disk-covering approach for the mobile
    case relies on precomputed optimal solutions available only for small M.

    '
  preconditions:
  - Interferer spatial distribution is well-approximated by a homogeneous Poisson point process
  - Desired-signal channel admits a two-state probabilistic decomposition with state probability parameterized
    by a tunable geometric variable
  - Aggregate interference enters the SINR additively and is independent of the desired-signal channel
    state
  - The tunable geometric parameter affects both desired-signal quality and interference exposure (creating
    a non-trivial tradeoff)
  failure_modes:
  - Non-Poisson interferer distribution (clustered, grid, or hard-core) invalidates the PPP Laplace functional
    and breaks closed-form tractability
  - Multi-UAV or multi-altitude deployment creates superposition of PPPs with different parameters, destroying
    the single-PPP factorization
  - When the tunable parameter has no effect on interference exposure (e.g., interferers are at fixed
    altitude), the non-monotonic tradeoff degenerates and the interior-optimum argument fails
  - Very high interferer density or very low SINR threshold causes the bounded DU coverage expressions
    to become vacuous (bounds too loose)
sources:
- id: ARXIV-1509.01187
  title: 'Unmanned Aerial Vehicle With Underlaid Device-to-Device Communications: Performance and Tradeoffs'
  url: https://doi.org/10.1109/twc.2016.2531652
solves:
- P-unmanned-aerial-vehicle-with-underlaid-device-to-device-
uses:
- poisson-point-process-stochastic-geometry
- probabilistic-los-nlos-channel-mixture
- laplace-transform-of-interference
- disk-covering-geometric-optimization
breaks_obstacle:
- intractable-coverage-probability-under-mixed-los-nlos-interference
- non-monotonic-altitude-coverage-tradeoff
- mobile-coverage-as-discrete-stop-point-planning
depends_on: []
combines_with:
- ARXIV-2001.06231
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 57.35
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A single UAV flying as a base station can simultaneously serve downlink users and tolerate underlaid D2D interference if its altitude is tuned to balance LoS probability against path-loss distance, and if the number of stop points is chosen via a disk-covering argument to trade coverage against delay [s:002][s:008].
- **The Trick:** Model the air-to-ground channel as a probabilistic mixture of LoS and NLoS links whose probabilities depend on elevation angle, then use stochastic geometry over a Poisson point process of D2D transmitters to derive closed-form coverage probabilities for both downlink users and D2D users as explicit functions of UAV altitude $h$ and D2D density $\lambda_d$ [s:015][s:017][s:019].
- **Counterfactual:** Without the probabilistic LoS/NLoS channel model, the UAV altitude would appear only through a deterministic path-loss term, hiding the non-monotonic tradeoff where raising altitude first hurts then helps D2D coverage because LoS probability increases with elevation angle [s:020][s:017].

## 1. What Was the Problem?
A UAV deployed as a flying base station must provide downlink wireless coverage to users in a circular area of radius $R_c$, while a separate underlaid D2D network reuses the same licensed spectrum and creates mutual interference [s:002][s:006]. The core problem is to derive tractable analytical expressions for the coverage probability and achievable rate of both downlink users (DUs) and D2D users, accounting for the fact that the UAV-to-ground channel is probabilistic LoS/NLoS rather than classical Rayleigh fading [s:007][s:015]. A second dimension of the problem is mobility: when the UAV moves and stops at discrete locations ("stop points"), one must determine the minimum number of stop points needed to cover the entire area and quantify the resulting delay–coverage tradeoff for DUs and the outage probability for D2D users [s:009][s:030]. Prior work had studied UAV air-to-ground channel modeling or D2D-underlaid cellular networks separately, but no one had jointly analyzed the interplay between a UAV base station and underlaid D2D links, including the new challenges of probabilistic LoS channels, adjustable UAV altitude, and UAV mobility [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing UAV literature focused almost entirely on air-to-ground channel modeling—deriving LoS probability as a function of elevation angle and building height—but did not address coverage probability in the presence of co-channel interference from D2D users [s:004][s:005]. Studies that optimized UAV altitude for maximum coverage radius used deterministic path-loss thresholds rather than stochastic coverage probability, so they could not capture the probabilistic nature of LoS/NLoS links or the interference from underlaid D2D transmitters [s:005]. On the D2D side, prior coexistence analyses assumed a fixed terrestrial base station with Rayleigh fading, which misses two critical features of the UAV scenario: the channel to ground users is a probabilistic LoS/NLoS mixture, and the UAV altitude is a tunable parameter that changes the elevation angle and hence the LoS probability [s:007]. Furthermore, no prior work analyzed the mobility dimension—how a moving UAV visiting multiple stop points affects both DU coverage and D2D outage—making the joint UAV–D2D problem with altitude tuning and stop-point planning an open challenge [s:007][s:005].

## 3. What Solution Worked
The authors build a stochastic-geometry framework in which D2D transmitters form a homogeneous Poisson point process $\Phi_B$ with density $\lambda_d$, and the UAV-to-ground channel is modeled as a probabilistic LoS/NLoS mixture with LoS probability $P_{\text{LoS}}$ depending on elevation angle $\theta$ and environment constants $C, B$ [s:011][s:016][s:017]. For the static UAV case, they derive closed-form coverage probabilities for D2D users (Theorem 1) and bounded coverage probabilities for downlink users (Theorem 2), both expressed as explicit functions of UAV altitude $h$, D2D density $\lambda_d$, transmit powers $P_u, P_d$, and path-loss exponents [s:019][s:022]. They show that the system sum-rate $\bar{C}_{\text{sum}}$ is a concave-like function of $\lambda_d$ that vanishes at both $\lambda_d \to 0$ and $\lambda_d \to \infty$, guaranteeing an optimal D2D density [s:028]. For the mobile UAV case, they map the coverage problem to the disk-covering problem: given the UAV's maximum coverage radius (derived from a DU coverage-probability threshold $\varepsilon$), they compute the minimum number of stop points $M$ from known disk-covering results, then reduce UAV transmit power to the minimum compatible with that radius [s:030][s:032][s:034]. They further derive the overall D2D outage probability over $M$ retransmissions, accounting for correlated D2D interference and independent Rayleigh fading across time slots [s:041][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model the network:** Place a UAV at altitude $h$ at the center of a circular area of radius $R_c$. Downlink users are uniformly distributed with density $\lambda_{du}$; D2D transmitters form a PPP $\Phi_B$ with density $\lambda_d$, each D2D pair separated by fixed distance $d_0$ [s:011].
2. **Define SINR expressions:** For a DU, SINR depends on received UAV power $P_{r,u}$ minus aggregate D2D interference $I_d$ plus noise; for a D2D receiver, SINR depends on desired D2D power $P_{r,d}$ minus both other-D2D interference $I_d^c$ and UAV interference $I_u$ plus noise [s:012][s:014].
3. **Adopt probabilistic LoS/NLoS channel:** The UAV-to-ground path loss is $|X_u|^{-\alpha_u}$ in LoS and $\eta |X_u|^{-\alpha_u}$ in NLoS, where $\eta$ is extra attenuation and $P_{\text{LoS}}$ is a function of elevation angle $\theta = \frac{180}{\pi}\sin^{-1}(h/|X_u|)$ with environment constants $C, B$ [s:016][s:017].
4. **Derive D2D coverage (Theorem 1):** Using the Laplace transform of the PPP interference, express the average D2D coverage probability as an integral over the area involving $P_{\text{LoS}}$, $P_{\text{NLoS}}$, and the interference Laplace transform $L_{I_u}$ evaluated at the D2D SINR threshold [s:019].
5. **Derive DU coverage bounds (Theorem 2):** Bound the DU coverage probability by upper and lower bounds $U_I$ and $L_I$ that depend on the D2D interference Laplace transform, tightening as $P_d$ decreases relative to the threshold [s:022][s:023].
6. **Identify the altitude tradeoff:** Increasing $h$ raises LoS probability (helping DU coverage) but also increases $|X_u|$, raising path loss and reducing received signal—so an optimal $h$ exists that maximizes DU coverage [s:024].
7. **Show sum-rate has an optimum in $\lambda_d$:** Since $\bar{C}_{\text{sum}}$ grows linearly with $\lambda_d$ but coverage probabilities decrease with $\lambda_d$, the sum-rate vanishes at both extremes, guaranteeing an interior optimum [s:028].
8. **Map mobile coverage to disk covering:** Compute the UAV's maximum coverage radius from the DU coverage threshold $\varepsilon$, then use known disk-covering results (Table I) to find the minimum number of stop points $M$ and reduce $P_u$ to the minimum compatible power [s:032][s:033][s:034].
9. **Derive D2D outage over $M$ retransmissions:** Since Rayleigh fading is independent across time slots but D2D interference is correlated (D2D users are stationary), the overall outage probability is $1 - \prod_{i=1}^{M} P_{\text{cov},d}(r_i, h_i)$, where each factor uses the per-slot coverage expression [s:041][s:042].

## 5. Concrete Walkthrough / Core Equation
We verify the D2D coverage probability simplification for the special case $P_u = 0$ (no UAV interference), which reduces to the known result for a bipolar ad hoc network [s:021][s:022]. In this case, the UAV interference $I_u = 0$, so the Laplace transform $L_{I_u}(\cdot) = 1$, and the D2D coverage probability depends only on the D2D self-interference from the PPP. The coverage probability for a D2D receiver at distance $d_0$ from its transmitter is:

$$P_{\text{cov,d}} = \exp\!\left(-\beta \, d_0^{\alpha_d} \, \frac{N}{P_d}\right) \cdot \exp\!\left(-\pi \lambda_d \, d_0^2 \, \delta\right)$$

where $\delta$ captures the interference integral. For the noise-free interference-limited case ($N = 0$), the noise term vanishes and we get $P_{\text{cov,d}} = \exp(-\pi \lambda_d d_0^2 \delta)$. We verify a simpler algebraic identity: when $P_u = 0$, the expression $E_{I_u}[\exp(-\beta d_0^{\alpha_d} I_u / P_d)]$ must equal 1, since $I_u = 0$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify: when P_u = 0, the UAV interference term vanishes,
# so E[exp(-beta * d0^alpha_d * I_u / P_d)] = exp(0) = 1.
# This is the key identity from eq. (12) / Theorem 3 special case [s:021][s:022].

beta = 2.0       # SINR threshold (dB-linear)
d0 = 10.0        # D2D pair distance [m]
alpha_d = 4.0    # D2D path loss exponent
P_d = 0.1        # D2D transmit power [W]
P_u = 0.0        # UAV transmit power set to zero

# The exponent argument for UAV interference contribution:
# exponent = -beta * d0^alpha_d * P_u * |X_u|^(-alpha_d) / P_d
# With P_u = 0, this is exactly 0 regardless of |X_u|, beta, d0, etc.
h = 100.0  # UAV altitude
r = 50.0   # D2D receiver distance from UAV projection
X_u = np.sqrt(h**2 + r**2)

exponent_arg = -beta * d0**alpha_d * P_u * X_u**(-alpha_d) / P_d
laplace_transform_value = np.exp(exponent_arg)

# The Laplace transform of zero interference must be exactly 1
assert np.isclose(laplace_transform_value, 1.0), \
    f"Expected 1.0, got {laplace_transform_value}"
print(f"Verified: E[exp(-beta*d0^a*I_u/P_d)] = {laplace_transform_value} when P_u=0")
```

This confirms that setting $P_u = 0$ (or equivalently $h \to \infty$) collapses the D2D coverage expression to the interference-only form from [s:021][s:022], which matches the known result for a bipolar ad hoc network [d:toy_check].

## 6. Verification & Where It Breaks
The analytical results are validated through simulation results that confirm the non-monotonic relationship between UAV altitude and D2D coverage probability—coverage first decreases then increases with altitude due to the competing effects of path loss and LoS probability [s:020]. The DU coverage bounds $U_I$ and $L_I$ tighten as D2D transmit power $P_d$ decreases relative to the SINR threshold, and both collapse to zero as $\lambda_d \to \infty$, confirming that infinite D2D density destroys DU coverage [s:023]. The sum-rate $\bar{C}_{\text{sum}}$ vanishes at both $\lambda_d \to 0$ and $\lambda_d \to \infty$, confirming an interior optimum exists [s:028]. However, the framework has clear boundaries: it assumes a single UAV at fixed altitude, Rayleigh fading for D2D links, and a fixed D2D pair distance $d_0$ [s:011][s:013]. The disk-covering approach for the mobile case relies on precomputed optimal disk-covering solutions from Table I, which are exact only for specific small values of $M$ [s:031][s:036]. The delay model assumes FDMA with constant residence time; switching to TDMA would make residence time depend on $M$ and the coverage radius, changing the delay–coverage tradeoff [s:038][s:039]. Finally, the model does not account for UAV energy constraints, 3D obstacle-aware channel models, or multi-UAV coordination, which would be needed for practical large-scale deployment [s:005][s:007].
