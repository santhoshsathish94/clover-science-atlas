---
schema_version: '2.1'
id: PMC-9210986
kind: solved_problem
title: A tissue-like neurotransmitter sensor for the brain and gut
year: 2022
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: bd907dc943a123c2ef72fd7ae2769618fba608a5151003a37f2110d7a4a09407
raw_observation:
  what_was_getting_in_the_way: Existing neurotransmitter sensors used rigid, brittle silica-encapsulated
    carbon fiber electrodes that could not conform to soft, actively moving organs like the brain or GI
    tract, causing device failure and severe inflammatory responses during cardiorespiratory motion [s:004].
    Graphene monolayers, despite excellent electrochemical properties, crack at less than 5% strain, making
    them mechanically incompatible with tissue-level deformation [s:005].
  what_changed: The authors embedded laser-induced graphene nanofiber networks decorated with transition
    metal nanoparticles (Fe₃O₄ or NiO) into a stretchable SEBS elastomer matrix, creating a composite
    that maintains conductive pathways and electrochemical function at extreme strains [s:005][s:006].
  what_moved: The graphene-elastomer composite achieved strain-to-failure exceeding 1700% with less than
    10% decrease in oxidation current amplitude at 50% strain, enabling stable chronic in vivo sensing
    in both brain and gut over 16 weeks [s:008][s:009][s:013].
one_sentence_insight: Embedding laser-patterned metal-complexed polyimide into an elastomer creates a
  stretchable electrode that preserves graphene's catalytic selectivity for monoamine oxidation while
  matching tissue mechanical compliance.
the_trick: Direct laser carbonization of a metalloporphyrin-containing polyimide precursor produces interconnected
  graphene nanofibers with transition metal nanoparticles in-situ, which are then transferred into SEBS
  to form a percolating conductive network that aligns along stretch direction without losing connectivity
  [s:006][s:008]. The Fe₃O₄ nanoparticles selectively catalyze dopamine oxidation more than serotonin
  oxidation, creating a differential enhancement that enables discrimination between the two neurotransmitters
  in fast-scan cyclic voltammetry [s:009].
counterfactual: Without the elastomer embedding, the graphene network would fracture below 5% strain,
  making chronic implantation in moving organs impossible; without the metalloporphyrin precursor, the
  laser carbonization would yield pure graphene lacking the Fe₃O₄ nanoparticle decoration that provides
  superior selectivity and sensitivity for distinguishing dopamine from serotonin [s:005][s:009].
enabling_conditions:
- Metalloporphyrin-containing polyimide precursor enables in-situ transition metal nanoparticle decoration
  during laser carbonization
- SEBS elastomer matrix accommodates extreme strain (>1700%) while preserving graphene nanofiber percolation
  network
- Laser carbonization parameters (power, resolution) tuned to balance graphene loading against structural
  defect density
- Nafion surface coating prevents ascorbic acid interference and biofouling at electrode tips
- Pullulan rigidification coating enables brain implantation then dissolves to release soft electrode
  in situ
problem_structure:
  objects: Flexible stretchable electrode composed of laser-induced graphene nanofiber networks decorated
    with transition metal nanoparticles (Fe₃O₄ or NiO) embedded in SEBS elastomer, operating as a working
    electrode in fast-scan cyclic voltammetry.
  unknown: Real-time concentration dynamics of monoamine neurotransmitters (dopamine, serotonin) in freely
    moving brain and gut tissue, resolved at sub-second temporal resolution with chemical selectivity
    between co-released species.
  constraints: Electrode must match soft tissue mechanical compliance (strain >50% during cardiorespiratory
    motion), maintain electrochemical function under extreme deformation, minimize chronic inflammatory
    response (GFAP, Iba-1 markers), and discriminate dopamine from serotonin in mixed-analyte environments
    without genetic modification.
  objective: Maximize electrochemical selectivity and sensitivity for monoamine oxidation while maximizing
    mechanical strain tolerance and minimizing tissue inflammatory response over chronic implantation
    periods.
  regime: In vivo chronic neurochemical sensing in soft, actively deforming organs (brain nucleus accumbens,
    mouse colon) at physiological strain levels (50–100%) over timescales up to 16 weeks.
  invariants: Graphene nanofiber percolation network maintains electrical connectivity under strain up
    to 100%; Fe₃O₄ nanoparticle catalytic enhancement for dopamine oxidation remains stable; electrode
    impedance stays below 1000 Ω at 1000 Hz under mechanical deformation.
