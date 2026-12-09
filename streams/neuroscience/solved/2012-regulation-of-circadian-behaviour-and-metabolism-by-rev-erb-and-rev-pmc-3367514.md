---
schema_version: '2.1'
id: PMC-3367514
kind: solved_problem
title: Regulation of circadian behaviour and metabolism by REV-ERB-α and REV-ERB-β
year: 2012
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ad633ebc38ec48bf042a8efb155191666a7c5a1155991bc9c818093d13fd5034
one_sentence_insight: REV-ERBα and REV-ERBβ are not dispensable accessories but co-occupy
  the same genomic sites as BMAL1, and their combined loss collapses circadian gene
  expression and behavior.
the_trick: Generate genome-wide ChIP-seq cistromes of both REV-ERB isoforms using
  isoform-specific antibodies, revealing massive overlap with each other and with
  the BMAL1 cistrome at clock and metabolic genes. Then build double-knockout mice
  (liver-specific and inducible) to demonstrate that only the combined loss of both
  paralogs produces the severe circadian and metabolic phenotypes that single knockouts
  never revealed.
counterfactual: Without the cistromic overlap data and double-knockout models, the
  mild single-knockout phenotypes would have continued to support the prevailing view
  that REV-ERBs are peripheral stabilizers rather than core clock components. The
  functional redundancy between paralogs would have masked their indispensable combined
  role indefinitely.
enabling_conditions:
- Isoform-specific antibodies enabling independent ChIP-seq of REV-ERBα and REV-ERBβ
- Cre-Lox recombination system allowing tissue-specific and inducible double knockouts
  to bypass global lethality
- Genome-wide transcriptomics over 24-hour cycles to quantify rhythmicity loss
- Pure C57BL/6 genetic background to obtain fully penetrant single-knockout phenotypes
problem_structure:
  objects: Two paralogous nuclear receptor transcription factors (REV-ERBα, REV-ERBβ),
    their genomic binding sites (RORE elements), the BMAL1 cistrome, and the transcriptional
    negative-feedback loop governing circadian gene expression in mouse liver.
  unknown: The true regulatory role of REV-ERBα and REV-ERBβ — whether they are core
    or accessory components of the circadian oscillator — and the genome-wide map
    of their combined transcriptional targets.
  constraints: Functional redundancy between paralogs masks single-gene deletion phenotypes;
    global double knockouts are lethal; isoform-specific antibodies were previously
    unavailable; genetic background confounds penetrance of single-knockout phenotypes.
  objective: Determine whether REV-ERBα and REV-ERBβ are indispensable for circadian
    rhythmicity by quantifying their genomic co-occupancy with BMAL1 and measuring
    transcriptomic and behavioral collapse upon combined loss.
  regime: Mammalian hepatic circadian system at genome-wide scale, examined across
    a full 24-hour cycle in vivo and in cultured cells.
  invariants: The CLOCK-BMAL1 → E-box → PER/CRY negative-feedback loop is conserved;
    REV-ERB proteins bind DR1/DR2 nuclear receptor motifs; RORE elements are the shared
    regulatory elements for the repressive arm.
failed_attempts:
- approach: Single-gene knockout of Rev-erbα alone
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Single Rev-erbα−/− mice showed only a mild period phenotype and results
    varied dramatically by genetic background, making it impossible to distinguish
    whether REV-ERBα was a core clock component or merely a peripheral stabilizer.
  span: s:004
- approach: Single-gene knockout of Rev-erbβ alone
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Rev-erbβ−/− mice showed no overt circadian deficit at all, which
    reinforced the assumption that REV-ERBs were dispensable accessory factors rather
    than revealing that functional redundancy with REV-ERBα masked the phenotype.
  span: s:006
- approach: Cultured-cell depletion of REV-ERBβ without genome-wide binding data
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Depletion of REV-ERBβ in cultured cells caused only modest rhythmic
    changes, and without genome-wide cistromic data showing where both isoforms co-bind,
    the field could not identify the full set of genes under combined REV-ERB regulation.
  span: s:005
