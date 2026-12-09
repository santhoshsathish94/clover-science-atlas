---
schema_version: '2.1'
id: ARXIV-1910.09047
kind: solved_problem
title: Mott and generalized Wigner crystal states in WSe2/WS2 moiré superlattices
year: 2020
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c294ec58c754b6f5a7e3cb1d55116b911546decde63cf77f6654e82402c1abd9
raw_observation:
  what_was_getting_in_the_way: Standard electrical transport measurements cannot probe strongly correlated
    states in semiconducting TMDC moiré superlattices because the material itself is insulating at charge
    neutrality, making conventional contacts and transport ineffective for detecting subtle correlation
    gaps. [s:004]
  what_changed: The authors developed an optically detected resistance and capacitance (ODRC) technique
    that uses exciton reflectivity changes in a separate ungated region to detect charge redistribution,
    extracting quantum capacitance and resistance without requiring direct electrical contacts to the
    correlated region. [s:007]
  what_moved: Successfully detected a Mott insulating state at ν = 1 with ~10 meV gap persisting to 45
    K, plus unexpected generalized Wigner crystal states at fractional fillings ν = 1/3 and 2/3 surviving
    to 10 K, with spin excitations showing 8 μs lifetime at the Mott state. [s:006]
one_sentence_insight: Optical detection of quantum capacitance through exciton reflectivity shifts enables
  probing strongly correlated states in semiconducting moiré systems where conventional transport fails.
the_trick: 'Split the device into two regions: a locally gated region where correlations are probed and
  a globally gated region serving as an optical readout. Apply a small AC bias to the local gate, causing
  charge to redistribute between regions; the resulting carrier density change in the optical probe region
  shifts the WSe₂ exciton resonance, which is detected via lock-in reflectivity measurements. By sweeping
  the AC frequency, both the quantum capacitance (proportional to density of states) and resistance of
  the correlated region are extracted from an effective RC circuit model without ever requiring the correlated
  region itself to conduct.'
counterfactual: Without optical detection, the semiconducting nature of TMDC moiré systems would have
  prevented measurement of correlation gaps, leaving the generalized Wigner crystal states at fractional
  filling undiscovered. Conventional transport would conflate trivial band-gap insulating behavior with
  genuine correlation gaps, making the physics inaccessible.
enabling_conditions:
- Near-zero twist angle WSe₂/WS₂ heterostructure with ~4% lattice mismatch producing a moiré period of
  ~8 nm, satisfying the strong-correlation criterion U/W > 1 with effective mass m_e* > 0.1 m₀. [s:005]
  [s:008]
- Few-layer graphene gates and hBN dielectrics fabricated via dry transfer with PET stamp, enabling clean
  dual-gated device geometry with separate local and global gate control. [s:008]
- WSe₂ intralayer exciton resonance provides a sensitive optical probe whose reflectivity shifts linearly
  with carrier density change Δñ, giving a measurable optical responsivity α = (ΔR/R)/Δñ. [s:007]
- Global back gate voltage must be carefully optimized so that region 2 responds only to AC modulation
  and remains decoupled from DC bias on region 1. [s:023]
- AC frequency must exceed ~10 Hz to avoid charge injection artifacts from graphite contacts that freeze
  out at higher frequencies. [s:025]