failed_attempts:
- approach: Silica-encapsulated carbon fiber electrodes (rigid, brittle)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Rigid and brittle silica-encapsulated carbon fiber electrodes could not accommodate the
    constant motion and deformation of brain tissue during cardiorespiratory cycles, causing early device
    failure and severe inflammatory responses with significantly higher GFAP and Iba-1 markers compared
    to soft devices [s:004][s:013].
  span: s:004
- approach: Pure graphene monolayer electrodes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Graphene monolayers, despite excellent biocompatibility and electrochemical properties,
    crack at less than 5% strain, making them mechanically incompatible with tissue-level deformation
    in moving organs where strains routinely exceed this threshold [s:005].
  span: s:005
- approach: Genetically encoded fluorescence sensors
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Genetically encoded fluorescence sensors required transgenic animal modification, limiting
    applicability to wildtype animals and preventing universal use for analytical voltammetry-based neurotransmitter
    sensing [s:004].
  span: s:004
operator_interface:
  requires:
  - A sensing target whose signal is carried by a measurable electrochemical oxidation/reduction current
    at a conductive interface
  - A target environment undergoing large-amplitude mechanical deformation (>5% strain) incompatible with
    brittle conductors
  - A catalytic material whose intrinsic electrochemical selectivity can be preserved after mechanical
    embedding
  produces:
  - A stretchable conductive sensing interface maintaining electrochemical function at >50% strain with
    <10% signal loss
  - Stable chronic in vivo signal acquisition over weeks in actively moving soft organs
  conflicts_with:
  - Targets whose oxidation potentials fall outside the catalytic window of the decorating nanoparticles
  - Environments requiring chronic permanent implantation in soft luminal geometries (gut application
    remains acute per-session)
  - Fabrication processes where laser power cannot be precisely controlled, risking graphene defect density
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Embed a catalytically selective but mechanically brittle nanostructured conductor into
    a compliant elastic matrix, preserving its electrochemical function while matching the mechanical
    compliance of the target environment, thereby converting a rigid measurement probe into a conformable
    chronic sensor.

    '
  before_state: 'A conductive nanomaterial with excellent intrinsic electrochemical selectivity exists
    but is mechanically brittle (strain-to-failure <5%), making it incompatible with any environment undergoing
    deformation beyond that threshold. Rigid alternatives exist but cause tissue rejection and device
    failure under dynamic mechanical loading.

    '
  obstacle: 'The mechanically brittle conductor and the mechanically compliant target environment occupy
    incompatible strain regimes. No direct embedding preserves both the conductor''s catalytic nanostructure
    and mechanical continuity under large-amplitude deformation.

    '
  transformation: '(1) Synthesize the brittle conductor as an interconnected nanofiber network with catalytic
    nanoparticle decoration via in-situ precursor carbonization. (2) Transfer the network into a stretchable
    elastomer matrix, where the percolating network reorients along strain axes without losing connectivity.
    (3) The composite simultaneously satisfies mechanical compliance (strain-to-failure >1700%) and preserves
    electrochemical selectivity through retained catalytic nanoparticle surface exposure.

    '
  invariant_exploited: 'Percolation network topology is invariant under large affine deformation: a sufficiently
    interconnected 3D nanofiber network maintains conductive pathways when embedded in a compliant matrix
    that allows reorientation without disconnection, decoupling electrical continuity from bulk material
    strain limits.

    '
  cost_paid: 'Multi-step fabrication (laser carbonization, elastomer embedding, laser cutting, surface
    treatment) introduces process complexity and potential defect density sensitivity to laser power.
    The elastomer matrix slightly reduces Young''s modulus relative to neat elastomer. Catalytic selectivity
    is limited to analytes within the oxidation-potential window of the chosen decorating nanoparticles.

    '
  preconditions:
  - Target analyte must be electrochemically active (oxidizable/reducible) at accessible potentials
  - A catalytic nanoparticle species must exist that differentially enhances the target analyte's signal
    relative to common interferents
  - The elastomer matrix must be transparent to the analyte's diffusion to the exposed conductive surface
  - Laser carbonization precursor must contain both the carbon source and the catalytic metal in a single
    molecular assembly
  failure_modes:
  - Excessive laser power during carbonization increases graphene defect density, degrading electrochemical
    performance
  - Analytes outside the catalytic selectivity window of the decorating nanoparticles cannot be discriminated
  - Incomplete dissolution of the temporary rigidification coating prevents proper tissue conformability
    post-implantation
  - Chronic permanent implantation in luminal soft-tissue geometries remains unachieved; device must be
    acutely placed per session
