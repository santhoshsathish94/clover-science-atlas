---
schema_version: '2.1'
id: ARXIV-1509.01187
kind: solved_problem
title: 'Unmanned Aerial Vehicle With Underlaid Device-to-Device Communications: Performance
  and Tradeoffs'
year: 2016
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 0db842d48cff10830b7b1ba72bc214051776c55e4be4556a192ebd8ec91aed4b
one_sentence_insight: Raising a UAV base station improves its line-of-sight link but
  increases path loss and D2D interference geometry, creating a non-monotonic altitude
  tradeoff with no universally optimal height.
the_trick: Model the air-to-ground channel as a probabilistic mixture of LoS and NLoS
  components whose weights depend on elevation angle (and thus altitude), then overlay
  a homogeneous Poisson point process for D2D transmitters so that stochastic geometry
  yields closed-form coverage probabilities for both downlink and D2D users as explicit
  functions of UAV altitude h and D2D density λ_d. This lets the competing effects
  of LoS probability gain and path-loss penalty be read directly off the same formula,
  revealing the non-monotonic tradeoff.
counterfactual: Without the probabilistic LoS/NLoS mixture, altitude enters only through
  deterministic path loss, which monotonically degrades signal — hiding the fact that
  higher altitude also raises LoS probability and can improve coverage in certain
  regimes. The key design insight (that neither very low nor very high altitude is
  universally best) would remain invisible.
enabling_conditions:
- Air-to-ground channel admits a tractable probabilistic LoS/NLoS model parameterized
  by elevation angle and environment constants C and B.
- D2D transmitter locations can be modeled as a homogeneous Poisson point process,
  enabling Laplace-transform-based interference analysis.
- D2D pair distance d0 is fixed and known, decoupling D2D link quality from stochastic
  geometry of other pairs.
- UAV altitude h is a free design parameter that continuously tunes the LoS probability
  and path loss simultaneously.
problem_structure:
  objects: A UAV base station at altitude h above the center of a circular coverage
    area of radius R_c; ground downlink users distributed uniformly; D2D transmitter-receiver
    pairs whose locations follow a homogeneous PPP with density λ_d; probabilistic
    LoS/NLoS air-to-ground channel with elevation-angle-dependent LoS probability;
    aggregate interference from D2D and UAV links.
  unknown: Closed-form coverage probability and average rate for both downlink users
    and D2D users as functions of UAV altitude h, D2D density λ_d, transmit powers,
    and SINR threshold β; plus the minimum number of stop points M for a mobile UAV
    to cover the full area.
  constraints: UAV link follows probabilistic LoS/NLoS model (not Rayleigh fading);
    D2D users reuse the same licensed spectrum as the UAV downlink; D2D pair distance
    d0 is fixed; D2D user locations are static across time slots (correlated interference);
    FDMA access with fixed residence time per stop point for the mobile case.
  objective: Maximize or characterize coverage probability and sum-rate for both downlink
    and D2D users as explicit functions of altitude and D2D density, identifying optimal
    operating points and the delay-outage tradeoff for mobile UAV deployment.
  regime: Finite-density PPP regime with fixed path-loss exponents; interference-limited
    or noise-limited depending on transmit powers; static or slow-moving UAV with
    discrete stop points; urban/suburban environment where LoS probability varies
    with elevation angle.
  invariants: Total D2D density λ_d and pair distance d0 are fixed across the coverage
    area; the LoS/NLoS channel model parameters C and B are environment constants;
    the UAV altitude h is the single scalar design variable controlling both LoS probability
    and distance-dependent path loss.
failed_attempts:
- approach: Pure air-to-ground channel modeling without coverage probability analysis
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior work derived LoS probability as a function of elevation angle
    and characterized path loss, but never computed coverage probability as a stochastic
    metric, leaving the key performance question unanswered.
  span: s:004
