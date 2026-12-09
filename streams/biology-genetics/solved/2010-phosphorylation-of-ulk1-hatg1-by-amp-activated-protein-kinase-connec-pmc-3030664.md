---
schema_version: '2.1'
id: PMC-3030664
kind: solved_problem
title: Phosphorylation of ULK1 (hATG1) by AMP-Activated Protein Kinase Connects Energy
  Sensing to Mitophagy
year: 2010
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6934205059160003d12e8ef448b23b2afaabf213b882198f156acc84c902b617
one_sentence_insight: AMPK directly phosphorylates ULK1 at four conserved sites, creating
  a two-pronged activation gate that couples cellular energy sensing to autophagy
  and mitophagy initiation.
the_trick: Rather than relying solely on TORC1 de-repression to unleash ULK1 during
  starvation, the authors discovered that AMPK provides a direct activating phosphorylation
  signal on ULK1 itself at four conserved serine/threonine residues. This creates
  a two-pronged control where AMPK simultaneously suppresses mTOR (removing TORC1-mediated
  inhibition) and directly phosphorylates ULK1 to activate it, ensuring autophagy
  fires only under genuine energy deficit. The identification was enabled by a motif-based
  substrate screen combined with a 14-3-3 phospho-binding interaction assay.
counterfactual: Without AMPK phosphorylation of ULK1, cells cannot initiate autophagy
  or clear damaged mitochondria during starvation, leading to aberrant p62 accumulation,
  defective mitophagy, and accelerated cell death—phenocopying complete loss of ULK1/2
  or the central autophagy gene Atg5.
enabling_conditions:
- ULK1 contains four conserved AMPK substrate motif sites (Ser467, Ser555, Thr574,
  Ser637) conserved across mammals and C. elegans
- 14-3-3 phospho-binding protein serves as a detectable readout for AMPK-dependent
  phosphorylation events
- AMPK-deficient and ULK1-deficient mouse and worm models are available for genetic
  epistasis
- Phenformin (AMPK activator) enables controlled energy stress experiments in cultured
  cells
- Purified AMPK and ULK1 permit cell-free in vitro kinase reconstitution
problem_structure:
  objects: A conserved kinase cascade (LKB1 → AMPK → ULK1/Atg1 complex with Atg13
    and FIP200) operating within a nutrient-sensing network that also includes TORC1/mTOR
    as an inhibitory input.
  unknown: The direct biochemical substrate relationship between AMPK (energy sensor)
    and ULK1 (autophagy initiator), and the specific phosphorylation sites required
    for ULK1 activation during energy stress.
  constraints: ULK1 is constitutively suppressed by TORC1 under nutrient-rich conditions;
    any activating signal must override this suppression only under genuine energy
    deficit. The four AMPK sites must be conserved across species for the mechanism
    to be biologically meaningful.
  objective: Identify and validate the direct activating phosphorylation of ULK1 by
    AMPK that couples energy sensing to autophagy initiation, establishing a two-pronged
    activation gate (AMPK phosphorylation AND TORC1 de-repression).
  regime: Mammalian cellular physiology under energy stress (ATP depletion); conserved
    across metazoan evolution from C. elegans to humans.
  invariants: The four AMPK consensus motif sites on ULK1 are conserved across mammals
    and C. elegans; two sites (Ser555, Thr574) are conserved in ULK2 as well. The
    two-pronged logic (AMPK-on AND TORC1-off) is invariant regardless of upstream
    stressor type.
failed_attempts:
- approach: Reliance on TORC1 inhibition alone to explain ULK1 activation during starvation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Researchers understood that autophagy is suppressed by TORC1 under
    nutrient-rich conditions, but no activating signal had been identified; the positive
    regulatory input that actually turns ULK1 on during starvation was completely
    unknown, leaving the mechanistic link between metabolic stress and autophagy purely
    correlative with no direct biochemical substrate relationship established.
  span: s:004
- approach: Downstream autophagy effector analysis without upstream kinase identification
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The bottleneck was not downstream autophagy effectors or TORC1 inhibition
    but rather the missing upstream signal that couples AMPK energy sensing to ULK1
    activation; without identifying an activating kinase, it was impossible to explain
    how cells sense energy status and translate that into autophagy initiation.
  span: s:010
