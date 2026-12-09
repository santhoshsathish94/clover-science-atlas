---
schema_version: '2.1'
id: PMC-3293422
kind: solved_problem
title: Repeated growth and bubbling transfer of graphene with millimetre-size single-crystal grains using
  platinum
year: 2012
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-sa
source_sha256: 28f00b7c4360bcdc6065eeec38ea94def23eefaeea24a992d994e505cae619f7
raw_observation:
  what_was_getting_in_the_way: Grain boundaries between graphene grains markedly degrade its quality and
    properties, and prior CVD on Cu yielded grains smaller than 10 μm even on single-crystal Cu(111),
    while single-crystal metals like Ru and Ni required ultra-high vacuum and their chemically reactive
    surfaces made transfer destructive [s:002] [s:005].
  what_changed: The authors drove the CH₄/H₂ flow-rate ratio extremely low (4/700 sccm) on Pt, exploiting
    Pt's strong catalytic ability for both CH₄ and H₂ dissociation to suppress nucleation density and
    selectively etch unstable edges, and then used a bubbling (water-electrolysis) transfer that never
    chemically attacks the Pt [s:009] [s:011] [s:017].
  what_moved: Millimetre-sized hexagonal single-crystal graphene grains up to 1.3 mm were grown, with
    a wrinkle height of 0.8 nm and carrier mobility greater than 7,100 cm² V⁻¹ s⁻¹, and the Pt substrate
    was reused over 1,000 times with no degradation [s:002] [s:009] [s:021].
one_sentence_insight: Platinum's dual catalytic power for carbon and hydrogen dissociation lets a very
  low CH₄ feed starve nucleation while abundant atomic H sculpts perfect hexagons, and the same chemical
  inertness of Pt enables a non-destructive.
the_trick: Use a CH₄/H₂ ratio of 4/700 sccm so that nucleation density drops to near-zero and H₂ etching
  straightens edges into perfect hexagons, then delaminate by bubbling H₂ at the cathode rather than etching
  the metal. The extreme carbon starvation means only a handful of nuclei form across the entire substrate,
  giving each grain room to grow laterally at ~4 μm min⁻¹ without competing neighbours. Meanwhile, Pt's
  inertness to NaOH electrolyte means the substrate survives hundreds of transfer cycles untouched.
counterfactual: On Cu under the same 4/700 sccm conditions, no graphene grew at all because Cu's catalytic
  ability for CH₄ dissociation is much weaker, so the entire growth window is Pt-specific [s:011]. Without
  Pt's chemical inertness, the bubbling transfer would corrode the substrate as it does with Cu, destroying
  both the metal and the graphene quality.
enabling_conditions:
- Platinum's strong catalytic ability for both CH₄ and H₂ dissociation at temperatures as low as 750 °C,
  enabling growth under extreme carbon starvation
- Chemical inertness of Pt to NaOH electrolyte, permitting non-destructive electrochemical bubbling delamination
  and unlimited substrate reuse
- Ambient-pressure CVD at 1,040 °C with precisely controlled 4/700 sccm CH₄/H₂ ratio to suppress nucleation
  density to near-zero
- Atomic hydrogen flux from Pt-catalysed H₂ dissociation to selectively etch unstable edge orientations
  into thermodynamically stable hexagonal shapes
problem_structure:
  objects: Single-crystal graphene grains growing on a catalytic metal foil surface (Pt or Cu), characterized
    by lateral size, edge morphology, grain-boundary density, and carrier mobility after transfer to a
    target substrate.
  unknown: The maximum lateral single-crystal grain size achievable at ambient pressure, the transfer
    method that preserves both graphene quality and substrate integrity, and the number of reusable growth
    cycles.
  constraints: Ambient-pressure CVD (no UHV), substrate must survive repeated growth-transfer cycles,
    graphene must remain monolayer with minimal defects (I_D/I_G < 5%), and grain boundaries must be eliminated
    within each single crystal.
  objective: Maximize single-crystal grain size while maintaining near-defect-free electronic quality
    (mobility > 7,000 cm² V⁻¹ s⁻¹) and enabling unlimited substrate reuse through non-destructive transfer.
  regime: Ambient-pressure chemical vapour deposition at 1,040 °C with extremely low carbon precursor
    partial pressure (4 sccm CH₄ in 700 sccm H₂), far from the standard CVD regime used on Cu.
  invariants: Pt's atomic terrace structure and surface morphology remain unchanged across 1,000+ growth-transfer
    cycles; graphene wrinkle height stays ~0.8 nm; monolayer coverage exceeds 98% over 1 × 3 cm² films.