- approach: Deterministic coverage analysis for optimal UAV altitude
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Studies on optimal UAV altitude compared deterministic path loss
    to a threshold to find maximum coverage radius, which cannot capture the probabilistic
    nature of LoS/NLoS transitions or the stochastic interference from co-channel
    D2D users.
  span: s:005
- approach: D2D coexistence analysis assuming Rayleigh fading for the base station
    link
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing D2D coexistence work assumed classical Rayleigh fading for
    the base station link, which does not capture the probabilistic LoS/NLoS nature
    of air-to-ground channels and therefore misrepresents the interference landscape
    seen by D2D users.
  span: s:007
- approach: UAV deployment analysis ignoring D2D underlay interference
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: No prior work simultaneously addressed the probabilistic LoS/NLoS
    UAV channel, adjustable altitude as a design parameter, and the interplay between
    UAV downlink and underlaid D2D interference, making it impossible to isolate the
    altitude-D2D density tradeoff.
  span: s:007
operator_interface:
  requires:
  - A spatially distributed set of interfering nodes modeled as a homogeneous Poisson
    point process with known density
  - A two-component (LoS/NLoS) channel model whose mixing probability depends on a
    tunable geometric parameter (e.g., altitude) via an elevation-angle-dependent
    logistic function
  - SINR threshold-based coverage criterion with additive Gaussian noise and power-law
    path loss
  - Fixed or bounded pair distance for the desired link in the underlaid network
  produces:
  - Closed-form coverage probability for each network tier as an explicit function
    of the tunable geometric parameter and interferer density
  - Identification of non-monotonic tradeoff curves revealing optimal parameter settings
  - Upper and lower bounds on coverage probability when exact closed-form is intractable
  - Minimum number of relay stop-points for full-area coverage via disk-covering reduction
  conflicts_with:
  - When interferer density approaches infinity, coverage collapses to zero and the
    framework provides no useful operating point
  - When the LoS/NLoS logistic model parameters do not reflect the actual propagation
    environment, coverage predictions become unreliable
  - When the desired-link distance is not fixed or isotropic, the closed-form Laplace-transform
    expressions lose tractability
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Model a spatially distributed interference field as a homogeneous
    Poisson point process, combine it with a two-component probabilistic channel model
    whose mixing weight depends on a tunable geometric parameter, and derive closed-form
    coverage probabilities via the Laplace functional of the PPP, revealing non-monotonic
    tradeoffs in the tunable parameter.

    '
  before_state: 'A network with a central transmitter at a tunable height above a
    planar region, ground receivers distributed randomly, and a co-channel underlaid
    network of short-range transmitters also distributed randomly. Channel quality
    depends on both distance and a probabilistic LoS/NLoS mixture governed by elevation
    angle. No tractable joint performance metric exists.

    '
  obstacle: 'The air-to-ground channel is a probabilistic mixture (LoS vs. NLoS) whose
    mixing probability varies with the tunable geometric parameter, while the underlaid
    network introduces PPP-distributed interference that also depends on the same
    parameter. Deterministic coverage analysis cannot capture the stochastic interaction,
    and prior Rayleigh-fading assumptions for the central link are invalid.

    '
  transformation: '(1) Express the received power as a two-component mixture with
    elevation-angle-dependent LoS probability. (2) Model underlaid transmitters as
    a homogeneous PPP. (3) Compute the Laplace transform of the aggregate interference
    from the PPP, conditioning on the LoS/NLoS state. (4) Integrate over the mixture
    to obtain closed-form (or bounded) coverage probabilities as explicit functions
    of the tunable parameter and interferer density. (5) For the mobile case, reduce
    full-area coverage to a disk-covering problem to determine the minimum number
    of stop-points.

    '
  invariant_exploited: 'The Laplace functional of a homogeneous PPP factorizes over
    independent points, enabling a closed-form expression for the interference distribution
    despite random node positions. The two-component channel mixture is conditionally
    independent given the LoS state, allowing decomposition into tractable sub-problems.

    '
  cost_paid: 'The LoS/NLoS logistic model introduces two environment-dependent constants
    that must be calibrated; the closed-form coverage expressions are only exact for
    the D2D tier and yield bounds for the downlink tier; the fixed isotropic pair-distance
    assumption for the underlaid network is a simplification that may not hold in
    practice; the mobile-UAV extension assumes FDMA with fixed residence time, which
    breaks under TDMA scheduling.

    '
  preconditions:
  - Interferer nodes are sufficiently dense and randomly distributed to be modeled
    as a homogeneous PPP
  - The LoS/NLoS channel mixture follows a logistic function of elevation angle with
    known or calibrated parameters
  - Path loss follows a power-law model with distinct exponents for LoS and NLoS components
  - The desired-link distance in the underlaid network is fixed or has a known distribution
    independent of interferer positions
  failure_modes:
  - Interferer density approaching infinity causes coverage to collapse to zero, eliminating
    any useful operating regime
  - Miscalibration of the LoS/NLoS logistic parameters leads to incorrect coverage
    predictions and suboptimal altitude selection
  - Non-isotropic or distance-dependent pairing in the underlaid network invalidates
    the fixed-distance assumption, breaking closed-form tractability
  - The disk-covering reduction for the mobile case assumes uniform user density and
    FDMA access; TDMA or clustered deployments require a different covering strategy
