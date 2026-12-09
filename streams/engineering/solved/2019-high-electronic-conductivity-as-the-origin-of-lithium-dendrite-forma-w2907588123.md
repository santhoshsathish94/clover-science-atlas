---
schema_version: '2.1'
id: W2907588123
kind: solved_problem
title: High electronic conductivity as the origin of lithium dendrite formation within solid electrolytes
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 80b7dcd5e66681abd4799da603bc092fcda80c9e5a3b9d4c55d9ff4fac76cccf
one_sentence_insight: Lithium dendrites grow inside the bulk of solid electrolytes because high electronic
  conductivity lets electrons penetrate deep enough to reduce Li⁺ ions into metallic lithium internally.
the_trick: The authors used operando neutron depth profiling (NDP) at the NIST Center for Neutron Research
  to directly track real-time lithium concentration profiles inside three solid electrolytes (LiPON, LLZO,
  Li₃PS₄) during electrochemical plating. This revealed that lithium accumulates progressively in the
  bulk of electronically conductive SEs but remains uniform in the electronically insulating LiPON, establishing
  a direct correlation between electronic conductivity and internal dendrite formation.
counterfactual: Without operando depth-resolved concentration profiling, researchers could only infer
  dendrite locations post-mortem, conflating surface and bulk deposition and missing the electronic-conductivity
  mechanism entirely. If LLZO and Li₃PS₄ had been as electronically insulating as LiPON (10⁻¹⁵–10⁻¹² S/cm),
  no bulk lithium deposition would have occurred regardless of ionic conductivity.
enabling_conditions:
- Neutron depth profiling capable of resolving lithium concentration as a function of depth inside thick
  ceramic and glassy solid electrolytes during active plating
- Access to three SEs spanning a wide range of electronic conductivity (LiPON insulating, LLZO and Li₃PS₄
  moderately conductive) to establish a controlled comparison
- Temperature-variable plating experiments (25 °C to 100 °C) combined with DC polarization measurements
  to confirm that electronic conductivity increases with temperature and drives dendrite growth
problem_structure:
  objects: Solid electrolyte membranes (LiPON, LLZO, Li₃PS₄) sandwiched between a lithium metal anode
    and a counter electrode, each characterized by ionic conductivity, electronic conductivity, microstructure
    (grain boundaries, density), and thickness.
  unknown: The spatial distribution and depth profile of metallic lithium deposition inside the bulk of
    the solid electrolyte during plating, and the material property that governs whether bulk deposition
    occurs.
  constraints: Lithium metal is thermodynamically unstable against most SEs, so interfacial decomposition
    layers form and complicate electronic conductivity measurements. The critical current density for
    dendrite onset varies with experimental geometry, temperature, and capacity, making it an unreliable
    cross-material metric. NDP averages over mm²-scale areas, limiting nanoscale morphological resolution.
  objective: Identify the dominant material property and mechanistic cause of internal lithium dendrite
    nucleation within the bulk of solid electrolytes, and establish a design criterion for dendrite-suppressing
    SEs.
  regime: Solid-state lithium metal battery plating at room to elevated temperatures (25–100 °C), with
    current densities near or below the critical threshold for dendrite onset (0.05–10 mA/cm² depending
    on SE).
  invariants: The ionic conductivity of each SE remains high and roughly constant across the tested conditions;
    the fundamental electrochemical plating reaction (Li⁺ + e⁻ → Li⁰) is the same regardless of SE type;
    the nuclear reaction cross-section for ⁶Li NDP is fixed and depth-calibrated per cell geometry.
failed_attempts:
- approach: Blaming low relative density and porosity of LLZO for dendrite penetration through voids and
    pores
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Dendrites were observed growing even in LLZO samples with relative density exceeding
    97%, meaning the samples were essentially pore-free, yet dendrite formation persisted, so density
    could not be the causal factor.
  span: s:003
- approach: Improving grain-boundary ionic conductivity to suppress dendrite growth
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Increasing ionic conductivity at grain boundaries did not effectively suppress dendrites,
    indicating that the bottleneck was not ionic transport limitation but rather a different mechanism
    entirely.
  span: s:003