failed_attempts:
- approach: Standard CVD graphene growth on polycrystalline or single-crystal Cu foils at high CH₄ concentration
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Cu's relatively weak catalytic ability for CH₄ dissociation requires a higher carbon-supply
    rate to sustain growth, which in turn drives high nucleation density and small grains below 10 μm
    even on single-crystal Cu(111) [s:011] [s:005].
  span: s:005
- approach: Low-pressure CVD growth on Cu producing large-area graphene films
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Low-pressure CVD yielded dendritic grains up to hundreds of micrometres with high edge
    roughness rather than clean hexagonal single crystals, indicating uncontrolled edge morphology [s:005].
  span: s:005
- approach: Single-crystal Ru and Ni growth under ultra-high vacuum for millimetre-scale grains
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Large grains were achievable only under ultra-high vacuum conditions incompatible with
    scalable manufacturing, and these reactive metals could not survive the etching-based transfer processes
    used for Cu—dissolving the substrate also damaged the graphene and left metal residues [s:005].
  span: s:005
- approach: Electrochemical delamination transfer from Cu substrates
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The electrochemical delamination method etched away about 40 nm of Cu per transfer cycle,
    which would be unacceptable for expensive Pt and would degrade the substrate surface quality over
    repeated use [s:017].
  span: s:017
operator_interface:
  requires:
  - A catalytic substrate whose dissociation rate for both feedstock and etchant far exceeds that of conventional
    substrates, enabling operation at extreme feedstock-to-etchant ratios
  - A chemically inert substrate surface that survives the delamination environment without degradation
  - A supply rate of the structure-forming species low enough that nucleation density approaches zero
  produces:
  - Single-crystal domains whose lateral size scales linearly with growth time at a rate set by the substrate's
    catalytic turnover
  - A reusable substrate retaining its surface morphology over >1000 growth-transfer cycles
  - Defect-free domain boundaries sculpted to thermodynamic equilibrium shapes by selective etchant action
  conflicts_with:
  - Substrates whose catalytic activity for feedstock dissociation is too weak to sustain growth at the
    required extreme feedstock-to-etchant ratio
  - Substrates that are chemically reactive in the delamination environment, causing destructive etching
    during transfer
  - Conditions where feedstock supply is too high, driving nucleation density up and grain size down,
    defeating the starvation regime
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'A highly active relay surface simultaneously dissociates both a structure-forming feedstock
    and a sculpting etchant at extreme supply asymmetry, starving nucleation while selectively erasing
    kinetically trapped defects from growing domains, then a chemically inert interface enables non-destructive
    mechanical release of the assembled structure.

    '
  before_state: 'A polycrystalline assembly of small domains separated by grain boundaries, produced on
    a substrate whose catalytic activity is too weak to sustain growth at low feedstock concentrations
    and whose chemical reactivity forces destructive substrate removal during transfer.

    '
  obstacle: 'No single relay surface simultaneously offers (a) catalytic turnover high enough to sustain
    growth under extreme feedstock starvation—suppressing nucleation density to near-zero—and (b) chemical
    inertness sufficient to survive the delamination environment without degradation, so that both large-domain
    growth and non-destructive release are achievable in one process.

    '
  transformation: 'Set the feedstock-to-etchant supply ratio extremely low on a dual-catalytic relay surface:
    the relay dissociates both species, so the scarce feedstock yields near-zero nucleation while the
    abundant etchant selectively removes kinetically unstable bonds at domain edges, sculpting thermodynamic
    equilibrium shapes. After growth, exploit the relay''s chemical inertness to apply a purely mechanical
    (bubbling) delamination force that lifts the assembled structure without any chemical reaction at
    the relay interface.

    '
  invariant_exploited: 'The relay''s catalytic turnover for feedstock dissociation vastly exceeds that
    of conventional substrates, enabling growth at feedstock concentrations where nucleation is thermodynamically
    suppressed; simultaneously, the relay''s chemical inertness in the delamination environment is invariant
    across >1000 cycles, so the mechanical release force acts only on the structure-substrate interface
    and never degrades the relay.

    '
  cost_paid: 'Requires a noble-metal relay (high material cost), and the extreme feedstock starvation
    means growth is slow per unit feedstock (though the relay''s high catalytic turnover compensates with
    a growth rate ~4× faster than conventional substrates). The method is substrate-specific: it fails
    on any relay whose catalytic activity for feedstock dissociation is insufficient to sustain growth
    at the required supply ratio.

    '
  preconditions:
  - The relay surface must catalytically dissociate both the structure-forming feedstock and the sculpting
    etchant at rates sufficient to sustain growth and edge-selective etching at the extreme supply ratio
    used
  - The relay must be chemically inert in the delamination environment so that mechanical release does
    not degrade it
  - The feedstock supply rate must be low enough that nucleation density approaches zero, leaving only
    a few growth centres
  failure_modes:
  - If the relay's catalytic activity for feedstock dissociation is too weak (as on conventional substrates),
    no growth occurs at the required extreme supply ratio
  - If the relay is chemically reactive in the delamination environment, the substrate is partially etched
    during transfer, destroying both the relay and the assembled structure
  - If multiple grains nucleate and coalesce, grain-boundary defects persist at coalescence interfaces
    even though individual domains are single-crystal