sources:
- id: ARXIV-1509.01187
  title: 'Unmanned Aerial Vehicle With Underlaid Device-to-Device Communications:
    Performance and Tradeoffs'
  url: https://doi.org/10.1109/twc.2016.2531652
solves:
- P-unmanned-aerial-vehicle-with-underlaid-device-to-device-
uses:
- probabilistic-los-nlos-channel-mixture
- homogeneous-ppp-stochastic-geometry
- laplace-transform-of-interference
- elevation-angle-dependent-los-probability
- disk-covering-for-mobile-relay
breaks_obstacle:
- deterministic-channel-model-hides-altitude-tradeoff
- no-joint-analysis-of-underlaid-interference-and-air-channel
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e6e6a188e132
  domain_engineer:
    role: eng-06
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 59.05
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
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

- **One-Sentence Insight:** A UAV flying as a base station creates probabilistic LoS/NLoS links whose quality depends on altitude, while underlaid D2D users sharing the same spectrum create interference that also depends on UAV altitude — producing a non-monotonic tradeoff where neither increasing nor decreasing altitude is universally better [s:007] [s:020].
- **The Trick:** Model the air-to-ground channel as a probabilistic mixture of LoS and NLoS components with elevation-angle-dependent probabilities, then use stochastic geometry over a homogeneous PPP of D2D transmitters to derive closed-form coverage probabilities for both downlink users and D2D users as explicit functions of UAV altitude $h$ and D2D density $\lambda_d$ [s:015] [s:016] [s:017].
- **Counterfactual:** Without the probabilistic LoS/NLoS channel model, the UAV altitude would appear only through deterministic path loss, hiding the key insight that raising altitude increases LoS probability but also increases distance — a tension that creates a non-trivial optimum [s:017] [s:020].

## 1. What Was the Problem?

A single UAV deployed as a flying base station must provide downlink wireless service to ground users in a circular area of radius $R_c$, while a separate underlaid D2D communication network reuses the same licensed spectrum [s:002] [s:006]. The UAV's signal experiences probabilistic LoS and NLoS air-to-ground channels whose characteristics depend on altitude, building density, and elevation angle — unlike the classical Rayleigh fading assumed for terrestrial base stations [s:007] [s:015]. Meanwhile, D2D users communicating directly with each other generate mutual interference and also suffer interference from the UAV's downlink transmission [s:011] [s:012]. The core problem is to derive tractable analytical expressions for the coverage probability and average rate of both downlink users (DUs) and D2D users, and to determine how UAV altitude and D2D user density jointly affect system performance [s:008]. For the mobile UAV case, the problem extends to finding the minimum number of stop points needed to cover the entire area and analyzing the resulting delay-outage tradeoff [s:009] [s:030].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on UAV communications focused almost entirely on air-to-ground channel modeling — deriving LoS probability as a function of elevation angle and building height, and characterizing path loss [s:004]. Studies on UAV deployment, such as optimal altitude for maximum coverage radius, used deterministic coverage by comparing path loss to a threshold and did not consider coverage probability as a stochastic metric [s:005]. Work on D2D coexistence with cellular networks assumed classical Rayleigh fading for the base station link, which does not capture the probabilistic LoS/NLoS nature of air-to-ground channels [s:007]. No prior work simultaneously addressed three challenges: (1) the probabilistic LoS/NLoS channel model for the UAV link, (2) the adjustable UAV altitude as a design parameter affecting channel quality, and (3) the interplay between UAV downlink and underlaid D2D interference [s:007]. Existing UAV studies also did not analyze the impact of UAV mobility on D2D and network performance [s:007].