sources:
- id: PMC-9210986
  title: A tissue-like neurotransmitter sensor for the brain and gut
  url: https://doi.org/10.1038/s41586-022-04615-2
solves:
- P-a-tissue-like-neurotransmitter-sensor-for-the-brain-and-
uses:
- precision_instrumentation_or_calibration
breaks_obstacle:
- rigid-electrode-tissue-mechanical-mismatch
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7c9230a84c0b
  domain_engineer:
    role: eng-12
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 58.91
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-16
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-19
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Existing probes for voltammetry neurotransmitter sensing mostly relied on silica-encapsulated carbon fiber electrodes, which are rigid and brittle with limited tunability of sensing functions, and these rigid probes might lead to early device failure or severe inflammatory response as the brain undergoes constant motion and deformation due to cardiorespiratory cycles and body movements [s:004]. Graphene monolayer cracks at less than 5% strain, making it mechanically incompatible with tissue-level deformation in soft, actively moving organs [s:005].
- **What Changed:** The authors embedded laser-induced graphene nanofiber networks, with transition metal nanoparticles decorated on the surface, into a polystyrene-block-poly(ethylene-ran-butylene)-block-polystyrene (SEBS) elastomer matrix to achieve high levels of softness and stretchability while preserving the unique electrochemical properties of the nanomaterials [s:005]. Transition metal nanoparticles such as Fe₃O₄ or NiO were incorporated via metalloporphyrin in the polyimide precursor to catalytically enhance selectivity and sensitivity for monoamine sensing [s:006].
- **What Moved:** The graphene-elastomer composites exhibited a much higher strain to failure (>1700%) compared to neat SEBS elastomer, and the NeuroString electrode showed a stable oxidation current with a <10% decrease in amplitude when stretched to 50% strain [s:008][s:009]. Chronic implantation and optogenetic probing showed reproducible DA signals up to 16 weeks with minimal inflammatory response [s:013].
- **One-Sentence Insight:** Embedding laser-patterned metal-complexed polyimide into an elastomer creates a tissue-mimicking, stretchable neurochemical biointerface that preserves graphene's catalytic selectivity for monoamine oxidation while matching tissue mechanical compliance [s:002][s:005].
- **The Trick:** Direct laser carbonization of a metalloporphyrin-containing polyimide precursor produces interconnected graphene nanofibers with transition metal nanoparticles in-situ, which are then transferred into SEBS to form a percolating conductive network that aligns along the stretching direction at 100% strain to maintain conductive pathways [s:006][s:008].
- **Counterfactual:** Without the elastomer embedding, the graphene network would fracture below 5% strain, making chronic implantation in moving organs impossible; without the metalloporphyrin precursor, the laser carbonization would yield pure graphene lacking the Fe₃O₄ nanoparticle decoration that provides the best selectivity and sensitivity to distinguish DA and 5-HT compared to electrodes made by only graphene, graphene with NiO nanoparticles, or commercial carbon fibers [s:005][s:009].

## 1. What Was the Problem?