operator_interface:
  requires:
  - A conserved substrate motif recognized by an upstream sensor kinase
  - A known inhibitory regulator whose suppression gates the target
  - A phospho-dependent binding partner to confirm sensor-target interaction
  - A non-phosphorylatable mutant construct to test necessity of each site
  produces:
  - A direct biochemical substrate link between sensor kinase and effector
  - A two-pronged activation gate (direct phosphorylation + de-repression) ensuring
    activation only under genuine stress
  - A validated set of essential phosphorylation sites whose mutation phenocopies
    complete effector loss
  conflicts_with:
  - Upstream sensor kinase is itself inactivated (e.g., loss of its activating kinase)
  - Inhibitory regulator remains constitutively active, overriding sensor phosphorylation
  - Redundant parallel kinases partially compensate, masking individual site necessity
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A conserved-motif screen identifies a direct substrate of a sensor
    kinase; site-directed mutagenesis of the identified phosphorylation sites proves
    that direct activating phosphorylation—combined with removal of an inhibitory
    gate—is strictly necessary for effector activation under stress.

    '
  before_state: 'An effector complex whose activation is known to require removal
    of an inhibitory signal, but no direct activating input from the upstream sensor
    has been identified; the link between sensor activity and effector activation
    remains purely correlative.

    '
  obstacle: 'The activating signal that turns the effector ON during stress is unknown;
    only the inhibitory brake (whose removal permits activation) has been characterized,
    leaving the positive regulatory input as a missing causal link.

    '
  transformation: '(1) Search for effector proteins containing the sensor kinase''s
    optimal substrate motif. (2) Confirm sensor-dependent phosphorylation via a phospho-binding
    interaction assay. (3) Validate direct substrate relationship in vitro. (4) Construct
    a non-phosphorylatable mutant (all candidate sites → non-phosphorylatable residues)
    and show it phenocopies complete effector loss under stress, proving the identified
    sites are necessary and sufficient for sensor-driven activation.

    '
  invariant_exploited: 'Conservation of the sensor kinase''s substrate recognition
    motif across species and paralogs ensures that identified phosphorylation sites
    are functionally relevant; the two-pronged logic (direct activation AND de-repression)
    creates a Boolean AND gate that prevents spurious activation.

    '
  cost_paid: 'Requires identification of all functionally critical phosphorylation
    sites (incomplete site identification may leave residual activity); dependence
    on a single upstream sensor means loss of that sensor breaks the activation route
    entirely; does not reveal relative contribution of individual sites or compensatory
    kinases.

    '
  preconditions:
  - Sensor kinase is active and its substrate motif is conserved in the target
  - An inhibitory regulator exists whose suppression is necessary but not sufficient
    for effector activation
  - A phospho-dependent binding partner or antibody is available to detect sensor-dependent
    phosphorylation in cells
  - The effector can be depleted and reconstituted with mutant alleles in a cellular
    system
  failure_modes:
  - Upstream sensor kinase is inactivated (e.g., loss of its own activating kinase),
    breaking the chain before the effector
  - Inhibitory regulator remains constitutively active under stress, overriding direct
    phosphorylation and keeping the effector off
  - Redundant parallel kinases phosphorylate the same sites, masking the necessity
    of the identified sensor in some contexts
  - Incomplete identification of critical phosphorylation sites leads to a mutant
    that retains partial function, underestimating the sensor's contribution
sources:
- id: PMC-3030664
  title: Phosphorylation of ULK1 (hATG1) by AMP-Activated Protein Kinase Connects
    Energy Sensing to Mitophagy
  url: https://doi.org/10.1126/science.1196371
solves:
- P-phosphorylation-of-ulk1-hatg1-by-amp-activated-protein-k
uses:
- conserved-motif-substrate-identification
- targeted-molecular-genetic-perturbation
breaks_obstacle:
- missing-activating-signal-in-inhibited-pathway
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3b0487fb88f7
  domain_engineer:
    role: eng-13
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 71.83
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** AMPK directly phosphorylates ULK1 at four conserved serine/threonine sites (Ser467, Ser555, Thr574, Ser637), and this phosphorylation is strictly required for ULK1 to drive autophagy and mitophagy under energy stress, coupling cellular nutrient sensing to mitochondrial quality control. [s:005] [s:002]

- **The Trick:** Rather than relying solely on TORC1-mediated de-repression of ULK1 under starvation, AMPK provides a direct activating phosphorylation signal on ULK1 itself, creating a two-pronged control: AMPK simultaneously suppresses mTOR (which inhibits ULK1) and directly phosphorylates ULK1 to activate it, ensuring autophagy fires only under genuine energy deficit. [s:010] [s:004]

- **Counterfactual:** Without AMPK phosphorylation of ULK1, cells cannot initiate autophagy or clear damaged mitochondria during starvation, leading to aberrant p62 accumulation, defective mitophagy, and accelerated cell death—phenocopying complete loss of ULK1/2 or the central autophagy gene Atg5. [s:002] [s:009]

