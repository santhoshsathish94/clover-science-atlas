---
schema_version: '2.1'
id: W2098645122
kind: solved_problem
title: 'Advanced Control Architectures for Intelligent Microgrids—Part II: Power Quality,
  Energy Storage, and AC/DC Microgrids'
year: 2012
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 51c1af5604dde305e65396c358c3c04b4f9271b037aad443bce06c9ac93c8ee0
one_sentence_insight: Local droop laws on each converter's conductance, frequency,
  or DC voltage let distributed generators share power-quality compensation and storage
  duties without any communication link.
the_trick: Map every cooperative task—harmonic compensation, unbalance compensation,
  storage dispatch, AC/DC sharing—onto a local droop variable whose set-point shifts
  with a sensed network quantity (harmonic voltage, negative-sequence voltage, frequency,
  or DC voltage). Because the droop coefficient is chosen inversely proportional to
  each unit's rated capacity, the steady-state operating point automatically allocates
  total compensation or power in proportion to ratings, so no inter-unit communication
  is needed.
counterfactual: Without these coordinated droop laws, compensation current and storage
  power would have to be allocated by oversized DG units, higher source ratings, or
  dedicated communication links, which defeats autonomous islanded operation and inflates
  conversion cost.
enabling_conditions:
- Each DG connects through a power-electronic interface converter capable of independent
  current injection at harmonic and negative-sequence frequencies.
- DG rated capacities are known and droop coefficients can be set inversely proportional
  to those ratings.
- Network frequency (or DC voltage) is measurable locally and shifts monotonically
  with aggregate power imbalance.
- Line impedances are high enough in islanded mode that voltage distortion and unbalance
  are genuinely present and require compensation.
problem_structure:
  objects: Distributed generators, energy storage systems, and loads connected through
    power-electronic interface converters; sequence-domain voltage and current phasors
    (positive-sequence, negative-sequence, harmonic); droop coefficients, conductances,
    and rated power capacities.
  unknown: The steady-state allocation of harmonic compensation current, negative-sequence
    compensation current, active storage power, and AC/DC inter-link power among all
    DGs such that each unit's share is proportional to its rated capacity.
  constraints: No inter-unit communication is available; each DG acts only on locally
    sensed quantities (voltage, frequency, DC voltage). DG current ratings are finite,
    so compensation current must not crowd out active and reactive power supply. International
    power-quality standards impose hard harmonic and unbalance limits.
  objective: Cooperative sharing of compensation power and storage power in proportion
    to rated capacity, achieved autonomously through local droop equilibrium, while
    keeping voltage distortion and unbalance within standards.
  regime: Islanded or grid-connected low-voltage microgrids with high line impedance,
    deep renewable penetration, and mixed single-phase and three-phase loads; both
    fundamental-frequency and harmonic-frequency operating bands.
  invariants: Total harmonic compensation power equals the sum of individual DG harmonic
    contributions; total negative-sequence reactive power equals the sum of individual
    DG negative-sequence contributions; active power balance (generation minus load)
    is maintained at every instant through storage response.
failed_attempts:
- approach: Oversizing DG units to handle worst-case compensation current alone
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: When voltage is highly unbalanced and distorted, the required compensation
    current is very large, forcing each DG to be oversized or causing compensation
    to interfere with normal active and reactive power supply [s:006].
  span: s:006
- approach: Treating AC and DC microgrids as fully independent networks with no interlinking
    converter control
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Independent AC and DC operation defeats the purpose of linking the
    two sub-microgrids and requires much higher source ratings because energy cannot
    be shared across the boundary [s:020].
  span: s:020
- approach: Placing distributed storages under the same droop rules as sources without
    separate autonomy logic
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Many discussions focused on source power sharing without treating
    storages as autonomous entities, so storages placed separately from sources lacked
    control rules distinct enough to achieve rightful autonomy [s:017].
  span: s:017