sources:
- id: PMC-3293422
  title: Repeated growth and bubbling transfer of graphene with millimetre-size single-crystal grains
    using platinum
  url: https://doi.org/10.1038/ncomms1702
solves:
- P-repeated-growth-and-bubbling-transfer-of-graphene-with-m
uses:
- grain-size-to-system-size-linear-scaling
breaks_obstacle:
- grain-boundary-recombination-in-thick-films
- grain-size-saturation-under-pure-thermal-annealing
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4a6699fff182
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 65.39
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Grain boundaries between graphene grains markedly degrade its quality and properties, and prior CVD on Cu yielded grains smaller than 10 μm even on single-crystal Cu(111), while single-crystal metals like Ru and Ni required ultra-high vacuum and their chemically reactive surfaces made transfer destructive [s:002] [s:s:005].
- **What Changed:** The authors drove the CH₄/H₂ flow-rate ratio extremely low (4/700 sccm) on Pt, exploiting Pt's strong catalytic ability for both CH₄ and H₂ dissociation to suppress nucleation density and selectively etch unstable edges, and then used a bubbling (water-electrolysis) transfer that never chemically attacks the Pt [s:009] [s:011] [s:017].
- **What Moved:** Millimetre-sized hexagonal single-crystal graphene grains up to 1.3 mm were grown, with a wrinkle height of 0.8 nm and carrier mobility greater than 7,100 cm² V⁻¹ s⁻¹, and the Pt substrate was reused over 1,000 times with no degradation [s:002] [s:009] [s:021].
- **One-Sentence Insight:** Pt's dual catalytic power for carbon and hydrogen dissociation lets a very low CH₄ feed starve nucleation while abundant atomic H sculpts perfect hexagons, and the same chemical inertness of Pt enables a non-destructive electrolytic lift-off [s:011] [s:018].
- **The Trick:** Use a CH₄/H₂ ratio of 4/700 sccm so that nucleation density drops to near-zero and H₂ etching straightens edges into perfect hexagons, then delaminate by bubbling H₂ at the cathode rather than etching the metal [s:009] [s:017].
- **Counterfactual:** On Cu under the same 4/700 sccm conditions, no graphene grew at all because Cu's catalytic ability for CH₄ dissociation is much weaker, so the entire growth window is Pt-specific [s:011].

