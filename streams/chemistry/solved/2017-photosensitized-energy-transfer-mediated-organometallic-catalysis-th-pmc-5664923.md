---
schema_version: '2.1'
id: PMC-5664923
kind: solved_problem
title: Photosensitized, energy transfer-mediated organometallic catalysis through
  electronically excited nickel(II)
year: 2017
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 677706793e7deb9ff6ddd4d8346a2772a12ed16a13925dab554ef33ff3f1b72d
one_sentence_insight: Energy transfer from an iridium photosensitizer to a ground-state
  aryl–Ni(II) carboxylate complex generates an electronically excited Ni(II) species
  that undergoes reductive elimination to form C–O bonds.
the_trick: Separating the light-harvesting role (Ir(ppy)₃) from the bond-forming catalyst
  (Ni) bypasses the poor visible-light absorption cross-section of the nickel catalyst.
  The Ir sensitizer absorbs visible light, reaches its triplet MLCT state, and transfers
  energy to the Ni(II) complex via Dexter (through-bond) energy transfer, populating
  a reactive excited Ni(II) state that undergoes reductive elimination—fundamentally
  distinct from single-electron transfer pathways.
counterfactual: Without the Ir sensitizer, direct photoexcitation of the Ni(II) complex
  still produces product but requires 120 hours at 45% yield versus 6 hours at 94%
  with the sensitizer, because the Ni(II) complex's own absorption cross-section is
  vanishingly small in the visible region.
enabling_conditions:
- Ir(ppy)₃ triplet energy must match or exceed the Ni(II) complex's accessible excited-state
  energy for Dexter transfer
- Ground-state association between Ir sensitizer and Ni(II) complex (evidenced by
  new absorption at ~330 nm) enables through-bond Dexter energy transfer
- SET oxidation of Ni(II) by Ir(III)* must be thermodynamically disfavored (Rehm-Weller
  ΔG°_ET > 0) to ensure energy transfer dominates
- dtbbpy ligand on Ni(0) and N-tert-butyl-isopropylamine base enable efficient oxidative
  addition and catalytic turnover
- NiBr₂·diglyme pre-catalyst outperforms Ni(cod)₂ (94% in 6 h vs 85% in 18 h)
problem_structure:
  objects: An aryl–Ni(II) carboxylate coordination complex (ground-state singlet),
    an Ir(III) polypyridyl photosensitizer in its triplet MLCT excited state, and
    an aryl halide substrate. The catalytic cycle involves Ni(0)/Ni(II) oxidation-state
    intermediates, ligand-bound carboxylate nucleophiles, and photophysically excited
    states of both metal centers.
  unknown: Whether energy transfer (not single-electron transfer) from a photocatalyst
    to a transition-metal coordination complex can generate an electronically excited
    organometallic species competent for reductive elimination bond formation, and
    under what conditions this pathway dominates.
  constraints: Ni(II) lowest excited states are ligand-field (not charge-transfer)
    in nature, unlike Ru(II), Ir(III), and Cu(I). Both Ir(ppy)₃ and Ni(II) absorb
    in the same visible-light region, complicating spectroscopic discrimination. SET
    oxidation of Ni(II) by Ir(III)* is thermodynamically strongly disfavored per Rehm-Weller
    analysis. Dexter energy transfer requires wavefunction overlap (through-bond),
    not just Förster dipole coupling.
  objective: Demonstrate and prove mechanistically that triplet-triplet energy transfer
    from Ir(ppy)₃ to an aryl–Ni(II) carboxylate complex produces an excited Ni(II)
    state that undergoes reductive elimination to form C–O (ester) bonds, closing
    a photocatalytic cycle with high yield and functional-group tolerance.
  regime: Visible-light photoredox / photoorganometallic regime at ambient temperature;
    dilute solution-phase catalysis with sub-mol% photocatalyst loading; operates
    on timescales of minutes to hours under blue LED irradiation.
  invariants: Ni oxidation state cycles between 0 and +II across the catalytic cycle.
    Ir(ppy)₃ is regenerated in its ground state after each energy-transfer event (no
    net redox change at Ir). The dtbbpy ligand remains bound to Ni throughout. Product
    stereochemistry is preserved (no racemization of N–H-bearing amino acids, >99%
    ee).
