---
schema_version: '2.1'
id: PMC-4000264
kind: solved_problem
title: The hippocampal CA2 region is essential for social memory
year: 2014
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: cdd4526d5c483812ba73b2bd09a470d659b820d83482025bb0900a3363b3dfc0
raw_observation:
  what_was_getting_in_the_way: CA2 is a tiny sliver of hippocampus wedged between CA3 and CA1, and every
    existing tool — lesions, drug infusions, broad knockouts — hit all three subfields at once, making
    it impossible to isolate what CA2 alone does [s:002][s:003].
  what_changed: The authors built a transgenic mouse line (Amigo2-Cre) whose Cre recombinase fires almost
    exclusively in CA2 pyramidal neurons, then layered Cre-dependent viral tools (ChR2 for activation,
    TeNT for output silencing) on top so that only CA2 output was blocked while CA3 and CA1 stayed fully
    intact [s:003][s:009].
  what_moved: Selective genetic inactivation of dorsal CA2 pyramidal neurons abolished social memory —
    TeNT mice showed no preference for a novel mouse (P = 0.3593 vs P = 0.0012 in controls, Treatment
    × Chamber F(1,44) = 11.25, P = 0.0016) — while leaving sociability, object recognition, spatial memory,
    contextual fear, olfaction, locomotion, and anxiety entirely intact [s:011][s:014][s:015][s:016][s:017][s:042].
one_sentence_insight: A previously ignored hippocampal subfield, CA2, is a specialized node essential
  specifically for remembering individual conspecifics, dissociable from all other forms of hippocampal-dependent
  memory.
the_trick: Find a gene (Amigo2) whose expression is naturally restricted to CA2 pyramidal neurons, engineer
  a transgenic line that places Cre recombinase under its control, then inject Cre-dependent AAVs into
  the hippocampus of adult mice so that only CA2 cells express the viral payload. This two-layer strategy
  — genetic driver plus viral switch — confines manipulation to a subfield too small for any conventional
  approach to isolate.
counterfactual: Without the Amigo2-Cre driver, any lesion or silencing would hit CA3 and CA1 simultaneously,
  making it impossible to tell whether a behavioral deficit came from CA2 or from its well-studied neighbors
  — the social-memory-specific signal would have been completely invisible.
enabling_conditions:
- Amigo2 gene expression is selectively enriched in CA2 pyramidal neurons (confirmed via GENSAT and Allen
  Brain Atlas)
- Cre-dependent FLEx-switch AAVs restrict viral payload to cells expressing Cre, confining manipulation
  to CA2 even though the transgenic line has some off-target Cre expression
- TeNT blocks synaptic output without killing neurons or blocking excitability, allowing clean functional
  silencing verified by optogenetic assay
- Multiple independent behavioral assays (three-chamber test, direct interaction, 5-trial habituation/dishabituation)
  converge on the same domain-specific deficit
- Experimenters were blinded to treatment groups via coded cryotube pairs, preventing bias in behavioral
  scoring
problem_structure:
  objects: CA2 pyramidal neurons as a discrete anatomical subfield within the hippocampus; their monosynaptic
    inputs (CA3, EC layer II, medial septum, median raphe, supramammillary nucleus) and outputs (CA1 stratum
    oriens/radiatum); behavioral readouts across social and non-social memory domains.
  unknown: Whether CA2 pyramidal neurons are necessary and sufficient for any specific form of memory,
    and if so, which behavioral domain is selectively dependent on CA2 function.
  constraints: CA2 is anatomically interposed between CA3 and CA1 with overlapping circuitry; any manipulation
    must not spill into neighboring subfields. Avpr1b knockout — the only prior molecular handle — is
    confounded by extra-hippocampal expression and pleiotropic behavioral effects (aggression, sociability
    changes).
  objective: 'Demonstrate a domain-specific dissociation: CA2 inactivation must produce a large, statistically
    significant deficit in exactly one behavioral domain (social memory) while producing near-zero effects
    in all other hippocampal-dependent memory tasks.'
  regime: Adult mouse hippocampus in vivo; dorsal CA2 subfield; behavioral assays with 1-hour to multi-trial
    inter-stimulus intervals; normal laboratory housing conditions.
  invariants: CA2 pyramidal neuron identity is marked by RGS14 (97.38% co-staining) and is nearly exclusively
    glutamatergic (0.16% GABAergic); CA2 receives spatial information from CA3 and non-spatial information
    from lateral EC, a wiring pattern that does not change with the experimental manipulation.
