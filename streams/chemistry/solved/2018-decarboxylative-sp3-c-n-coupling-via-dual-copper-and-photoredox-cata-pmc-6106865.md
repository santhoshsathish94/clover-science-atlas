---
schema_version: '2.1'
id: PMC-6106865
kind: solved_problem
title: Decarboxylative sp3 C–N coupling via dual copper and photoredox catalysis
year: 2018
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 94b39af4c1e3087b73391988ef341a821d6f8656f09e57d454f6ee8f2d600315
one_sentence_insight: Merging copper catalysis with photoredox catalysis enables general,
  mild sp³ C–N bond formation from abundant alkyl carboxylic acids and diverse N-nucleophiles
  at room temperature.
the_trick: A visible-light-excited iridium photocatalyst oxidizes a copper(I)-amido
  complex to copper(II)-amido via single-electron transfer, while the reduced iridium
  species simultaneously reduces an iodomesitylene dicarboxylate to release an alkyl
  radical through decarboxylation. The copper(II)-amido then captures this alkyl radical
  to form a copper(III) intermediate whose reductive elimination forges the sp³ C–N
  bond and regenerates the copper(I) catalyst.
counterfactual: Without the photoredox catalyst and light, the radical generation
  and copper oxidation steps stall, causing dramatic yield losses — for example, product
  36 drops to 20% and product 34 to 26%. The dual-catalyst synergy is essential; neither
  catalyst alone can drive both the oxidative and reductive halves of the cycle.
enabling_conditions:
- Visible-light irradiation (blue LED, 34 W) to excite the Ir(III) photocatalyst to
  its long-lived triplet state (τ = 1.1 μs)
- Thermodynamic compatibility between photocatalyst excited-state reduction potential
  (0.94 V vs SCE) and Cu(II)/Cu(I) couple (0.08 V vs SCE), giving ΔE = 0.86 V driving
  force
- In-situ formation of iodomesitylene dicarboxylate from carboxylic acid and iodomesitylene
  diacetate as a radical precursor
- Copper(I) pre-catalyst with bidentate nitrogen ligand (BPhen or dOMe-Phen) to form
  the copper(I)-amido intermediate
- Base (BTMG) for deprotonation of less acidic N-nucleophiles such as anilines and
  sulfonamides
problem_structure:
  objects: Alkyl carboxylic acids (primary, secondary, tertiary) serving as radical
    precursors; diverse N-nucleophiles (N-heterocycles, amides, sulfonamides, anilines)
    as coupling partners; copper catalyst with bidentate ligand; iridium photoredox
    catalyst; iodomesitylene dicarboxylate as redox-active ester mediator.
  unknown: The sp³ C–N coupled product — a new bond between an alkyl carbon (derived
    from decarboxylation) and a nitrogen atom from the chosen N-nucleophile, with
    regioselectivity controlled across polyfunctional substrates.
  constraints: The alkyl radical must be generated under mild conditions (room temperature,
    visible light) without requiring pre-formed alkyl halides; the N-nucleophile must
    coordinate to copper before radical capture; regioselective mono-functionalization
    must be achievable on substrates bearing multiple nucleophilic sites; tertiary
    alkyl substrates must be accessible despite steric bulk.
  objective: Maximize yield and generality of sp³ C–N cross-coupling across the widest
    possible substrate scope (primary, secondary, tertiary alkyl acids × diverse N-nucleophiles)
    under conditions compatible with complex pharmaceutical molecules.
  regime: Room-temperature solution-phase organic synthesis; radical lifetimes are
    short (picosecond-to-nanosecond window for radical capture by Cu(II)); the copper(III)
    intermediate is highly unstable and must undergo rapid reductive elimination.
  invariants: The copper catalyst cycles between Cu(I) and Cu(III) oxidation states;
    the iridium photocatalyst cycles between Ir(III) and Ir(II); each turnover consumes
    one carboxylic acid (releasing CO₂) and one N–H bond (releasing H⁺ captured by
    base); the mesitylene co-product is innocuous.
failed_attempts:
- approach: Classical nucleophilic substitution (SN2/SN1) between N-nucleophiles and
    alkyl halides
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Tertiary alkyl halides are often elusive or impossible as alkylation
    partners due to competing elimination, and primary amines undergo polyalkylation
    because the initially formed secondary amine is more nucleophilic than the starting
    amine, making mono-selective functionalization of polyfunctional substrates a
    persistent challenge.
  span: s:012
- approach: Transition metal-catalyzed sp³ C–N coupling using aliphatic halides
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods still require pre-formed alkyl halide electrophiles,
    which limits generality because they cannot directly use the abundant and stable
    pool of alkyl carboxylic acids as coupling partners, and they lack the mild conditions
    needed for complex medicinally relevant molecules.
  span: s:003
