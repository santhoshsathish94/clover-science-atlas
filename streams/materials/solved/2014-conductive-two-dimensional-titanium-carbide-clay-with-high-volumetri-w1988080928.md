---
schema_version: '2.1'
id: W1988080928
kind: solved_problem
title: Conductive two-dimensional titanium carbide ‘clay’ with high volumetric capacitance
year: 2014
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 306971a107aed01960c1e797bd67b21b12e9e73756df7dc9947cf461e4132008
one_sentence_insight: A mild LiF/HCl etchant simultaneously removes Al from Ti₃AlC₂
  and intercalates water, producing a rollable Ti₃C₂Tₓ clay whose films reach 900
  F/cm³ volumetric capacitance.
the_trick: Dissolving LiF in 6 M HCl generates HF in situ at low concentration, which
  selectively etches the Al A-layer from Ti₃AlC₂ while simultaneously allowing water
  and cations to intercalate between the resulting Ti₃C₂Tₓ sheets. This single-step
  etch-and-intercalate eliminates the need for separate post-synthesis intercalation,
  delamination, and filtration, and the intercalated water acts as a molecular lubricant
  that lets multilayer particles shear into continuous, free-standing films under
  mechanical rolling.
counterfactual: Without the single-step etch-and-intercalate route, MXene films would
  still require the laborious sequence of post-synthesis intercalation (e.g., DMSO),
  prolonged sonication (~4 h), and filtration, and attempts to roll HF-etched MXene
  into films failed because tightly bound layers lacked the intercalated water needed
  for lubrication during shearing.
enabling_conditions:
- LiF/HCl etchant generates HF in situ at low concentration, avoiding hazardous concentrated
  HF while still selectively removing the Al A-layer
- Mild etching temperature (40 °C) and extended duration (45 h) produce larger, defect-free
  flakes with higher delamination yield (~45%)
- Repeated water washing raises pH toward neutral, driving cation and water co-intercalation
  that expands the c-lattice parameter to 28 Å
- Intercalated water molecules serve as interlayer lubricants enabling facile shearing
  of multilayer particles into continuous films during rolling
- Surface terminations (Ti–O and Ti–F bonds) provide intrinsic pseudocapacitive redox
  activity at surface Ti atoms
problem_structure:
  objects: Two-dimensional transition-metal carbide (MXene) nanosheets derived from
    a ternary MAX-phase ceramic (Ti₃AlC₂), characterized by layered crystallographic
    structure with tunable surface terminations and intercalated species between sheets.
  unknown: The optimal combination of etchant chemistry, processing route, and film
    morphology that simultaneously maximizes volumetric capacitance, electrical conductivity,
    and mechanical processability into thick free-standing electrodes.
  constraints: Electrode material must combine metallic-level conductivity with faradaic
    (pseudocapacitive) charge storage; volumetric capacitance must exceed ~300 F/cm³
    (carbon benchmark); film must be free-standing and additive-free; processing must
    avoid hazardous concentrated HF; electrode thickness must be scalable beyond thin-film
    regimes.
  objective: Maximize volumetric capacitance (F/cm³) while maintaining high Coulombic
    efficiency, rate capability, and mechanical integrity of free-standing thick electrodes.
  regime: Nanoscale-thick films (tens of micrometers) of 2D layered materials operating
    in aqueous electrolyte; pseudocapacitive regime where surface redox dominates
    over bulk diffusion at scan rates ≥20 mV/s.
  invariants: The Ti₃C₂ core structure is preserved after Al etching; surface Ti atoms
    remain electrochemically active; the c-lattice expansion from intercalation is
    reversible upon rehydration; Coulombic efficiency remains near 100% over 10,000
    cycles indicating no parasitic faradaic degradation.
failed_attempts:
- approach: Concentrated HF etching of MAX phases to produce MXenes
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Concentrated HF etching introduced nanometer-size defects in the
    MXene flakes, degrading flake quality and lateral dimensions, and the resulting
    material required a laborious multi-step post-synthesis process (DMSO intercalation,
    ~4 h sonication, filtration) to convert into films.
  span: s:003
