---
schema_version: '2.1'
id: PMC-5488708
kind: solved_problem
title: Enantioselective cyanation of benzylic C–H bonds via copper-catalyzed radical
  relay
year: 2016
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ff397b75745096b43647471b54f25c25133af78afc63e6b59a3128af3ea0cff5
one_sentence_insight: A copper-catalyzed radical relay lets a diffusible benzylic
  radical escape the H-abstraction site and be captured at a separate chiral Cu center,
  enabling enantioselective C–CN bond formation.
the_trick: Instead of forcing the benzylic radical to rebound immediately at the metal-oxo
  site where it was generated, the method deliberately lets the radical diffuse freely
  through solution before encountering a distinct L*Cu(II)(CN) species. This decouples
  the achiral H-atom abstraction event from the enantioselective C–CN reductive elimination,
  so stereocontrol is set entirely at the chiral copper center where the radical is
  captured and reductively eliminated.
counterfactual: Without the radical relay, a rebound mechanism would force the radical
  to react at the same achiral metal-oxo site where H-abstraction occurred, producing
  racemic product with no enantiocontrol. The spatial and temporal separation between
  abstraction and bond-forming sites is the sole origin of stereochemical information.
enabling_conditions:
- NFSI as the only oxidant that activates Cu(I) to generate the productive radical
  species for cyanation
- Chiral bis(oxazoline) ligand with spirocyclic or indane substituents to create a
  well-defined asymmetric pocket at Cu(II)
- TMSCN as cyanide source to form the L*Cu(II)(CN)2 trapping agent
- CuOAc as the copper pre-catalyst at 2 mol% loading with sub-stoichiometric ligand
  ratio
problem_structure:
  objects: Unactivated benzylic C–H bonds on aromatic substrates (toluene derivatives,
    naphthylenes, heterocycle-containing arenes) and a chiral L*Cu(II)(CN)2 organometallic
    complex serving as the radical trap and stereodetermining catalyst.
  unknown: The mapping from a racemic benzylic C–H substrate to a single enantiomer
    of the corresponding benzylic nitrile product, with maximum enantiomeric excess
    and yield.
  constraints: The C–H bond is inert and unactivated; no pre-functionalization or
    directing group is allowed. The radical intermediate is achiral and diffusible,
    so all stereochemical information must originate from the catalyst. Substrate
    must possess a benzylic C–H bond; tertiary benzylic positions and sterically encumbered
    sites are inaccessible.
  objective: Maximize enantiomeric excess and yield in a single-step conversion of
    benzylic C–H to benzylic C–CN under mild, catalytic conditions with broad functional-group
    tolerance.
  regime: Catalytic turnover regime at room temperature with sub-stoichiometric copper
    loading; operates on individual molecular substrates in solution-phase organic
    synthesis.
  invariants: Copper cycles between Cu(I) and Cu(II) oxidation states across the catalytic
    cycle. The chiral ligand environment is conserved throughout turnover. The benzylic
    radical is configurationally labile (achiral), so product stereochemistry is set
    exclusively during reductive elimination at the chiral Cu(III) intermediate.
failed_attempts:
- approach: Enzymatic radical rebound mechanism inspired by cytochrome P450 and non-heme
    iron oxygenases
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The radical rebound pathway keeps the radical in close contact with
    the metal throughout, limiting the types of bonds that can be formed and making
    enantiocontrol difficult when abstraction and rebound occur at the same achiral
    site.
  span: s:003
- approach: Kharasch–Sosnovsky allylic oxidation using peroxide-based oxidants with
    alkene substrates
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The alkene substrate must be used in large excess relative to the
    peroxide oxidant, severely restricting net product yield and limiting scope over
    nearly 60 years of development.
  span: s:004
- approach: Direct Cu-catalyzed cyanation with alternative oxidants (tBuO2H, (tBuO)2,
    PhCO3tBu, (PhCO2)2, oxone, SelectFluor-BF4) combined with achiral bis(oxazoline)
    ligand and TMSCN
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: All tested oxidant/ligand combinations except NFSI virtually failed
    to produce the desired cyanation product, indicating that the specific radical-generating
    capability of NFSI was the missing ingredient for productive catalysis.
  span: s:005