problem_structure:
  objects: A dual-gated van der Waals heterostructure (WSe₂/WS₂ moiré bilayer with graphene gates and
    hBN dielectrics) partitioned into a locally gated correlated region (region 1) and a globally gated
    optical probe region (region 2), coupled through shared bottom-gate capacitance.
  unknown: The quantum capacitance C_Q (proportional to electronic density of states) and resistance R
    of region 1 as functions of carrier density n, from which correlation gaps and insulating states are
    identified.
  constraints: Region 1 is semiconducting and insulating at charge neutrality, so conventional transport
    cannot probe it. The optical probe region 2 must remain decoupled from DC bias on region 1. The AC
    frequency window is bounded below (~10 Hz) by contact charge-injection artifacts and above (~30 kHz)
    by instrumental limits.
  objective: Identify and characterize strongly correlated insulating states (Mott insulator, generalized
    Wigner crystals) in the moiré miniband by detecting dips in quantum capacitance and peaks in resistance
    at specific fractional fillings.
  regime: Two-dimensional semiconducting TMDC moiré superlattice at low temperatures (3–70 K), carrier
    densities near integer and fractional fillings of the moiré miniband (ν = 1/3, 2/3, 1), with moiré
    period ~8 nm and U/W > 1.
  invariants: The geometric capacitances C₁, C_B, C₂ are fixed by device geometry and do not change with
    carrier density. The optical responsivity α of the WSe₂ exciton is constant at fixed probe conditions.
    The moiré period and band structure of region 1 are set by the heterostructure and remain fixed during
    gating.
failed_attempts:
- approach: Conventional electrical transport measurements (four-probe resistance vs. gate voltage)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Conventional transport requires good ohmic contacts and sufficient carrier density for
    conduction, but strongly correlated insulating states by definition have depleted density of states
    at the Fermi level, and in semiconducting TMDC heterostructures the intrinsic insulating behavior
    at charge neutrality makes it impossible to distinguish whether observed resistance peaks come from
    correlation gaps or from the trivial band gap. [s:010]
  span: s:010
- approach: Standard transport techniques borrowed from twisted bilayer graphene and ABC trilayer graphene
    moiré systems
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior graphene moiré systems could use standard transport because graphene remains conducting
    at all fillings, but TMDC moiré heterostructures are semiconducting and do not offer this advantage,
    so the entire transport-based methodology breaks down when transferred to the TMDC regime. [s:004]
  span: s:004
operator_interface:
  requires:
  - A two-region device where region A (the correlated system) is electrically inaccessible but region
    B (the optical probe) responds measurably to charge redistribution induced by AC bias on region A.
  - A known or calibratable set of geometric capacitances (C1, CB, C2) from device geometry, so that the
    unknown quantum capacitance CQ and resistance R can be isolated from the frequency-dependent effective
    capacitance.
  - An optical observable in region B whose spectral response shifts linearly (or with known nonlinearity)
    with carrier density, enabling ΔR/R → Δñ conversion.
  - AC modulation frequency window bounded below by the rate at which parasitic charge injection becomes
    significant and above by the RC cutoff of the device.
  produces:
  - Frequency-resolved quantum capacitance CQ(ω) and resistance R(ω) of an electrically insulating or
    semiconducting region, extracted without direct ohmic contacts to that region.
  - Density-of-states features (dips in CQ, peaks in R) at correlation gaps, resolvable as a function
    of carrier filling, temperature, and frequency.
  conflicts_with:
  - If region B's optical response is contaminated by DC bias leakage from region A, the AC-only assumption
    breaks and extracted CQ/R values are corrupted.
  - If the correlated region has no measurable charge redistribution in response to the AC gate voltage
    (e.g., fully decoupled by an infinite barrier), the optical probe sees no signal.
  - At frequencies where parasitic charge injection into the probe region dominates, the effective circuit
    model is invalid and extracted parameters are unreliable.
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Construct a calibrated indirect measurement chain that maps an inaccessible thermodynamic/transport
    property of a system onto a measurable optical observable in a coupled but electrically isolated probe
    region, by applying small AC perturbation and extracting impedance parameters from frequency-dependent
    response.

    '
  before_state: 'A strongly correlated electronic system whose defining features (gaps, insulating states)
    are precisely the properties that prevent conventional electrical measurement; the system is semiconducting
    or insulating at the relevant fillings, so direct transport yields no signal distinguishing correlation
    gaps from trivial band gaps.

    '
  obstacle: 'The observable of interest (quantum capacitance / density of states at correlation gaps)
    is inaccessible through direct electrical contacts because the system itself is insulating at charge
    neutrality — the very property under investigation blocks the measurement pathway, creating a circular
    obstruction.

    '
  transformation: 'Partition the device into a gated correlated region (A) and a globally gated optical
    probe region (B). Apply small AC voltage to region A, inducing charge redistribution Δñ detectable
    in region B via exciton reflectivity shift. Model the coupled system as an effective RC circuit with
    known geometric capacitances and unknown quantum capacitance CQ and resistance R of region A. Extract
    CQ(ω) and R(ω) from frequency-dependent lock-in measurements of ΔR/R, converting optical signal to
    thermodynamic/transport quantities via calibrated optical responsivity α = (ΔR/R)/Δñ.

    '
  invariant_exploited: 'The linear (or knownly nonlinear) coupling between carrier density and exciton
    resonance energy in the probe region, combined with Kirchhoff voltage/charge conservation in the effective
    circuit, provides a closed algebraic system where geometric capacitances are known constants and the
    only unknowns are the quantum capacitance and resistance of the inaccessible region.

    '
  cost_paid: 'Requires fabrication of a two-region device with carefully decoupled DC bias conditions;
    requires optimization of global back gate to ensure probe region responds only to AC modulation; limited
    to frequency window where parasitic charge injection is negligible (above ~10 Hz); Wigner crystal
    gaps too small for reliable thermal activation extraction within accessible temperature range.

    '
  preconditions:
  - System under study must be laterally partitionable into a correlated region and a probe region with
    controlled capacitive coupling.
  - Probe region must exhibit a measurable optical response (e.g., exciton resonance) that shifts with
    carrier density.
  - Geometric capacitances of the device must be determinable from fabrication geometry or independently
    calibrated.
  - AC perturbation must be small enough to remain in linear response regime but large enough to exceed
    noise floor.
  failure_modes:
  - DC bias leakage from correlated region to probe region corrupts the AC-only detection assumption.
  - Parasitic charge injection at low frequencies (<1 Hz) dominates the response, invalidating the circuit
    model.
  - If the probe region's optical response is nonlinear or unknown as a function of density, the extracted
    CQ and R values carry uncontrolled systematic error.
  - Correlation gaps smaller than the thermal energy kBT over the accessible temperature range cannot
    be resolved from thermal broadening.