operator_interface:
  requires:
  - A system with two or more redundant regulatory components whose individual ablation
    yields weak or null phenotypes
  - Genome-wide binding-site data (or equivalent occupancy profiling) for each component
    to identify co-occupied targets
  - A conditional or inducible double-ablation model to bypass compensatory or lethality
    effects of global deletion
  produces:
  - Quantitative demonstration that combined loss of redundant components collapses
    system-level rhythmic or oscillatory output
  - Genome-wide map of co-occupied regulatory targets enriched for the relevant functional
    gene ontology
  - Causal link between individual component occupancy and downstream transcriptional
    or metabolic phenotype
  conflicts_with:
  - Systems where one component is the sole non-redundant driver (single ablation
    suffices; double ablation adds no information)
  - Systems where compensatory upregulation of a third component fully restores output
    after double ablation
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Simultaneous ablation of two redundant regulatory components, guided
    by genome-wide co-occupancy profiling, reveals that their combined action is indispensable
    for maintaining system-level oscillatory output, resolving the ambiguity left
    by individually weak single-ablation phenotypes.

    '
  before_state: 'A regulatory system with two paralogous components (A and B) that
    share extensive target overlap; single ablations of A or B individually produce
    negligible or ambiguous phenotypes, leaving their collective functional role unresolved.

    '
  obstacle: 'Functional redundancy between two components masks each one''s contribution:
    removing either alone triggers compensation by the other, so single-ablation phenotypes
    are weak or null, preventing inference about the pair''s joint necessity.

    '
  transformation: '(1) Profile genome-wide binding sites of each component independently
    and compute their overlap to identify co-occupied targets. (2) Construct a conditional
    double-ablation model that removes both components simultaneously in a controlled
    tissue, bypassing systemic lethality. (3) Measure system-level output (oscillatory
    gene expression, behavioral rhythms, metabolic readouts) in the double-ablation
    model versus controls.

    '
  invariant_exploited: 'The extensive co-occupancy of both components at the same
    regulatory loci implies a shared repressive (or activating) function at those
    loci; removing both eliminates the shared function, whereas removing either alone
    leaves the other to compensate at the same loci.

    '
  cost_paid: 'Requires generation of isoform-specific molecular tools (antibodies,
    conditional alleles), construction of multiple genetically modified organism lines,
    genome-wide profiling experiments, and longitudinal phenotyping across circadian
    or oscillatory timescales—substantially more resources than single-ablation approaches.

    '
  preconditions:
  - Two or more components with demonstrated or hypothesized co-binding at shared
    regulatory loci
  - Availability of genome-wide occupancy profiling (e.g., ChIP-seq or equivalent)
    for each component
  - A conditional or inducible genetic system enabling tissue-specific or temporal
    double ablation to avoid systemic lethality
  - A measurable system-level output that is sensitive to the combined regulatory
    function
  failure_modes:
  - If co-occupancy is low or absent, double ablation phenocopies single ablation
    and provides no additional mechanistic insight
  - If a third component compensates for the double loss, system-level output is partially
    or fully restored, obscuring the two components' joint role
  - If the double ablation causes systemic lethality or pleiotropic defects that confound
    the specific output measurement, the causal chain from molecular loss to system-level
    phenotype is broken
sources:
- id: PMC-3367514
  title: Regulation of circadian behaviour and metabolism by REV-ERB-α and REV-ERB-β
  url: https://doi.org/10.1038/nature11048
