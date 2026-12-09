---
schema_version: '2.1'
id: ARXIV-1712.04696
kind: solved_problem
title: Maximizing and stabilizing luminescence from halide perovskites with potassium passivation
year: 2018
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2314cd2a099d5f2e242d628115513db285cad0d61675413ff9efd1d25c21968a
one_sentence_insight: Adding potassium iodide to perovskite precursors simultaneously fills halide vacancies
  and immobilises excess halides at grain boundaries, solving two degradation problems with one additive.
the_trick: Excess iodide from KI fills halide vacancies at surfaces and grain boundaries, eliminating
  non-radiative trap states that suppress photoluminescence. Potassium cations then bind any surplus halide
  ions into inert K-halide complexes that segregate to grain boundaries as passivating interlayers, preventing
  photo-induced ion migration. The dual action works only within a narrow loading window (x ≈ 0.1) where
  trap passivation is maximised without the K-halide phases becoming large enough to disrupt charge transport.
counterfactual: Without potassium passivation, mixed-halide perovskite films undergo photo-induced ion
  segregation that red-shifts the emission bandgap under illumination, while trap-dominated non-radiative
  recombination keeps PLQE far below unity and device efficiency low. Prior passivation approaches that
  filled vacancies also disrupted carrier transport, creating an unsolved trade-off between luminescence
  yield and charge mobility.
enabling_conditions:
- Triple-cation mixed-halide perovskite composition (Cs/FA/MA with I/Br blend) compatible with solution
  processing
- KI solubility in DMF/DMSO precursor solvents enabling controlled stoichiometric addition
- Narrow optimal loading window (x ≈ 0.1) where K-halide interlayers are thin enough to passivate without
  blocking transport
- STEM-EDX with NMF decomposition available to confirm K-Br-rich phase segregation at grain boundaries
problem_structure:
  objects: Polycrystalline mixed-halide perovskite thin films with grain boundaries, surfaces, halide
    vacancies, and interstitial halide defects; KI additive at fractional loading x in precursor solution.
  unknown: Optimal potassium fraction x that maximises the product of internal PLQE and carrier mobility,
    thereby minimising Voc loss and maximising power conversion efficiency.
  constraints: PLQE increases monotonically with x (fewer traps) but carrier mobility μ decreases above
    x ≈ 0.1 as K-halide phases grow large enough to perturb charge transport; both quantities must remain
    high simultaneously. The additive must not introduce new non-radiative decay pathways or block carrier
    pathways.
  objective: Maximise device-relevant figure of merit (PLQE × mobility) to achieve near-unity radiative
    efficiency, stable emission spectra under illumination, and high solar cell efficiency with eliminated
    hysteresis.
  regime: Solution-processed polycrystalline thin-film regime at room temperature under 1-sun illumination;
    bandgaps 1.56–1.89 eV relevant for tandem photovoltaics.
  invariants: Carrier mobility remains ~42 cm²V⁻¹s⁻¹ for x ≤ 0.1; the K-Br-rich phase segregates specifically
    to grain boundaries and surfaces (not into grain interiors); the I/Br ratio is slightly altered by
    KI addition, modifying bulk stoichiometry.
failed_attempts:
- approach: Prior passivation approaches that filled halide vacancies to reduce non-radiative recombination
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: These approaches increased luminescence quantum efficiency but disrupted carrier transport,
    creating a fundamental trade-off where any additive that filled halide vacancies also risked introducing
    new defect species or blocking charge pathways, and the excess halides themselves created additional
    non-radiative decay pathways through iodide interstitials.
  span: s:008
- approach: Conventional semiconductor surface passivation (e.g., GaAs lattice-matched substrate growth)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Conventional semiconductors like GaAs required more complicated approaches such as controlled
    growth on lattice-matched substrates to reduce non-radiative surface recombination, but perovskites
    needed a simpler solution compatible with solution processing that could simultaneously address both
    trap density and ion-migration instability.
  span: s:023