- approach: Relying on communication links to coordinate compensation current allocation
    among DGs
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without these coordinated droop laws, compensation would depend on
    stronger communication links, which weakens autonomous operation and increases
    conversion or capacity burden [s:006][s:020].
  span: s:013
operator_interface:
  requires:
  - A set of N heterogeneous agents, each with a measurable local output and a known
    rated capacity
  - A shared scalar or vector consensus variable (e.g., frequency, voltage magnitude)
    that monotonically encodes aggregate supply-demand imbalance
  - Each agent can independently adjust its contribution through a local control law
    driven by the consensus variable
  produces:
  - Proportional allocation of aggregate compensation or supply among agents in proportion
    to rated capacity, without inter-agent communication
  - Steady-state equilibrium where each agent's contribution equals its rated capacity
    times the common droop product
  conflicts_with:
  - When agents are homogeneous in capacity, proportional sharing degenerates to equal
    sharing and the droop coefficient loses its discriminating role
  - When the consensus variable is noisy or oscillatory, the droop law amplifies transient
    errors and may drive agents to incorrect steady-state allocations
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'Each of N heterogeneous agents maps a locally sensed shared scalar
    error signal through a gain inversely proportional to its rated capacity, producing
    a contribution that at equilibrium equals the common droop product divided by
    the agent-specific gain, thereby achieving capacity-proportional aggregate allocation
    without communication.

    '
  before_state: 'N agents with heterogeneous rated capacities face a shared aggregate
    demand or disturbance; no agent knows the global demand or the contributions of
    other agents; each agent can only sense a local proxy variable (e.g., a system-wide
    scalar) that reflects the aggregate imbalance.

    '
  obstacle: 'Allocating a shared aggregate task among heterogeneous agents in proportion
    to capacity, without inter-agent communication, requires a mechanism that converts
    a single local measurement into a globally consistent proportional split.

    '
  transformation: 'Assign each agent i a droop coefficient b_i = 1 / c_i (inverse
    of rated capacity c_i). Each agent adjusts its output x_i until the local consensus
    variable satisfies b_i · x_i = Δ (a common steady-state droop product). At equilibrium,
    x_i = Δ · c_i, so the share x_i / Σ x_j = c_i / Σ c_j, achieving exact proportional
    allocation.

    '
  invariant_exploited: 'The algebraic identity that if every agent''s output times
    its inverse-capacity gain equals the same scalar at equilibrium, then each agent''s
    output is necessarily proportional to its capacity — a fixed-point property of
    the droop law that requires no coordination protocol.

    '
  cost_paid: 'Steady-state deviation of the consensus variable from its nominal value
    (the droop product Δ is nonzero at equilibrium, so the shared variable is not
    perfectly regulated); transient overshoot proportional to the inverse of the droop
    gain; requires each agent to have accurate local knowledge of its own rated capacity.

    '
  preconditions:
  - Each agent has a well-defined, measurable rated capacity used to set its droop
    coefficient
  - The shared consensus variable is measurable by every agent and responds monotonically
    to aggregate imbalance
  - Agent dynamics are fast enough relative to the disturbance timescale that the
    quasi-steady-state droop equilibrium is reached
  - The aggregate demand or disturbance is within the total rated capacity of all
    agents combined
  failure_modes:
  - If the consensus variable is non-monotonic or multi-valued (e.g., frequency oscillations
    crossing multiple droop thresholds), agents may converge to incorrect or unstable
    allocations
  - If an agent's actual available capacity deviates from its rated capacity (e.g.,
    storage depletion), the proportional guarantee breaks because the droop coefficient
    is fixed at the rated value
  - If communication delays or sensor noise corrupt the consensus variable, the steady-state
    droop product differs across agents, destroying the proportionality invariant
sources:
- id: W2098645122
  title: 'Advanced Control Architectures for Intelligent Microgrids—Part II: Power
    Quality, Energy Storage, and AC/DC Microgrids'
  url: https://doi.org/10.1109/tie.2012.2196889
