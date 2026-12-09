---
schema_version: '2.1'
id: PMC-4991939
kind: solved_problem
title: Identification of pre-leukaemic haematopoietic stem cells in acute leukaemia
year: 2014
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7b85fe63b987f0a3837801f393081404cb1c98d18d778c1d553c1b8e8f09c9c1
raw_observation:
  what_was_getting_in_the_way: AML is diagnosed only after blasts are visible, so every mutation is already
    present in the bulk tumor and researchers cannot tell which came first or which cell type was the
    origin [s:002].
  what_changed: The authors sorted phenotypically normal stem, progenitor, and mature cells away from
    leukemic blasts using a 12-parameter FACS panel, then genotyped each fraction independently by ddPCR,
    revealing that DNMT3a mutations sit in non-leukemic HSCs without the co-occurring NPM1c mutation found
    only in blasts [s:007][s:006].
  what_moved: DNMT3a-mutated HSCs showed a multilineage repopulation advantage in xenografts (1 repopulating
    HSC per 7.3×10⁵ cells), establishing them as functional pre-leukemic stem cells that survive chemotherapy
    and persist in remission [s:009][s:008].
one_sentence_insight: DNMT3a mutation arises early in a hematopoietic stem cell, creating a clonally expanded
  pre-leukemic pool from which AML later evolves after additional mutations like NPM1c are acquired.
the_trick: Separate phenotypically normal stem and progenitor cells from leukemic blasts by high-resolution
  flow sorting, then genotype each fraction independently. The early mutation (DNMT3a) persists in normal-looking
  cells at measurable allele frequency, while the late mutation (NPM1c) is restricted to blasts—so the
  temporal order of mutations becomes visible purely from their distribution across sorted populations.
counterfactual: Without sorting non-leukemic populations away from blasts, one would see only co-occurring
  DNMT3a and NPM1c mutations in the bulk tumor and conclude they arose together, missing the pre-leukemic
  stem cell entirely [s:006][s:007].
enabling_conditions:
- Deep targeted sequencing (Tar-seq, ~250× depth) of 103 leukemia genes to discover candidate early mutations
  in blasts [s:016]
- 12-parameter FACS panel achieving >95% post-sort purity for phenotypically defined HSC/MPP, MLP, CMP,
  GMP, MEP, and mature lymphoid populations [s:007][s:021]
- ddPCR with 0.1% allele-frequency detection limit to quantify mutation burden in each sorted fraction
  [s:019]
- Limiting-dilution xenograft assays in NSG mice with ELDA software to functionally validate repopulation
  capacity of DNMT3a-mutated HSCs [s:009][s:023]
- Longitudinal sampling at diagnosis, remission, and relapse in the same patients to track mutation persistence
  through chemotherapy [s:008]
problem_structure:
  objects: Phenotypically defined hematopoietic stem cell, multipotent progenitor, and mature cell fractions
    sorted from AML patient blood; somatic point mutations (DNMT3a, NPM1c, FLT3-ITD) measured as allele
    frequencies per fraction.
  unknown: The temporal order of somatic mutations in AML evolution and the identity of the pre-leukemic
    cell of origin (which cell type first acquires the initiating mutation).
  constraints: Bulk tumor sequencing collapses all mutations into a single observation per patient; no
    observable pre-leukemic disease stage exists for de novo AML; ddPCR detection floor is 0.1% allele
    frequency; blast contamination of sorted fractions must be below 5%.
  objective: Identify which mutation arose first, in which cell type, and whether that cell type has functional
    stem-cell properties independent of the leukemic blast population.
  regime: Human AML patients at diagnosis, remission, and relapse; heterozygous somatic mutations in clonally
    expanded populations ranging from 0.1% to 50% allele frequency; xenograft repopulation at limiting
    dilution (~1 cell per 10⁵–10⁶).
  invariants: DNMT3a mutation persists in non-leukemic fractions across diagnosis, remission, and relapse;
    NPM1c is restricted to CD33+ blasts; mutation order DNMT3a → NPM1c → FLT3-ITD is consistent across
    patients.