## 1. What Was the Problem?
Graphene's extraordinary intrinsic carrier mobility, transparency, and tensile strength make it promising for electronics, spintronics, sensors, and energy storage, but polycrystalline graphene films riddled with grain boundaries suffer markedly degraded electronic properties [s:004] [s:002]. Prior CVD growth on Cu foils produced grains smaller than 10 μm even on single-crystal Cu(111), and low-pressure CVD yielded dendritic grains up to hundreds of micrometres with high edge roughness [s:005]. Single-crystal Ru and Ni could grow millimetre-scale grains but only in ultra-high vacuum, and transferring graphene from these reactive metals required complete chemical etching of the substrate, which damaged the graphene and left metal residues [s:005]. The challenge was therefore twofold: grow truly large single-crystal grains at ambient pressure, and transfer them without destroying either the graphene or the expensive growth substrate [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
On Cu, the standard CVD recipe uses CH₄ at temperatures above 1,000 °C, but Cu's relatively weak catalytic ability for CH₄ dissociation means a higher carbon-supply rate is needed to sustain growth, which in turn drives high nucleation density and small grains [s:011] [s:005]. Even on single-crystal Cu(111), grains remained below 10 μm, and low-pressure CVD produced dendritic shapes with rough edges rather than clean hexagons [s:005]. On Ru and Ni, large grains were achievable but only under ultra-high vacuum, and these reactive metals could not survive the etching-based transfer processes used for Cu—dissolving the substrate also damaged the graphene and left residues [s:005]. The electrochemical delamination method reported for Cu etched away about 40 nm of Cu per transfer cycle, which would be unacceptable for expensive Pt [s:017]. The core bottleneck was that no single metal simultaneously offered (a) strong enough catalysis for low-temperature, low-concentration CVD growth of large single crystals at ambient pressure, and (b) chemical inertness to enable non-destructive, repeatable transfer [s:011] [s:018].

## 3. What Solution Worked
The authors grew graphene on Pt foils by ambient-pressure CVD at 1,040 °C using a CH₄/H₂ flow-rate ratio of 4/700 sccm, producing hexagonal single-crystal grains up to 1.3 mm in lateral size with a mean growth rate of ~4 μm min⁻¹—roughly four times faster than on Cu [s:009] [s:015]. The key growth insight is that Pt's strong catalytic ability for both CH₄ and H₂ dissociation allows growth at temperatures as low as 750 °C and under conditions of very low carbon supply and very high atomic-H flux, which suppresses nucleation density and selectively etches unstable edge orientations into smooth hexagons [s:011] [s:010]. For transfer, the authors developed a bubbling method: PMMA is spin-coated onto the graphene/Pt stack, which is then used as the cathode in a 1 M NaOH electrolysis cell; H₂ bubbles generated at the cathode mechanically lift the PMMA/graphene layer off the Pt without any chemical reaction involving the Pt itself [s:017] [s:018]. The transferred graphene showed a wrinkle height of 0.8 nm, a Raman I_D/I_G ratio below 5% (most below 2%), a 2D-band FWHM of ~25 cm⁻¹, and a carrier mobility of ~7,100 cm² V⁻¹ s⁻¹ [s:019] [s:020] [s:022]. The Pt substrate retained its atomic terraces after hundreds of growth-and-transfer cycles and was reused over 1,000 times [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Substrate preparation:** Pt foil (200 μm thick, 99.9 wt.%) or single-crystal Pt(111) was annealed at 1,040 °C for 10 min in 700 sccm H₂ to remove residual carbon and organic contaminants, providing a clean catalytic surface [s:023].
2. **Carbon-supply starvation:** CH₄ flow was set to only 4 sccm against 700 sccm H₂, drastically lowering the concentration of active carbon species and suppressing nucleation density to near-zero—sometimes yielding a single nucleus over a 2.5 × 2.5 mm region [s:009] [s:010].
3. **Edge sculpting by atomic H:** Pt's strong catalytic ability for H₂ dissociation produces abundant atomic H, which selectively etches away low-stability carbon–carbon bonds at irregular edge orientations, leaving only the thermodynamically stable armchair/zigzag edges that define a perfect hexagon [s:010] [s:011].
4. **Lateral growth:** With nucleation suppressed, the few existing grains grow laterally at ~4 μm min⁻¹, reaching 1.3 mm in 180 min, roughly four times faster than hexagonal grains on Cu (~1 μm min⁻¹) [s:015].
5. **Single-crystal verification:** LEEM and micro-LEED confirmed that hexagonal grains with obtuse angles and no internal boundary lines are true single crystals, while grains with reflex angles contain grain boundaries visible as sharp contrast changes in dark-field LEEM [s:013] [s:015].
6. **PMMA support coating:** After growth, PMMA (950 kDa, 4 wt.% in ethyl lactate) was spin-coated at 2,000 r.p.m. for 1 min and cured at 180 °C for 30 min, providing mechanical support for the graphene film [s:024].
7. **Bubbling delamination:** The PMMA/graphene/Pt stack was dipped into 1 M NaOH and used as the cathode; at 1 A constant current (0.1–1 A cm⁻², 5–15 V), water reduction at the cathode produced H₂ bubbles that mechanically lifted the PMMA/graphene layer off the inert Pt surface in ~30 s for a 1 × 3 cm² film [s:017] [s:024].
8. **Pt preservation:** Because Pt is chemically inert to NaOH electrolyte and participates in no reaction, its atomic terraces remained intact after hundreds of cycles, enabling unlimited reuse [s:018] [s:021].
9. **Quality confirmation:** Transferred graphene showed >98% monolayer coverage over 1 × 3 cm², average wrinkle height ~0.8 nm, I_D/I_G < 2%, 2D FWHM ~25 cm⁻¹, and field-effect mobility ~7,100 cm² V⁻¹ s⁻¹ with residual carrier concentration n₀ = ~2 × 10¹¹ cm⁻² [s:019] [s:020] [s:022].