solves:
- P-advanced-control-architectures-for-intelligent-microgrid
uses:
- droop-proportional-resource-sharing
breaks_obstacle:
- communication-free-cooperative-resource-allocation
- heterogeneous-capacity-proportional-sharing
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4e87de21d45b
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 69.04
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Cooperative power-quality and storage control in microgrids can be achieved by letting each converter inject sequence currents or storage power according to local droop laws, so DGs share compensation without communication [s:013].
- **The Trick:** Map each power-quality or storage task to a local droop variable: harmonic conductance for harmonic voltage, negative-sequence conductance for unbalance, STATCOM sequence admittance for grid-connected regulation, and frequency or DC-voltage droop for storage and AC/DC sharing [s:012][s:013][s:015][s:021].
- **Counterfactual:** Without these coordinated droop laws, compensation would depend on oversized DGs, higher source ratings, or stronger communication links, which weakens autonomous operation and increases conversion or capacity burden [s:006][s:020].

## 1. What Was the Problem?
A microgrid is a local grid with distributed generators, energy storage systems, and dispersed loads that may operate grid-connected or islanded [s:004]. Its DGs are often connected through power electronic interface converters whose main role is to control power injection, while proper control can also compensate voltage harmonics [s:004]. Deep penetration of renewable energy sources can lead to severe voltage distortion and voltage fluctuation, and international standards include power-quality limitations for proper microgrid operation [s:011]. In islanding networks, voltage distortion and voltage unbalance are severe because of high line impedance and uneven conditions [s:011]. Single-phase loads can create voltage unbalances, and highly unbalanced distorted voltage can require large compensation current [s:006]. Distributed storages also raise an autonomy problem because many discussions focused on source power sharing without treating storages as autonomous entities [s:017]. Finally, AC and DC microgrids need coordination through an interfacing converter so they can share energy without requiring much higher source ratings [s:020].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was not only the presence of harmonics or unbalance; it was how compensation current and compensation power were allocated among many DGs [s:013]. Voltage unbalance compensation can use series active power filters injecting negative-sequence voltage or shunt active power filters injecting negative-sequence currents [s:006]. When voltage is highly unbalanced and distorted, a large amount of current is needed, so DGs must be oversized or compensation interferes with active and reactive power supply [s:006]. A utility intertie can also expose the microgrid and utility grid to internal disturbances such as harmonics, unbalance, and other power-quality noises [s:007]. Treating each microgrid as an independent network may work only if DC sources supply only DC loads and AC sources supply only AC loads, but that defeats the purpose of linking the two microgrids and requires much higher source ratings [s:020]. Distributed storages placed separately from sources also need control rules different from source droop rules, otherwise they are not rightfully autonomous [s:017].