operator_interface:
  requires:
  - A substrate C–H bond with sufficient bond dissociation energy to permit intermolecular
    H-atom abstraction by a diffusible radical
  - A chiral catalytic center capable of binding both the diffusible radical intermediate
    and a coupling partner, with a ligand environment that differentiates diastereomeric
    transition states for the product-forming step
  - An oxidant/activator system that generates the H-abstraction radical species catalytically
    without producing uncontrolled background racemic pathways
  produces:
  - A stereodefined product at a formerly inert C–H site, with enantioselectivity
    governed by the chiral catalyst during the product-forming step rather than the
    bond-breaking step
  - A diffusible radical intermediate whose lifetime is sufficient to reach a distinct
    catalytic site, decoupling activation from functionalization
  conflicts_with:
  - Substrates where steric bulk around the C–H bond prevents effective H-atom abstraction
    (e.g., tertiary benzylic positions or large adjacent substituents)
  - Functional groups incompatible with the radical-generating oxidant or the chiral
    metal catalyst
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: radical_relay_decoupled_activation_and_functionalization
  abstract_form: 'A two-site catalytic relay in which bond activation (H-atom abstraction)
    and bond formation (enantioselective coupling) are spatially decoupled: a diffusible
    intermediate generated at an achiral activation site migrates to a distinct chiral
    capture site where stereochemistry is installed, preventing racemization that
    would occur if both events shared a single site.

    '
  before_state: 'An inert, unactivated bond (C–H) in a prochiral substrate, with no
    pre-existing handle for selective transformation; any direct activation at a single
    catalytic site would produce a racemic mixture because the activation event lacks
    stereochemical bias.

    '
  obstacle: 'When bond-breaking and bond-forming occur at the same catalytic center
    (radical rebound), the activation event is achiral or only weakly biased, so the
    resulting intermediate is functionalized without stereocontrol, yielding racemic
    product. The structural obstruction is the co-location of activation and functionalization
    at a single site.

    '
  transformation: '(1) An achiral radical species abstracts H from the substrate,
    generating a diffusible, configurationally labile radical intermediate. (2) The
    intermediate diffuses away from the activation site. (3) A distinct chiral catalytic
    center captures the radical via radical addition to an open-shell metal complex,
    forming a higher-valent metal intermediate. (4) Enantioselectivity-determining
    reductive elimination from the chiral metal center forges the stereodefined product
    bond. Steps (1) and (3–4) are catalytically coupled through a shared redox cycle
    but spatially and mechanistically decoupled.

    '
  invariant_exploited: 'The configurational lability of the free radical intermediate:
    because the radical is planar (or rapidly inverting) and diffusible, it carries
    no memory of the activation geometry, allowing the chiral capture site to impose
    stereochemistry from scratch. The energy ordering (radical addition barrier <
    reductive elimination barrier) ensures that the enantioselectivity-determining
    step occurs exclusively at the chiral site.

    '
  cost_paid: 'A stoichiometric oxidant/activator is consumed to generate the H-abstraction
    radical; the radical relay introduces a diffusional step that limits the rate
    and requires the radical lifetime to exceed the diffusion time to the capture
    site; substrate scope is bounded by C–H bond dissociation energies accessible
    to the abstraction radical and by steric accessibility of the target C–H bond.

    '
  preconditions:
  - The target C–H bond must be kinetically accessible to intermolecular H-atom abstraction
    (BDE low enough, sterically unhindered)
  - A chiral catalyst must exist that can capture a diffusible carbon radical and
    undergo reductive elimination with stereochemical discrimination (ΔΔG‡ between
    diastereomeric transition states > ~9 kJ/mol for >95% ee)
  - The radical intermediate must be sufficiently long-lived to diffuse to the capture
    site before unproductive back-hydrogen-atom-transfer or decomposition
  failure_modes:
  - Excessive steric bulk near the C–H bond prevents effective H-atom abstraction,
    collapsing the activation step
  - Radical lifetime too short (e.g., rapid intramolecular quenching or back-HAT)
    prevents diffusion to the chiral capture site, reverting to a same-site rebound
    with racemic outcome
  - Incompatible functional groups are degraded by the radical-generating oxidant
    or by the radical intermediate itself
  - If the reductive elimination barrier is lower than the radical addition barrier,
    the enantioselectivity-determining step may shift or the mechanism may change,
    eroding stereocontrol
sources:
- id: PMC-5488708
  title: Enantioselective cyanation of benzylic C–H bonds via copper-catalyzed radical
    relay
  url: https://doi.org/10.1126/science.aaf7783