- approach: Mechanical rolling of HF-etched multilayer MXene into free-standing films
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Attempts to roll HF-produced MXene into films were unsuccessful because
    the tightly bound layers lacked the intercalated water needed for lubrication
    during shearing, making the multilayer particles impossible to shear into continuous
    films.
  span: s:009
- approach: Carbon-based electrodes (activated carbon, activated graphene) for volumetric
    supercapacitors
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Carbon-based electrodes are capped at ~300 F/cm³ volumetric capacitance,
    cannot access metal redox chemistry, and their conductivity is substantially decreased
    by redox-active functional groups, limiting the achievable energy density for
    volume-constrained applications.
  span: s:002
- approach: Hydrated RuO₂ thin-film electrodes for high volumetric capacitance
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Hydrated RuO₂ reaches 1000–1500 F/cm³ but only for thin films, making
    it unsuitable for thick, scalable, free-standing electrodes needed in practical
    volume-constrained devices.
  span: s:002
operator_interface:
  requires:
  - A layered precursor with at least one selectively removable sub-layer bonded to
    a robust framework
  - A mild in-situ etchant system that generates the active species at low concentration
    rather than adding it bulk
  - Post-etch swelling medium (protic solvent) capable of intercalating between framework
    layers
  produces:
  - A processable, lubricated 2D-flake suspension or paste with expanded inter-layer
    spacing suitable for rolling, casting, or filtration into free-standing films
  - Surface-functionalized flakes with larger lateral dimensions and fewer structural
    defects than bulk-etchant routes
  conflicts_with:
  - Precursors where all layers are equally bonded (no selectivity for in-situ etchant)
  - Frameworks that collapse irreversibly upon intercalant removal (no swelling pathway)
  - Applications requiring purely single-species surface termination (mixed termination
    is inherent)
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'Selectively remove one sub-lattice from a layered composite structure
    via a low-concentration in-situ-generated etchant, simultaneously intercalating
    a swelling medium that expands inter-layer spacing and provides lubrication for
    mechanical exfoliation into processable thin films.

    '
  before_state: 'A densely packed, multi-layer composite structure in which one sub-lattice
    is strongly bonded to the framework, preventing inter-layer sliding, separation,
    or film formation; any etchant strong enough to remove the sacrificial sub-lattice
    also introduces structural defects and requires hazardous bulk handling.

    '
  obstacle: 'The sacrificial sub-lattice cannot be removed by a mild bulk etchant
    without either (a) leaving layers too tightly bound to shear into films or (b)
    requiring a hazardous, defect-inducing aggressive etchant; post-etch processing
    demands multiple sequential steps (intercalation, delamination, filtration) that
    limit scalability and film quality.

    '
  transformation: 'Generate the active etchant species in situ at low effective concentration
    from a benign precursor pair; this selectively removes the sacrificial sub-lattice
    while simultaneously intercalating solvent and cations into the resulting framework,
    expanding the inter-layer spacing and creating a lubricated, moldable paste that
    can be mechanically sheared into ordered thin films in a single continuous step.

    '
  invariant_exploited: 'Differential bond lability: the sacrificial sub-lattice is
    selectively reactive under mild acidic conditions while the framework layers remain
    structurally intact; the intercalated solvent molecules preserve the layered symmetry
    (c-direction periodicity) while reducing the inter-layer shear strength to enable
    mechanical exfoliation.

    '
  cost_paid: 'Extended reaction time (45 h at 40 °C) versus faster aggressive etching;
    mixed surface terminations (O/F) rather than pure single-species termination;
    incomplete removal of sacrificial sub-lattice leaves residual precursor peaks;
    film density decreases with increasing thickness due to open-core morphology,
    capping volumetric performance at larger dimensions.

    '
  preconditions:
  - Layered precursor must contain at least one sub-lattice with selectively higher
    reactivity under mild conditions than the framework
  - The etchant precursor pair must generate the active species at sufficiently low
    concentration to avoid framework degradation
  - A protic swelling medium must be available to intercalate and expand inter-layer
    spacing post-etch
  failure_modes:
  - If the etchant concentration is too high, framework layers are degraded and defect
    density increases, destroying mechanical and electronic integrity
  - If the precursor lacks a selectively removable sub-lattice (all layers equally
    bonded), no selective etching occurs
  - If the intercalated medium cannot be retained (e.g., irreversible collapse upon
    drying), the lubrication pathway for film formation is lost
  - Film thickness beyond a critical limit introduces open-core porosity that reduces
    volumetric capacitance despite preserved rate performance