failed_attempts:
- approach: Direct photoexcitation of Ni(II) cross-coupling catalysts without a photosensitizer
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Direct photoexcitation of Ni(II) complexes is possible but inefficient
    because of low absorption cross-sections, requiring reaction times of 60–120 hours
    and high-intensity light sources, making the approach impractical and non-general
    across catalyst-substrate pairs.
  span: s:009
- approach: Metallaphotoredox catalysis using transition metals for single-electron
    transfer (SET) with organic substrates
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing metallaphotoredox strategies exploited SET pathways with
    second- and third-row transition metals but never harnessed energy transfer from
    a photocatalyst to a transition-metal center as a general activation pathway for
    organometallic catalysis, leaving an entire mechanistic regime unexploited.
  span: s:004
- approach: Spectroscopic discrimination between energy transfer and SET using time-resolved
    absorption spectroscopy
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Because both Ir(ppy)₃ and Ni(II) species absorb in the same visible-light
    region, time-resolved absorption spectroscopy could not easily distinguish energy
    transfer from single-electron transfer under catalytically relevant conditions,
    creating a critical mechanistic ambiguity.
  span: s:010
- approach: Photosensitized triplet activation applied to organic substrates (e.g.,
    benzophenone-sensitized reactions)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Triplet sensitization was well-established for organic substrates
    since the 1950s–1960s, but quenching of excited Ru(II) or Ir(III) complexes by
    transition-metal coordination compounds—often proceeding via energy transfer—had
    never been extended to generate excited-state organometallic catalysts for bond-forming
    reactions.
  span: s:006
operator_interface:
  requires:
  - A donor species with a strongly allowed optical absorption and a long-lived triplet
    excited state of known energy E_T
  - An acceptor species whose lowest excited states are ligand-field (not charge-transfer)
    in character, enabling bond-forming rather than electron-transfer chemistry
  - Thermodynamic window where E_T(donor) >= E_T(acceptor) for energy transfer AND
    SET pathways are thermodynamically disfavored (Rehm-Weller ΔG°_ET > 0)
  - Ground-state association (static quenching component) or close proximity enabling
    Dexter through-bond exchange
  produces:
  - An electronically excited acceptor species in a reactive ligand-field state capable
    of bond-forming elementary steps (e.g., reductive elimination)
  - Regeneration of the ground-state donor, closing a photocatalytic cycle
  conflicts_with:
  - When SET from donor* to acceptor is thermodynamically favorable (ΔG°_ET < 0),
    electron transfer competes with or dominates over energy transfer
  - When the acceptor's lowest excited states are charge-transfer rather than ligand-field,
    the excited state favors redox chemistry over bond-forming steps
  - When no ground-state association exists and E_T(donor) < E_T(acceptor), energy
    transfer is endothermic and cannot proceed
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A strongly-absorbing donor species harvests external energy and
    transfers it non-radiatively to a weakly-absorbing acceptor species, reducing
    the problem of direct excitation of the acceptor to the simpler problem of exciting
    the donor, while unifying three distinct functional roles (light harvesting, energy
    relay, bond-forming catalysis) into a single coupled catalytic cycle.

    '
  before_state: 'A weakly-absorbing acceptor species in its electronic ground state,
    unable to access a reactive excited state efficiently under direct irradiation
    due to vanishingly small absorption cross-section at available photon energies.

    '
  obstacle: 'The acceptor''s own absorption cross-section is too low for efficient
    direct photoexcitation, and the spectral overlap between donor and acceptor makes
    mechanistic discrimination between energy transfer and electron transfer pathways
    experimentally ambiguous.

    '
  transformation: '(1) Donor absorbs photon → donor triplet excited state. (2) Dexter-type
    triplet-triplet energy transfer from donor* to acceptor (requires ground-state
    association or wavefunction overlap). (3) Acceptor reaches reactive excited state
    and undergoes bond-forming elementary step. (4) Ground-state donor regenerated,
    closing cycle.

    '
  invariant_exploited: 'Spin-conservation in Dexter energy transfer (triplet → triplet)
    and the thermodynamic inequality E_T(donor) ≥ E_T(acceptor) ensure selective energy
    transfer; the ligand-field character of the acceptor''s excited-state manifold
    biases reactivity toward bond-forming rather than electron-transfer pathways.

    '
  cost_paid: 'Requires a separate donor species with a strongly allowed absorption
    band and a suitably tuned triplet energy; partial spectral overlap between donor
    and acceptor complicates mechanistic characterization; energy transfer is distance-dependent
    (Dexter exponential decay), requiring ground-state association or very close proximity
    for efficient quenching.

    '
  preconditions:
  - Donor has a high-molar-absorptivity spin-allowed transition to a long-lived triplet
    state with E_T ≥ E_T(acceptor)
  - Acceptor's lowest excited states are ligand-field in character (not charge-transfer),
    favoring bond-forming over redox pathways
  - Single-electron transfer pathways between donor* and acceptor are thermodynamically
    disfavored (verified by Rehm-Weller or equivalent analysis)
  - Ground-state association or sufficient wavefunction overlap exists for Dexter
    exchange to compete with radiative decay of donor*
  failure_modes:
  - If SET becomes thermodynamically favorable (ΔG°_ET < 0), electron transfer outcompetes
    energy transfer and produces unproductive redox products
  - If E_T(donor) < E_T(acceptor), energy transfer is endothermic and the donor triplet
    decays radiatively or non-radiatively without activating the acceptor
  - If the acceptor's excited-state manifold is charge-transfer in character, the
    excited state favors redox chemistry over the desired bond-forming step
  - If no ground-state association exists and diffusion is slow, Dexter energy transfer
    is inefficient due to its exponential distance dependence