solves:
- P-enantioselective-cyanation-of-benzylic-c-h-bonds-via-cop
uses:
- hydrogen-atom-transfer-catalysis
breaks_obstacle:
- racemic-product-from-same-site-abstraction-and-functionalization
- slow-oxidative-addition-at-transition-metal-center
depends_on: []
combines_with:
- PMC-6607890
- PMC-6106865
provenance:
  memory_snapshot_sha: 424fc07b4126
  domain_engineer:
    role: eng-12
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 70.83
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A copper-catalyzed radical relay pathway converts benzylic C–H bonds directly into enantioenriched benzylic nitriles by generating a diffusible radical via hydrogen-atom abstraction and trapping it at a chiral Cu center for asymmetric C(sp3)–CN bond formation [s:002].
- **The Trick:** Rather than using a radical rebound mechanism (where the radical stays bound to the metal), the method lets the benzylic radical diffuse freely before being captured by an L\*Cu(II)(CN) species, decoupling H-atom abstraction from enantioselective C–CN bond formation and enabling high stereocontrol at a distinct catalytic site [s:003][s:014].
- **Counterfactual:** Without the radical relay design—i.e., if the radical were forced to rebound immediately at the H-abstraction site—enantiocontrol would be lost because the abstraction event occurs at an achiral metal-oxo or metal-oxo-like species, producing racemic product [s:003][s:016].