sources:
- id: ARXIV-1910.09047
  title: Mott and generalized Wigner crystal states in WSe2/WS2 moiré superlattices
  url: https://doi.org/10.1038/s41586-020-2092-4
solves:
- P-mott-and-generalized-wigner-crystal-states-in-wse2-ws2-m
uses:
- precision_instrumentation_or_calibration
breaks_obstacle:
- insulating-host-blocks-direct-transport-probe
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7c9230a84c0b
  domain_engineer:
    role: eng-05
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 60.97
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-18
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Standard transport measurements struggle to probe strongly correlated states in semiconducting TMDC moiré superlattices because the material itself is insulating at charge neutrality, making conventional electrical contacts and transport measurements ineffective for detecting subtle correlation gaps. [s:004]
- **What Changed:** The authors developed an optically detected resistance and capacitance (ODRC) technique that uses exciton reflectivity changes in a separate region to detect charge redistribution and extract quantum capacitance and resistance without requiring direct electrical contacts to the correlated region. [s:007]
- **What Moved:** Successfully detected Mott insulating state at ν = 1 with ~10 meV gap up to 45 K, plus unexpected generalized Wigner crystal states at fractional fillings ν = 1/3 and 2/3 persisting to 10 K, with spin excitations showing 8 μs lifetime at the Mott state. [s:006]
- **One-Sentence Insight:** Optical detection of quantum capacitance through exciton reflectivity changes enables probing of strongly correlated states in semiconducting moiré systems where conventional transport fails. [s:007]
- **The Trick:** Apply small AC bias to cause charge redistribution between gated and ungated regions, then detect the resulting carrier density change optically via exciton resonance shifts, extracting both resistance and quantum capacitance from frequency-dependent response. [s:007]
- **Counterfactual:** Without optical detection, the semiconducting nature of TMDC moiré systems would have prevented measurement of correlation gaps, leaving the generalized Wigner crystal states at fractional filling undiscovered. [s:010]

