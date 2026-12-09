---
schema_version: '2.1'
id: PMC-3337988
kind: solved_problem
title: Ultrathin and lightweight organic solar cells with high flexibility
year: 2012
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-sa
source_sha256: 922a5b389d344d0fdb20c978bccfdf79e8e12e31d438692e882e54907ada6f39
raw_observation:
  what_was_getting_in_the_way: The mechanical properties of organic solar cells—weight and flexibility—were
    entirely dominated by the device substrate, which at the time was typically 125-μm-thick plastic foil
    or rigid glass, leaving the actual solar cell (a few hundred nanometres thick) constituting less than
    0.25% of total device thickness [s:004][s:005].
  what_changed: The authors replaced conventional substrates with 1.4-μm-thick PET foil, temporarily supported
    it on PDMS-coated glass during planar processing, then peeled the finished device off [s:006][s:010][s:026].
  what_moved: Total device thickness dropped below 2 μm, specific weight reached 10 W g⁻¹ (over ten times
    better than any prior solar cell technology), and devices survived reversible tensile strains exceeding
    300% from the wrinkled state while maintaining 4.2% power conversion efficiency [s:002][s:006][s:012].
one_sentence_insight: The substrate, not the active layers, was the bottleneck for organic solar cell
  weight and flexibility; removing it after fabrication unlocks extreme mechanical properties without
  sacrificing performance [s:004][s:025].
the_trick: Use a commodity 1.4-μm PET foil as substrate, support it on PDMS-coated glass during standard
  planar processing (spin coating, thermal annealing, vacuum evaporation), then peel the completed device
  off [s:010][s:026]. The PDMS coating provides a weak van der Waals interface that keeps the flimsy foil
  flat during fabrication yet releases cleanly afterward, while replacing brittle ITO with flexible PEDOT:PSS
  ensures the electrode stack itself can survive extreme bending [s:010][s:013][s:023].
counterfactual: Without the temporary glass support, the 1.4-μm PET foil would be too flimsy to handle
  during spin coating and vacuum deposition; without using PEDOT:PSS instead of ITO, the device would
  require a brittle transparent oxide electrode incompatible with extreme bending [s:010][s:013][s:023].
enabling_conditions:
- Commodity 1.4-μm PET foil (Mylar 1.4 CW02) available as a capacitor dielectric with sufficient mechanical
  integrity to survive planar processing when temporarily supported
- PDMS-coated glass provides a weak van der Waals interface that maintains planarity during spin coating,
  thermal annealing, and vacuum evaporation yet allows clean peeling afterward
- PEDOT:PSS replaces brittle ITO as the transparent electrode, providing flexibility-compatible conductivity
  (~100 Ω sq⁻¹ at 150 nm thickness)
- All fabrication steps are planar processes (spin coating, thermal evaporation) compatible with reel-to-reel
  manufacturing, avoiding transfer printing or bespoke geometries
problem_structure:
  objects: A thin-film organic photovoltaic device stack (transparent electrode, bulk-heterojunction active
    layer, metal electrode) deposited on an ultrathin polymer substrate, temporarily supported on a compliant
    elastomer-coated rigid carrier during fabrication.
  unknown: The maximum achievable specific weight (power output per unit mass in W g⁻¹) and reversible
    mechanical strain for an organic solar cell, given that the substrate dominates total mass and stiffness.
  constraints: The active device layers total only ~450 nm; any substrate thicker than a few micrometres
    dominates mass and bending stiffness. The transparent electrode must be both conductive and mechanically
    flexible (ruling out ITO). The substrate must survive standard planar processing (spin coating, thermal
    annealing at 150 °C, vacuum evaporation at 10⁻⁶ mbar) yet be removable afterward.
  objective: Maximize specific weight (W g⁻¹) and reversible tensile strain while maintaining power conversion
    efficiency comparable to conventional rigid-substrate reference devices.
  regime: Ultrathin-film regime where substrate thickness (~1.4 μm) is comparable to or smaller than the
    active layer stack (~450 nm), making substrate mass and stiffness no longer dominant. Mechanical deformation
    regime involves large compressive strains (>300% tensile equivalent) accommodated by wrinkle/fold
    formation with radii of curvature ~10 μm.
  invariants: The active layer stack composition and thickness (PEDOT:PSS 150 nm, P3HT:PCBM 200 nm, Ca/Ag
    115 nm) remains unchanged regardless of substrate removal. The PET surface roughness (RMS ≈12 nm,
    peak-to-peak 162 nm) is intrinsic to the commodity foil and does not degrade device performance despite
    being comparable to layer thicknesses.