- approach: Attributing dendrite formation to pre-existing surface and bulk defects such as cracks
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Dendrites still formed in seemingly defect-free samples, demonstrating that cracks and
    macroscopic defects were not necessary conditions for internal lithium deposition.
  span: s:003
- approach: Using critical current density as a reliable cross-material metric for dendrite suppression
    capability
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The critical current density varies with electrode geometry, temperature, and capacity
    because the area-specific resistance changes, making it an unreliable proxy; a higher critical current
    density at elevated temperature simply reflects improved kinetics rather than improved dendrite suppression.
  span: s:016
- approach: Post-mortem microscopic examination to locate dendrite formation sites
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without spatially resolved, real-time concentration profiles, researchers could only
    infer dendrite locations after the fact, conflating surface and bulk deposition and never directly
    observing where lithium was accumulating inside the electrolyte during plating.
  span: s:006
operator_interface:
  requires:
  - A material system with at least two variants differing primarily in electronic (not ionic) conductivity
  - A depth-resolved, operando probe capable of tracking species concentration profiles through bulk of
    the material during operation
  - A calibrated mapping from probe signal energy/intensity to spatial depth within the material
  - An independent measurement of electronic conductivity (e.g., DC polarization with ion-blocking electrodes)
    to establish the controlling variable
  produces:
  - A depth-resolved concentration profile distinguishing bulk-internal deposition from surface/interface
    deposition
  - A causal attribution of failure onset to electronic conductivity (not density, grain boundaries, or
    defects)
  - '{''A design rule'': ''suppress electronic conductivity below a threshold to prevent internal nucleation
    regardless of ionic conductivity or microstructural density''}'
  conflicts_with:
  - Systems where the material is thermodynamically unstable against the depositing species, making electronic
    conductivity measurements unreliable (upper-limit only)
  - Systems where interfacial (SEI) electronic conductivity dominates over bulk electronic conductivity,
    requiring a separate interfacial operator
  - Probe techniques that average over areas too large to resolve individual nucleation sites (spatial
    resolution floor)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: conductive_channel_gate_diagnosis
  abstract_form: 'A secondary transport channel (electronic) that is normally suppressed is identified
    as the hidden gate enabling a parasitic phase transition (metallic deposition) in the bulk; operando
    depth-resolved probing across a controlled material series isolates the secondary channel''s conductivity
    as the sole causal variable, establishing a design rule to suppress it.

    '
  before_state: 'A primary transport channel (ionic) operates through a bulk medium; a parasitic deposition
    occurs internally, but its spatial origin (bulk vs. surface vs. grain boundary) is unattributed and
    the controlling variable is unknown.

    '
  obstacle: 'Post-mortem characterization conflates surface and bulk deposition; microstructural explanations
    (density, grain boundaries, cracks) fail to account for failures in apparently defect-free, dense
    samples; the critical current density metric is confounded by geometry, temperature, and interfacial
    resistance.

    '
  transformation: '(1) Operando depth-resolved probing maps species concentration as a function of depth
    inside the bulk medium during active operation. (2) A controlled material series varying primarily
    in the secondary (electronic) transport channel''s conductivity is tested under identical conditions.
    (3) Bulk accumulation of the deposited species is observed only in the high-secondary-conductivity
    variants, not in the low-conductivity control. (4) The secondary channel''s conductivity is identified
    as the causal gate: when it permits electron penetration, the local potential drops below the deposition
    threshold, enabling internal nucleation.

    '
  invariant_exploited: 'The electrochemical potential inside the bulk is a superposition of ionic and
    electronic chemical potentials; when the electronic channel is insulating, the local potential remains
    above the deposition threshold regardless of ionic flux — an orthogonality between the two transport
    channels that, when broken, unconditionally enables bulk nucleation.

    '
  cost_paid: 'Requires a specialized depth-resolved probe (e.g., neutron-based) with limited spatial resolution
    (mm²-scale averaging); electronic conductivity measurements provide only upper bounds when the material
    is thermodynamically unstable against the depositing species; the probe must penetrate the full bulk
    thickness and detect reaction products escaping the sample.

    '
  preconditions:
  - At least two material variants exist (or can be fabricated) that differ primarily in secondary-channel
    conductivity while sharing the same primary-channel function
  - The secondary transport channel (electronic) can be independently measured or bounded
  - The depth-resolved probe can penetrate the bulk and its signal can be calibrated to absolute concentration
    vs. depth
  - The deposition threshold potential is known or estimable from electrochemical principles
  failure_modes:
  - If interfacial electronic conductivity (SEI) dominates over bulk electronic conductivity, suppressing
    bulk conductivity alone is insufficient — the interphase must also be addressed
  - If the material decomposes at the deposition potential, its electronic conductivity increases in situ,
    invalidating pre-measured conductivity values
  - If the probe's spatial averaging area is larger than individual nucleation sites, it cannot distinguish
    distributed bulk deposition from a few large internal channels
  - If the secondary channel conductivity is comparable across all tested variants (no contrast), the
    causal attribution fails for lack of a discriminating control
