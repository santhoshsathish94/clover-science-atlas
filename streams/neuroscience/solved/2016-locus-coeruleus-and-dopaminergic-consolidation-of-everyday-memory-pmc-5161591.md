---
schema_version: '2.1'
id: PMC-5161591
kind: solved_problem
title: Locus coeruleus and dopaminergic consolidation of everyday memory
year: 2016
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 469b45adab988858aa0fc54c71de76982fee7a639d47062766f6124ecee4a339
raw_observation:
  what_was_getting_in_the_way: The field assumed that novelty-enhanced memory consolidation was driven
    exclusively by dopamine from VTA-TH+ neurons projecting to the hippocampus, yet anatomical tracing
    revealed only a paucity of such VTA-TH+ projections to the dorsal hippocampus, while the locus coeruleus
    showed overwhelmingly larger dopaminergic axonal coverage in the same region [s:009].
  what_changed: The authors systematically redirected attention from VTA to LC by combining Cre-dependent
    optogenetics targeting TH+ neurons in both nuclei, axonal tracing, extracellular unit recording during
    novelty exploration, and selective pharmacological blockade of D1/D5 versus β-adrenoceptor pathways
    in the hippocampus [s:007], [s:009], [s:013].
  what_moved: Optogenetic activation of LC-TH+ neurons (25 Hz burst, 5 min) produced 52.2% correct digging
    at 24 h post-encoding — a level of memory retention otherwise unobserved without stimulation — and
    this enhancement was blocked by intrahippocampal D1/D5 antagonist SCH23390 but not by β-adrenoceptor
    antagonist propranolol, while VTA activation produced no significant effect [s:012], [s:013].
one_sentence_insight: LC-TH+ neurons, not VTA-TH+ neurons, are the primary dopaminergic source mediating
  post-encoding novelty-driven memory enhancement in the hippocampus via D1/D5 receptors [s:002], [s:013].
the_trick: The authors used Cre-dependent optogenetics in TH-Cre mice to selectively stimulate TH+ neurons
  in either LC or VTA, then tested whether memory retention at 24 h was rescued, and simultaneously blocked
  receptor subtypes in the hippocampus to identify which dopamine receptor pathway was necessary — a clean
  double-dissociation between nucleus and receptor [s:011], [s:013]. By combining anatomical tracing,
  physiological recording, causal optogenetic manipulation, and pharmacological receptor blockade, they
  isolated both the source nucleus and the receptor mechanism in a single experimental framework.
counterfactual: Had the authors stopped at the VTA hypothesis, they would have missed the dominant anatomical
  and functional role of LC-TH+ projections, and the pharmacological blockade experiments would have attributed
  novelty effects to noradrenergic signaling rather than discovering a dopaminergic mechanism originating
  from LC terminals [s:019], [s:013].
enabling_conditions:
- Cre-dependent optogenetics in TH-Cre mice enabling cell-type-specific stimulation of TH+ neurons in
  distinct nuclei
- Cre-dependent anterograde and retrograde axonal tracing to map projection density from LC versus VTA
  to dorsal hippocampus
- Selective pharmacological blockade of D1/D5 receptors (SCH23390) versus β-adrenoceptors (propranolol)
  in the dorsal hippocampus
- Extracellular unit recording in awake mice during novelty exploration to compare firing-rate modulation
  of LC-TH+ versus VTA-TH+ neurons
- Ex vivo slice electrophysiology to measure CA3-to-CA1 EPSC potentiation and theta-burst LTP augmentation
  under optogenetic LC-TH+ activation