failed_attempts:
- approach: Flexible OPV on 125-μm-thick plastic foils with 5 mm bending radius
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The 125-μm plastic substrate was still orders of magnitude thicker than the functional
    device layers, so the substrate continued to dominate weight and stiffness, leaving the actual solar
    cell as less than 0.25% of total device thickness and preventing any meaningful improvement in specific
    weight or flexibility [s:004][s:005].
  span: s:005
- approach: Stretchable OPV on 200–500 μm thick PDMS supports or patterned PDMS layers achieving 27% tensile
    strain
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Even the softest PDMS supports were 200–500 μm thick, still dwarfing the few-hundred-nanometre
    active device, so the substrate remained the mechanical bottleneck and the solar cell constituted
    a negligible fraction of total thickness [s:005].
  span: s:005
- approach: Standard OPV devices using indium tin oxide (ITO) as the transparent electrode
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: ITO is a brittle ternary oxide that fractures under mechanical deformation, making it
    fundamentally incompatible with extreme bending or stretching, and its scarcity and cost were considered
    significant hurdles for mass production [s:013][s:023].
  span: s:013
operator_interface:
  requires:
  - A functional layer stack whose total thickness is orders of magnitude smaller than the conventional
    support substrate
  - A temporary rigid support with weak (van der Waals) adhesion to the thin carrier, enabling planar
    processing and clean release
  - All functional layers must be compatible with planar deposition processes (spin coating, thermal annealing,
    vacuum evaporation) on the thin carrier
  - At least one functional layer must be replaceable with a mechanically compliant alternative to any
    brittle constituent (e.g., flexible conductor replacing brittle transparent oxide)
  produces:
  - A freestanding device whose total thickness is dominated by the functional layers rather than the
    substrate, achieving specific performance per unit mass far exceeding substrate-dominated baselines
  - Mechanical deformability (bending, stretching, wrinkling) governed by the thin carrier and functional
    layers, not by a rigid or thick substrate
  conflicts_with:
  - If any functional layer requires a brittle or rigid constituent that cannot survive the strain imposed
    by the thin carrier, the operator fails at that layer
  - If the thin carrier is too rough relative to functional layer thickness, performance may degrade (though
    this paper shows tolerance up to ~12 nm RMS roughness)
  - Repeated cyclic deformation induces visco-elastic permanent deformation in the elastomeric support,
    causing progressive performance loss
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: temporary_support_release
  abstract_form: 'Fabricate a thin functional structure on a commodity-thin carrier temporarily bonded
    to a rigid support via weak adhesion, process using standard planar methods, then release the carrier
    to eliminate the substrate as the dominant contributor to system-level mechanical and mass properties.

    '
  before_state: 'A functional structure (total thickness t_func) is embedded in or deposited on a support
    substrate (thickness t_sub >> t_func), so that system-level mechanical compliance and mass per unit
    area are dominated by the substrate, not the functional layers.

    '
  obstacle: 'The substrate, not the functional layers, is the bottleneck for weight and flexibility; the
    substrate is orders of magnitude thicker than the functional stack, and the thin carrier alone is
    too flimsy to survive standard planar processing (spin coating, thermal annealing, vacuum evaporation)
    without rigid support.

    '
  transformation: '(1) Select a commodity carrier with thickness approaching t_func. (2) Bond it to a
    rigid support via weak (van der Waals) adhesion, restoring planarity and handling robustness. (3)
    Fabricate all functional layers using standard planar processes on the supported carrier. (4) Replace
    any brittle functional constituent with a mechanically compliant alternative. (5) Peel the completed
    device from the rigid support, yielding a freestanding thin device whose mechanical and mass properties
    are now governed by the functional layers and thin carrier.

    '
  invariant_exploited: 'The functional layers'' performance depends on their own thickness, composition,
    and interface quality—not on the substrate thickness—so removing the substrate after fabrication preserves
    all functional performance while eliminating the substrate''s contribution to mass and stiffness.
    The weak van der Waals bond between carrier and rigid support is strong enough for planar processing
    but weak enough for clean release.

    '
  cost_paid: 'A temporary rigid support and a release step are required, adding process complexity. The
    thin carrier''s surface roughness (≈12 nm RMS, 162 nm peak-to-peak) is comparable to functional layer
    thicknesses, imposing a roughness tolerance requirement. Repeated mechanical cycling induces visco-elastic
    permanent deformation in the elastomeric support, causing progressive performance degradation (27%
    power loss after 22 cycles). Electrical contact to the freestanding device remains a mechanical weak
    point.

    '
  preconditions:
  - Functional layer stack thickness must be orders of magnitude smaller than conventional substrate thickness
    (t_func << t_sub)
  - A commodity thin carrier exists with sufficient mechanical integrity to survive planar processing
    when temporarily supported
  - Weak-adhesion bonding to a rigid support is achievable and reversible (clean peel without damage)
  - All functional layers can be deposited and processed using planar methods (no 3D structuring or substrate-specific
    steps required)
  - At least one functional constituent (e.g., transparent electrode) has a mechanically compliant alternative
    available
  failure_modes:
  - If the thin carrier tears, wrinkles irreversibly, or delaminates during processing, the device is
    destroyed before release
  - If a functional layer contains a brittle constituent with no compliant alternative, it fractures under
    the strains enabled by the thin carrier
  - Repeated cyclic deformation causes visco-elastic creep in the elastomeric support, leading to progressive
    loss of device area and performance
  - If the carrier surface roughness exceeds a critical fraction of the thinnest functional layer thickness,
    short circuits or performance degradation occur
  - Electrical contacting of the freestanding device introduces contact resistance that may dominate degradation
    measurements