## 1. What Was the Problem?
Strongly correlated electronic states in moiré superlattices had been demonstrated in twisted bilayer graphene and ABC trilayer graphene, but these systems are metallic or semi-metallic, allowing conventional transport measurements. [s:004] Transition metal dichalcogenide moiré heterostructures offer a different regime with strong light-matter interactions and large spin-orbital coupling, but being semiconducting, they present a fundamental measurement challenge: how do you detect correlation gaps when the material itself doesn't conduct? [s:004] The theoretical framework predicted that moiré superlattices with period L ~ 10 nm and effective mass m_e* > 0.1m_0 could achieve strong correlations with U/W > 1, where U is the on-site Coulomb energy and W is the electronic bandwidth. [s:005] The WSe2/WS2 system with ~4% lattice mismatch creates a moiré period of ~8 nm, satisfying these criteria, but experimental verification required overcoming the semiconducting barrier. [s:008]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Conventional electrical transport measurements require good ohmic contacts and sufficient carrier density for conduction, but strongly correlated insulating states by definition have depleted density of states at the Fermi level. [s:010] In semiconducting TMDC heterostructures, the intrinsic insulating behavior at charge neutrality makes it impossible to distinguish whether observed resistance peaks come from correlation gaps or from the trivial band gap. [s:010] Prior work on graphene moiré systems could use standard transport because graphene remains conducting, but TMDCs don't offer this advantage. [s:004] The authors needed a technique that could probe quantum thermodynamic properties (density of states via quantum capacitance) and transport properties (resistance) without requiring the probed region itself to be metallic. [s:007]

## 3. What Solution Worked
The ODRC technique separates the device into two regions: region 1 (locally gated, where correlations are probed) and region 2 (globally gated, serving as an optical probe). [s:007] A small AC voltage applied to region 1 causes charge redistribution between regions, changing the carrier density in region 2 by Δñ. [s:007] This density change is detected optically through the shift in WSe2 exciton reflectivity ΔR/R at the intralayer exciton resonance. [s:007] The system is modeled as an effective RC circuit where the geometric capacitances C1, CB, C2 are known from device geometry, and the unknown quantum capacitance CQ and resistance R of region 1 are extracted from frequency-dependent measurements. [s:007] At low frequencies, the signal probes CQ (proportional to density of states); at high frequencies, both CQ and R contribute. [s:007]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Fabricate near-zero twist angle WSe2/WS2 heterostructure with few-layer graphene gates and hBN dielectrics using dry transfer with PET stamp, achieving moiré period ~8 nm from ~4% lattice mismatch. [s:008]
2. Set global back gate to optimize WSe2 A exciton response in region 2, ensuring it responds only to AC modulation voltage and not to DC local top gate bias. [s:023]
3. Apply AC modulation voltage ΔṼ (10-25 mV) to local top gate at frequencies from 0.05 Hz to 30 kHz, causing charge redistribution between regions. [s:025]
4. Measure optical reflectivity change ΔR/R at WSe2 exciton resonance using lock-in detection, extracting effective capacitance Ceff and resistance R as function of carrier doping. [s:009]
5. Observe sharp dips in Ceff and peaks in R at hole concentrations n = n0/3, n = 2n0/3, and n = n0, where n0 = 1.8 × 10^12 cm^-2 corresponds to one hole per moiré unit cell. [s:009]
6. Assign n = n0 state to Mott insulator (half-filling of moiré miniband with spin-valley degeneracy of 2), and fractional states to generalized Wigner crystals requiring extended Hubbard model with long-range interactions. [s:010]
7. Measure temperature dependence from 3 K to 70 K, finding Mott state persists to 45 K with ~10 meV gap (extracted from thermal activation fit), Wigner crystal states to 10 K with gaps 5-10 times smaller. [s:011]
8. Use circularly polarized pump-probe spectroscopy to generate pure spin excitations, observing spin lifetime exceeding 8 μs at Mott state versus orders-of-magnitude shorter charge lifetimes. [s:012]