problem_structure:
  objects: Two neuromodulatory nuclei (LC and VTA) containing TH+ neurons that project to the dorsal hippocampus;
    hippocampal CA3-CA1 synapses; D1/D5 and α/β-adrenoceptor populations on hippocampal neurons; a behavioral
    memory task with 23 sandwell locations changing daily.
  unknown: Which nucleus (LC vs VTA) is the primary dopaminergic source for novelty-driven memory consolidation
    in the hippocampus, and which receptor pathway (D1/D5 dopaminergic vs noradrenergic) mediates the
    synaptic potentiation underlying memory persistence.
  constraints: TH+ neurons in LC are classically noradrenergic, creating a receptor-mechanism ambiguity;
    optogenetic inhibition of LC-TH+ neurons is confounded by firing rebound when inhibitory light is
    turned off [s:017]; only male mice were tested; the stimulation protocol (25 Hz, 5 min) may not capture
    full temporal dynamics of natural LC activation [s:011], [s:021].
  objective: Identify the causal source nucleus and receptor subtype responsible for post-encoding novelty-driven
    enhancement of everyday memory consolidation, demonstrated through optogenetic rescue of memory decay
    and pharmacological dissociation of receptor mechanisms.
  regime: In vivo mouse hippocampal circuitry at the 24-hour post-encoding consolidation window, with
    weak memory encoding producing substantial decay absent novelty or stimulation; ex vivo CA3-CA1 slice
    electrophysiology measuring EPSC potentiation and theta-burst LTP over approximately 30–45 minutes.
  invariants: The dopaminergic identity of LC-TH+ axons is confirmed by co-localization of eYFP, TH, and
    the noradrenergic transporter NET [s:009]; D1/D5 receptor dependence of memory enhancement and synaptic
    potentiation holds across behavioral, slice-level, and LTP-augmentation assays; VTA-TH+ activation
    consistently produces no significant memory enhancement regardless of stimulation protocol.
failed_attempts:
- approach: Pharmacological studies of dopamine-dependent enhancement of memory persistence without cell-type-specific
    source identification
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Pharmacological blockade of dopamine receptors in the hippocampus could demonstrate that
    dopamine was necessary for memory enhancement, but could not identify which nucleus released the dopamine,
    leaving the source ambiguous [s:003].
  span: s:003
- approach: Subiculum-accumbens-pallidal-VTA-CA1 pathway model proposed by Lisman and Grace
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The proposed pathway pointed toward VTA as the dopaminergic source, but this model had
    never been tested with cell-type-specific causal manipulations in TH+ neurons, and anatomical tracing
    later revealed a paucity of VTA-TH+ projections to the dorsal hippocampus [s:019], [s:009].
  span: s:019
- approach: Assuming noradrenergic receptor mechanism for LC-mediated novelty effects based on LC's classical
    transmitter identity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Because LC-TH+ neurons are classically noradrenergic, prior work attributed any LC-driven
    hippocampal effects to noradrenergic signaling, but selective pharmacological blockade revealed that
    memory enhancement was sensitive to D1/D5 antagonists and resistant to β-adrenoceptor antagonists,
    pointing to a dopaminergic rather than noradrenergic mechanism [s:013], [s:019].
  span: s:013
- approach: Optogenetic inhibition of LC-TH+ neurons during behavioral novelty testing
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: LC-TH+ neurons displayed a substantial rebound of firing when inhibitory light was turned
    off, which would likely overcome the earlier period of quiescence, making it impossible to cleanly
    suppress LC activity during the critical behavioral window [s:017].
  span: s:017