## 1. What Was the Problem?

Autophagy is a conserved survival mechanism initiated under nutrient-poor and low-energy conditions to generate metabolic intermediates and eliminate damaged organelles including mitochondria. [s:004] In mammals, the autophagy-initiating complex contains ULK1 or ULK2 (orthologs of yeast Atg1), Atg13, and FIP200, which signals to downstream autophagy regulators. [s:004] This complex is suppressed under nutrient-rich conditions by TORC1, but the biochemical events that actively *activate* ULK1 or Atg1 during energy stress remained unidentified. [s:004] AMPK is a highly conserved sensor of cellular energy status, activated when intracellular ATP drops, and it restores ATP by regulating metabolic enzymes and inhibiting anabolic pathways. [s:003] The LKB1-AMPK pathway links tumor suppression to metabolic control, and its inactivation occurs in human cancers and metabolic disease. [s:003] The critical question was whether AMPK directly connects to the autophagy machinery, and if so, how. [s:002] [s:010]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior to this work, the autophagy-initiating kinase complex (Atg1/ULK1 with Atg13 and FIP200) was known to be inhibited by TORC1 under nutrient-rich conditions, but no activating signal had been identified. [s:004] Researchers understood that autophagy is suppressed by TORC1, yet the positive regulatory input—what actually turns ULK1 *on* during starvation—was completely unknown. [s:004] Without identifying an activating kinase, it was impossible to explain how cells sense energy status and translate that into autophagy initiation. [s:004] The bottleneck was not downstream autophagy effectors or TORC1 inhibition, but rather the missing upstream signal that couples AMPK energy sensing to ULK1 activation. [s:004] [s:010] This gap meant that the mechanistic link between metabolic stress and autophagy induction remained purely correlative, with no direct biochemical substrate relationship established. [s:004]

## 3. What Solution Worked

The authors used a two-part screen: first, they searched eukaryotic protein databases for proteins containing the optimal AMPK substrate motif, then they screened for proteins that bound to 14-3-3 (a phospho-binding protein) in wild-type but not AMPK-deficient cells under energy stress. [s:005] This screen identified ULK1, which contains four conserved AMPK phosphorylation sites (Ser467, Ser555, Thr574, Ser637) and binds 14-3-3 in an AMPK-dependent manner. [s:005] Two of these sites (Ser555 and Ser574) are conserved back to *C. elegans* and in the mammalian family member ULK2. [s:005] In vivo, AMPK-deficient mouse livers showed p62 accumulation and defective mitophagy, while ULK1-deficient mice accumulated defective mitochondria in mature red blood cells. [s:006] In *C. elegans*, loss of AMPK or ULK1 orthologs blocked autophagy induction by reduced insulin signaling. [s:007] Reconstitution of ULK1-deficient cells with a non-phosphorylatable 4SA mutant (Ser→Ala at all four AMPK sites) failed to restore p62 degradation or cell survival, proving that AMPK phosphorylation of ULK1 is essential. [s:008] [s:009]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Motif-based substrate prediction:** ULK1 was identified by searching for the optimal AMPK substrate motif, revealing four conserved sites (Ser467, Ser555, Thr574, Ser637) in mammals, with Ser555 and Ser574 conserved in *C. elegans* and ULK2. [s:005]

2. **14-3-3 binding screen:** ULK1 bound to 14-3-3 in wild-type cells under energy stress (phenformin treatment) but not in AMPK-deficient cells, confirming AMPK-dependent phosphorylation. [s:005] [s:011]

3. **In vitro kinase confirmation:** Purified active AMPK directly phosphorylated myc-tagged ULK1 in cell-free assays using ³²P-γ-ATP, confirming direct substrate relationship. [s:011]

4. **In vivo autophagy defect in AMPK/ULK1-null mice:** AMPK-deficient livers accumulated p62 (an autophagy substrate marker) with colocalizing ubiquitin aggregates, and ULK1-deficient mice showed defective mitochondria in red blood cells normally devoid of mitochondria. [s:006]

5. **Conserved genetic epistasis in *C. elegans*:** Loss of *aak-2* (AMPKα) or *unc-51* (ULK1) blocked autophagy induction in *daf-2* insulin-signaling mutants, and constitutively active AMPK increased autophagy ~3-fold, requiring ULK1. [s:007] [s:013]