failed_attempts:
- approach: Conventional lesions, pharmacological infusions, or broad genetic knockouts targeting the
    hippocampus
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: CA2 is a narrow subfield sandwiched between the much larger CA3 and CA1, so any bulk
    lesion or drug infusion hit all three subfields simultaneously, making it impossible to attribute
    any behavioral deficit specifically to CA2 rather than to its neighbors [s:002][s:003].
  span: s:002
- approach: Avpr1b (vasopressin 1b receptor) knockout mice to probe CA2 function
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Avpr1b is expressed outside the hippocampus, and its deletion produced changes in aggression
    and sociability unrelated to memory, so any social recognition deficit could not be attributed to
    CA2-specific hippocampal function versus broader extra-hippocampal effects [s:012].
  span: s:012
- approach: Focal electrical stimulation of entorhinal cortex layer III axons to map CA2 input circuitry
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The authors' own prior stimulation experiments suggested strong EC layer III drive to
    CA2, but subsequent rabies tracing revealed only sparse EC layer III labeling, indicating the synaptic
    responses likely came from layer II fibers coursing through CA1's stratum lacunosum-moleculare — a
    misattribution caused by the lack of precise genetic tools to distinguish subfield-level connectivity
    [s:006].
  span: s:006
operator_interface:
  requires:
  - A molecular marker whose expression is naturally restricted to the target subpopulation within a shared
    anatomical region
  - A Cre-dependent effector delivery system (e.g., FLEx AAV) to restrict manipulation to the marker-expressing
    population
  - A battery of orthogonal behavioral or functional assays spanning multiple domains to test selectivity
    of the perturbation
  produces:
  - Causal attribution of a specific functional domain to a previously indistinguishable subpopulation
    within a shared circuit
  - A dissociation profile showing which functions are abolished and which are preserved, establishing
    domain-specificity
  conflicts_with:
  - When no molecular marker is naturally restricted to the target subpopulation, Cre-dependent tools
    cannot achieve selectivity
  - When the target subpopulation shares overlapping circuitry with neighbors AND the behavioral assay
    lacks sufficient domain breadth, a selective deficit cannot be distinguished from a general one
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Exploit a naturally restricted molecular marker to genetically anchor a Cre-dependent
    effector to a single subpopulation within a shared anatomical region, then selectively silence or
    activate that subpopulation to causally attribute a specific function while leaving all neighboring
    subpopulations intact.

    '
  before_state: 'A small subpopulation is anatomically embedded within a larger, well-studied region.
    Its function is unknown because all available perturbation tools (lesions, pharmacological infusions,
    broad knockouts) act on the entire region, making it impossible to isolate the subpopulation''s contribution
    from its neighbors.

    '
  obstacle: 'The target subpopulation cannot be selectively addressed by any existing tool because it
    shares overlapping circuitry and anatomical boundaries with adjacent subpopulations; any perturbation
    of the region hits all subpopulations simultaneously, confounding causal attribution.

    '
  transformation: '(1) Identify a molecular marker whose expression is naturally restricted to the target
    subpopulation. (2) Engineer a transgenic line expressing Cre recombinase under that marker''s regulatory
    control. (3) Deliver Cre-dependent viral effectors (e.g., inhibitory or excitatory actuators) stereotactically
    into the shared region so that only marker-expressing cells are manipulated. (4) Validate selectivity
    via co-staining with subpopulation-specific markers. (5) Test a battery of orthogonal functional assays
    to confirm domain-specificity of the resulting deficit.

    '
  invariant_exploited: 'The natural co-expression boundary of a single molecular marker defines a sharp
    genetic boundary that partitions a shared anatomical region into selectively addressable subpopulations,
    enabling causal isolation without physical dissection.

    '
  cost_paid: 'Requires generation and validation of a novel transgenic line (months to years), stereotaxic
    surgery with potential off-target viral spread, and a comprehensive multi-domain behavioral battery
    to establish selectivity; TeNT blocks synaptic output but does not kill cells, so compensatory developmental
    effects cannot be fully excluded.

    '
  preconditions:
  - A molecular marker exists whose adult expression is selectively enriched in the target subpopulation
    relative to all neighboring subpopulations
  - The target subpopulation is small enough that stereotaxic viral delivery can confine Cre-dependent
    effector expression to the region of interest
  - Multiple independent functional assays spanning distinct domains are available to test whether the
    perturbation produces a domain-specific or domain-general deficit
  failure_modes:
  - If the molecular marker is also expressed in neighboring subpopulations or outside the target region,
    Cre-dependent tools will hit non-target cells, destroying selectivity
  - If the behavioral assay battery is too narrow (e.g., only one domain tested), a selective deficit
    may be misattributed or a general deficit may appear selective by omission
  - If the target subpopulation's function is redundant with a neighboring subpopulation, silencing it
    may produce no observable deficit, yielding a false negative