operator_interface:
  requires:
  - A shared molecular or phenotypic marker (e.g., a specific transporter or enzyme) that is expressed
    across multiple anatomically or functionally distinct source populations, creating a confound where
    prior work has attributed an effect to one population by default
  - At least two candidate source populations that share the marker but differ in projection territory,
    functional response magnitude, or downstream receptor profile
  - A selective genetic tool (e.g., Cre-dependent construct) that can target the shared marker independently
    in each candidate source population
  - A downstream readout sensitive to the effector molecule released by the true source, plus pharmacological
    tools that can dissociate candidate effector pathways at the target site
  produces:
  - Causal identification of which source population among marker-sharing candidates drives the observed
    effect, with double-dissociation between source-specific manipulation and receptor-specific blockade
    at the target
  - Quantitative attribution of effect magnitude to the identified source, separable from other marker-sharing
    sources
  conflicts_with:
  - When all candidate source populations project equally to the target and respond identically to the
    stimulus, source-specific manipulation cannot dissociate their contributions
  - When the effector molecule is released by multiple sources converging on the same receptor, receptor
    blockade at the target cannot distinguish which source released it
  - When the shared marker is not expressed in one candidate source under the experimental conditions,
    genetic targeting becomes non-selective and the double-dissociation collapses
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'When multiple anatomically distinct source populations share a molecular marker previously
    used to attribute a downstream effect to one default population, deploy marker-selective causal perturbation
    independently in each candidate source, combined with receptor-level pharmacological dissociation
    at the shared target, to identify which source actually drives the effect and through which effector
    pathway.

    '
  before_state: 'A downstream effect (e.g., synaptic potentiation, behavioral enhancement) is observed
    at a target site. Prior work has attributed this effect to one candidate source population (Population
    A) based on the shared molecular marker and prior association, without cell-type-specific causal testing.
    Other candidate populations (Population B, C, …) that also express the same marker and project to
    the same target have been implicitly excluded but never causally tested.

    '
  obstacle: 'The shared molecular marker creates a false attribution: the default population (A) is assumed
    to be the sole or dominant source, but anatomical tracing may reveal that a non-default population
    (B) actually dominates projection territory to the target. Pharmacological blockade at the target
    cannot distinguish which source released the effector, and the assumed effector pathway (e.g., one
    receptor type) may be wrong—the true effector may act through a different receptor despite originating
    from a population classically associated with the wrong one.

    '
  transformation: '(1) Use a marker-selective genetic tool (e.g., Cre-dependent optogenetics in marker-expressing
    animals) to independently activate or manipulate each candidate source population and measure the
    downstream effect. (2) Trace axonal projections from each candidate source to the target to quantify
    relative innervation. (3) Record population-specific activity during the natural eliciting stimulus
    to compare response magnitude. (4) Apply receptor-subtype-selective pharmacological antagonists at
    the target site to dissociate which effector pathway mediates the effect produced by the identified
    source. The conjunction of source-specific causal manipulation and target-site receptor dissociation
    yields a double-dissociation that reassigns causation from the default to the true source and corrects
    the effector pathway.

    '
  invariant_exploited: 'The invariant is the shared molecular marker itself: it is the only handle available
    for targeting all candidate sources, but its shared expression is precisely what creates the misattribution.
    By exploiting the marker for selective manipulation in each source independently (via anatomical targeting
    of the genetic construct), the operator converts a confound (shared marker) into a controlled variable
    (marker-selective perturbation per source). The double-dissociation between source identity and receptor
    identity is the structural invariant that breaks the prior false attribution.

    '
  cost_paid: 'Requires transgenic animals expressing the marker-conditional genetic tool, stereotaxic
    or equivalent targeting of each candidate source, ex vivo electrophysiology or equivalent high-resolution
    synaptic readout, and pharmacological dissection at the target site—substantially more experimental
    infrastructure than pharmacological blockade alone. Additionally, the operator may fail if the true
    source population exhibits compensatory rebound during inhibition (as observed with LC neurons showing
    firing rebound after optogenetic silencing), limiting the ability to perform loss-of-function tests.

    '
  preconditions:
  - At least two anatomically distinct source populations express the same molecular marker and project
    to a common target
  - A genetic tool exists that allows selective manipulation of marker-expressing neurons within each
    source population independently
  - The downstream effect is measurable with sufficient temporal and spatial resolution to attribute it
    to source-specific manipulation
  - Distinct pharmacological antagonists exist for the candidate effector receptor pathways at the target
    site
  failure_modes:
  - If all candidate sources project equally and respond identically, source-specific manipulation yields
    no differential effect and the double-dissociation cannot be established
  - If the effector molecule is co-released by multiple sources onto the same receptor, receptor blockade
    at the target cannot disambiguate which source is responsible, collapsing the source-attribution half
    of the dissociation
  - If the true source population exhibits activity rebound upon inhibition (e.g., post-inhibitory firing
    rebound), loss-of-function manipulation fails to suppress the effect, leaving only gain-of-function
    evidence which is weaker
  - If the marker is dynamically regulated (up- or down-regulated) by the experimental manipulation itself,
    the genetic tool's selectivity is compromised during the critical window