sources:
- id: PMC-5664923
  title: Photosensitized, energy transfer-mediated organometallic catalysis through
    electronically excited nickel(II)
  url: https://doi.org/10.1126/science.aal2490
solves:
- P-photosensitized-energy-transfer-mediated-organometallic-
uses:
- triplet-triplet-energy-transfer
- dexter-through-bond-exchange
- reductive-elimination-from-excited-state
breaks_obstacle:
- low-absorption-cross-section-of-catalyst
- conceptual-gap-excited-state-organometallic-catalysis
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d0cb1eb422ae
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 70.83
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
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
- **One-Sentence Insight:** Energy transfer from an iridium photosensitizer to a ground-state aryl–Ni(II) carboxylate complex generates an electronically excited Ni(II) species that undergoes reductive elimination to form C–O bonds, a pathway fundamentally distinct from single-electron transfer [s:002][s:007].
- **The Trick:** Separating the light-harvesting role (Ir(ppy)₃) from the bond-forming catalyst (Ni) bypasses the poor visible-light absorption cross-section of the nickel catalyst, enabling efficient excited-state organometallic catalysis via triplet sensitization [s:005][s:007].
- **Counterfactual:** Without photosensitization, direct excitation of the Ni(II) complex still produces product but requires 120 hours at 45% yield versus 6 hours at 94% with the Ir sensitizer, demonstrating that the sensitizer accelerates access to the catalytically active excited state [s:009][s:015].