## 3. What Solution Worked

The authors built a unified stochastic geometry framework combining probabilistic LoS/NLoS air-to-ground channel models with homogeneous PPP modeling of D2D transmitters [s:011] [s:015]. For the static UAV case, they derived closed-form coverage probability expressions for both DUs and D2D users as functions of UAV altitude $h$, D2D density $\lambda_d$, transmit powers, and SINR threshold $\beta$ [s:019] [s:022]. The LoS probability was modeled as $P_{\text{LoS}} = \frac{1}{1 + C \exp(-B(\theta - C))}$ where $\theta$ is the elevation angle depending on altitude and user position [s:017]. For the mobile UAV case, the disk covering problem was used to compute the minimum number of stop points $M$ needed for full area coverage, and the overall D2D outage probability across $M$ retransmissions was derived [s:030] [s:041]. The framework revealed that increasing D2D density $\lambda_d$ does not monotonically improve sum-rate — there exists an optimal $\lambda_d$ that maximizes $\bar{C}_{\text{sum}}$ [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model the network geometry:** Place the UAV at altitude $h$ at the center of a circular area of radius $R_c$. D2D transmitters follow a homogeneous PPP $\Phi_B$ with density $\lambda_d$. Downlink users are uniformly distributed with density $\lambda_{du}$ [s:011].
2. **Define SINR expressions:** For a D2D receiver, SINR includes desired signal from its paired transmitter, interference from other D2D transmitters, and interference from the UAV, all normalized by noise power $N$ [s:012] [s:013]. For a DU, SINR includes the UAV signal and aggregate D2D interference [s:014].
3. **Apply probabilistic LoS/NLoS channel model:** The received UAV power at distance $|X_u| = \sqrt{h^2 + r^2}$ is $P_u |X_u|^{-\alpha_u}$ for LoS and $P_u |X_u|^{-\alpha_u} \eta$ for NLoS, where $\eta$ is additional NLoS attenuation [s:016]. LoS probability depends on elevation angle $\theta = \frac{180}{\pi} \sin^{-1}(h / |X_u|)$ via environment-dependent constants $C$ and $B$ [s:017].
4. **Derive D2D coverage probability:** Using the Laplace transform of interference from the PPP of D2D transmitters, the coverage probability for a D2D receiver at $(r, \varphi)$ is obtained in closed form, incorporating both LoS and NLoS UAV interference contributions [s:019].
5. **Derive DU coverage bounds:** Upper and lower bounds on DU coverage probability are derived using the Laplace transform of D2D interference $L_I(T)$ and $U_I(T)$, combined with the probabilistic LoS/NLoS UAV link [s:022].
6. **Identify the altitude tradeoff:** Increasing $h$ increases LoS probability (good for DUs) but increases $|X_u|$ which increases path loss (bad for DUs) and changes interference geometry for D2D users — creating a non-monotonic D2D coverage curve [s:020] [s:024].
7. **Solve the mobile UAV case via disk covering:** Map the coverage problem to covering a disk of radius $R_c$ with $M$ smaller disks of radius $R_{\min}$, using known results from Table I to find minimum $M$ [s:030] [s:031].
8. **Derive D2D outage over $M$ retransmissions:** Since Rayleigh fading is independent across time slots but D2D interference is correlated (user locations are static), the overall outage probability accounts for this mixed correlation structure [s:041] [s:042].

## 5. Concrete Walkthrough / Core Equation

Let us verify the D2D coverage probability in the special case where the UAV has zero transmit power ($P_u = 0$) or is at infinite altitude ($h \to \infty$). In this limit, the UAV causes no interference, and the D2D coverage probability reduces to the known result for a bipolar ad hoc network [s:021] [s:022]. The formula from equation (12) gives:

$$P_{\text{cov, D2D}} = \exp\left(-\pi \lambda_d d_0^2 \, \delta(2/\alpha_d) \, \Gamma(1 + 2/\alpha_d)\right)$$

where $\delta(x) = x$ for $x > 0$ (i.e., $\delta(2/\alpha_d) = 2/\alpha_d$), $d_0$ is the fixed D2D pair distance, $\alpha_d$ is the D2D path loss exponent, and $\Gamma$ is the gamma function [s:022]. This is the standard interference-limited coverage probability for a D2D pair in a PPP network with no external interference. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from Eq. (12): P_u=0 or h->inf limit for D2D coverage
lam_d = 1e-4        # D2D density (pairs/m^2)
d0 = 25.0            # fixed D2D pair distance (m)
alpha_d = 4.0        # D2D path loss exponent

# Compute Gamma(1 + 2/alpha_d) = Gamma(1.5) = 0.5*sqrt(pi) exactly
delta = 2.0 / alpha_d  # = 0.5
gamma_val = 0.5 * np.sqrt(np.pi)  # Gamma(1.5) = 0.5*sqrt(pi)

# Coverage probability from Eq. (12)
exponent = -np.pi * lam_d * (d0 ** 2) * delta * gamma_val
P_cov_d2d = np.exp(exponent)

# Verify: exponent negative, P_cov in (0,1)
assert exponent < 0, "Exponent must be negative"
assert 0 < P_cov_d2d < 1, "Coverage probability must be in (0,1)"

# Verify monotonicity: doubling d0 must decrease coverage
d0_large = 50.0
exponent2 = -np.pi * lam_d * (d0_large ** 2) * delta * gamma_val
P_cov_d2d_large = np.exp(exponent2)
assert P_cov_d2d_large < P_cov_d2d, "Larger D2D distance must reduce coverage"

# Verify: as lam_d -> 0, coverage -> 1
P_cov_low_density = np.exp(-np.pi * 1e-8 * (d0**2) * delta * gamma_val)
assert P_cov_low_density > 0.99, "Low density should give near-unity coverage"
```

[d:toy_check]

## 6. Verification & Where It Breaks

The analytical results are validated through simulation results showing agreement between derived coverage probabilities and Monte Carlo simulations across varying UAV altitudes and D2D densities [s:002]. Key verified behaviors include: D2D coverage probability first decreases then increases with UAV altitude due to the competing effects of path loss and LoS probability [s:020]; increasing D2D density $\lambda_d$ does not monotonically improve system sum-rate, with $\bar{C}_{\text{sum}}$ tending to zero as $\lambda_d \to 0$ and $\lambda_d \to \infty$ [s:028]; and for a given D2D density, increasing DU coverage probability from 0.4 to 0.7 requires increasing the number of stop points from 5 to 23 [s:009]. The framework breaks down when: (1) D2D user density $\lambda_d \to \infty$, causing infinite interference and zero DU coverage [s:023]; (2) the LoS/NLoS model parameters $C$ and $B$ do not accurately reflect the actual environment, since these are environment-dependent constants [s:017]; and (3) the assumption that D2D receiver-transmitter distance $d_0$ is fixed and isotropic may not hold in practical deployments [s:011]. The mobile UAV analysis assumes FDMA multiple access with fixed residence time per stop point, which may not apply to TDMA systems where residence time scales with the number of users per stop [s:038] [s:039].