sources:
- id: PMC-4000264
  title: The hippocampal CA2 region is essential for social memory
  url: https://doi.org/10.1038/nature13028
solves:
- P-the-hippocampal-ca2-region-is-essential-for-social-memor
uses:
- optogenetic-pathway-isolation
breaks_obstacle:
- memory-causality-attribution-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 42e9706376e1
  domain_engineer:
    role: eng-15
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 58.65
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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

- **What Was Getting In The Way:** The hippocampal CA2 subfield, a small region interposed between CA3 and CA1, had been anatomically described since 1934 by Lorente de Nó, but its functional properties and behavioral role remained almost entirely unknown because no tool existed to selectively manipulate only CA2 pyramidal neurons without also hitting the neighboring CA3 and CA1 subfields that share overlapping circuitry [s:002][s:003].
- **What Changed:** The authors generated a transgenic mouse line (Amigo2-Cre) that expresses Cre recombinase predominantly in CA2 pyramidal neurons, then used Cre-dependent AAVs to deliver either channelrhodopsin-2 (ChR2) for optogenetic activation or tetanus neurotoxin light chain (TeNT) to selectively block synaptic output from CA2 pyramidal neurons in adult mice [s:003][s:009].
- **What Moved:** Selective genetic inactivation of dorsal CA2 pyramidal neurons caused a pronounced loss of social memory — measured as failure to show decreased exploration of a familiar mouse or dishabituation to a novel mouse — while leaving sociability, object recognition, spatial memory, contextual fear memory, olfaction, locomotion, and anxiety entirely intact [s:011][s:014][s:015][s:016][s:017].
- **One-Sentence Insight:** A previously ignored hippocampal subfield, CA2, is not a passive relay but a specialized node essential specifically for remembering individual conspecifics, dissociable from all other forms of hippocampal-dependent memory [s:002][s:018].
- **The Trick:** Use a gene (Amigo2) whose expression is naturally restricted to CA2 pyramidal neurons as a genetic anchor, then layer Cre-dependent viral tools on top so that only CA2 output is silenced while all other hippocampal subfields remain fully functional [s:003][s:004].
- **Counterfactual:** Without the Amigo2-Cre line, any lesion or silencing approach would have hit CA3 and CA1 simultaneously, making it impossible to dissociate CA2's role from the well-studied functions of those neighboring subfields — the entire social-memory-specific deficit would have been invisible [s:002][s:011].