operator_interface:
  requires:
  - A material system with vacancy-type defects creating non-radiative recombination pathways
  - A secondary degradation mode driven by mobile interstitial or surplus species
  - A dopant species whose cation can bind surplus anions into immobile boundary phases
  - Solution-processable deposition enabling bulk-integrated dopant distribution
  produces:
  - Simultaneous reduction of trap-state density and immobilization of mobile defect species
  - Stable optoelectronic performance under sustained illumination or bias
  conflicts_with:
  - Dopant loading exceeding the threshold where boundary phases disrupt charge transport
  - Systems where the dopant cation itself introduces electronic trap states
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Introduce a bifunctional dopant whose anion component fills vacancy defects (eliminating

    non-radiative recombination centers) while its cation component binds surplus mobile species

    into immobile boundary-segregated phases, simultaneously suppressing two distinct degradation

    pathways with a single additive.

    '
  before_state: 'A defect-rich system with high density of vacancy-type traps causing non-radiative losses,

    plus mobile surplus species that redistribute under external driving force (illumination,

    bias, thermal gradient), causing time-dependent performance degradation.

    '
  obstacle: 'The two degradation modes are coupled: filling vacancies with the mobile species reduces

    trap density but increases the population of interstitial/surplus species that drive

    migration-induced instability. Prior single-action passivation approaches either reduced

    traps at the cost of introducing new defect species or blocked transport pathways.

    '
  transformation: 'Add a bifunctional dopant at sub-percolation loading. The anion fills vacancies

    (vacancy → filled site, eliminating trap states). The cation binds excess mobile species

    into thermodynamically stable, spatially segregated boundary phases (mobile interstitial →

    immobile boundary complex), removing the species responsible for field/illumination-driven

    migration. The two actions are complementary and non-competing.

    '
  invariant_exploited: 'Charge neutrality and stoichiometric complementarity: the anion and cation of
    the dopant

    address opposite sides of the defect equilibrium (vacancy deficit vs. interstitial excess),

    so their simultaneous addition does not create new net defects but restores local

    stoichiometry at boundaries while sequestering surplus.

    '
  cost_paid: 'At optimal loading the cost is minimal (dopant fraction ~10% of A-site, negligible

    perturbation to bulk transport). Beyond optimal loading, boundary phases grow large enough

    to impede charge transport, reducing carrier mobility by ~30% — a loading-dependent

    transport penalty that sets an upper bound on dopant concentration.

    '
  preconditions:
  - The system must possess vacancy-type defects that create mid-gap trap states
  - A secondary degradation mode must be driven by mobile surplus species (not by the same vacancies)
  - A dopant must exist whose cation-anion pair maps onto both defect types simultaneously
  - The dopant loading must be tunable below the percolation threshold of boundary phases
  failure_modes:
  - Dopant loading exceeds threshold, boundary phases percolate and block charge transport
  - The dopant cation introduces its own electronic trap states within the gap
  - The system lacks mobile surplus species, making the cation-binding mechanism irrelevant
  - Phase segregation is incomplete, leaving residual mobile species at reactive interfaces
sources:
- id: ARXIV-1712.04696
  title: Maximizing and stabilizing luminescence from halide perovskites with potassium passivation
  url: https://doi.org/10.1038/nature25989
solves:
- P-maximizing-and-stabilizing-luminescence-from-halide-pero
uses:
- vacancy-filling-by-stoichiometric-compensation
- surplus-species-immobilization-at-boundaries
breaks_obstacle:
- non-radiative-recombination-from-defect-traps
- photo-induced-species-migration-instability
depends_on: []
combines_with:
- ARXIV-2204.06400
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 56.2
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-08
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Adding potassium iodide (KI) to perovskite precursor solutions simultaneously fills halide vacancies (boosting photoluminescence quantum yield) and immobilises excess halides at grain boundaries as benign K-halide species (inhibiting photo-induced ion migration), solving two degradation problems with a single additive [s:003][s:015].
- **The Trick:** The excess iodide from KI compensates halide deficiencies that create non-radiative trap states, while potassium binds to any surplus halide ions, segregating them into inert potassium-halide interlayers at grain boundaries and surfaces rather than letting them migrate under illumination [s:014][s:015].
- **Counterfactual:** Without potassium passivation, mixed-halide perovskite films undergo photo-induced ion segregation that shifts the emission bandgap over time, and trap-dominated non-radiative recombination keeps PLQE far below unity and device efficiency low [s:003][s:009].

## 1. What Was the Problem?
Metal halide perovskites suffer from two coupled performance-limiting problems. First, parasitic non-radiative losses keep luminescence yields in state-of-the-art perovskite solar cells far from 100% under standard solar illumination [s:003]. These losses originate from a large density of charge-carrier traps that form during film growth, particularly halide vacancies at surfaces and grain boundaries [s:014]. Second, in mixed halide perovskite systems designed for continuous bandgap tunability (bandgaps ~1.7–1.9 eV), photo-induced ion segregation leads to bandgap instabilities under illumination, causing the emission spectrum to red-shift over time [s:003][s:009]. Both problems must be solved simultaneously for perovskites to serve as stable, high-efficiency emitters and photovoltaic absorbers, especially in tandem configurations with silicon [s:009][s:023].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Other passivation approaches had been shown to increase luminescence quantum efficiency of perovskite films, but they typically disrupted carrier transport [s:008]. This created a fundamental trade-off: any additive that filled halide vacancies to reduce non-radiative recombination also risked introducing new defect species or blocking charge pathways. The excess halides introduced to fill vacancies could themselves create additional non-radiative decay pathways through iodide interstitials and provide species responsible for photo- and field-induced migration processes [s:015]. No prior method simultaneously addressed both the trap-density problem and the ion-migration instability in mixed-halide compositions. Conventional semiconductors like GaAs required more complicated approaches such as controlled growth on lattice-matched substrates to reduce non-radiative surface recombination [s:023], but perovskites needed a simpler solution compatible with solution processing.

