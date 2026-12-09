---
schema_version: '2.1'
id: PMC-6192026
kind: solved_problem
title: Direct arylation of strong aliphatic C–H bonds
year: 2018
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c33ca3c408e562504ea6c44b42ea8638025ec9354b08af83c8c8aed127e57e57
one_sentence_insight: A polyoxometalate HAT photocatalyst paired with nickel cross-coupling
  enables direct arylation of strong, unactivated aliphatic C–H bonds without prefunctionalization.
the_trick: The decatungstate anion, when photoexcited by near-UV light, abstracts
  a hydrogen atom from inert C–H bonds (BDEs up to 100 kcal mol⁻¹) to generate a carbon-centered
  radical. This radical is captured by a Ni⁰ species that undergoes oxidative addition
  into an aryl halide followed by reductive elimination, forging a C(sp³)–C(sp²) bond.
  The doubly-reduced decatungstate then shuttles electrons back to the nickel catalyst,
  closing both catalytic cycles simultaneously.
counterfactual: Without the decatungstate HAT photocatalyst, there is no viable pathway
  to abstract hydrogen from strong, unactivated aliphatic C–H bonds, because no other
  species in the system can overcome bond dissociation energies near 100 kcal mol⁻¹.
  Traditional methods would require prefunctionalized alkylmetal or bromide coupling
  partners, defeating the atom-economy goal of direct C–H functionalization.
enabling_conditions:
- Strict exclusion of oxygen and water (standard benchtop techniques suffice)
- Near-UV irradiation at 390 nm (Kessil 34 W LEDs) to excite the decatungstate photocatalyst
- Five equivalents of the C–H nucleophile (alkane substrate) to ensure optimal yield
- Thermodynamic feasibility of electron transfer from doubly-reduced decatungstate
  to nickel precatalyst (ΔE = +0.05 V)
- Acetonitrile solvent with potassium phosphate base
problem_structure:
  objects: Strong aliphatic C–H bonds (BDEs up to 100 kcal mol⁻¹) on saturated hydrocarbon
    frameworks, aryl bromide electrophiles, a polyoxometalate HAT photocatalyst (decatungstate
    anion), and a nickel cross-coupling catalyst (NiBr₂•dtbbpy precatalyst).
  unknown: The C(sp³)–C(sp²) cross-coupled product formed by direct arylation at an
    unactivated, undirected aliphatic C–H site.
  constraints: C–H bonds must be strong and unactivated (no pre-existing directing
    groups, no heteroatom α-activation required). Selectivity is governed by the decatungstate's
    preference for electron-rich, sterically accessible (hydridic) C–H bonds and nickel's
    preference for less sterically hindered radical capture. Strict anhydrous and
    anaerobic conditions are required.
  objective: Maximize yield of the direct C(sp³)–C(sp²) arylation product while maintaining
    broad substrate scope across cyclic, linear, benzylic, bridged bicyclic, and α-heteroatom
    alkanes coupled with diverse aryl bromides.
  regime: Mild-condition organic photoredox regime operating at room temperature under
    near-UV irradiation, bridging the gap between radical hydrogen-atom-transfer chemistry
    and organometallic cross-coupling catalysis.
  invariants: The decatungstate anion is regenerated through disproportionation and
    electron shuttling, maintaining photocatalyst turnover. The nickel catalyst cycles
    through Ni⁰/Niᴵ/Niᴵᴵᴵ oxidation states. Total electron bookkeeping per turnover
    requires three electrons (two for Niᴵᴵ→Ni⁰ reduction, one for Niᴵ→Ni⁰ regeneration),
    supplied by successive reductions of doubly-reduced decatungstate.
failed_attempts:
- approach: Metallaphotoredox C(sp³)–H functionalization relying on low BDEs and polarity
    effects
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Existing metallaphotoredox approaches for C(sp³)–H functionalization
    relied on low bond dissociation energies and/or polarity effects (α-heteroatom,
    benzylic, and formyl positions), limiting them to activated C–H bonds only and
    failing on strong, unactivated aliphatic C–H bonds.
  span: s:003