solves:
- P-regulation-of-circadian-behaviour-and-metabolism-by-rev-
uses:
- genome-wide-binding-site-overlap-profiling
- conditional-double-gene-deletion
- circadian-transcriptional-feedback-loop-modeling
breaks_obstacle:
- paralog-functional-redundancy-masking-single-knockout-phenotype
- missing-genome-wide-target-map-for-repressive-transcription-factors
depends_on: []
combines_with:
- PMC-3880190
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 65.36
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** REV-ERBα and REV-ERBβ are not mere accessory stabilizers of the circadian clock but integral drivers whose combined genomic occupancy overlaps extensively with BMAL1 at core clock and metabolic genes, and their dual loss collapses circadian gene expression and behavior [s:002][s:012].
- **The Trick:** Generate genome-wide cistromes of both REV-ERB isoforms, discover massive overlap with the BMAL1 cistrome, then build double-knockout mice to prove that the combined repressive arm is indispensable for rhythmic transcription [s:005][s:007].
- **Counterfactual:** Without the cistromic overlap data, the mild single-knockout phenotypes would have continued to support the prevailing view that REV-ERBs are dispensable accessory factors rather than core clock components [s:004][s:012].

## 1. What Was the Problem?
The mammalian circadian clock relies on a transcriptional negative-feedback loop in which CLOCK-BMAL1 activates E-box genes while their products (PER1, CRY1) inhibit BMAL1 activity [s:003]. REV-ERBα and REV-ERBβ were proposed to form an accessory feedback loop that stabilizes this oscillator by repressing *Bmal1* transcription via RORE elements [s:004]. However, single-knockout mice showed only mild phenotypes: *Rev-erbα*−/− mice had essentially intact wheel-running behavior, and *Rev-erbβ* depletion in cultured cells caused only modest rhythmic changes [s:004]. This left open whether REV-ERBs were truly required for core clock function or merely played a peripheral stabilizing role. The precise regulatory potential and genome-wide targets of both isoforms remained unresolved [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Functional redundancy between paralogs is common for core clock components, meaning deletion of a single gene often produces weak or absent phenotypes [s:003]. Single *Rev-erbα*−/− mice showed only a mild period phenotype and frequent postnatal lethality in some backgrounds, while *Rev-erbβ*−/− mice showed no overt circadian deficit at all [s:006][s:010]. Prior studies in mixed genetic backgrounds reported even less penetrant phenotypes for *Rev-erbα*−/−, further obscuring the true role [s:010]. Without genome-wide binding data showing where both isoforms act together, and without double-knockout models, the field could not distinguish whether REV-ERBs were core or accessory. The lack of isoform-specific antibodies also limited earlier cistromic analyses [s:005].

## 3. What Solution Worked
The authors generated isoform-specific antibodies and performed genome-wide ChIP-seq (cistromes) of REV-ERBα and REV-ERBβ in mouse liver at ZT8, revealing that 54.8% and 60.7% of their respective peaks overlap [s:005]. These shared peaks showed extensive overlap with the BMAL1 cistrome and were enriched for clock and lipid metabolism genes [s:005][s:014]. Using Cre-Lox recombination, they built three genetically modified mouse lines: global single knockouts, liver-specific double knockouts (L-DKO via albumin-Cre), and tamoxifen-inducible double knockouts (iDKO via CreER) [s:006][s:007]. The L-DKO mice showed disruption of over 90% of circadianly expressed hepatic genes, comparable to loss of core clock components [s:008]. The iDKO mice displayed fragmented wheel-running rhythms and metabolic dysregulation including elevated glucose and triglycerides [s:010][s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Cistromic profiling** of REV-ERBα and REV-ERBβ in liver at ZT8 identified shared binding at over 50% of total sites, with de novo motif analysis revealing DR1 and DR2 nuclear receptor motifs [s:005].
2. **BMAL1 cistrome overlap** was demonstrated, showing that BMAL1, REV-ERBα, and REV-ERBβ co-occupy genes enriched for clock and metabolic functions [s:002][s:014].
3. **Liver-specific double knockout (L-DKO)** mice were generated using albumin-Cre to delete both *Rev-erbα* and *Rev-erbβ* in liver, bypassing global lethality [s:007].
4. **Microarray transcriptomics** over 24 hours showed that over 90% of ~900 circadianly expressed genes in wildtype liver lost rhythmicity in L-DKO, with gene ontology mirroring the cistromic enrichment [s:008].
5. **Co-occupied gene expression** was validated: 45% of genes co-bound by REV-ERBs and BMAL1 showed significantly perturbed expression in L-DKO liver [s:009].
6. **Wheel-running assays** in pure C57BL/6 *Rev-erbα*−/− mice revealed a fully penetrant 30-minute period shortening, while iDKO mice showed profoundly disrupted circadian behavior [s:010].
7. **Metabolic phenotyping** of iDKO mice showed increased circulating glucose and triglycerides, reduced free fatty acids, and a distinct RER phase shift, linking REV-ERB loss to metabolic dysregulation [s:011].

## 5. Concrete Walkthrough / Core Equation
The core circadian model described in the paper is a transcriptional negative-feedback loop: CLOCK-BMAL1 activates E-box genes (including *Per1* and *Cry1*), whose protein products inhibit BMAL1, closing the loop [s:003]. REV-ERBα/β are recruited to RORE elements to repress *Bmal1* transcription, forming a second repressive arm [s:002][s:012]. We can model the steady-state BMAL1 mRNA level as a balance between activation (proportional to active CLOCK-BMAL1) and repression (proportional to REV-ERB concentration). At steady state, activation equals repression. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Model: BMAL1 mRNA steady-state = activation - repression = 0
# activation = k_act * BMAL1_active (CLOCK-BMAL1 drives E-box genes)
# repression = k_rep * REV_ERB (REV-ERB represses Bmal1 via RORE)
# At steady state: k_act * BMAL1_active = k_rep * REV_ERB

k_act = 2.0   # activation rate constant (arbitrary units)
k_rep = 3.0   # repression rate constant (arbitrary units)

# In wildtype: REV-ERB level sets BMAL1 steady state
REV_ERB_wt = 1.0
BMAL1_active_wt = (k_rep * REV_ERB_wt) / k_act
assert np.isclose(BMAL1_active_wt, 1.5), "WT steady state: 3.0*1.0/2.0 = 1.5"

# In DKO: REV-ERB = 0, so repression vanishes
REV_ERB_dko = 0.0
BMAL1_active_dko = (k_rep * REV_ERB_dko) / k_act
assert BMAL1_active_dko == 0.0, "DKO: no repression means BMAL1 activation cannot be balanced"

# Ratio of DKO to WT BMAL1 active level
ratio = BMAL1_active_dko / BMAL1_active_wt
assert np.isclose(ratio, 0.0), "Complete loss of repression in DKO"
```

[d:toy_check]

## 6. Verification & Where It Breaks
The cistromic overlap data (54.8% and 60.7% shared peaks) and the transcriptomic collapse (>90% of rhythmic genes disrupted in L-DKO) provide strong convergent evidence [s:005][s:008]. The 45% perturbation rate among co-occupied genes directly links REV-ERB occupancy to functional output [s:009]. However, residual rhythmic expression of some genes persisted in L-DKO livers, indicating that other mechanisms (e.g., extra-hepatic clock signals or REV-ERB-independent pathways) can maintain partial rhythmicity [s:008]. The *Rev-erbβ*−/− single knockout showed no circadian phenotype, suggesting REV-ERBβ may function primarily outside the oscillator or only in combination with REV-ERBα [s:010]. Background genetics matter: *Rev-erbα*−/− mice in mixed 129/Sv-C57BL/6 backgrounds showed reduced fertility but no postnatal lethality, while pure C57BL/6 showed frequent postnatal lethality before 2 weeks [s:006][s:010]. The metabolic phenotypes (elevated glucose, triglycerides) are consistent with known links between circadian disruption and metabolic disease but the precise causal chain from gene-level dysregulation to whole-body metabolism remains partially mapped [s:011].