sources:
- id: PMC-3337988
  title: Ultrathin and lightweight organic solar cells with high flexibility
  url: https://doi.org/10.1038/ncomms1772
solves:
- P-ultrathin-and-lightweight-organic-solar-cells-with-high-
uses:
- thin-film-deposition-on-compliant-substrate
breaks_obstacle:
- substrate-dominates-mechanical-response
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2d973c21311b
  domain_engineer:
    role: eng-06
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 63.33
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The mechanical properties of organic solar cells—weight and flexibility—were entirely dominated by the device substrate, which at the time was typically 125-μm plastic foil or rigid glass, leaving the actual solar cell constituting less than 0.25% of total device thickness [s:004][s:005].
- **What Changed:** The authors replaced conventional substrates with 1.4-μm-thick PET foil (commercially available Mylar 1.4 CW02, a commodity foil capacitor dielectric), temporarily supported it on PDMS-coated glass during planar processing, then peeled the finished device off [s:006][s:010][s:026].
- **What Moved:** Total device thickness dropped below 2 μm, specific weight reached 10 W g⁻¹ (over ten times better than any prior solar cell technology), and devices survived reversible tensile strains exceeding 300% from the wrinkled state while maintaining 4.2% power conversion efficiency [s:002][s:006][s:012].
- **One-Sentence Insight:** The substrate, not the active layers, was the bottleneck for organic solar cell weight and flexibility; removing it after fabrication unlocks extreme mechanical properties without sacrificing performance [s:004][s:025].
- **The Trick:** Use a commodity 1.4-μm PET foil as substrate, support it on PDMS-coated glass during standard planar processing (spin coating, thermal annealing, vacuum evaporation), then peel the completed device off [s:010][s:026].
- **Counterfactual:** Without the temporary glass support, the 1.4-μm PET foil would be too flimsy to handle during spin coating and vacuum deposition; without using PEDOT:PSS instead of ITO, the device would require a brittle transparent oxide electrode incompatible with extreme bending [s:010][s:013][s:023].

## 1. What Was the Problem?