- approach: Hydrogen atom transfer strategies using electrophilic open-shell species
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Hydrogen atom transfer strategies using electrophilic open-shell
    species worked only for weak, hydridic C–H bonds and could not abstract hydrogen
    from strong aliphatic C–H bonds with BDEs up to 100 kcal mol⁻¹.
  span: s:002
- approach: Substrate-directed transition metal C–H insertion methods
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior C(sp³)–heteroatom bond forming reactions and substrate-directed
    transition metal C–H insertion methods could not achieve undirected carbon–carbon
    bond formation from strong, inert C–H bonds, as they required pre-installed directing
    groups or prefunctionalized coupling partners.
  span: s:002
- approach: Decatungstate photocatalysis applied to oxygenations, dehydrogenations,
    conjugate additions, and fluorinations
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The decatungstate anion had been broadly utilized for oxygenations,
    dehydrogenations, conjugate additions, and fluorinations of strong aliphatic C–H
    bonds, but had never been combined with nickel catalysis to achieve cross-coupling,
    leaving the C–C bond-forming regime unexplored.
  span: s:004
operator_interface:
  requires:
  - A substrate bearing C–H bonds with BDEs up to ~100 kcal/mol accessible to photoexcited
    HAT abstractor
  - A transition-metal precatalyst whose reduction potential is thermodynamically
    matched (within ~0.1 V) to the reduced photocatalyst's electron-donating potential
  - A sacrificial electron acceptor (aryl halide) to close the metal catalytic cycle
    via oxidative addition
  - Strict anhydrous, anaerobic conditions to prevent photocatalyst quenching and
    metal oxidation
  produces:
  - A C(sp³)–C(sp²) cross-coupled product from direct C–H cleavage without prefunctionalization
  - Regioselectivity governed by combined electronic (hydridic character) and steric
    (radical capture face) selectivity
  - Dual catalytic cycle closure with net redox-neutral stoichiometry
  conflicts_with:
  - Substrates lacking accessible C–H bonds (e.g., fully halogenated or perfluorinated)
  - Conditions with competing low-BDE C–H bonds that outcompete target abstraction
  - Protic or oxidizing solvents that quench the reduced photocatalyst or radical
    intermediates
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Two independent catalytic cycles—one photochemical radical generator
    and one organometallic coupler—are merged into a single redox-neutral pipeline
    by matching their electron-transfer potentials, converting an inert bond into
    a radical intermediate that is captured by the second catalyst for bond construction.

    '
  before_state: 'A strong, unactivated C–H bond (high BDE, no directing group, no
    prefunctionalization) that resists direct transition-metal insertion or nucleophilic
    substitution, coupled with a separate electrophilic coupling partner requiring
    its own activation pathway.

    '
  obstacle: 'The bond dissociation energy of the target C–H bond (up to ~100 kcal/mol)
    exceeds the activation threshold of conventional metallcatalytic or polar activation
    strategies, and no single catalyst can both abstract hydrogen from such a strong
    bond and perform cross-coupling chemistry.

    '
  transformation: 'A photoexcited HAT photocatalyst abstracts a hydrogen atom from
    the strong C–H bond to generate a carbon-centered radical; this radical is intercepted
    by a low-valent transition-metal species (generated in situ via multi-electron
    reduction by the sacrificially reduced photocatalyst) which undergoes radical
    capture, oxidative addition into an electrophilic partner, and reductive elimination
    to forge a new C–C bond, closing both catalytic cycles through complementary single-electron
    transfers.

    '
  invariant_exploited: 'Thermodynamic redox-potential matching: the reduction potential
    of the sacrificially reduced photocatalyst (E ≈ −1.52 V) is sufficiently negative
    relative to the metal precatalyst reduction potential (E ≈ −1.47 V) to drive spontaneous
    electron transfer (ΔE = +0.05 V), enabling autonomous cycle closure without external
    reductant.

    '
  cost_paid: 'Near-UV irradiation (390 nm) required for photocatalyst excitation;
    excess (5 equiv) of the C–H substrate to outcompete photocatalyst degradation
    pathways; strict exclusion of oxygen and water; modest ΔE (+0.05 V) leaves little
    thermodynamic margin, making the system sensitive to solvent and substrate perturbations
    of redox potentials.

    '
  preconditions:
  - A photocatalyst whose excited state is a sufficiently strong HAT agent for the
    target C–H BDE
  - A transition-metal precatalyst with a reduction potential thermodynamically accessible
    by the reduced photocatalyst (ΔE > 0)
  - An electrophilic coupling partner (e.g., aryl halide) compatible with the metal's
    oxidative addition manifold
  - Aprotic, non-oxidizing reaction medium to preserve radical intermediates and reduced
    photocatalyst states
  failure_modes:
  - Competing C–H bonds with lower BDE or higher hydridic character outcompete the
    target site, eroding regioselectivity
  - Mismatched redox potentials (ΔE ≤ 0) halt catalytic cycle closure, stalling turnover
  - Presence of oxygen or water quenches the reduced photocatalyst or oxidizes the
    low-valent metal, terminating both cycles
  - Substrates with sterically inaccessible C–H bonds resist HAT abstraction regardless
    of thermodynamic driving force