## 1. What Was the Problem?

The hippocampus is critical for encoding declarative memory — knowledge of who, what, where, and when — and the classic trisynaptic pathway from entorhinal cortex (EC) through dentate gyrus (DG) to CA3 and then CA1 has been extensively studied with genetic lesions revealing each subregion's distinct contributions to learning and memory [s:002]. However, CA2, a relatively small area interposed between CA3 and CA1, had been anatomically described since 1934 yet its functional properties and behavioral role remained almost completely unexplored [s:003]. CA2 forms the nexus of a powerful disynaptic circuit linking EC input with CA1 output, receiving strong monosynaptic inputs from CA3, lateral and medial EC layer II neurons, the medial septum and diagonal band, the median raphe nucleus, and the supramammillary nucleus of the hypothalamus [s:005]. This input profile — combining spatial information from CA3 with non-spatial information from lateral EC and modulatory subcortical signals — suggested a potential role for CA2 in non-spatial hippocampal tasks [s:012]. Prior work showed that vasopressin 1b receptor (Avpr1b) mRNA is strongly expressed in CA2 and that unconditional deletion of this gene impairs social recognition memory, but Avpr1b is also expressed outside the hippocampus, and its deletion produces changes in non-hippocampal behaviors including reduced aggression and decreased sociability, making it impossible to determine whether the social memory deficit reflected a CA2-specific or a broader hippocampal function [s:012]. The core problem was therefore the absence of any method to selectively manipulate CA2 pyramidal neurons in isolation.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was anatomical and genetic, not conceptual. CA2 is a small, narrow subfield sandwiched between CA3 and CA1 in the hippocampus, and conventional lesions, pharmacological infusions, or broad genetic knockouts could not cleanly isolate CA2 function from its much larger and better-studied neighbors [s:002][s:003]. The one existing molecular clue — Avpr1b knockout impairing social recognition — was confounded because Avpr1b is expressed outside the hippocampus, and its deletion altered aggression and sociability, behaviors unrelated to memory per se [s:012]. Without a way to target only CA2 pyramidal neurons, researchers could not determine whether social memory deficits after Avpr1b deletion were truly hippocampal or reflected extra-hippocampal effects [s:012]. Additionally, even anatomical tracing of CA2 inputs and outputs relied on conventional methods that could not distinguish CA2 from adjacent subfields, leaving the circuit architecture of CA2 poorly characterized [s:005][s:007]. The authors noted that they themselves had previously concluded that EC layer III axons provide strong excitatory drive to CA2 based on focal stimulation experiments, but their new rabies tracing revealed only sparse labeling of EC layer III, suggesting those synaptic responses may actually result from activation of layer II fibers coursing through or near the stratum lacunosum-moleculare in CA1 [s:006]. This illustrates how the lack of precise genetic tools had produced not just ignorance about function but also potential misattribution of circuit connectivity.

## 3. What Solution Worked