Organic solar cells offer lightweight, mechanically robust photovoltaics for applications like electronic textiles, synthetic skin, and robotics, but their mechanical properties were entirely dominated by the substrate rather than the active device layers [s:004]. The functional OPV cell itself comprises only a few hundred nanometres of material (two electrodes, a light-harvesting active layer, and blocking/transport layers), yet the thinnest reported substrates were 125-μm plastic foils, making the actual solar cell constitute less than 0.25% of total device thickness [s:004][s:005]. This substrate dominance meant that weight and flexibility—the primary claimed benefits of OPV technology—remained far below their theoretical potential [s:004]. The problem was particularly acute for applications where payload weight is a premium, such as aircraft, spacecraft, or personal portable power, where specific weight (power output per unit mass in W g⁻¹) matters more than power per unit area [s:021]. Prior stretchable OPV devices used 200–500 μm thick PDMS supports or patterned PDMS layers, still leaving the solar cell as a tiny fraction of total thickness [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was substrate thickness, not active layer thickness or device architecture [s:004][s:005]. Prior work demonstrated flexible OPV on 125-μm plastic foils with 5 mm bending radius, and stretchable devices on 200–500 μm PDMS achieving 27% tensile strain, but in both cases the actual solar cell constituted less than 0.25% of total device thickness [s:005]. The substrate dominated weight and stiffness because it was orders of magnitude thicker than the functional layers [s:004]. Additionally, standard OPV devices used indium tin oxide (ITO) as the transparent electrode, a brittle ternary oxide considered a cost- and production-volume-limiting material that is incompatible with extreme mechanical deformation [s:013][s:023]. The scarcity and cost of indium, combined with the requirement for smooth substrates for thin-film deposition, were considered significant hurdles for mass production [s:013]. Prior approaches tried to make the substrate itself stretchable (using PDMS) or thinner (using 125-μm plastic), but never addressed the fundamental issue that the substrate was the mechanical bottleneck [s:005].

## 3. What Solution Worked

The authors constructed OPV devices on 1.4-μm-thick PET foil (Mylar 1.4 CW02, a commodity foil capacitor dielectric), temporarily supported the flimsy PET on PDMS-coated glass slides during all planar processing steps, then peeled the completed device off [s:006][s:010][s:026]. They replaced ITO with PEDOT:PSS as the transparent electrode, which is highly flexible compared with the brittle ternary oxide [s:023]. The device stack consisted of PEDOT:PSS (150 nm), P3HT:PCBM bulk heterojunction (200 nm), and Ca/Ag electrodes (115 nm total), giving roughly 450 nm of active layers on the 1.4-μm substrate for a total device thickness below 2 μm [s:007][s:023][s:027]. The PET adheres to the PDMS-coated glass via weak van der Waals bonding, which allows standard laboratory processes including spin coating, thermal annealing, and vacuum evaporation, then the PET can be easily removed by peeling [s:010][s:026]. This approach uses entirely planar fabrication processes compatible with reel-to-reel processing, avoiding transfer printing or integrating specific geometries into cell construction [s:018]. The resulting devices achieved 4.2% power conversion efficiency with 10 W g⁻¹ specific weight, survived reversible tensile strains exceeding 300%, and withstood bending around a 35-μm-radius human hair [s:006][s:008][s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Substrate selection and support:** The 1.4-μm PET foil is cut to size and placed onto a PDMS-coated glass slide, adhering via weak van der Waals bonding [s:010][s:026]. The glass support maintains planarity during processing and eases handling; the PET can be peeled away afterward without damage [s:010][s:026].

2. **Transparent electrode deposition:** PEDOT:PSS (Clevios PH1000 with 5 vol% DMSO and 0.5 vol% fluorosurfactant) is spin-coated at 1,000 r.p.m. for 60 s then 2,000 r.p.m. for 60 s onto the PET, dried at 120 °C for 30 min, yielding 150-nm-thick layers with ~100 Ω sq⁻¹ sheet resistance [s:027]. The fluorosurfactant promotes wetting on the hydrophobic PET surface [s:027].

3. **Active layer deposition:** A solution of 30 mg ml⁻¹ P3HT and 30 mg ml⁻¹ PCBM in dichlorobenzene is spun at 1,500 r.p.m. for 120 s, yielding 200-nm-thick films [s:027]. Samples are annealed at 150 °C for 15 min in a nitrogen glovebox [s:027].

4. **Electrode evaporation:** 15 nm Ca and 100 nm Ag are thermally evaporated at 1 Å s⁻¹ and 10⁻⁶ mbar pressure [s:027]. The P3HT:PCBM is partly wiped away with a toluene-soaked swab to expose PEDOT:PSS for contacting [s:027].

5. **Surface roughness tolerance:** The PET substrate has RMS roughness of ≈12 nm with maximum peak-to-peak distance of 162 nm, which is very rough compared with the 150–200 nm nominal PEDOT and P3HT film thicknesses, but this roughness does not negatively affect device performance [s:009][s:032].

6. **Device performance:** Optimized devices achieve VOC=580 mV, JSC=11.9 mA cm⁻², FF=61%, and η=4.2% under one sun illumination, comparable to reference devices on ITO-coated glass [s:012][s:013][s:033]. Average performance across 50+ devices: η=3.9±0.3%, VOC=570±15 mV, JSC=11.3±0.7 mA cm⁻², FF=59±3% [s:012].

7. **Mechanical deformation mechanism:** When attached to pre-stretched elastomer and compressed, the device forms a complex network of wrinkles and folds with radii of curvature on the order of 10 μm, enabling reversible compression to 80% (corresponding to 400% tensile strain from the wrinkled state) [s:008][s:015][s:031][s:035]. The wrinkling allows the device to accommodate large compressive strains without fracture [s:015][s:016].

8. **Cyclic durability:** Devices cycled from 0% to 50% compression and back more than 20 times showed a 27% decrease in power after 22 cycles, with gradual decreases in JSC, FF, and output power [s:019][s:037]. The JSC decrease is attributed to the elastomer's visco-elastic permanent deformation preventing full return to original area, while FF reduction may be due to increased resistivity from cracks in metal or PEDOT:PSS electrodes [s:020].

## 5. Concrete Walkthrough / Core Equation

The paper reports that the OPV devices have a per-area mass of 4 g m⁻² and 4% efficiency, giving 10 W g⁻¹ specific weight [s:021]. The specific weight formula is: specific weight = (efficiency × incident power) / (mass per unit area), where incident power under standard AM 1.5 Global spectrum is 100 mW cm⁻² [s:021][s:028]. We verify this identity below using the exact values stated in the paper.

```python
# [d:toy_check]
import numpy as np

# Exact values as stated in the paper spans [s:012] and [s:021]
# [s:012]: "η=4.2%" — we use the paper's own rounded "4% efficiency" from [s:021]
# [s:021]: "4 g m^-2" per-area mass, "4% efficiency, giving 10 W g^-1"
# [s:028]: "100 mW cm^-2" incident power = 100 W/m^2 * 10 = 1000 W/m^2
eta_percent = 4          # percent, as stated in [s:021]
P_incident_W_per_m2 = 1000.0  # W/m^2, from 100 mW/cm^2 in [s:028]
mass_per_area = 4.0      # g/m^2, as stated in [s:021]

# Specific weight identity: (eta_fraction * P_incident) / mass_per_area
eta_fraction = eta_percent / 100.0
specific_weight = eta_fraction * P_incident_W_per_m2 / mass_per_area

# The paper states this equals 10 W g^-1 [s:021]
assert np.isclose(specific_weight, 10.0, rtol=1e-9), f"Got {specific_weight}"

print(f"Specific weight = ({eta_percent}% * {P_incident_W_per_m2} W/m^2) / {mass_per_area} g/m^2 = {specific_weight} W/g")
```

The calculation confirms the paper's stated identity: 4% efficiency × 1000 W m⁻² incident power ÷ 4 g m⁻² per-area mass = 10 W g⁻¹ specific weight [s:021]. This is over ten times higher than commercial space-rated silicon cells (0.82 W g⁻¹) and triple-junction cells (0.39 W g⁻¹), and roughly three times higher than CIGS cells on 25-μm polyimide (3 W g⁻¹) [s:021].

## 6. Verification & Where It Breaks

**Verification:** Device performance was measured under a solar simulator (A.M. 1.5 Global spectrum, 100 mW cm⁻² intensity, spectral mismatch correction) using a Keithley 236 source metre in a nitrogen-filled glovebox [s:011][s:028]. Layer thicknesses were measured with atomic force microscopy, and SEM images of compressed devices were taken after gold coating at 20 kV acceleration voltage [s:028]. Mechanical compression was performed using a custom fixture with rigid delimiters spaced 1 cm apart, allowing quasi-linear compression by moving the delimiters closer in 1 mm steps (10% increments) [s:015][s:029]. I-V characteristics were measured at each compression step under solar illumination [s:015][s:029].

**Where it breaks:** The devices show gradual degradation under repeated cycling, with 27% power loss after 22 cycles [s:019][s:037]. The JSC decrease is attributed to the elastomer's visco-elastic permanent deformation, leaving visible ripples and preventing full return to original device area [s:020]. The FF reduction may result from increased resistivity due to cracks forming in the metal or PEDOT:PSS electrodes under repeated cycling, though separate resistivity tests showed less than 10% increase in Ag film resistance and no detectable increase in PEDOT:PSS after 100 cycles [s:020]. Additionally, there is resistance induced by deterioration of the rigid metal wire contact, making it difficult to separate device degradation from external contact degradation [s:020]. The PEDOT:PSS electrode thickness presents a trade-off: thicker electrodes are more conductive but less transparent, affecting FF and JSC differently [s:014]. For large-area devices, a silver grid underlying the PEDOT:PSS electrode is likely required to lower series resistance, though this reduces JSC due to shading [s:014][s:033].