sources:
- id: W1988080928
  title: Conductive two-dimensional titanium carbide ‘clay’ with high volumetric capacitance
  url: https://doi.org/10.1038/nature13970
solves:
- P-conductive-two-dimensional-titanium-carbide-clay-with-hi
uses:
- selective-layer-selective-removal
- in-situ-mild-etchant-generation
- intercalation-driven-lubricated-shearing
breaks_obstacle:
- hazardous-bulk-etchant-barrier
- tightly-bound-layers-prevent-film-formation
- multi-step-processing-bottleneck
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: ca38f1509219
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 73.12
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Dissolving LiF in 6 M HCl to etch Al from Ti₃AlC₂ at 40 °C for 45 h produces a hydrophilic, water-swelling Ti₃C₂Tₓ "clay" that can be rolled into highly conductive films reaching volumetric capacitance up to 900 F/cm³ [s:002].
- **The Trick:** The mild LiF/HCl etchant intercalates water and cations in a single step, expanding the c-lattice parameter and acting as a lubricant that allows facile shearing of multilayer particles into rollable films—no separate intercalation, delamination, or filtration step needed [s:006][s:009].
- **Counterfactual:** Without the single-step etch-and-intercalate route, MXene films would still require the laborious sequence of post-synthesis intercalation, delamination, and filtration, limiting film thickness and scalability [s:006].