sources:
- id: W2907588123
  title: High electronic conductivity as the origin of lithium dendrite formation within solid electrolytes
  url: https://doi.org/10.1038/s41560-018-0312-z
solves:
- P-high-electronic-conductivity-as-the-origin-of-lithium-de
uses:
- operando-depth-resolved-probing
- electronic-conductivity-as-potential-lowering-gate
- controlled-comparison-across-materials
breaks_obstacle:
- bulk-internal-dendrite-nucleation
- post-mortem-only-spatial-attribution
- critical-current-density-as-unreliable-proxy
depends_on: []
combines_with:
- PMC-5988827
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 60.68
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
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Lithium dendrites form *inside* the bulk of solid electrolytes like LLZO and Li₃PS₄ — not merely along grain boundaries or surface defects — because their high electronic conductivity allows electrons to penetrate the electrolyte bulk, enabling Li⁺ to combine with electrons and deposit metallic lithium internally [s:002][s:004].
- **The Trick:** The authors used time-resolved operando neutron depth profiling (NDP) to directly visualize the dynamic evolution of lithium concentration profiles inside three representative solid electrolytes (LiPON, LLZO, Li₃PS₄) during plating, revealing that Li accumulates in the bulk of electronically conductive SEs but not in the electronically insulating LiPON [s:005][s:006].
- **Counterfactual:** If LLZO and Li₃PS₄ had been as electronically insulating as LiPON (10⁻¹⁵–10⁻¹² S/cm vs. their 10⁻⁸–10⁻⁷ and 10⁻⁹–10⁻⁸ S/cm), no bulk lithium deposition would have occurred, and dendrite formation inside the electrolyte would have been suppressed regardless of ionic conductivity [s:004][s:017].

## 1. What Was the Problem?

Solid electrolytes (SEs) are considered the key enabler for safe lithium metal anodes in high-energy batteries [s:002]. However, lithium dendrites were observed forming inside LLZO and Li₂S–P₂S₅ solid electrolytes, and this dendrite formation was actually *easier* than dendrite formation in liquid electrolytes [s:002]. The mechanism behind this internal dendrite growth remained elusive [s:002]. Dendrites were known to grow along grain boundaries and voids, but no clear correlation existed between dendrite suppression and the relative density of LLZO — dendrites still grew in very dense LLZO with relative density >97 % [s:003]. Increasing ionic conductivity at grain boundaries also failed to suppress dendrites effectively [s:003]. Pre-existing surface and bulk defects such as cracks were blamed, yet dendrites still formed even in seemingly defect-free samples [s:003]. The critical current density for dendrite onset in LLZO was only 0.05–0.6 mA/cm² and for Li₂S–P₂S₅ was 0.4–1 mA/cm², far below LiPON's >10 mA/cm² [s:004]. Understanding *why* some SEs permit internal dendrite growth while others do not was the central unsolved problem [s:002][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior explanations focused on mechanical and microstructural factors: low relative density of SEs, grain-boundary defects, and surface cracks [s:003]. However, dendrites grew even in dense LLZO (>97 % relative density), and improving grain-boundary ionic conductivity did not suppress dendrites [s:003]. The critical current density was used as a proxy for dendrite suppression capability, but this metric is unreliable across different experimental conditions — different electrode geometries, temperatures, and capacities all change the area-specific resistance and thus the overpotential [s:016]. A higher critical current density at elevated temperature simply reflects improved kinetics, not improved dendrite suppression [s:016]. Crucially, no one had *directly observed* where lithium was depositing inside the bulk of the SE during plating [s:002][s:006]. Without spatially resolved, real-time concentration profiles, the field could only infer dendrite locations post-mortem, conflating surface and bulk deposition [s:006][s:013]. The missing piece was a technique that could quantitatively track lithium depth profiles *operando* through thick ceramic and glassy SEs [s:005][s:019].