sources:
- id: PMC-6192026
  title: Direct arylation of strong aliphatic C–H bonds
  url: https://doi.org/10.1038/s41586-018-0366-x
solves:
- P-direct-arylation-of-strong-aliphatic-c-h-bonds
uses:
- photoredox-single-electron-transfer
breaks_obstacle:
- high-bde-inert-c-h-bond-activation
- prefunctionalization-required-for-sp3-coupling
depends_on: []
combines_with:
- PMC-2846291
provenance:
  memory_snapshot_sha: bab1aa934ec6
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 69.75
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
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

- **One-Sentence Insight:** Merging a highly oxidizing polyoxometalate (decatungstate) HAT photocatalyst with nickel cross-coupling catalysis enables direct arylation of strong, unactivated aliphatic C–H bonds without any prefunctionalization [s:003][s:004].
- **The Trick:** The decatungstate anion ([W₁₀O₃₂]⁴⁻) generates high-energy carbon-centered radicals from inert C–H bonds (BDEs up to 100 kcal mol⁻¹) via photoexcited HAT, and these radicals are captured by a Ni⁰ species that undergoes standard organometallic steps (oxidative addition, reductive elimination) to forge C(sp³)–C(sp²) bonds [s:004][s:005].
- **Counterfactual:** Without the POM photocatalyst, there is no viable pathway to abstract hydrogen from strong, unactivated aliphatic C–H bonds; traditional methods require prefunctionalized alkylmetal or bromide coupling partners, defeating the atom-economy goal [s:002].

## 1. What Was the Problem?