## 1. What Was the Problem?
Electrochemical capacitors (pseudocapacitors) offer charging times of seconds to minutes with power densities exceeding batteries, but for portable electronics and automobiles volume is at a premium [s:002]. The best volumetric capacitances of carbon-based electrodes are in the 300 F/cm³ range [s:002]. Hydrated RuO₂ reaches 1000–1500 F/cm³ via highly reversible redox reactions, but only for thin films [s:002]. Activated graphene electrodes achieve 200–350 F/cm³ versus 60–100 F/cm³ for activated carbons, yet graphene is limited to carbon chemistry, does not tap metal redox reactions, and its conductivity is substantially decreased by redox-active functional groups [s:003]. The challenge was to produce a material combining high volumetric capacitance, metallic conductivity, and processability into thick, free-standing electrodes [s:002][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
All MXenes produced to date were made by etching MAX phases in concentrated hydrofluoric acid (HF) [s:003]. HF is hazardous and expensive, creating a safety and cost barrier to scale-up [s:005]. HF-etched MXenes exhibited nanometer-size defects in the flakes [s:009]. Converting HF-etched multilayer MXene into films required a laborious multi-step process: post-synthesis intercalation (e.g., with DMSO), delamination by sonication (~4 h), and filtration [s:009][s:006]. Attempts to roll HF-produced MXene into films were unsuccessful because the tightly bound layers lacked the intercalated water needed for lubrication during shearing [s:009]. Carbon-based electrodes, while safe, were capped at ~300 F/cm³ volumetric capacitance and could not access metal redox chemistry [s:002][s:003].

## 3. What Solution Worked
The team dissolved LiF in 6 M HCl, slowly added Ti₃AlC₂ powder, and heated at 40 °C for 45 h [s:006]. After washing to remove reaction products and raise pH, the sediment formed a clay-like paste that could be rolled between water-permeable membranes in a roller mill to produce flexible, free-standing films in minutes [s:006]. The resulting additive-free films demonstrated volumetric capacitance up to 900 F/cm³ [s:002]. The LiF/HCl etchant was much milder than HF, yielding flakes with larger lateral dimensions and no nanometer-size defects [s:009]. Sonication times dropped from ~4 h to 30–60 min, with delamination yield of ~45% by mass [s:009]. Electrodes showed no measurable capacitance losses after 10,000 cycles with Coulombic efficiency close to 100% [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Etch:** LiF dissolved in 6 M HCl generates HF *in situ* at low concentration, selectively removing the Al A-layer from Ti₃AlC₂ MAX phase at 40 °C for 45 h [s:006].
2. **Wash & swell:** Repeated water washing removes reaction products and raises pH toward neutral; the resulting Ti₃C₂Tₓ sediment swells with water and cation intercalation, expanding the c-lattice parameter to 28 Å [s:006][s:008].
3. **Clay formation:** The swollen, hydrophilic material behaves like clay—rollable when wet, moldable, and rehydratable [s:006][s:007].
4. **Rolling:** Wet clay is rolled between water-permeable membranes; intercalated water acts as a lubricant enabling facile shearing of multilayer particles while maintaining c-direction order [s:008][s:009].
5. **Film quality:** XRD of rolled films shows strong (0002) ordering in the c-direction with reduced (110) peak intensity, indicating particle shearing [s:008]. Thinner films show more shearing and substantial flexibility even when fully dried [s:008].
6. **Electrochemical performance:** At scan rates ≥20 mV/s, the response is surface capacitive (not diffusion-limited), consistent with shallow- and deep-trap sites and intrinsic pseudocapacitive redox of surface Ti atoms [s:011]. Electrodes 75 µm thick still show good rate performance, demonstrating scalability [s:012].

## 5. Concrete Walkthrough / Core Equation
We verify the Dunn et al. charge-storage relationship used to separate capacitive and diffusion-limited contributions [s:011]. The current at a given scan rate *v* follows: *i(V) = k₁·v + k₂·v^(1/2)*, where *k₁·v* is the surface capacitive (non-diffusion) term and *k₂·v^(1/2)* is the diffusion-limited term [s:011]. We construct a small fixed-array check confirming that at high scan rates the capacitive term dominates, consistent with the paper's finding that at ≥20 mV/s the response is surface capacitive [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed scan rates (mV/s) spanning below and above 20 mV/s threshold
v = np.array([5.0, 10.0, 20.0, 50.0, 100.0])

# Toy rate constants (arbitrary but fixed units)
k1 = 0.5   # capacitive coefficient
k2 = 2.0   # diffusion coefficient

# Compute both contributions
capacitive = k1 * v
diffusion = k2 * np.sqrt(v)
total = capacitive + diffusion

# Fraction of total current that is capacitive
frac_cap = capacitive / total

# At v >= 20 mV/s, capacitive fraction should exceed 0.5 (dominant)
# v=20: cap=10, diff=2*sqrt(20)≈8.94, frac≈0.528 > 0.5 ✓
assert frac_cap[2] > 0.5, "Capacitive should dominate at 20 mV/s"
assert frac_cap[3] > 0.5, "Capacitive should dominate at 50 mV/s"
assert frac_cap[4] > 0.5, "Capacitive should dominate at 100 mV/s"
# At v=5 mV/s, diffusion should still be significant
assert frac_cap[0] < 0.5, "Diffusion significant at low scan rate"
```

## 6. Verification & Where It Breaks
EDX confirmed Al removal and XRD showed disappearance of Ti₃AlC₂ peaks, though traces remain for incomplete transformation [s:007]. XPS showed Ti–F and Ti–O bonding, consistent with O- and F-containing surface terminations [s:007]. Electrochemical stability was verified over 10,000 cycles with no measurable capacitance loss and Coulombic efficiency close to 100%, ruling out parasitic reactions [s:010]. However, the authors note that capacitance values are still preliminary and depend on electrode thickness: thicker electrodes (≥15 µm) have lower densities with more open cores, leading to lower volumetric capacitances despite similar rate performance [s:012]. The clay-like rolling method cannot produce electrodes thinner than what filtration allows, and the exact optimization of film density versus thickness remains an open engineering challenge [s:012]. The mild etchant produces O/F-terminated surfaces rather than purely F-terminated ones, and the full electrochemical implications of mixed terminations are not yet fully resolved [s:007].