6. **4SA mutant phenocopies ULK1 loss:** U2OS cells and ULK1⁻/⁻ MEFs reconstituted with 4SA ULK1 (non-phosphorylatable) failed to degrade p62, failed to clear damaged mitochondria, and died at rates matching complete ULK1/2 or Atg5 loss during starvation. [s:008] [s:009] [s:014]

7. **Two-pronged activation model:** AMPK both inhibits mTOR (removing TORC1-mediated suppression of ULK1) and directly phosphorylates ULK1, ensuring activation only under genuine energy deficit. [s:010]

## 5. Concrete Walkthrough / Core Equation

The core biochemical logic is a two-pronged activation gate: ULK1 activity requires (1) removal of TORC1-mediated inhibition and (2) direct AMPK phosphorylation. We can model this as a Boolean activation function where ULK1 is active only when AMPK is ON (providing phosphorylation) AND mTOR is OFF (removing suppression). [d:toy_check]

Consider a simplified model where ULK1 activity = AMPK_phosphorylation AND NOT TORC1_suppression. If we encode AMPK activity as a binary variable `A` (1 = active, 0 = inactive) and TORC1 activity as `T` (1 = active, 0 = inactive), then ULK1 activity `U = A * (1 - T)`. The 4SA mutant breaks the `A` term regardless of energy status, phenocopying `A = 0`. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Two-pronged ULK1 activation model
# A = AMPK active (1) or inactive (0)
# T = TORC1 active (1) or inactive (0)
# U = ULK1 active (1) or inactive (0)

def ulk1_active(A, T):
    """ULK1 requires AMPK phosphorylation AND absence of TORC1 suppression."""
    return A * (1 - T)

# Test all four states
# Energy stress: AMPK ON, TORC1 OFF -> ULK1 ON
assert ulk1_active(1, 0) == 1, "Energy stress should activate ULK1"

# Nutrient-rich: AMPK OFF, TORC1 ON -> ULK1 OFF
assert ulk1_active(0, 1) == 0, "Nutrient-rich should suppress ULK1"

# 4SA mutant: AMPK sites broken -> ULK1 OFF even during energy stress
# (models A=0 because phosphorylation cannot occur)
assert ulk1_active(0, 0) == 0, "4SA mutant fails even without TORC1"

# Paradoxical: AMPK ON but TORC1 ON -> ULK1 OFF (TORC1 dominates)
assert ulk1_active(1, 1) == 0, "TORC1 suppression blocks ULK1"

# Verify: ULK1 active ONLY in energy stress with functional AMPK sites
states = [(a, t) for a in [0, 1] for t in [0, 1]]
active_states = [(a, t) for a, t in states if ulk1_active(a, t) == 1]
assert active_states == [(1, 0)], "Only AMPK-on/TORC1-off activates ULK1"
```

This confirms the two-pronged logic: ULK1 fires only when AMPK is active (phosphorylating ULK1) and TORC1 is suppressed (removing inhibition), matching the experimental observation that the 4SA mutant phenocopies complete ULK1 loss. [d:toy_check] [s:010]

## 6. Verification & Where It Breaks

**Verification tiers:** The paper uses multiple orthogonal approaches: (1) in vitro kinase assays with purified AMPK and ULK1 confirming direct phosphorylation [s:011], (2) phospho-specific antibodies and 14-3-3 binding assays in cells treated with phenformin (AMPK activator) [s:011], (3) genetic epistasis in *C. elegans* showing AMPK and ULK1 are required for autophagy induced by reduced insulin signaling [s:007], (4) mouse knockout phenotypes showing p62 accumulation and mitochondrial defects in AMPK- and ULK1-deficient liver [s:006] [s:012], and (5) reconstitution experiments in ULK1⁻/⁻ MEFs showing the 4SA mutant fails to restore p62 degradation, mitochondrial clearance, or cell survival during starvation [s:008] [s:009] [s:014].

**Where it breaks:** The 4SA mutant (Ser→Ala at all four AMPK sites) completely abolishes ULK1 function during starvation, indicating these sites are non-redundant and essential. [s:008] [s:009] However, the paper does not identify which specific site(s) are most critical or whether other kinases can partially compensate under certain conditions. [s:005] The mechanism is specific to energy stress; under nutrient-rich conditions, TORC1 suppresses ULK1 regardless of AMPK status. [s:010] The pathway's dependence on LKB1 means that cancers with LKB1 inactivation would break this autophagy activation route upstream of AMPK. [s:003] [s:010] Additionally, the paper focuses on mitophagy and p62 degradation but does not fully dissect how ULK1 phosphorylation coordinates with downstream autophagy effectors beyond p62. [s:006] [s:010]