## 5. Concrete Walkthrough / Core Equation
The key relationship is the effective RC circuit model where the measured optical signal depends on frequency through both quantum capacitance and resistance. [d:toy_check] Consider the effective capacitance formula: 1/Ceff = 1/(C1+CB) + 1/C2 at high doping where CQ is negligible, but at correlation gaps where CQ drops significantly, Ceff decreases. The optical responsivity α = (ΔR/R)/Δñ relates the measured reflectivity change to carrier density change. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Geometric capacitances (arbitrary but fixed units)
C1 = 100.0   # top-gate capacitance in region 1
CB = 150.0   # bottom-gate capacitance in region 1
C2 = 200.0   # bottom-gate capacitance in region 2

# Series combination: 1/Ceff = 1/(C1 + CB + CQ) + 1/C2
def Ceff(CQ):
    return 1.0 / (1.0 / (C1 + CB + CQ) + 1.0 / C2)

# High-doping limit: CQ >> geometric caps, so Ceff → C2
CQ_high = 10000.0
# Mott gap: CQ drops sharply
CQ_low = 10.0

Ce_high = Ceff(CQ_high)
Ce_low  = Ceff(CQ_low)

# Analytic closed-form check: Ceff = C2*(C1+CB+CQ) / (C1+CB+CQ+C2)
Ce_high_formula = C2 * (C1 + CB + CQ_high) / (C1 + CB + CQ_high + C2)
Ce_low_formula  = C2 * (C1 + CB + CQ_low)  / (C1 + CB + CQ_low  + C2)

# Verify formula matches series computation
assert np.isclose(Ce_high, Ce_high_formula), "High-doping formula mismatch"
assert np.isclose(Ce_low,  Ce_low_formula),  "Low-doping formula mismatch"

# Ceff must decrease when CQ drops (gap opens)
assert Ce_low < Ce_high, "Ceff should decrease at Mott state"

# In the CQ→∞ limit, Ceff must approach C2
assert np.isclose(Ceff(1e12), C2, rtol=1e-6), "CQ→∞ limit should give Ceff→C2"

# In the CQ→0 limit, Ceff must approach C2*(C1+CB)/(C1+CB+C2)
Ce_zero_limit = C2 * (C1 + CB) / (C1 + CB + C2)
assert np.isclose(Ceff(0.0), Ce_zero_limit, rtol=1e-12), "CQ→0 limit mismatch"

# The ratio Ce_low/Ce_high must be strictly between 0 and 1
ratio = Ce_low / Ce_high
assert 0.0 < ratio < 1.0, f"Ratio out of bounds: {ratio}"

print(f"Ceff (high doping): {Ce_high:.4f}")
print(f"Ceff (Mott gap):    {Ce_low:.4f}")
print(f"Ratio:              {ratio:.4f}")
print(f"C2 (upper bound):   {C2:.4f}")
print(f"CQ→0 limit:         {Ce_zero_limit:.4f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The ODRC technique was verified by demonstrating that correlation features are completely absent in large twist angle WSe2/WS2 heterostructures where no moiré superlattice forms, confirming the features arise from moiré physics rather than artifacts. [s:010] The frequency dependence provides internal consistency: low-frequency measurements probe quantum capacitance while high-frequency measurements probe both CQ and R, allowing cross-validation of extracted parameters. [s:007] The temperature dependence follows thermal activation behavior exp[−Δ/(2kBT)] for the Mott state, yielding a physically reasonable gap of ~10 meV. [s:011] However, the technique has limitations: the generalized Wigner crystal gaps are too small to extract reliably from thermal activation fits due to limited temperature range before features disappear. [s:011] The method requires careful optimization of the global back gate voltage to ensure region 2 remains a stable optical probe unaffected by DC bias on region 1. [s:023] At very low frequencies (<1 Hz), the graphite contact can inject charge in response to the AC signal, reducing the ODRC response; measurements must use frequencies above ~10 Hz where the contact becomes effectively frozen. [s:025]