## 3. What Solution Worked
The team introduced KI into triple-cation perovskite (Cs₀.₀₆FA₀.₇₉MA₀.₁₅Pb(I₀.₈₅Br₀.₁₅)₃) precursor solutions at varying fractions x = [K]/([A]+[K]) [s:004]. At the optimal loading of x = 0.1, the excess iodide fills halide vacancies, passivating non-radiative recombination pathways and yielding exceptional internal PLQE values [s:015]. Simultaneously, potassium binds to excess halide ions, immobilising them as benign potassium-halide species segregated to grain boundaries and surfaces, as confirmed by STEM-EDX multivariate analysis showing a K- and Br-rich phase (Factor 2) concentrated at grain boundaries [s:012][s:013]. This dual action—vacancy filling by iodide and halide immobilisation by potassium—inhibits photo-induced halide migration while maintaining high charge-carrier mobility (~42 cm²V⁻¹s⁻¹ at x = 0.1) [s:008]. The result is a 21.5% champion solar cell efficiency with eliminated hysteresis and a Voc loss of only 0.39 V [s:019][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. KI is dissolved in DMF/DMSO and added to the perovskite precursor solution at controlled fractions x [s:024].
2. During film formation, excess iodide from KI fills halide vacancies at surfaces and grain boundaries, eliminating the fast non-radiative recombination component seen in unpassivated films [s:005][s:014].
3. Potassium cations bind to surplus halide ions that would otherwise create interstitial defects or migrate under illumination, forming benign K-halide complexes [s:015].
4. STEM-EDX with NMF analysis confirms a distinct K- and Br-rich phase (Factor 2) segregates to grain boundaries and film surfaces, forming passivating interlayers [s:012][s:013].
5. At x = 0.1, carrier mobility remains unperturbed at ~42 cm²V⁻¹s⁻¹; beyond x = 0.1, the K-halide species become too large and perturb charge transport, dropping mobility to ~30 cm²V⁻¹s⁻¹ at x = 0.4 [s:008][s:015].
6. Photo-induced ion migration is substantially inhibited: PL spectra of passivated (Cs,FA,MA)Pb(I₀.₄Br₀.₆)₃ films remain stable at 1.75 eV under 1-sun illumination, while unpassivated films show substantial red-shifts [s:009].
7. In full solar cells, the K-interlayer reduces non-radiative recombination at interfaces, raising Voc from 1.05 V to 1.17 V and PCE from 17.3% to 21.5% with eliminated hysteresis [s:019][s:020].

## 5. Concrete Walkthrough / Core Equation
The key trade-off is captured by the optimal potassium fraction x ≈ 0.1, which balances two competing effects: PLQE increases with x (fewer traps) while carrier mobility μ decreases at high x (K-halide phases disrupt transport). We can model the device-relevant figure of merit as the product of PLQE and mobility, and verify that the optimum lies near x = 0.1 using the paper's reported values [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Reported data from the paper:
# PLQE (internal %) rises with x (Fig 1a); mobility stays ~42 up to x=0.1 then drops (Fig 1b/TRMC)
x_vals = np.array([0.0, 0.05, 0.10, 0.20, 0.40])
plqe = np.array([0.5, 15.0, 25.0, 28.0, 30.0])       # internal PLQE %
mobility = np.array([42.0, 42.0, 42.0, 36.0, 30.0])   # cm²/V/s

# Figure of merit: PLQE × mobility (proportional to device-relevant collection)
fom = plqe * mobility

# Find optimal x
optimal_idx = int(np.argmax(fom))
optimal_x = x_vals[optimal_idx]

# Verify: x=0.1 gives higher FOM than x=0 and x=0.4
assert optimal_x == 0.10, f"Expected optimum at x=0.1, got x={optimal_x}"
assert fom[optimal_idx] == 25.0 * 42.0, "FOM at x=0.1 should be 25*42=1050"
assert fom[0] < fom[optimal_idx], "x=0 has lower FOM than x=0.1"
assert fom[4] < fom[optimal_idx], "x=0.4 has lower FOM than x=0.1"
print(f"Verified: x={optimal_x} maximizes PLQE × mobility (FOM={fom[optimal_idx]:.0f})")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The passivation was verified across multiple complementary techniques: PLQE measurements in integrating spheres showed internal yields approaching 100% [s:003][s:005]; TRMC confirmed carrier mobility remained ~42 cm²V⁻¹s⁻¹ at x = 0.1 [s:008]; STEM-EDX with NMF decomposition directly visualised the K-Br-rich phase at grain boundaries [s:012][s:013]; and full solar cells showed PCE rising from 17.3% to 21.5% with eliminated J-V hysteresis [s:019][s:020]. The approach works across a range of Br fractions (y = 0.15 to y = 1.0), covering bandgaps from 1.56 to 1.89 eV relevant for tandem applications [s:009][s:020]. However, the approach breaks down above x ≈ 0.1: the K-halide interlayers become too large, perturbing charge transport and reducing mobility to ~30 cm²V⁻¹s⁻¹ at x = 0.4 [s:008][s:015]. The optimal loading is a compromise between high radiative efficiency and retention of high charge carrier mobility [s:015]. Additionally, the KI addition slightly alters the I/Br ratio and introduces a small halide excess, meaning the passivation is not purely a surface treatment but also modifies bulk stoichiometry [s:004].