- approach: Mitsunobu alkylation, reductive amination, and olefin hydroamination
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Each classical method carries significant substrate limitations —
    Mitsunobu works only for activated positions, reductive amination requires carbonyl
    partners, and hydroamination is restricted to specific olefin geometries — none
    providing a general platform for coupling diverse alkyl carboxylic acids with
    a broad array of N-nucleophiles.
  span: s:003
operator_interface:
  requires:
  - A carboxylic-acid precursor convertible to a redox-active ester (hypervalent-iodine
    aryl ester) that undergoes mesolytic cleavage and decarboxylation to release a
    carbon-centered radical upon one-electron reduction
  - A photosensitizer whose excited-state reduction potential exceeds the oxidation
    potential of the metal-amido intermediate by a positive margin (ΔE > 0)
  - A transition-metal center capable of cycling through at least two oxidation states
    (M^n and M^{n+1}) with accessible M^{n+1}-radical adduct geometry permitting reductive
    elimination
  - An N–H nucleophile with sufficient acidity (or exogenous base) to form a metal-amido
    complex under reaction conditions
  produces:
  - A new sp³ C–N single bond formed with single-regioisomer selectivity from a carboxylic
    acid and a diverse N–H nucleophile
  - Regeneration of both the photocatalyst and the metal catalyst, enabling catalytic
    turnover of both cycles
  conflicts_with:
  - Substrates or products that quench the excited photocatalyst or absorb at the
    irradiation wavelength
  - N-nucleophiles whose metal complexes are redox-incompatible (oxidation potential
    outside the photocatalyst's accessible window)
  - Radical intermediates prone to unquenched side reactions (e.g., β-hydride elimination,
    HAT) faster than capture by the metal-amido complex
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: dual_cycle_redox_radical_capture
  abstract_form: 'Two interlocked catalytic cycles—one photochemical, one organometallic—are
    coupled through a shared single-electron-transfer event: an external photon drives
    SET to oxidize a metal center while simultaneously reducing a precursor to release
    a reactive intermediate, which is then captured by the oxidized metal center and
    eliminated to form a new bond, regenerating both catalysts.

    '
  before_state: 'Two independent reactive species exist in the same solution but cannot
    react directly at useful rates: (A) a metal center in a low oxidation state bound
    to a nucleophilic fragment, and (B) a stable precursor molecule that can be converted
    to a reactive radical upon one-electron reduction.

    '
  obstacle: 'No single catalyst can simultaneously (i) generate a reactive radical
    from a stable precursor under mild conditions and (ii) selectively deliver that
    radical to a specific nucleophilic site on a metal center for bond formation,
    because the redox potentials required for radical generation and for metal oxidation
    are incompatible within a single catalytic manifold.

    '
  transformation: 'A photosensitizer absorbs a photon to reach a long-lived excited
    state with a strongly oxidizing potential. This excited state oxidizes the metal
    center (M^n → M^{n+1}) via SET while the resulting reduced photosensitizer simultaneously
    reduces the stable precursor, triggering mesolytic cleavage and release of a carbon-centered
    radical. The oxidized metal center M^{n+1}, now bearing the nucleophilic fragment,
    captures the radical to form an M^{n+1}-radical adduct, which undergoes reductive
    elimination to forge the new bond and regenerate the M^n catalyst. The reduced
    photosensitizer is re-oxidized by the mesolytic cleavage cascade, closing the
    photocatalytic cycle.

    '
  invariant_exploited: 'Thermodynamic complementarity of redox potentials: the excited-state
    photosensitizer is simultaneously a strong enough oxidant for the metal center
    (ΔE_ox > 0) and its reduced form is a strong enough reductant for the precursor,
    enabling one photon to drive two thermodynamically distinct half-reactions in
    a coupled fashion. The metal center''s ability to access a higher oxidation state
    that is radical-capturing and reductively-eliminating provides the kinetic selectivity
    gate.

    '
  cost_paid: 'One photon per turnover (quantum efficiency bounded by photosensitizer
    excited-state lifetime τ ≈ 1.1 μs); stoichiometric base for less-acidic nucleophiles;
    pre-activation of the carboxylic acid to a hypervalent-iodine ester (one extra
    synthetic step); requirement for a specialized iridium photocatalyst and blue
    LED irradiation apparatus.

    '
  preconditions:
  - The carboxylic acid must be convertible to a redox-active hypervalent-iodine aryl
    ester under mild conditions without racemization or decomposition
  - The N–H nucleophile must form a stable metal-amido complex whose oxidation potential
    lies within the accessible window of the excited photosensitizer
  - The generated carbon-centered radical must have a lifetime sufficiently long to
    be captured by the metal-amido complex (k_capture >> k_side-reactions)
  - The metal center must support a reductive elimination pathway from the M^{n+1}-radical
    adduct with a low enough barrier at ambient temperature
  failure_modes:
  - If the N–H nucleophile's metal complex has an oxidation potential too high, the
    excited photosensitizer cannot oxidize it and the metal cycle stalls
  - If the radical is too short-lived or too reactive (e.g., prone to β-hydride elimination
    or hydrogen-atom transfer), it is consumed before capture by the metal center
  - If the photocatalyst or substrate absorbs at the irradiation wavelength, competitive
    light absorption reduces effective photon flux
  - For N-nucleophiles lacking sufficient acidity, insufficient metal-amido complex
    forms without exogenous base, and the metal cycle cannot initiate