## 3. What Solution Worked
The paper’s solution is a set of cooperative control laws for power-quality, storage, and AC/DC coordination [s:003]. For harmonic compensation, DG units emulate resistance at harmonic frequencies, and harmonic-power calculation feeds a conductance-based control path [s:004][s:010]. For unbalance compensation, negative-sequence conductance \(G_x^-\) regulates negative-sequence current \(i_x^-\) to compensate negative-sequence voltage \(E_x^-\) [s:013]. A \(Q^- - G^-\) droop lets DGs cooperatively share unbalance compensation without communication, with droop coefficient selected inversely proportional to DG rated power [s:013][s:014]. For grid-connected microgrids, a STATCOM can flexibly compensate reactive power and respond faster than conventional voltage regulation methods [s:015]. A STATCOM reference current can use positive-sequence conductance and negative-sequence conductance with positive- and negative-sequence fundamental voltages [s:015][s:016]. For distributed storages, frequency versus active power droop determines charging or discharging power from sensed network frequency [s:018]. For AC/DC microgrids, normalized frequency and DC-voltage variables are equalized through PI and inner current control, enabling rated proportional active power sharing [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The microgrid interface converter controls power injection, and the same converter control can compensate voltage harmonics by making the DG unit emulate resistance at harmonic frequencies [s:004].
2. In cooperative harmonic compensation, harmonic power calculation produces a conductance command, and the DG current reference combines harmonic power calculation with voltage control and current control paths [s:010].
3. The \(H-G_h\) droop equation uses droop coefficient \(b_x\), rated harmonic power \(H_{0x}\), and rated conductance \(G_0\), and choosing \(b_x\) inversely proportional to rated harmonic power shares total harmonic power among DGs in proportion to rated capacity [s:012].
4. For voltage unbalance, negative-sequence current is expressed through negative-sequence conductance, so increasing \(G_x^-\) increases injected \(i_x^-\) and reduces \(E_x^-\) [s:013].
5. The \(Q^- - G^-\) droop increases \(G^-\) when negative-sequence voltage rises, causing all DGs to reach a steady-state point and share \(Q^-\) according to droop selection [s:014].
6. In grid-connected operation, STATCOM control uses positive-sequence conductance and negative-sequence conductance to form reference current from positive- and negative-sequence fundamental voltages [s:015][s:016].
7. Distributed storages sense network frequency, which represents excess generation capacity, then share charging and discharging active power based on their ratings [s:018].
8. In hybrid AC/DC operation, normalized frequency and DC-voltage errors are forced equal by PI control followed by inner current control, so active power is shared according to overall ratings [s:021].

## 5. Concrete Walkthrough / Core Equation
Use a tiny two-DG harmonic-sharing case with fixed values only, because the paper states that harmonic droop coefficient is inverse to rated harmonic power and total harmonic power is shared in proportion to rated capacity [s:012]. Let DG1 have rated harmonic power \(H_{01}=2\) and DG2 have rated harmonic power \(H_{02}=3\), so \(b_1=1/2\) and \(b_2=1/3\) [d:toy_check]. If the common harmonic droop product is \(b_xH_x=0.6\), then DG1 supplies \(H_1=0.6/(1/2)=1.2\) and DG2 supplies \(H_2=0.6/(1/3)=1.8\) [d:toy_check]. The shares are \(1.2/(1.2+1.8)=0.4\) and \(1.8/(1.2+1.8)=0.6\), matching the rated-capacity ratio \(2:3\) [d:toy_check]. This verifies the algebraic identity implied by the droop-sharing rule, not a stochastic or multi-regime simulation [d:toy_check].

```python
# [d:toy_check]
import numpy as np

H0 = np.array([2.0, 3.0])          # rated harmonic powers [s:012]
b = 1.0 / H0                       # inverse-rated droop coefficients [s:012]
common_droop_product = 0.6         # b_x * H_x at steady state [d:toy_check]

H = common_droop_product / b       # harmonic power supplied by each DG [d:toy_check]
shares = H / H.sum()               # normalized sharing [d:toy_check]

assert np.allclose(b, np.array([0.5, 1.0 / 3.0]))
assert np.allclose(H, np.array([1.2, 1.8]))
assert np.allclose(shares, np.array([0.4, 0.6]))
assert np.allclose(shares, H0 / H0.sum())
```

## 6. Verification & Where It Breaks
Verification in the paper is structural and control-law based: the microgrid power-quality conditioner should control its shunt converter in voltage mode, its series converter in current mode, and its series converter as a large impedance during utility voltage sag [s:008]. For comparison, UPQC-style objectives control shunt conversion in current mode and series conversion in voltage mode, showing that the microgrid conditioner has different control objectives [s:008][s:009]. Cooperative harmonic and unbalance compensation is verified by the droop relations: harmonic power sharing follows inverse rated harmonic power, and negative-sequence reactive power sharing follows inverse rated DG power [s:012][s:014]. Distributed storage control is verified by sensing network frequency and deciding both amount and direction of active power flow [s:023]. AC/DC coordination is verified by normalized frequency and DC-voltage equalization, after which converters enforce rated proportional active power sharing without dependence on source communication [s:021][s:023]. It breaks if the droop assumptions are violated, if DGs are not sized or controlled for required compensation current, or if independent AC and DC operation removes the intended energy-sharing benefit [s:006][s:020].