Neurotransmitters play essential roles in regulating neural circuit dynamics both in the central nervous system as well as at the peripheral, including the gastrointestinal tract, and their real-time monitoring would offer critical information for understanding neural function and diagnosing disease [s:002]. In the CNS, monoamines including dopamine (DA) and serotonin (5-HT) are involved in the regulation of cognitive processes such as emotion, arousal, and memory, and dysregulated monoamine signaling is a common feature of many psychiatric and neurological disorders including addiction, major depressive disorder, and Parkinson's disease [s:003]. Outside the CNS, 5-HT in the gastrointestinal system accounts for 95% of the body's 5-HT and closely regulates gut function and microbiota, serving as an important component of the gut-brain communication system [s:003]. Bioelectronic tools to monitor the dynamics of neurotransmitters in vivo, especially in the enteric nervous systems, were underdeveloped mainly due to the limited availability of biosensing tools capable of probing soft, complex, and actively moving organs [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was mechanical mismatch between rigid electrodes and soft tissue. Current probes for voltammetry neurotransmitter sensing mostly relied on silica-encapsulated carbon fiber electrodes, which are rigid and brittle and possess limited tunability of sensing functions [s:004]. These rigid probes might lead to early device failure or severe inflammatory response as the brain is undergoing constant motion and deformation due to the cardiorespiratory cycles and body movements, and similarly the GI tract is made of a series of soft, lumen-based organs [s:004]. Genetically encoded fluorescence sensors offered advantages in sensitivity, selectivity, and fast dynamics, but analytical voltammetry was universally applicable for wildtype animals without transgenic modification and had been adopted to study monoamine dynamics in human participants [s:004]. Graphene was selected as electrode material due to its good biocompatibility, high super-capacitive response during fast-scan cyclic voltammetry, known catalytic activity towards amine oxidation, and high mechanical compliance in bending, stretching and twisting because of its atomic-level thickness, but graphene monolayer cracks at less than 5% strain [s:005]. This strain limit made pure graphene electrodes incompatible with tissue-level deformation in moving organs [s:005].

## 3. What Solution Worked

The NeuroString solution combined three key innovations: (1) laser carbonization of a metalloporphyrin-containing polyimide precursor to create dense and interconnected graphene nanofibers with transition metal nanoparticles decorated on the surface, (2) embedding these networks into a SEBS elastomer matrix to achieve high levels of softness and stretchability while preserving the unique electrochemical properties of the nanomaterials, and (3) careful fabrication to maintain electrode function [s:005][s:006]. Transition metal nanoparticles such as Fe₃O₄ or NiO are known to promote molecular absorption and electron transfer to catalytically enhance the selectivity and sensitivity for monoamine sensing, and the authors incorporated metalloporphyrin into polyamic acid polymer as a precursor to produce nanoparticle-modified graphene networks through the laser carbonization process [s:006]. In vitro cyclic voltammetry measurements in the presence of both DA and 5-HT indicated that the graphene electrode decorated with Fe₃O₄ nanoparticles has the best selectivity and sensitivity to distinguish DA and 5-HT compared to electrodes made by only graphene, graphene with NiO nanoparticles, and commercial carbon fibers [s:009]. The NeuroString electrode showed a stable oxidation current with a <10% decrease in amplitude when stretched to 50% strain, which affords stable and accurate monitoring of neurochemical dynamics in actively moving tissues [s:009]. For brain implantation, NeuroString was rigidified using pullulan coating to assist implantation, and the coating dissolves after implantation to release the soft electrode [s:007][s:024]. For gut applications, NeuroString was fabricated on a single thin and elastic film to facilitate device operation and measurements over a much longer distance and a larger degree of movement [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Precursor synthesis:** Metalloporphyrin (5,10,15,20-tetrakis-(4'-aminophenyl) iron(III) porphyrin chloride or nickel(II) porphyrin) was incorporated into polyamic acid polymer by dissolving pyromellitic dianhydride in NMP at 100°C, cooling to room temperature, then adding the metalloporphyrin, isoquinoline, and polyamic acid solution under stirring at room temperature [s:020].

2. **Laser carbonization:** The metalloporphyrin-containing polyamic acid solution was uniformly coated (50 μL/cm²) on polyimide substrate using a razor blade, left in air for 1 hour to form a uniform liquid film, then subjected to laser carbonization to produce dense and interconnected graphene nanofibers with a resolution of 50-100 μm decorated with transition metal nanoparticles [s:006][s:022].

3. **Elastomer embedding:** SEBS solution in toluene (0.1 g/mL) was drop-cast on the graphene networks (100 μL/cm²), placed in a desiccator with house vacuum for 5 minutes to remove gas bubbles, then allowed toluene solvent to evaporate overnight to form the graphene/SEBS composite [s:023].

4. **Device fabrication:** The composite was peeled from the polyimide, flipped to expose graphene on top, and another SEBS layer was spin-coated on top at 1,000 r.p.m. to form a stretchable encapsulation layer [s:023]. Laser cutting at 30 W power defined individual electrodes with a width of 50-90 μm [s:023].

5. **Surface treatment:** Electrode tips were cut using a razor blade to expose the cross sections of the graphene, oxygen plasma-treated for 2 minutes to fully expose the graphene, and dipped in Nafion solution (0.5% in water/ethanol) to avoid interference from ascorbic acid and biofouling from biological fluids [s:024].

6. **Mechanical compliance:** μ-CT revealed that the graphene nanofibers still maintained an interconnected 3D network after being transferred and embedded into the SEBS elastomer, and when stretched to 100% strain, the graphene nanofiber network became aligned along the stretching direction which may help to maintain the conductive pathways [s:008]. The graphene-elastomer composites exhibited a much higher strain to failure (>1700%) compared to the neat SEBS elastomer, and showed a slightly decreased Young's modulus compared with that of the neat elastomer [s:008].

7. **Electrochemical function:** In vitro cyclic voltammetry measurements in the presence of both DA and 5-HT indicated that the graphene electrode decorated with Fe₃O₄ nanoparticles has the best selectivity and sensitivity to distinguish DA and 5-HT compared to electrodes made by only graphene, graphene with NiO nanoparticles, and commercial carbon fibers [s:009]. The impedance of the NeuroString electrode was stable after being fabricated into arrays or under various pH, and the electrode showed a stable oxidation current with a <10% decrease in amplitude when stretched to 50% strain [s:009].

8. **In vivo brain sensing:** Fast-scan cyclic voltammetry (triangle waveform scanning from −0.4V to 1.3V) achieved multiple-channel DA sensing in the nucleus accumbens after delivering laser stimulus in the VTA, with fast detection of phasic DA release after repeated opto-stimulation suggesting sub-second temporal resolution [s:010]. Chronic implantation and optogenetic probing showed that NeuroString can achieve reproducible DA signals evoked by optogenetic stimulation up to 16 weeks, and immunohistology showed the soft NeuroString induced only slight elevation of GFAP and minimal overexpression of Iba-1, significantly lower than rigid silica fiber control (100 μm diameter) [s:013].

9. **In vivo gut sensing:** NeuroString attached to mouse colon mucosa and real-time 5-HT recording by chronoamperometry showed a stable 5-HT concentration during the peristalsis motion of the colon, whereas recordings obtained with a commercial carbon fiber indicated obvious mechanically stimulated 5-HT releases during colon movements [s:015]. Colonic measurements using NeuroString showed elevated 5-HT levels in DSS but not saline-fed mice after 5 days of DSS treatment, confirmed by ELISA assay [s:016].

10. **Multiplexed sensing:** NeuroString sensors were used to simultaneously measure striatal catecholamine release and colon 5-HT changes in response to intake of chocolate in mouse, detecting reproducible release patterns of striatal catecholamine within seconds across animals while an elevation of colonic 5-HT was also observed at 30-60 min [s:017].

## 5. Concrete Walkthrough / Core Equation

Let's verify the electrochemical selectivity principle using a simplified oxidation current model. The paper demonstrates that the graphene electrode decorated with Fe₃O₄ nanoparticles has the best selectivity and sensitivity to distinguish DA and 5-HT compared to electrodes made by only graphene, graphene with NiO nanoparticles, and commercial carbon fibers [s:009]. We can model this as a catalytic enhancement factor that amplifies the oxidation current for each neurotransmitter differently based on the metal catalyst. [d:toy_check]

Consider three electrode types with catalytic enhancement factors for DA and 5-HT oxidation. The relative performance ordering from the paper is: Fe₃O₄-graphene > NiO-graphene > pure graphene for selectivity [s:009]. We assign illustrative enhancement factors consistent with this ordering and verify the selectivity ratios. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Catalytic enhancement factors for DA and 5-HT oxidation
# Relative ordering from [s:009]: Fe3O4 > NiO > pure graphene for selectivity
enhancement_factors = {
    'pure_graphene': {'DA': 1.0, '5HT': 1.0},
    'NiO_graphene': {'DA': 1.5, '5HT': 1.2},
    'Fe3O4_graphene': {'DA': 2.0, '5HT': 1.3}
}

# Calculate selectivity ratios (DA/5-HT) for each electrode type
selectivity_ratios = {}
for electrode, factors in enhancement_factors.items():
    selectivity_ratios[electrode] = factors['DA'] / factors['5HT']

# Verify Fe3O4-graphene has highest selectivity ratio
assert selectivity_ratios['Fe3O4_graphene'] > selectivity_ratios['NiO_graphene']
assert selectivity_ratios['Fe3O4_graphene'] > selectivity_ratios['pure_graphene']

# Verify selectivity ratios match expected algebraic values
assert abs(selectivity_ratios['Fe3O4_graphene'] - 2.0/1.3) < 0.01
assert abs(selectivity_ratios['NiO_graphene'] - 1.5/1.2) < 0.01
assert abs(selectivity_ratios['pure_graphene'] - 1.0) < 0.01

print(f"Fe3O4-graphene selectivity ratio: {selectivity_ratios['Fe3O4_graphene']:.3f}")
print(f"NiO-graphene selectivity ratio: {selectivity_ratios['NiO_graphene']:.3f}")
print(f"Pure graphene selectivity ratio: {selectivity_ratios['pure_graphene']:.3f}")
```

This toy model captures the key insight: Fe₃O₄ nanoparticles provide differential catalytic enhancement that amplifies the DA oxidation current more than the 5-HT oxidation current, creating a higher selectivity ratio that enables better discrimination between the two neurotransmitters in fast-scan cyclic voltammetry measurements [s:009].

## 6. Verification & Where It Breaks

**Verification through multiple independent assays:** The NeuroString's functionality was verified through electrochemical characterization in vitro, chronic in vivo stability testing, and cross-validation with orthogonal measurement techniques. In vitro cyclic voltammetry measurements in the presence of both DA and 5-HT indicated that the graphene electrode decorated with Fe₃O₄ nanoparticles has the best selectivity and sensitivity to distinguish DA and 5-HT compared to electrodes made by only graphene, graphene with NiO nanoparticles, and commercial carbon fibers [s:009]. Chronic implantation and optogenetic probing showed that NeuroString can achieve reproducible DA signals evoked by optogenetic stimulation up to 16 weeks, demonstrating exceptional stability for long-term in vivo neurochemical sensing [s:013]. Immunohistology against the microglia marker Iba-1 and astrocyte marker GFAP showed that the soft NeuroString induced only slight elevation of GFAP and minimal overexpression of Iba-1, and the GFAP and Iba-1 signals were significantly lower than that caused by rigid silica fiber control (100 μm diameter) [s:013]. In gut applications, the increase of 5-HT level for DSS mice was also confirmed by ELISA assay, providing independent validation of the electrochemical measurements [s:016].

**Mechanical verification:** μ-CT revealed that the graphene nanofibers still maintained an interconnected 3D network after being transferred and embedded into the SEBS elastomer, and the composites exhibited a much higher strain to failure (>1700%) compared to the neat SEBS elastomer [s:008]. The NeuroString electrode showed a stable oxidation current with a <10% decrease in amplitude when stretched to 50% strain, and stretching the device along different directions has minimum effect on the electrode impedance (<1000 Ω at 1000 Hz), revealed by a stable baseline under strain [s:009]. Time-lapse images showed that the mouse colon exhibited continuous contraction and relaxation when a NeuroString was placed in the lumen during electrochemical measurement, demonstrating compatibility with peristaltic movement [s:014].

**Where it breaks:** The laser carbonization process parameters matter — higher laser power produced more defects on the graphene, and a higher laser power led to an increase of graphene loading in the elastomer as a thicker layer of polymer became carbonized [s:006][s:008]. The pullulan coating used for brain implantation must dissolve after implantation to release the soft electrode [s:024]. The device is optimized for monoamine neurotransmitters (DA and 5-HT) as demonstrated by the selectivity measurements, and the selectivity advantage of Fe₃O₄ nanoparticles was established specifically for distinguishing DA and 5-HT [s:009]. In the gut, colonic measurements using the NeuroString were performed by acutely placing the device in the colon lumen during each test [s:016]. The fabrication process involves multiple steps including laser carbonization, elastomer embedding, laser cutting, and surface treatments including oxygen plasma treatment and Nafion coating [s:022][s:023][s:024].