sources:
- id: PMC-6106865
  title: Decarboxylative sp3 C–N coupling via dual copper and photoredox catalysis
  url: https://doi.org/10.1038/s41586-018-0234-8
solves:
- P-decarboxylative-sp3-c-n-coupling-via-dual-copper-and-pho
uses:
- photoredox-single-electron-transfer
breaks_obstacle:
- sp3-c-n-cross-coupling-selectivity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: aa1ec649a058
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 64.61
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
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

- **One-Sentence Insight:** The synergistic combination of copper catalysis and photoredox catalysis provides a general platform for decarboxylative sp³ C–N bond formation using naturally abundant alkyl carboxylic acids and commercially available N-nucleophiles as coupling partners, at room temperature in 5 minutes to 1 hour [s:002].
- **The Trick:** The photocatalyst oxidizes a copper(I)-amido species to copper(II)-amido via single-electron transfer, while simultaneously reducing iodomesitylene dicarboxylate to release an alkyl radical; the copper(II)-amido then captures the radical to form a copper(III) intermediate that undergoes reductive elimination to forge the C–N bond [s:021].
- **Counterfactual:** Without the photoredox catalyst and light, the reaction efficiency drops profoundly depending on the N-nucleophile — for example, product 36 yield falls to 20% and product 34 to 26% in the absence of light and photocatalyst [s:023].

## 1. What Was the Problem?