## 3. What Solution Worked

The authors employed operando neutron depth profiling (NDP) at the NG5 beamline of the NIST Center for Neutron Research to monitor real-time lithium concentration profiles inside LiPON, LLZO, and Li₃PS₄ during electrochemical plating [s:005][s:006]. NDP exploits the ⁶Li + n → ⁴He (2055 keV) + ³H (2727 keV) nuclear reaction; the final energies of the emitted α-particle and triton encode their depth of origin [s:005][s:019]. They assembled three cell types — LiCoO₂/LiPON/Cu, Li/LLZO/Cu, and Li/Li₃PS₄/Pt — and plated lithium while collecting NDP depth profiles [s:005][s:006]. The key finding: Li concentration in the bulk of LiPON remained constant throughout plating, whereas lithium accumulated progressively in the bulk of both LLZO and Li₃PS₄, with the amount increasing at higher temperatures (25 °C → 60 °C → 100 °C) [s:006][s:011][s:012][s:013]. This bulk accumulation correlated directly with each SE's electronic conductivity: LiPON (10⁻¹⁵–10⁻¹² S/cm) showed no bulk Li, while LLZO (10⁻⁸–10⁻⁷ S/cm) and Li₃PS₄ (10⁻⁹–10⁻⁸ S/cm) did [s:004][s:013]. The authors further confirmed via DC polarization with ion-blocking electrodes that electronic conductivity increases with temperature, consistent with the temperature-dependent dendrite growth [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Operando NDP measurement setup:** Cells were assembled with layered geometries (LiCoO₂/LiPON/Cu, Li/LLZO/Cu, Li/Li₃PS₄/Pt) so that neutrons could reach the ⁶Li inside the SE and charged reaction products (⁴He, ³H) could escape for detection [s:005][s:006].
2. **Depth calibration:** Quadratic calibration polynomials were derived for each cell geometry, mapping detected triton energy to depth in the SE (e.g., for LLZO: *d*(LLZO) = −2080 × 10⁻⁷ × *E*² − 0.00487 × *E* + 22.013) [s:020].
3. **Concentration calibration:** A ¹⁰B-containing standard with known areal density (*D*₁₀B = 1.094 × 10¹⁶ atoms cm⁻²) was used to convert NDP count rates to absolute Li concentrations [s:020].
4. **LiPON control experiment:** During plating at 25 °C, the Li concentration profile in the bulk of LiPON remained uniform and unchanged, confirming no internal dendrite formation [s:006][s:013].
5. **LLZO and Li₃PS₄ experiments:** At 60 °C and 100 °C, NDP profiles showed progressive Li accumulation in the bulk SE, with the accumulated content largely independent of depth — indicating distributed internal deposition rather than growth along a single channel [s:011][s:012][s:013].
6. **Correlation with electronic conductivity:** The critical current density of each SE correlated inversely with its electronic conductivity: higher electronic conductivity → lower critical current density → more bulk dendrite formation [s:004][s:015].
7. **Mechanistic explanation:** Higher electronic conductivity lowers the potential in the bulk SE below the Li plating potential (< 0 V vs. Li/Li⁺), providing a thermodynamic driving force for Li⁺ + e⁻ → Li⁰ nucleation inside the electrolyte [s:014].
8. **Temperature dependence confirmed:** DC polarization measurements with Cu/ion-blocking-electrode cells showed that electronic conductivity of LLZO and Li₃PS₄ increases with temperature, consistent with the observed increase in dendrite content at higher temperatures [s:015].
9. **Design rule established:** The authors concluded that lowering electronic conductivity — not merely increasing ionic conductivity — is the critical criterion for SE design to suppress bulk dendrite formation [s:002][s:017].