Direct functionalization of carbon–hydrogen bonds represents the most ideal approach to molecular construction because C–H bonds are the most abundant moiety in organic molecules [s:002]. However, significant limitations exist in reactions at sp³-hybridized carbon atoms, with most transition metal-catalyzed cross-coupling approaches relying on prefunctionalized alkylmetal or bromide coupling partners [s:002]. While native functional groups (carboxylic acids, alkenes, alcohols) have improved efficiency by expanding feedstock range, true direct C–H arylation of strong aliphatic bonds remained unsolved [s:002]. Prior C(sp³)–heteroatom bond forming reactions and substrate-directed transition metal C–H insertion methods could not achieve undirected carbon–carbon bond formation from strong, inert C–H bonds [s:002]. The challenge was to couple aliphatic carbon frameworks with aryl bromide coupling partners directly at unactivated C–H sites [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was the high bond dissociation energy of strong aliphatic C–H bonds—up to 100 kcal mol⁻¹—which resisted conventional activation strategies [s:004]. Existing metallaphotoredox approaches for C(sp³)–H functionalization relied on low BDEs and/or polarity effects (α-heteroatom, benzylic, and formyl positions), limiting them to activated C–H bonds only [s:003]. Hydrogen atom transfer strategies using electrophilic open-shell species worked only for weak, hydridic C–H bonds [s:002]. No prior method had successfully merged a HAT photocatalyst capable of abstracting from strong, inert C–H bonds with transition metal cross-coupling catalysis [s:004]. The decatungstate anion, despite being broadly utilized for oxygenations, dehydrogenations, conjugate additions, and fluorinations of strong aliphatic C–H bonds, had never been combined with nickel catalysis [s:004].

## 3. What Solution Worked

The solution combined two catalytic cycles: (i) a polyoxometalate HAT photocatalyst (tetrabutylammonium decatungstate, TBADT) that generates carbon-centered radicals from strong C–H bonds under near-UV irradiation, and (ii) nickel catalysis (NiBr₂•dtbbpy precatalyst) that performs aryl oxidative addition and reductive elimination [s:003][s:005]. The dual system operates under mild conditions with 390 nm LEDs, potassium phosphate base, and acetonitrile solvent [s:006]. The initial test reaction of 5-bromo-2-trifluoromethylpyridine with cyclohexane achieved 70% analytical yield [s:006]. The protocol accommodates cyclic alkanes (57 to 70% yield), linear aliphatics (41 to 56% yield), benzylic positions (62 to 71% yield), bridged bicyclics (40 to 67% yield), and α-heteroatom substrates (48 to 70% yield) [s:007][s:008][s:009]. A broad range of aryl bromides—including electron-deficient, neutral, electron-rich, heteroaryl, and ortho-substituted variants—couples efficiently (25 to 71% yield) [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Photoexcitation:** TBADT (decatungstate anion **1**) absorbs near-UV light and undergoes intersystem crossing to produce triplet excited state **2** (τ = 55 ns) [s:005].
2. **HAT:** Excited-state decatungstate **2** abstracts a hydrogen atom from the alkyl nucleophile (e.g., norbornane **3**), affording singly-reduced decatungstate **4** and carbon-centered radical **5** [s:005].
3. **Disproportionation:** Singly-reduced decatungstate **4** disproportionates, regenerating active photocatalyst **1** and forming doubly-reduced decatungstate **6** [s:005].
4. **Reduction of Ni:** Doubly-reduced decatungstate **6** (E₁/₂red = –1.52 V vs. Ag/Ag⁺ in MeCN) performs two successive single-electron reductions of precatalyst NiBr₂•dtbbpy (Ep(Niᴵᴵ/Ni⁰) = –1.47 V vs. Ag/Ag⁺ in MeCN), generating Ni⁰ species **7** [s:005].
5. **Radical capture:** Ni⁰ species **7** captures alkyl radical **5**, furnishing Niᴵ-alkyl species **8** [s:005].
6. **Oxidative addition:** Niᴵ-alkyl species **8** undergoes oxidative addition into aryl halide **9**, forming Niᴵᴵᴵ species **10** [s:014].
7. **Reductive elimination:** Niᴵᴵᴵ species **10** undergoes reductive elimination to afford the arylated product **11** and Niᴵ–Br species **12** [s:014].
8. **Cycle closure:** Single electron transfer between **6** and **12** regenerates both Ni⁰ species **7** and reduced photocatalyst **4**, closing both catalytic cycles [s:014].

## 5. Concrete Walkthrough / Core Equation

Consider the catalytic cycle's redox bookkeeping: doubly-reduced decatungstate **6** must deliver electrons to reduce the nickel precatalyst Niᴵᴵ through Ni⁰, and then regenerate Ni⁰ from Niᴵ–Br **12** via single electron transfer [s:005][s:014]. The two relevant half-cell potentials quoted verbatim in [s:005] are Ep(Niᴵᴵ/Ni⁰) = –1.47 V versus Ag/Ag⁺ in MeCN and E₁/₂red([W₁₀O₃₂]⁵⁻/[W₁₀O₃₂]⁶⁻) = –1.52 V versus Ag/Ag⁺ in MeCN [s:005]. The paper's mechanistic proposal requires that the doubly-reduced POM anion **6** be the stronger reductant, i.e., its half-cell potential must be more negative than the nickel couple, so that successive single-electron transfers to nickel are thermodynamically allowed [s:005]. The following deterministic check verifies (a) the ordering of the two verbatim potentials and (b) the electron bookkeeping implied by "two successive single-electron reductions" of Niᴵᴵ to Ni⁰ plus one SET from **6** to Niᴵ–Br **12** [s:005][s:014].

```python
# [d:toy_check]
import numpy as np

# Verbatim potentials from [s:005], V vs Ag/Ag+ in MeCN
E_Ni_II_Ni0 = np.float64(-1.47)  # Ep(Ni(II)/Ni(0))
E_W5_W6     = np.float64(-1.52)  # E1/2red([W10O32]5-/[W10O32]6-)

# (a) Ordering: POM(6-) couple must be MORE NEGATIVE than Ni couple [s:005]
assert E_W5_W6 < E_Ni_II_Ni0, "POM couple must be the stronger reductant"

# (b) Electron bookkeeping per turnover [s:005][s:014]
e_to_Ni0        = 2  # "two successive single-electron reductions" -> Ni(II) to Ni(0)
e_to_reoxidize  = 1  # one SET from 6 to Ni(I)-Br species 12 -> Ni(0)
electrons_total = e_to_Ni0 + e_to_reoxidize
e_per_POM6      = 1  # each W(V)->W(VI) oxidation donates one electron
pom6_required   = electrons_total / e_per_POM6

assert pom6_required == 3.0, "electron bookkeeping mismatch"
assert electrons_total == 3, "unexpected total electron count"
```

The assertion that E₁/₂red([W₁₀O₃₂]⁵⁻/[W₁₀O₃₂]⁶⁻) = –1.52 V is more negative than Ep(Niᴵᴵ/Ni⁰) = –1.47 V is exactly the thermodynamic condition the paper invokes to justify reduction of the nickel precatalyst by **6** [s:005][d:toy_check].

## 6. Verification & Where It Breaks

The protocol requires strict exclusion of both oxygen and water, though standard benchtop techniques suffice [s:006]. Five equivalents of the C–H nucleophile afford optimal yields; lower substrate loadings diminish efficiency [s:006]. The reaction operates under near-UV light (Kessil 34 W 390 nm light-emitting diodes) [s:006]. Selectivity is governed by two complementary factors: decatungstate prefers electron-rich, sterically accessible C–H bonds, while nickel catalysis favors capture at less-hindered faces [s:004][s:008]. Bridged bicyclic alkanes show complete exo-selectivity, and a bromide substituent on the bridging methylene of norbornane strongly influences site-selectivity, giving only the anti product (**27**, 67% yield) [s:008]. Electron-withdrawing substituents improve regiocontrol, with ketones affording products functionalized distal to the carbonyl moiety (**21**, **22**, **31–35**, 31 to 65% yield) [s:007]. The protocol tolerates alkyl halides (**41** and **42**, 50 and 70% yield) and free alcohols (**56**, 55% yield) [s:009][s:010]. However, yields for some heteroaryl bromides are modest: N-Boc-indole **59** gave 38% yield and bromopyridines **60–69** gave 25 to 64% yield [s:010]. The application to epibatidine achieved an unoptimized 28% yield of protected epibatidine (**82a**) in two steps from the commercially available unprotected amine [s:012].