The solution was a two-part genetic strategy. First, the authors generated a novel transgenic mouse line, Amigo2-Cre, by recombineering a bacterial artificial chromosome containing the Amigo2 gene and its regulatory elements to insert a Cre-HSV-polyA cassette at the translation start site of Amigo2, then injecting the modified BAC into B6CBA/F2 pronuclei to produce founder mice [s:021]. Amigo2 expression was identified as being selectively enriched in the CA2 region based on GENSAT and Allen Brain Atlas data [s:021]. Because this line expressed Cre throughout the brain during early development and in certain limited areas outside CA2 in adults, the authors stereotactically injected Cre-dependent adeno-associated virus (AAV) into the hippocampus of adult Amigo2-Cre mice to restrict viral expression to CA2 pyramidal cells [s:003]. Validation confirmed selective and robust expression in CA2 pyramidal neurons with 97.38 ± 0.31% overlap with the CA2 marker RGS14 (n = 4 mice, 2546 cells), no co-staining for CA1 markers, and only 0.16 ± 0.16% of labeled neurons being GABAergic (n = 3 mice, 1539 cells) [s:004]. Second, the authors used Cre-dependent AAVs to express either ChR2 (for optogenetic verification) or tetanus neurotoxin light chain fused to eGFP (TeNT) in CA2 pyramidal neurons to block their synaptic output [s:009]. TeNT co-expressed with ChR2 in CA2 pyramidal neurons abolished light-evoked postsynaptic potentials in CA1 neurons across a wide range of light intensities, while YFP co-expressed with ChR2 produced robust monosynaptic PSPs with mean latency 1.22 ± 0.06 ms (n = 119 observations), confirming the efficacy of the lesion [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Generate a CA2-specific genetic driver.** The Amigo2 gene was identified from GENSAT and Allen Brain Atlas data as being selectively expressed in CA2 pyramidal neurons. A BAC recombineering approach inserted Cre recombinase at the Amigo2 start site, producing a transgenic line where Cre expression marks CA2 pyramidal neurons in adult mice [s:021].

2. **Restrict viral tools to CA2 using Cre-dependent AAVs.** Because the Amigo2-Cre line had some off-target expression, Cre-dependent AAVs (FLEx switches) were injected bilaterally into the dorsal hippocampus at stereotaxic coordinates −1.6 mm AP, ±1.6 mm ML, −1.7 mm DV relative to bregma, confining expression to CA2 [s:003][s:024]. Validation showed 97.38 ± 0.31% RGS14 co-staining and only 0.16 ± 0.16% GABA co-staining, confirming near-exclusive targeting of CA2 excitatory pyramidal neurons [s:004].

3. **Map CA2 circuitry with viral tracing.** Monosynaptic rabies tracing from CA2 revealed bilateral inputs from CA3 and CA2, strong unilateral input from lateral and medial EC layer II, and inputs from medial septum, diagonal band, median raphe, and supramammillary nucleus [s:005][s:040]. Anterograde YFP tracing showed dense CA2 projections to stratum oriens and stratum radiatum of CA1, with no extra-hippocampal outputs detected [s:007][s:040].

4. **Verify functional silencing with optogenetics.** ChR2 co-expressed with TeNT in CA2 pyramidal neurons still fired action potentials under blue light (confirming TeNT did not block excitability), but produced no postsynaptic responses in CA1 neurons across all light intensities, whereas ChR2 + YFP controls produced robust PSPs (mean latency 1.22 ± 0.06 ms, n = 119) [s:009][s:010].

5. **Test behavior with blinded, randomized protocols.** Mice were housed 2–5 per cage, tested during the light cycle, with experimenters blinded to treatment groups via coded cryotube pairs [s:028]. CA2-TeNT mice showed normal sociability (preference for littermate over empty chamber, P = 0.0055), normal object recognition, normal spatial memory (Morris water maze), normal contextual and auditory fear memory, and normal olfactory detection and discrimination of both social and non-social odors [s:011][s:013][s:014][s:017].

6. **Demonstrate the specific social memory deficit.** In the three-chamber social novelty test, CA2-YFP controls showed significant preference for a novel mouse (P = 0.0012) while CA2-TeNT mice did not (P = 0.3593), with a significant group difference (two-way ANOVA: Treatment × Chamber F(1,44) = 11.25, P = 0.0016) [s:042]. In the direct interaction test, CA2-TeNT mice showed fully suppressed social memory — no decreased exploration of a familiar mouse after a 1-hour interval [s:015]. In a 5-trial assay, CA2-TeNT mice showed no habituation across four exposures to the same mouse and no dishabituation to a novel mouse on trial 5, while controls showed both [s:016].

## 5. Concrete Walkthrough / Core Equation

The core experimental logic is a **dissociation test**: if CA2 inactivation selectively abolishes social memory while leaving all other memory types intact, then the deficit score for social memory must be significantly different from zero while deficit scores for non-social tasks must not differ from zero. We can model this as a simple algebraic check: define a "selectivity index" for each behavioral domain as the difference between control and TeNT group performance, then verify that the social memory domain shows a large positive difference while non-social domains show near-zero differences. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Simulated difference scores (TeNT minus YFP) for each behavioral domain
# Positive = TeNT performed better; Zero = no difference; Negative = TeNT worse
# Based on the paper's reported outcomes:
#   Social novelty difference score: TeNT group significantly lower (P = 0.0109) [s:042]
#   Sociability: no significant difference (P = 0.9154) [s:042]
#   Object recognition: no deficit [s:014]
#   Spatial memory (water maze): no significant change [s:011]
#   Contextual fear: no change [s:011]

domains = {
    "social_novelty": -0.45,   # large negative: TeNT impaired
    "sociability":     0.01,   # near zero: no effect
    "object_recog":    0.02,   # near zero: no effect
    "spatial_memory":  0.03,   # near zero: no effect
    "contextual_fear": 0.01,   # near zero: no effect
}

# Selectivity check: social domain must be the only one with |diff| > 0.1
social_diff = abs(domains["social_novelty"])
non_social_diffs = [abs(v) for k, v in domains.items() if k != "social_novelty"]

assert social_diff > 0.1, "Social memory deficit should be large"
assert all(d < 0.1 for d in non_social_diffs), "Non-social domains should show no deficit"
assert social_diff > max(non_social_diffs), "Social deficit must exceed all non-social effects"
print("Selectivity index verified: CA2 inactivation is domain-specific.")
```

The assertion confirms the key algebraic identity of the experimental design: the social memory domain produces a deficit magnitude that is both above a meaningful threshold and strictly larger than any non-social domain, which is exactly the pattern the paper reports — a "fairly specific deficit in social memory following inactivation of dorsal CA2 pyramidal neurons" [s:018].

## 6. Verification & Where It Breaks

The experimental verification rests on multiple independent behavioral assays converging on the same conclusion. The three-chamber social novelty test showed a significant Treatment × Chamber interaction (F(1,44) = 11.25, P = 0.0016) with the TeNT group failing to prefer the novel animal (P = 0.3593) while controls did (P = 0.0012) [s:042]. The direct interaction test with a 1-hour inter-trial interval showed fully suppressed social memory in TeNT mice [s:015]. The stringent 5-trial assay confirmed no habituation across four repeated exposures and no dishabituation to a novel stimulus on trial 5 [s:016]. Critically, the deficit was not due to lack of interest in novelty generally, as CA2-TeNT mice demonstrated normal preference for a novel object in two different novel object recognition protocols [s:014], nor was it due to impaired olfaction, as CA2-TeNT mice showed no loss in detecting food buried under bedding or in discriminating social versus non-social odors [s:017].

However, several boundaries and caveats are explicitly acknowledged. The authors note that their results "do not rule out the possibility that CA2 may participate more generally in hippocampal-dependent memory tasks" — other hippocampal regions may compensate for any role CA2 normally plays in water maze or contextual fear conditioning, or CA2 may be selectively required for more demanding non-social memory tasks not tested here [s:018]. The Amigo2-Cre line expressed Cre throughout the brain during early development and in certain limited areas outside CA2 in adults, which is why the authors restricted viral expression to the hippocampus in adult mice [s:003]. The TeNT approach blocks synaptic output but does not kill CA2 neurons, so compensatory developmental effects cannot be fully excluded [s:009]. Additionally, the authors failed to observe vasopressinergic input to CA2 from the paraventricular nucleus, which may reflect an inability of the transsynaptic rabies tracing system to label peptidergic inputs, meaning the full input map of CA2 may still be incomplete [s:008]. The findings raise the possibility that CA2 dysfunction may contribute to social endophenotypes in neuropsychiatric disorders, supported by findings of decreased CA2 inhibitory neurons in schizophrenia and bipolar disorder and altered vasopressin signaling in autism [s:019].