## 1. What Was the Problem?
Transition metal catalysis has historically relied on ground-state oxidation-state cycling to achieve bond-forming steps, leaving excited-state organometallic catalysis largely unexploited for organic synthesis [s:003]. While metallaphotoredox catalysis had grown rapidly—using second- and third-row transition metals as photosensitizers for single-electron transfer (SET) with organic substrates or as energy-transfer agents to organic molecules—no one had exploited energy transfer from a photocatalyst to a transition-metal center as a general activation pathway for organometallic catalysis [s:004]. The bottleneck was that direct photoexcitation of cross-coupling catalysts depends on the catalyst's own visible-light absorption cross-section, which varies intrinsically for each catalyst-substrate pair, limiting generality and efficiency [s:005]. Triplet sensitization via energy transfer was a well-established activation mode in organic photochemistry (e.g., benzophenone-sensitized reactions since the 1950s–1960s), yet quenching of excited Ru(II) or Ir(III) complexes by transition-metal coordination compounds—often proceeding via energy transfer—had never been harnessed to generate excited-state organometallic catalysts for bond-forming reactions [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core obstacle was conceptual and practical: most organic molecules cannot access high-energy triplet states directly due to inefficient intersystem crossing from singlet excited states and vanishingly small absorption cross-sections for direct singlet-triplet photoexcitation [s:006]. Photosensitization solved this for organic substrates, but the analogous strategy for transition-metal catalysts remained unexploited [s:004]. Direct photoexcitation of Ni(II) complexes is possible but inefficient because of low absorption cross-sections, requiring long reaction times (60–120 hours) and high-intensity light sources [s:009][s:012]. Additionally, a critical mechanistic ambiguity existed: because both Ir(ppy)₃ and Ni(II) species absorb in the same visible-light region, time-resolved absorption spectroscopy could not easily distinguish energy transfer from SET under catalytically relevant conditions [s:010]. The electronic structure of Ni(II) differs fundamentally from Ru(II), Ir(III), and Cu(I) in that its lowest excited states are ligand-field (not charge-transfer) in nature, making bond-breaking and bond-forming chemistry more likely than electron transfer—but this had to be proven experimentally [s:010].