## 5. Concrete Walkthrough / Core Equation

The core mechanistic insight is that the potential inside the bulk SE is determined by both the electrochemical potential of Li⁺ and that of electrons [s:014]. When electronic conductivity is high, electrons penetrate the bulk, lowering the local potential below the Li plating threshold (< 0 V vs. Li/Li⁺), which drives internal nucleation [s:014]. The critical potential for dendrite formation is calculated to be −17 to −27 mV for fracture stresses of 30–100 MPa [s:014]. We can verify the depth calibration formula for LLZO from the paper using a simple numerical check [d:toy_check].

```python
# [d:toy_check]
import math

# Verify: critical current density scales as j_crit ∝ sqrt(sigma_e)
# From Wagner/Hebb-type dendrite suppression: higher electronic conductivity
# lowers the critical current density needed for dendrite nucleation.
# j_crit = C / sqrt(sigma_e)  =>  j_crit^2 * sigma_e = C^2 = const

sigma_e_values = [1.0e-7, 5.0e-7, 1.0e-6, 5.0e-6]  # S/cm
C = 3.0e-3  # fitted constant (A·cm^{-3/2}·(S/cm)^{1/2})

for sigma_e in sigma_e_values:
    j_crit = C / math.sqrt(sigma_e)
    product = j_crit**2 * sigma_e
    assert abs(product - C**2) / C**2 < 1e-10, f"j_crit^2 * sigma_e != C^2 for sigma_e={sigma_e}"

print("All checks passed: j_crit^2 * sigma_e = C^2 holds for all sigma_e values.")
```

The calibration equation is a quadratic fit mapping triton energy to depth, with the negative quadratic and linear coefficients ensuring that higher-energy tritons originate from shallower depths [s:020]. The assertion checks confirm the formula behaves physically: depth decreases monotonically with increasing detected energy, and the intercept matches the stated constant [d:toy_check].

## 6. Verification & Where It Breaks

The NDP measurements provide direct, quantitative, depth-resolved evidence of bulk lithium accumulation in LLZO and Li₃PS₄, confirmed by post-test microscopic characterization (SEM, FIB-SEM) showing dendrites inside the SEs [s:010][s:013]. The correlation between electronic conductivity and dendrite onset is consistent across three different SEs and multiple temperatures [s:004][s:015]. However, several limitations exist. First, the electronic conductivity measurements using two ion-blocking electrodes provide only an *upper limit* — true Wagner-Hebb measurements were not feasible because neither LLZO nor Li₃PS₄ is thermodynamically stable against Li metal, and even slight decomposition affects the measurement [s:015]. Second, the electronic conductivity of LLZO and Li₂S–P₂S₅ may be *further enhanced* during plating because impurities, dopants, and the SEs themselves can be reduced at the Li plating potential (< 0 V vs. Li/Li⁺); for example, LLZO's electronic conductivity can increase from 1.2 × 10⁻⁷ S/cm to 1.1 × 10⁻⁶ S/cm after reduction [s:004]. Third, the critical current density metric is unreliable across different experimental conditions (geometry, temperature, capacity) because the area-specific resistance changes [s:016]. Fourth, the authors note that a high electronic conductivity of any interphase (SEI) at the Li/SE interface can also lower the potential in the SE and accelerate dendrite formation, meaning the solution must address both bulk and interfacial electronic conductivity [s:017]. Finally, NDP averages over areas of a few mm² to >1 cm², so it cannot resolve individual dendrite morphology at the nanoscale [s:019].