The efficient construction of C–N bonds is critically important because nitrogen-containing motifs are prevalent in natural products, pharmaceuticals, and functional materials [s:003]. While significant progress over three decades has been made in forming sp² C–N bonds using palladium, copper, or nickel catalysis, the incorporation of alkyl substrates to form sp³ C–N bonds remains one of the major challenges in cross-coupling chemistry [s:002]. Classical methods for sp³ C–N bond formation rely on nucleophilic substitution between N-nucleophiles and alkyl halides, Mitsunobu alkylations, reductive amination, or olefin hydroamination — each with significant substrate limitations [s:003]. The field needed a general, mild platform that could couple abundant alkyl carboxylic acids with a vast array of N-nucleophiles — including N-heterocycles, amides, sulfonamides, and anilines — under conditions compatible with complex, medicinally relevant molecules [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Traditional sp³ C–N bond formation via nucleophilic substitution with alkyl halides suffers from fundamental selectivity problems: tertiary alkyl halides are often elusive or impossible alkylation partners, and primary amines tend to undergo polyalkylation because the initial secondary amine adduct is more nucleophilic than the starting amine [s:012]. For substrates bearing multiple nucleophilic sites, achieving regioselective mono-functionalization has been a long-standing challenge [s:014]. Transition metal-catalyzed variants using aliphatic halides were reported, but these still require pre-formed alkyl halide electrophiles [s:003]. The bottleneck was the lack of a method that could simultaneously (i) generate alkyl radicals from abundant, non-halide precursors under mild conditions, and (ii) selectively deliver those radicals to a diverse set of N-nucleophiles without over-alkylation or loss of regiocontrol [s:004].

## 3. What Solution Worked

The solution is a dual copper/photoredox catalytic system that merges metallaphotoredox catalysis with copper in lieu of nickel [s:004]. The photocatalyst Ir(F-Meppy)₂(dtbbpy)PF₆ generates a long-lived triplet excited state (τ = 1.1 μs) upon visible light irradiation, which oxidizes a copper(I)-amido species to copper(II)-amido [s:005]. Simultaneously, the reduced iridium(II) species reduces iodomesitylene dicarboxylate (formed in situ from carboxylic acid and iodomesitylene diacetate) to release an alkyl radical [s:021]. The copper(II)-amido captures the alkyl radical to form a copper(III) intermediate, which undergoes reductive elimination to deliver the sp³ C–N product and regenerate the copper(I) catalyst [s:021]. This protocol works for primary, secondary, and tertiary alkyl carboxylic acids with a vast array of N-nucleophiles at room temperature, delivering products in good to excellent yields within 5 minutes to 1 hour [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Excitation of photocatalyst Ir(F-Meppy)₂(dtbbpy)PF₆ (complex **1**) by blue LED light (34 W) generates the long-lived triplet excited state \*Ir^III^ complex **2** (τ = 1.1 μs) [s:005].
2. The N-nucleophile coordinates with a copper(I) pre-catalyst (CuTC) and ligand (BPhen or dOMe-Phen), followed by deprotonation by base BTMG, to form the copper(I)-amido species **3** [s:005].
3. The excited \*Ir^III^ complex **2** (E_{1/2}^{red} [\*Ir^III^/Ir^II^] = 0.94 V vs. SCE in CH₃CN) oxidizes the copper(I)-amido **3** (E_{1/2}^{red} [Cu^II^(BPhen)₂/Cu^I^(BPhen)₂] = 0.08 V vs. SCE in DMF) via single-electron transfer to generate copper(II)-amido **4** and iridium(II) complex **5** [s:005].
4. Iodomesitylene dicarboxylate **8** (preformed from carboxylic acid **6** and iodomesitylene diacetate **7**) is reduced by iridium(II) complex **5**, triggering mesityl radical release, decarboxylation, and generation of alkyl radical **9**, while regenerating photocatalyst **1** [s:021].
5. Copper(II)-amido complex **4** captures alkyl radical **9** to form the highly unstable copper(III) complex **10** [s:021].
6. Reductive elimination from copper(III) complex **10** provides the desired sp³ C–N coupled product and regenerates copper(I) catalyst **3** after coordination with a fresh equivalent of N-nucleophile **11** [s:021].
7. Control experiments confirmed that both the copper(I) catalyst and the photoredox catalyst under light irradiation are crucial for achieving the best efficiency — in the absence of light and photocatalyst, yields drop dramatically (e.g., product 36: 20%, product 34: 26%) [s:023].

## 5. Concrete Walkthrough / Core Equation

Consider the redox feasibility of the key single-electron transfer step: the excited photocatalyst \*Ir^III^ must oxidize the copper(I)-amido species. The driving force is determined by the difference between the reduction potential of the excited photocatalyst and the oxidation potential of the copper species [s:005]. The photocatalyst \*Ir^III^ has E_{1/2}^{red} = 0.94 V vs. SCE, and the Cu^II^/Cu^I^ couple has E_{1/2}^{red} = 0.08 V vs. SCE. The thermodynamic driving force ΔE = E_{1/2}^{red}(\*Ir^III^) − E_{1/2}^{red}(Cu^II^) = 0.94 − 0.08 = 0.86 V, which is strongly positive, confirming that the SET from Cu^I^ to \*Ir^III^ is thermodynamically favorable [s:005]. The following toy check verifies this arithmetic identity using fixed arrays [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Reduction potentials from [s:005] (vs. SCE)
E_red_excited_Ir = 0.94   # *IrIII / IrII in CH3CN (V)
E_red_Cu = 0.08           # CuII(BPhen)2 / CuI(BPhen)2 in DMF (V)

# Thermodynamic driving force for SET from Cu(I) to *Ir(III)
delta_E = E_red_excited_Ir - E_red_Cu

# Verify: delta_E must be positive (spontaneous) and equal 0.86 V
assert np.isclose(delta_E, 0.86), f"Expected 0.86 V, got {delta_E}"
assert delta_E > 0, "SET from Cu(I) to *Ir(III) is not thermodynamically favorable"
print(f"ΔE = {delta_E:.2f} V — SET is favorable (positive driving force)")
```

## 6. Verification & Where It Breaks

The protocol was verified across an exceptionally broad substrate scope: primary alkyl acids (13–21, 50–82% yield), secondary alkyl acids (25–31, 40–85% yield), and tertiary alkyl acids (32–36, 53–80% yield) [s:007][s:008][s:009]. N-nucleophile scope includes indazoles, azaindoles, indoles, pyrazoles, pyrroles, imidazoles, triazoles, benzimidazoles, benzotriazoles, purines, carbazoles, anilines, sulfonamides, amides, phthalimides, and cyclic carbamates, all delivering products in good to excellent yields with single regioisomer selectivity [s:010][s:011]. Six known pharmaceuticals (Celebrex, Axitinib, Zelboraf, Actos, Rilutek, and Skelaxin) were successfully functionalized in 44–90% yield [s:013]. Sequential regioselective difunctionalization was demonstrated on heterocycle **64** bearing both an indazole nitrogen and a primary amide, with base-controlled selectivity [s:014]. The method breaks down relative to classical S~N~2/S~N~1 approaches only in that it requires photocatalyst, copper catalyst, and blue LED irradiation — control experiments show that omitting light and photocatalyst causes dramatic yield losses (e.g., product 36 drops to 20% yield) [s:015][s:023]. For N-nucleophiles equally or more acidic than pyrazoles, no exogenous base is needed; for less acidic N-nucleophiles like anilines and sulfonamides, base addition is required [s:010][s:011].