failed_attempts:
- approach: Bulk sequencing of AML blasts at diagnosis to infer mutation order
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Bulk sequencing reveals all mutations present in the leukemic clone simultaneously, making
    it impossible to determine which mutation came first or which cell type was the cell of origin because
    every mutation is co-present in the same blast population [s:002][s:006].
  span: s:002
- approach: Observing clinically overt pre-leukemic phases (MDS, CML) as proxies for early AML evolution
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Only a minority of AML cases evolve from a preceding clinically overt phase; for the
    majority there is no observable pre-leukemic disease stage, so this approach cannot address the general
    case [s:005].
  span: s:005
- approach: Extrapolating from solid tumor pre-neoplastic lesion studies (breast, lung, skin, colon) to
    AML
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior studies identified early mutations in pre-neoplastic lesions of solid cancers,
    but whether clinically relevant clones could be traced to a non-tumorigenic cell in AML remained open
    because the relevant normal stem cell populations had never been sorted and genotyped independently
    from blasts [s:004].
  span: s:004
operator_interface:
  requires:
  - A mixed population containing both a confounded target subset and phenotypically separable non-target
    subsets
  - A molecular marker detectable at single-cell-resolution sensitivity (≥0.1% allele frequency)
  - A functional assay capable of testing repopulation or activity of isolated subpopulations
  - Prior knowledge of phenotypic surface markers that distinguish the confounding subset from non-confounding
    subsets
  produces:
  - Temporal ordering of mutations or events by their differential distribution across sorted subpopulations
  - Identification of a functionally validated ancestral or initiating subpopulation hidden within a mixed
    population
  - Quantitative allele-frequency or marker-frequency profile per subpopulation enabling clonal architecture
    inference
  conflicts_with:
  - When the confounding subset and non-confounding subsets share identical phenotypic surface markers,
    making physical separation impossible
  - When the molecular marker of interest is below the detection sensitivity limit of the genotyping assay
    in the relevant subpopulations
  - When the initiating event does not leave a persistent molecular trace in non-transformed descendant
    populations (e.g., fully replaced or extinct ancestral clone)
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Deploy high-resolution phenotypic sorting combined with high-sensitivity molecular genotyping
    to temporally decompose a mixed population into its constituent subpopulations, revealing the causal
    ordering of events by their differential presence across phenotypically defined fractions.

    '
  before_state: 'A heterogeneous population in which a target subset of interest is embedded within and
    indistinguishable from non-target subsets at the bulk level; all molecular markers are co-present
    in the aggregate, making temporal or causal ordering of events invisible.

    '
  obstacle: 'The confounding subset and the non-confounding subsets are molecularly co-mingled in bulk
    measurement, so the aggregate signal is a superposition that cannot be decomposed into temporally
    ordered components without physical separation.

    '
  transformation: 'Apply a multi-parameter phenotypic sorting gate (≥12 surface markers) to physically
    isolate phenotypically defined subpopulations from the mixed population, then independently genotype
    each isolated fraction with a high-sensitivity assay (detection limit ≤0.1%), producing a per-fraction
    molecular profile that reveals which markers are restricted to the target subset and which are distributed
    across non-target fractions, thereby establishing temporal ordering.

    '
  invariant_exploited: 'Early-arising molecular events are inherited by and persist in phenotypically
    normal descendant subpopulations, while late-arising events are restricted to the transformed subset;
    this differential distribution across phenotypically defined fractions is invariant to bulk averaging
    and becomes visible only after physical separation.

    '
  cost_paid: 'Requires extensive phenotypic characterization (12+ surface markers) to define sorting gates;
    requires highly sensitive genotyping (ddPCR at 0.1% detection limit) to detect low-frequency mutations
    in non-target fractions; requires functional xenograft assays to validate that identified subpopulations
    are biologically active; limited to systems where phenotypic markers cleanly separate the confounding
    subset from non-confounding subsets.

    '
  preconditions:
  - The mixed population contains subpopulations distinguishable by phenotypic surface markers at >95%
    post-sort purity
  - A molecular marker exists that is differentially distributed between the target and non-target subpopulations
  - The genotyping assay has sufficient sensitivity (≤0.1% allele frequency) to detect the marker in non-target
    fractions
  - A functional assay (e.g., limiting-dilution transplantation) exists to validate biological activity
    of isolated subpopulations
  failure_modes:
  - When the confounding subset cannot be phenotypically separated from non-confounding subsets (no clean
    sorting gate exists)
  - When the initiating molecular event is erased or fully replaced in non-transformed descendants, leaving
    no persistent trace in normal-looking fractions
  - When the molecular marker frequency in non-target fractions falls below the assay detection limit,
    producing false-negative assignments
  - When phenotypic sorting introduces selection bias that alters the relative frequencies of subpopulations,
    distorting the inferred clonal architecture