sources:
- id: PMC-5161591
  title: Locus coeruleus and dopaminergic consolidation of everyday memory
  url: https://doi.org/10.1038/nature19325
solves:
- P-locus-coeruleus-and-dopaminergic-consolidation-of-everyd
uses:
- targeted_molecular_or_genetic_perturbation
breaks_obstacle:
- misattributed-source-despite-shared-marker
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2a399b2c74ec
  domain_engineer:
    role: eng-15
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 58.99
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-10
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The prevailing model assumed that novelty-enhanced memory consolidation was driven exclusively by dopamine released from tyrosine hydroxylase-expressing (TH+) neurons in the ventral tegmental area (VTA) projecting to the hippocampus, yet anatomical tract tracing revealed only a paucity of such VTA-TH+ projections to the dorsal hippocampus, while the locus coeruleus (LC) showed overwhelmingly larger dopaminergic axonal coverage in the same region [s:009].
- **What Changed:** The authors systematically redirected attention from VTA to LC by combining Cre-dependent optogenetics targeting TH+ neurons in both nuclei, anterograde/retrograde axonal tracing, extracellular unit recording during novelty exploration, and selective pharmacological blockade of D1/D5 versus β-adrenoceptor pathways in the hippocampus [s:007], [s:009], [s:013].
- **What Moved:** Optogenetic activation of LC-TH+ neurons (25 Hz burst, 5 min) produced 52.2% correct digging at 24 h post-encoding — a level of memory retention otherwise unobserved without stimulation — and this enhancement was blocked by intrahippocampal D1/D5 antagonist SCH23390 but not by β-adrenoceptor antagonist propranolol, while VTA activation produced no significant effect [s:012], [s:013].
- **One-Sentence Insight:** LC-TH+ neurons, not VTA-TH+ neurons, are the primary dopaminergic source mediating post-encoding novelty-driven memory enhancement in the hippocampus, acting through D1/D5 receptors rather than adrenoceptors [s:002], [s:013].
- **The Trick:** The authors used Cre-dependent optogenetics in TH-Cre mice to selectively stimulate TH+ neurons in either LC or VTA, then tested whether memory retention at 24 h was rescued, and simultaneously blocked receptor subtypes in the hippocampus to identify which dopamine receptor pathway was necessary — a clean double-dissociation between nucleus and receptor [s:011], [s:013].
- **Counterfactual:** Had the authors stopped at the VTA hypothesis, they would have missed the dominant anatomical and functional role of LC-TH+ projections, and the pharmacological blockade experiments would have attributed novelty effects to noradrenergic signaling rather than discovering a dopaminergic mechanism originating from LC terminals [s:019], [s:013].

## 1. What Was the Problem?