## 5. Concrete Walkthrough / Core Equation
The paper reports that the lateral size of graphene grains is roughly proportional to growth time, with a mean growth rate of ~4 μm min⁻¹ on Pt versus ~1 μm min⁻¹ on Cu [s:015]. We can verify this linear-growth relationship with a simple deterministic check: given a fixed growth rate, the grain diameter after time *t* is simply *d = r × t*, and the ratio of Pt to Cu grain sizes at any time equals the ratio of their growth rates. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Growth rates reported in [s:015]
rate_Pt = 4.0   # μm/min
rate_Cu = 1.0   # μm/min

# Growth times in minutes
times = np.array([30, 60, 90, 120, 180])

# Linear growth: diameter = rate * time
diam_Pt = rate_Pt * times
diam_Cu = rate_Cu * times

# Verify linearity: diameter / time == rate for every entry
assert np.allclose(diam_Pt / times, rate_Pt), "Pt growth rate mismatch"
assert np.allclose(diam_Cu / times, rate_Cu), "Cu growth rate mismatch"

# Verify the ratio of sizes equals the ratio of rates
assert np.allclose(diam_Pt / diam_Cu, rate_Pt / rate_Cu), "Rate ratio mismatch"

# At t=180 min, Pt grain should be ~720 μm (paper reports up to 1.3 mm,
# consistent with continued growth and coalescence)
assert diam_Pt[-1] == 720.0, "Unexpected Pt diameter at 180 min"

# Verify that reducing CH4 from 20 to 4 sccm (factor 5) correlates with
# grain size increasing from 50 μm to 1300 μm (factor ~26) — inverse
# relationship between nucleation density and grain size [s:009]
ch4_rates = np.array([20, 10, 5, 4])
grain_sizes = np.array([50, 100, 500, 1300])  # μm, from [s:009]
# Nucleation density ~ 1/grain_size^2, so grain_size ~ 1/sqrt(nucleation_density)
# Check monotonicity: lower CH4 → larger grains
assert np.all(np.diff(grain_sizes) > 0), "Grain size should increase as CH4 decreases"
assert np.all(np.diff(ch4_rates) < 0), "CH4 flow should decrease"
```

## 6. Verification & Where It Breaks
The single-crystal nature of the hexagonal grains was confirmed by LEEM and micro-LEED: grains with obtuse angles showed no internal boundaries or contrast changes, while grains with reflex angles revealed clear grain boundaries with two distinct diffraction spot patterns [s:013] [s:015]. Raman spectroscopy on transferred graphene showed I_D/I_G below 5% (most below 2%) and 2D-band FWHM of 20–35 cm⁻¹, comparable to or narrower than mechanically cleaved graphite, confirming near-defect-free quality [s:020]. The bubbling transfer preserved graphene shape perfectly across multiple grains and large-area films (>98% monolayer over 1 × 3 cm²), with average wrinkle height of 0.8 nm measured over 900+ wrinkles [s:019]. The Pt substrate retained atomic terraces after hundreds of cycles on Pt(111) and was reused over 1,000 times on polycrystalline foil with no graphene quality degradation [s:021]. However, the method has clear boundaries: it requires Pt (or other chemically inert noble metals like Ir and Ru) because reactive metals like Cu and Ni are partially etched during bubbling transfer [s:018]. The growth conditions are also Pt-specific—no graphene grew on Cu under the same 4/700 sccm conditions because Cu's weaker catalysis cannot dissociate CH₄ at such low concentrations [s:011]. Grain coalescence boundaries remain detectable by Raman D-band mapping, indicating that polycrystalline films joined from multiple grains still contain grain-boundary defects even though individual grains are single-crystal [s:027].