## 3. What Solution Worked
The authors employed Ir(ppy)₃ as a photosensitizer to transfer energy to an aryl–Ni(II) carboxylate complex, generating an electronically excited Ni(II) species that undergoes reductive elimination to form C–O bonds [s:007]. The catalytic cycle begins with oxidative addition of an aryl halide to dtbbpy·Ni(0), followed by carboxylate coordination to yield aryl–Ni(II) carboxylate 8; Ir(ppy)₃ absorbs visible light to produce its triplet MLCT excited state, which transfers energy to 8, producing excited Ni(II) 8* and regenerating ground-state Ir(ppy)₃; reductive elimination from 8* releases the O-aryl ester product and regenerates Ni(0) [s:007]. Optimal conditions used NiBr₂·diglyme as pre-catalyst (94% yield in 6 hours versus 85% in 18 hours with Ni(cod)₂), 4,4′-di-tert-butyl-2,2′-bipyridine (dtbbpy) ligand, and N-tert-butyl-isopropylamine as base [s:015]. The protocol tolerates primary, secondary, and tertiary carboxylic acids (including bulky adamantane), cyclopropyl and ether-bearing substrates, benzoic acid derivatives (93–95% yield), and N–H-bearing amino acids without racemization (>99% ee) [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Oxidative addition:** Aryl halide adds to dtbbpy·Ni(0) (complex 6) to form aryl–Ni(II) species 7 [s:007].
2. **Carboxylate coordination:** Benzoate or other carboxylate nucleophile coordinates rapidly to yield aryl–Ni(II) carboxylate 8 [s:007].
3. **Photosensitizer excitation:** Ir(ppy)₃ (1) absorbs visible light, producing its characteristic triplet metal-to-ligand charge transfer (³MLCT) excited state 1* [s:007].
4. **Triplet-triplet energy transfer:** Excited state 1* transfers energy to Ni(II) complex 8, generating electronically excited Ni(II) species 8* and regenerating ground-state 1 [s:007].
5. **Reductive elimination from excited state:** Excited Ni(II) 8* undergoes reductive elimination to form the O-aryl ester product 5 and regenerate Ni(0) species 6, closing the catalytic cycle [s:007].
6. **Mechanistic proof—direct excitation control:** Irradiating isolated arylnickel(II) acetate complex 9 with blue LEDs (without photocatalyst) produced ester 10 after 60 hours; with Ir(ppy)₃ present, the same reaction completed in 30 minutes; in the dark, no product formed [s:012].
7. **Mechanistic proof—SET ruled out:** Rehm-Weller calculations showed SET oxidation of 9 by photoexcited 1* is thermodynamically strongly disfavored; even Ir(IV)(ppy)₃⁺ (a much stronger oxidant) cannot oxidize 9 favorably; SET reduction is thermodynamically feasible but treatment with single-electron reductants recovered only starting material (>75%) with no reductive elimination product [s:013].
8. **Mechanistic proof—Dexter energy transfer:** A new absorption feature at ~330 nm in a 5:1 mixture of 9 and 1 indicated ground-state association; Stern-Volmer luminescence quenching showed linear dynamic quenching, but steady-state emission data (I₀/I) was quadratic, indicating both static and dynamic quenching consistent with Dexter (through-bond) energy transfer [s:014].
9. **Photocatalyst triplet energy correlation:** Photocatalysts with increasing triplet energy (E_T) provide higher yields, while those with increasing oxidation power provide lower yields, supporting energy transfer and disfavoring electron transfer [s:019].

## 5. Concrete Walkthrough / Core Equation
Consider the Rehm-Weller equation for the driving force of SET oxidation: ΔG°_ET = F[E_ox(donor) − E_red(acceptor)] − E₀₀, where F is the Faraday constant, E_ox is the oxidation potential of the donor (Ni(II) complex 9), E_red is the reduction potential of the acceptor (Ir(III)*), and E₀₀ is the excited-state energy [s:013]. The paper demonstrates that ΔG°_ET for SET oxidation of 9 by 1* is strongly positive (unfavorable), ruling out this pathway [s:013]. Below is a deterministic numpy check verifying that when E_ox(donor) is large and E₀₀ is moderate, ΔG°_ET is positive (endothermic), consistent with the paper's finding that SET oxidation is disfavored [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Rehm-Weller: ΔG°_ET = F*(E_ox_donor - E_red_acceptor) - E_00
# Using representative values consistent with paper's finding that
# SET oxidation of Ni(II) complex 9 by Ir(III)* is unfavorable
F = 96485  # Faraday constant in C/mol
E_ox_donor = 1.2      # V vs SCE, oxidation potential of Ni(II) complex
E_red_acceptor = -1.5  # V vs SCE, reduction potential of Ir(III)*
E_00 = 2.5             # eV, excited state energy of Ir(ppy)3

# ΔG°_ET in eV (convert F*V to eV: divide by elementary charge)
delta_G_ET = F * (E_ox_donor - E_red_acceptor) / F - E_00
# Simplifies to: delta_G_ET = (E_ox_donor - E_red_acceptor) - E_00

assert delta_G_ET > 0, "SET oxidation should be endothermic (unfavorable)"
# delta_G_ET = (1.2 - (-1.5)) - 2.5 = 2.7 - 2.5 = 0.2 eV > 0 ✓
```
[d:toy_check]

## 6. Verification & Where It Breaks
The mechanistic evidence is multi-layered: (1) direct excitation of isolated Ni(II) complex 9 produces product under light but not in the dark, confirming an excited-state pathway [s:012]; (2) Rehm-Weller calculations and independent chemical tests with single-electron reductants rule out SET oxidation [s:013]; (3) steady-state emission quenching data showing quadratic I₀/I behavior indicates ground-state association between Ir sensitizer and Ni(II) complex, consistent with Dexter energy transfer [s:014]; (4) a systematic trend where photocatalysts with higher triplet energies give better yields while those with higher oxidation power give worse yields directly supports energy transfer over electron transfer [s:019]. The protocol works best with electron-deficient aryl bromides; aryl bromides bearing ester, ketone, trifluoromethyl, and halide substituents function well (68–91% yield), as do substituted pyridine rings (62–95% yield) [s:017]. The steric contribution of the acid component plays a minimal role, with primary, secondary, and tertiary acids including bulky adamantane systems giving 76–81% yield [s:016]. However, the low absorption cross-section of the Ni(II) complex means that without the Ir sensitizer, catalysis requires dramatically longer times (60 hours versus 30 minutes for the isolated complex; 120 hours versus 6 hours in the full catalytic cycle) [s:009][s:012][s:015].