sources:
- id: PMC-4991939
  title: Identification of pre-leukaemic haematopoietic stem cells in acute leukaemia
  url: https://doi.org/10.1038/nature13038
solves:
- P-identification-of-pre-leukaemic-haematopoietic-stem-cell
uses:
- high-resolution-phenotypic-fraction-sorting
- high-sensitivity-ddpcr-genotyping
- limiting-dilution-xenograft-functional-assay
breaks_obstacle:
- heterogeneous-population-identity-ambiguity
- correlational-expression-data-insufficient-for-causal-niche-identification
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a6dfe5650348
  domain_engineer:
    role: eng-14
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 60.62
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** AML is typically diagnosed without observation of a pre-leukemic phase, so the cell of origin, the nature of initiating lesions, and the order of subsequent mutations remained poorly understood because by the time disease is visible, the blast population already carries every mutation and masks which came first [s:002].
- **What Changed:** The authors sorted highly purified, phenotypically defined non-leukemic stem, progenitor, and mature cell fractions from AML patient blood using a 12-parameter FACS strategy, then tested each fraction by ddPCR for mutation status, revealing that DNMT3a mutations were present at high allele frequency in HSCs and progenitors *without* the NPM1c mutation that was co-present in blasts [s:007][s:006].
- **What Moved:** DNMT3a-mutated HSCs showed a multilineage repopulation advantage over non-mutated HSCs in xenografts, establishing them as functional pre-leukemic HSCs (preL-HSC) that survive chemotherapy and persist in remission samples [s:002][s:008].
- **One-Sentence Insight:** DNMT3a mutation arises early in AML evolution in a hematopoietic stem cell, creating a clonally expanded pre-leukemic pool from which AML later evolves after additional mutations like NPM1c are acquired [s:013].
- **The Trick:** Separating phenotypically normal stem/progenitor cells from leukemic blasts by high-resolution flow sorting, then genotyping each fraction independently, reveals the temporal order of mutations because the early mutation persists in normal-looking cells while the late mutation is restricted to blasts [s:007][s:021].
- **Counterfactual:** Without sorting non-leukemic populations away from blasts, one would see only co-occurring DNMT3a and NPM1c mutations in the bulk tumor and conclude they arose together, missing the pre-leukemic stem cell entirely [s:006][s:007].

## 1. What Was the Problem?