## 1. What Was the Problem?
Direct stereoselective functionalization of C(sp3)–H bonds in complex molecules would enable far more efficient preparation of therapeutics and agrochemicals [s:002]. Clinical success of drug candidates correlates with the fraction of sp3-hybridized carbons and the number of stereogenic centers, making methods that install stereochemistry at C(sp3) positions critically important for pharmaceutical discovery [s:003]. Benzylic nitriles are especially valuable because they serve as precursors to phenethylamine and arylacetic acid derivatives—key scaffolds in bioactive molecules [s:010]. The challenge is to take an abundant, unactivated benzylic C–H bond and convert it into a stereodefined C–CN bond in a single step, under mild conditions, with broad functional-group tolerance and high enantioselectivity [s:002][s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Enzymatic oxygenases and halogenases (cytochrome P450, non-heme iron enzymes) inspire synthetic C–H oxidation methods that operate via a radical rebound mechanism: a metal-oxo abstracts H, then the radical rebounds to a metal-bound hydroxide or halide [s:003][s:016]. This rebound pathway keeps the radical in close contact with the metal throughout, which limits the types of bonds that can be formed and makes enantiocontrol difficult when the abstraction and rebound occur at the same site [s:003]. Kharasch–Sosnovsky allylic oxidations and related reactions face a parallel constraint: the alkene substrate is almost always used in large excess relative to the peroxide-based oxidant, severely restricting net product yield and limiting scope over nearly 60 years [s:004]. Initial attempts at direct Cu-catalyzed cyanation with various oxidants (tBuO2H, (tBuO)2, PhCO3tBu, (PhCO2)2, oxone, NFSI, SelectFluor-BF4) and TMSCN with an achiral bis(oxazoline) ligand virtually all failed to give the desired cyanation product [s:005].

## 3. What Solution Worked
The breakthrough was identifying NFSI as the only oxidant that afforded the desired cyanation product, then systematically optimizing the chiral ligand [s:005]. Bis(oxazoline) (BOX) ligands emerged as the most effective class; replacing gem-dimethyl substituents with a spirocyclic cyclopentyl group (L3) improved enantioselectivity to 95% ee, and indane-derived BOX ligands (L6, L8) gave some of the best results [s:006]. The optimal conditions use CuOAc (0.02 mmol), BOX ligand (0.024 mmol), TMSCN (0.6 mmol), and NFSI (0.3 mmol) in solvent at room temperature for 10 h, with the benzylic substrate as limiting reagent [s:017]. The reaction proceeds with typically 90–99% ee across a broad substrate scope including naphthylenes, alkylbenzenes, and pharmaceutically relevant heterocycles [s:002][s:007][s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Radical generation:** NFSI is activated by Cu(I), producing a reactive radical species (X·) that abstracts a hydrogen atom from the benzylic C–H bond, generating a diffusible, achiral benzylic radical [s:003][s:005].
2. **Radical relay (not rebound):** Unlike enzymatic radical rebound, the benzylic radical diffuses away from the H-abstraction site and encounters a separate L\*Cu(II)(CN) species [s:003][s:016].
3. **Radical capture at Cu(II):** The organic radical reacts with the open-shell d9 Cu(II) center in (L\*)Cu(II)(CN)2 to afford a benzyl–Cu(III) intermediate; DFT calculations show this addition has a low barrier [s:014].
4. **Enantioselectivity-determining reductive elimination:** C(sp3)–CN reductive elimination from the benzyl–Cu(III) species generates the benzylic nitrile product; DFT indicates this step has a higher barrier than radical addition, making it the enantioselectivity-determining step [s:014].
5. **Catalyst turnover:** Cu(I) is regenerated, re-entering the NFSI activation cycle [s:005][s:014].
6. **Evidence for diffusible radical:** Cyclopropane substrate 4i yields ring-opened product 7 (32% yield) alongside the cyanation product 5i (7% yield), confirming a free radical intermediate [s:013]. Competition KIE of 3.5 (vs. independent rate KIE of 1.6 ± 0.2) shows C–H cleavage is only partially turnover-limiting [s:013].

## 5. Concrete Walkthrough / Core Equation
Consider the enantioselectivity-determining reductive elimination step. The DFT result states that radical addition to Cu(II) has a lower barrier than reductive elimination, so the overall rate is governed by reductive elimination [s:014]. We can model the observed enantiomeric excess as arising from a difference in activation free energies (ΔΔG‡) between the two diastereomeric transition states for reductive elimination. The relationship between ΔΔG‡ and ee at 298 K is:

$$ee = \tanh\!\left(\frac{\Delta\Delta G^\ddagger}{2RT}\right)$$

For a typical 95% ee, we can back-calculate ΔΔG‡ and verify consistency [d:toy_check].

```python
# [d:toy_check]
import numpy as np

R = 8.314  # J/(mol·K)
T = 298.15  # K

# Forward: given ΔΔG‡ (J/mol), compute ee via tanh relationship
def ee_from_ddG(ddG):
    return np.tanh(ddG / (2.0 * R * T))

# Inverse: given ee, compute ΔΔG‡ (J/mol)
def ddG_from_ee(ee):
    return 2.0 * R * T * np.arctanh(ee)

# Compute ΔΔG‡ for 95% ee and verify round-trip
ddG_95 = ddG_from_ee(0.95)
assert abs(ee_from_ddG(ddG_95) - 0.95) < 1e-10, "Round-trip 95% failed"
assert 9.0 < ddG_95 / 1000.0 < 9.2, f"ΔΔG‡ for 95% ee out of range: {ddG_95/1000:.2f} kJ/mol"

# Compute ΔΔG‡ for 99% ee and verify round-trip
ddG_99 = ddG_from_ee(0.99)
assert abs(ee_from_ddG(ddG_99) - 0.99) < 1e-10, "Round-trip 99% failed"
assert 13.0 < ddG_99 / 1000.0 < 13.2, f"ΔΔG‡ for 99% ee out of range: {ddG_99/1000:.2f} kJ/mol"

# Cross-check: ΔΔG‡ = 9.08 kJ/mol → ee ≈ 95.0%
assert abs(ee_from_ddG(9.08e3) - 0.95) < 0.002, "Forward check 9.08 kJ/mol failed"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The method is verified by broad substrate scope (naphthylenes, alkylbenzenes, heterocycle-containing substrates) with typically >90% ee and isolated yields up to 91% [s:007][s:008]. Site selectivity is governed by both steric and electronic effects: para-substituent changes from electron-donating tert-butyl to electron-deficient –CF3 shift selectivity from 12:1 to 29:1 in favor of the benzylic position adjacent to naphthalene, with 97–98% ee maintained [s:011]. Catalyst control dominates over substrate control, as shown by diastereoselectivity experiments with enantiopure (R)-4h [s:012]. The method breaks down for tertiary benzylic C–H bonds and substrates with large homobenzylic substituents, presumably due to excessive steric hindrance for effective hydrogen-atom abstraction [s:008]. Products with free primary alcohols (e.g., 2d) show moderate conversion (42% yield, 52% unreacted starting material), indicating functional-group sensitivity at the low end [s:007]. Traditional acid-mediated nitrile hydrolysis erodes ee, though biocatalytic hydrolysis under mild conditions is noted as a viable workaround [s:010].