Memory for everyday events is rapidly forgotten within a day unless something novel or categorically relevant occurs shortly before or after encoding, a phenomenon observed in both humans and animals [s:003]. The authors used a mouse "everyday memory" task in which animals search for food reward in one of 23 possible sandwell locations that change daily, achieving stable choice performance around 80% across weeks of testing [s:005]. When reward availability was low during encoding, memory decayed substantially within 24 hours, but environmental novelty introduced shortly after encoding rescued this decay [s:006]. The central question was which neuromodulatory neurons detect environmental novelty and trigger the intracellular signal-transduction cascades in hippocampal neurons responsible for initial consolidation of these everyday memories [s:019]. Prior work had pointed toward a subiculum-accumbens-pallidal-VTA-CA1 pathway proposed by Lisman and Grace, supported by both animal and human studies, but this model had never been tested with cell-type-specific causal manipulations in TH+ neurons [s:019]. The problem was compounded by the fact that pharmacological studies of dopamine-dependent enhancement of memory persistence could not identify the neuronal source of the dopamine involved [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The field had long assumed VTA-TH+ neurons were the critical source of novelty-associated dopamine in the hippocampus, based on the known role of the SN/VTA system in processing unexpected reward in striatal and hippocampal tasks [s:020]. However, previous retrograde tracing and immunohistochemical work in rats had estimated that only a subset of VTA afferents to the hippocampus are dopaminergic, and the authors' own Cre-dependent anterograde tracing in mice confirmed a paucity of VTA-TH+ projections to the dorsal hippocampus, in stark contrast to the overwhelmingly larger projection from LC-TH+ neurons [s:009]. Electrophysiological recordings in awake mice revealed that while 12 out of 15 VTA-TH+ neurons showed increased firing during novelty, all 10 LC-TH+ neurons did so, and the firing rate modulation was quantitatively larger for LC-TH+ neurons [s:007]. Pharmacological blockade of VTA with lidocaine during novelty exploration had no effect on memory enhancement, while the α2-adrenoceptor agonist clonidine, which decreases LC neuronal activity, prevented the novelty effect [s:018], [s:019]. The bottleneck was therefore twofold: the wrong nucleus had been targeted by prior studies, and the receptor mechanism had been assumed to be noradrenergic rather than dopaminergic [s:013], [s:019].

## 3. What Solution Worked

The authors deployed a multi-pronged experimental strategy combining optogenetic activation of TH+ neurons in LC versus VTA, Cre-dependent anterograde and retrograde axonal tracing, extracellular unit recording during novelty exploration, and selective pharmacological receptor blockade in the dorsal hippocampus [s:011], [s:009], [s:007], [s:013]. Optogenetic burst stimulation of LC-TH+ neurons at 25 Hz for 5 minutes, delivered in the home cage 30 minutes after weak memory encoding, produced striking persistence of memory over 24 hours — 52.2% correct digging — whereas the same stimulation of VTA-TH+ neurons produced only a non-significant trend that did not differ from controls [s:012]. The memory enhancement from LC activation was blocked by intrahippocampal infusion of the D1/D5 receptor antagonist SCH23390 but was unaffected by the β-adrenoceptor antagonist propranolol, revealing a dopaminergic rather than noradrenergic mechanism [s:013]. Ex vivo electrophysiology confirmed that optogenetic activation of hippocampal LC-TH+ axons potentiated CA3-to-CA1 excitatory postsynaptic currents by 55% over approximately 30 minutes, an effect blocked by D1/D5 antagonists but resistant to α- and β-adrenoceptor antagonists [s:015]. Theta-burst LTP at CA3-CA1 synapses increased from 29% to 59% when combined with LC-TH+ optogenetic activation, and this augmentation was again blocked by SCH23390 [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. The authors first confirmed in 120 mice that environmental novelty enhances memory retention in the everyday memory task, and that this enhancement is blocked by intrahippocampal D1/D5 receptor antagonist SCH23390 but not by β-adrenoceptor antagonist propranolol, establishing a dopaminergic mechanism in the hippocampus [s:005], [s:006].
2. Cre-dependent AAV carrying ChR2-eYFP was injected into VTA or LC of TH-Cre mice, and extracellular recordings from identified TH+ neurons during novelty exploration showed that LC-TH+ neurons (10/10) fired more during novelty than VTA-TH+ neurons (12/15), with quantitatively larger firing rate modulation [s:007].
3. Anterograde tracing with Cre-dependent eYFP virus revealed that LC-TH+ neurons project substantially to the dorsal hippocampus, while VTA-TH+ neurons show a paucity of such projections, with co-localization of eYFP, TH, and the noradrenergic transporter NET confirming LC origin of hippocampal TH+ axons [s:009].
4. Optogenetic 25 Hz burst stimulation of LC-TH+ neurons for 5 minutes in the home cage after weak encoding produced 52.2% correct digging at 24 hours, a level of retention not seen without stimulation, while VTA stimulation had no significant effect [s:012].
5. Intrahippocampal microinfusion of SCH23390 (D1/D5 antagonist) blocked the LC-activation memory enhancement, while propranolol (β-adrenoceptor antagonist) did not, indicating that LC-TH+ neurons act through dopaminergic D1/D5 receptors in the hippocampus, possibly via co-release of dopamine [s:013].
6. Ex vivo slice electrophysiology showed that three trains of burst optogenetic stimulation of hippocampal LC-TH+ axons increased CA3-to-CA1 EPSCs by 55% over approximately 30 minutes, an effect blocked by D1/D5 antagonists but unaffected by prazosin and propranolol [s:015].
7. Theta-burst LTP at CA3-CA1 synapses was potentiated from 29% to 59% by combining LTP induction with LC-TH+ optogenetic activation, and this potentiation was blocked by SCH23390, confirming a dopaminergic mechanism for synaptic enhancement [s:016].
8. Pharmacological inactivation of VTA with lidocaine during novelty exploration had no effect on memory enhancement, while systemic clonidine (which reduces LC activity) prevented the novelty effect, providing causal evidence that LC, not VTA, mediates novelty-driven consolidation [s:018], [s:019].

## 5. Concrete Walkthrough / Core Equation

The key quantitative finding is the potentiation of LTP at CA3-CA1 synapses when LC-TH+ optogenetic activation is combined with theta-burst stimulation. Without LC activation, theta-burst stimulation alone induced LTP of 29% at 45 minutes. With LC-TH+ activation, LTP increased to 59%. The D1/D5 antagonist SCH23390 blocked this augmentation [s:016]. We can model this as a multiplicative potentiation factor: the ratio of combined LTP to LTP-alone gives the augmentation factor attributable to dopaminergic modulation. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# LTP magnitudes from [s:016]
ltp_alone = 29.0       # percent, theta-burst alone
ltp_with_lc = 59.0     # percent, theta-burst + LC-TH+ optogenetic activation

# Augmentation factor: how much LC activation boosts LTP
augmentation_factor = ltp_with_lc / ltp_alone
assert np.isclose(augmentation_factor, 59.0 / 29.0, atol=0.01), \
    f"Augmentation factor should be ~{59.0/29.0:.4f}, got {augmentation_factor}"

# Absolute increase in LTP magnitude
ltp_increase = ltp_with_lc - ltp_alone
assert np.isclose(ltp_increase, 30.0, atol=0.01), \
    f"LTP increase should be 30.0 percentage points, got {ltp_increase}"

# Verify the blocked condition: SCH23390 should reduce back toward baseline
# (paper states SCH blocks augmentation, so potentiation is D1/D5-dependent)
sch_blocked_ltp = ltp_alone  # augmentation removed
assert sch_blocked_ltp < ltp_with_lc, \
    "SCH-blocked LTP must be less than LC-augmented LTP"

print(f"Augmentation factor: {augmentation_factor:.4f}")
print(f"Absolute LTP increase: {ltp_increase:.1f} percentage points")
print("All checks passed.")
```

## 6. Verification & Where It Breaks

The study's conclusions rest on several converging lines of evidence: anatomical tracing showing LC dominance in hippocampal TH+ innervation [s:009], physiological recordings showing stronger novelty responses in LC-TH+ neurons [s:007], causal optogenetic manipulation demonstrating LC-specific memory enhancement [s:012], pharmacological dissociation between D1/D5 and adrenoceptor mechanisms [s:013], and ex vivo synaptic potentiation consistent with dopaminergic modulation [s:015], [s:016]. However, the authors acknowledge a paradox: LC-TH+ neurons are classically noradrenergic, yet the memory enhancement and synaptic potentiation are sensitive to D1/D5 receptor blockade and resistant to adrenoceptor blockade, raising the possibility of either heterodimerization between noradrenergic and dopaminergic receptors or co-release of dopamine from LC-TH+ axons in the hippocampus [s:013]. The authors were unable to use optogenetic inhibition of LC-TH+ neurons during the behavioral novelty test because these neurons displayed a substantial rebound of firing when the inhibitory light was turned off, which would likely overcome the earlier period of quiescence [s:017]. The study used only male mice, and the optogenetic stimulation protocol (25 Hz, 5 minutes) was chosen based on within-burst firing data but may not capture the full temporal dynamics of natural LC activation [s:011], [s:021]. The distinction between environmental novelty and reward expectancy remains important: VTA-TH+ activation was without functional effect post-encoding, suggesting these two signals engage distinct neuromodulatory systems [s:020].