Acute myeloid leukemia (AML) is a clonal disease arising from a single transformed cell, but the evolutionary trajectory from the first somatic mutation to full-blown leukemia had never been mapped in human patients [s:003]. The core problem was that AML is diagnosed only after the disease is clinically apparent, meaning researchers never observe the pre-leukemic phase in the same patient [s:002]. Prior knowledge from cancer genomics showed that relapse clones frequently do not evolve from the dominant diagnostic clone but instead trace back to minor subclones or undetected ancestral clones, implying that the initiating cell and its mutations are hidden at diagnosis [s:003]. Key unanswered questions included whether clinically relevant clones could be traced back to a non-tumorigenic cell, whether pre-cancerous ancestral clones persist after tumor development, and whether they survive treatment [s:004]. Human leukemia was particularly suited to addressing these questions because of deep understanding of normal hematopoiesis and the availability of functional assays for phenotypically defined populations at the single-cell level [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was that bulk sequencing of AML blasts at diagnosis reveals all mutations present in the leukemic clone simultaneously, making it impossible to determine which mutation came first or which cell type was the cell of origin [s:002][s:006]. Some AML cases evolve from a preceding clinically overt phase like MDS or CML, but for the majority of cases there is no observable pre-leukemic disease stage [s:005]. Prior studies had identified early mutations in pre-neoplastic lesions of breast, lung, skin, and colon cancers, but the question of whether clinically relevant clones could be traced to a non-tumorigenic cell in AML remained open [s:004]. The pioneering work of Fialkow in CML demonstrated that BCR-ABL1 arises in a multipotential HSC, but equivalent resolution for de novo AML was lacking [s:005]. Without the ability to isolate and genotype the normal-looking stem and progenitor cells separately from the blasts, the temporal order of mutations and the identity of the pre-leukemic ancestor were invisible [s:006][s:007].

## 3. What Solution Worked

The authors employed a high-resolution 12-parameter flow-cytometric sorting strategy to isolate phenotypically defined non-leukemic hematopoietic stem and progenitor populations—HSC/MPP, MLP, CMP, GMP, and MEP—along with mature B, T, and NK cells from the CD33-negative fraction of AML patient peripheral blood [s:007][s:021]. Each sorted population was then genotyped by droplet digital PCR (ddPCR) for DNMT3a and NPM1 mutations, with a detection limit of 1:1000 (0.1%) [s:019]. This revealed that DNMT3a mutations were present at variable allele frequencies across mature and progenitor populations without NPM1c, while NPM1c was found only in CD33+ blasts together with DNMT3a [s:007][s:025]. To prove that DNMT3a-mutated HSCs were functional pre-leukemic stem cells, the authors performed limiting-dilution xenograft assays in NSG mice, showing that DNMT3a-mutated HSCs generated multilineage engraftment with a competitive repopulation advantage [s:009][s:035]. Temporal sampling at diagnosis, remission, and relapse confirmed that DNMT3a-mutated cells persist through chemotherapy [s:008][s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Deep targeted sequencing (Tar-seq, ~250× read depth) of 103 leukemia genes in peripheral blood from 12 AML patients revealed DNMT3a mutations in 4 of 12 samples at ~50% allele frequency in blasts [s:006][s:016].
2. Critically, in 3 of those 4 patients, DNMT3a mutations were also detected in cultured T-cells at low allele frequency (1–20%), while NPM1c was found only in peripheral blood blasts, not T-cells, ruling out AML contamination of T-cell cultures [s:006][s:032].
3. High-resolution 12-parameter FACS sorting isolated HSC/MPP, MLP, CMP, GMP, MEP, and mature lymphoid populations from the CD33-negative fraction of 11 DNMT3a/NPM1c AML patients, achieving post-sort purity >95% [s:007][s:021].
4. ddPCR of each sorted fraction showed DNMT3a mutations present at variable allele frequency across stem/progenitor and mature populations without NPM1c, while NPM1c co-occurred with DNMT3a only in CD33+ blasts [s:007][s:025].
5. Temporal analysis of 5 patients at diagnosis, remission, and relapse showed DNMT3a allele frequency was similar or higher at remission compared to diagnosis, while NPM1c disappeared from non-blast populations at remission, proving DNMT3a-mutated cells survive chemotherapy [s:008][s:026].
6. Limiting-dilution xenografts of patient #11 peripheral blood mononuclear cells into NSG mice produced multilineage engraftment in 24 of 35 mice, with a calculated frequency of 1 repopulating HSC in 7.3×10⁵ cells, confirming DNMT3a-mutated HSCs are functional stem cells with repopulation capacity [s:009][s:028].
7. Historical xenograft data from 264 diagnostic AML samples showed 23% generated non-leukemic multilineage grafts, and 10 of 25 sequenced multilineage-graft samples (40%) came from patients bearing DNMT3a mutations, linking preL-HSC to xenograft engraftment [s:010][s:030].
8. The established mutation order—DNMT3a before NPM1c before FLT3-ITD—positions DNMT3a as the initiating event in HSCs, with NPM1c acquired later in GMP or MLP populations, driving progression to full AML [s:012][s:013][s:024].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified allele-frequency model for a heterozygous mutation in a clonally expanded population. If a founder HSC carries one mutant allele (heterozygous, allele frequency = 50%) and undergoes clonal expansion to replace a fraction *f* of the total hematopoietic compartment, then the measured allele frequency in a sorted population depends on whether that population is entirely derived from the mutant clone or is a mixture of mutant and wild-type cells [d:toy_check]. The ddPCR detection limit of 1:1000 (0.1%) means any allele frequency above 0.1% is detectable [s:019]. Below is a deterministic numpy check verifying that a heterozygous mutation at 50% allele frequency in a pure clone diluted by wild-type cells at fraction (1−f) yields the expected measured allele frequency:

```python
# [d:toy_check]
import numpy as np

# Heterozygous mutation: 1 mutant allele per cell out of 2 total alleles
# If fraction f of sorted population is from mutant clone,
# measured allele frequency = f * 0.5 (since mutant clone is het)
# plus (1-f) * 0.0 from wild-type cells

f = 0.6  # 60% of sorted cells are from mutant clone
mutant_allele_freq = f * 0.5 + (1 - f) * 0.0
assert np.isclose(mutant_allele_freq, 0.30), f"Expected 0.30, got {mutant_allele_freq}"

# Verify detection limit: 0.1% threshold
detection_limit = 0.001
assert mutant_allele_freq > detection_limit, "Signal below ddPCR detection limit"

# Check: if f=0.002, allele freq = 0.001, exactly at detection limit
f_edge = 0.002
edge_freq = f_edge * 0.5
assert np.isclose(edge_freq, detection_limit), f"Edge case failed: {edge_freq}"
```

This confirms that a heterozygous DNMT3a mutation in a clone comprising 60% of a sorted population yields a measured allele frequency of 30%, consistent with the variable allele frequencies observed across sorted fractions in the paper [s:025][d:toy_check].

## 6. Verification & Where It Breaks

The study verified its findings through multiple independent approaches: deep targeted sequencing at ~250× coverage for initial discovery [s:016], ddPCR with 0.1% detection sensitivity for validation across sorted populations [s:019], Sanger sequencing of 71 additional normal-karyotype AML samples [s:006], and functional xenograft repopulation assays in NSG mice with limiting-dilution analysis using ELDA software [s:009][s:023]. Temporal sampling at diagnosis, remission, and relapse in 5 patients provided longitudinal confirmation that DNMT3a-mutated cells persist through chemotherapy while NPM1c-bearing blasts are eliminated [s:008]. However, the study has clear boundaries: it examined only DNMT3a and NPM1 mutations in the context of AML, and the preL-HSC model was established for patients with DNMT3a mutations, which account for approximately 25% of adult AML cases [s:012]. For patients with IDH1/2 mutations, preL-HSC were suggested but not conclusively proven, as mutation testing was not available for the xenograft samples that generated multilineage grafts [s:010]. The finding that DNMT3a mutations appear in healthy adults at a frequency of 0.066% (3 in 4545) raises the possibility that these are acquired somatic mutations from clonally expanded HSCs rather than true germline variants, but definitive proof of pre-leukemic origin in healthy individuals was not provided [s:011]. The authors note that whether preL-HSCs are the direct reservoir of relapse requires future phylogenetic single-cell lineage analysis to establish [s:014].
