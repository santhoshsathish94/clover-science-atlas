---
schema_version: '2.1'
id: PMC-7145624
kind: solved_problem
title: 'CARD 2020: antibiotic resistome surveillance with the comprehensive antibiotic
  resistance database'
year: 2019
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 80cbd74a02e917939843ca7122ca3797ec66aba0d02cc18dd5440385a7090fb3
one_sentence_insight: CARD tames chaotic antimicrobial-resistance data by forcing
  every curated determinant through a strict ontological tagging system that links
  molecular sequences to clinical phenotypes.
the_trick: CARD imposes a four-tag classification hierarchy—AMR Gene Family, Resistance
  Mechanism, Drug Class, and specific Antibiotic—on every curated entry, turning an
  unstructured pile of gene names into a navigable ontology graph. It then gates inclusion
  behind a hard experimental-evidence filter requiring peer-reviewed MIC elevation
  data, which eliminates noisy or speculative annotations before they ever enter the
  database.
counterfactual: Without the controlled vocabulary and strict curation gate, historical
  gene variants (especially β-lactamases) accumulate unstandardized names across databases,
  producing conflicting resistance predictions and making cross-study surveillance
  impossible.
enabling_conditions:
- Expert human curation pipeline capable of assigning and validating ontological classification
  tags
- Peer-reviewed experimental MIC evidence available as an inclusion gate for each
  determinant
- Standardized detection models (PHM, PVM, RVM, POM) with curated BLAST bit-score
  thresholds and mutation parameters
- Harmonization agreements with external databases (NCBI NARMS, ResFinder, MEGARes)
  to resolve cross-database conflicts
problem_structure:
  objects: Molecular sequences (DNA, protein, rRNA), curated resistance determinants,
    ontological terms linked by typed relations (is_a, part_of, confers_resistance_to_drug_class),
    and detection models parameterized by bit-score thresholds and mutation profiles.
  unknown: A reliable mapping from raw genomic or metagenomic sequence data to clinical
    resistance phenotype (MIC elevation) for any given pathogen-determinant pair.
  constraints: Every determinant must carry a complete four-tag ontological path;
    inclusion requires peer-reviewed experimental MIC evidence; taxonomy must track
    NCBI name changes; detection models must distinguish wild-type basal expression
    from clinically resistant overexpression.
  objective: Maximize coverage of known resistance determinants while maintaining
    zero annotation imprecision—every prediction must be traceable to a curated, experimentally
    validated ontological entry.
  regime: High-diversity, high-volume regime with thousands of AMR publications per
    year, hundreds of thousands of indexed sequences, and taxonomic churn requiring
    continuous harmonization.
  invariants: Each curated determinant maps to exactly one ontological path; the four
    primary classification tags are mandatory; BLAST bit-score thresholds and mutation
    parameters are fixed per model and versioned with the database release.
failed_attempts:
- approach: Purely computational or automated prediction of AMR determinants without
    expert curation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Automated pipelines included AMR genes predicted by in silico methods
    but never experimentally characterized, so different tools produced contradictory
    results for the same genome, making it impossible to identify which predictions
    reflected true resistance.
  span: s:009
- approach: Simple presence/absence detection of resistance genes without modeling
    regulatory mutations
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Resistance mechanisms driven by protein overexpression—caused by
    mutations in regulatory proteins—could not be captured by binary gene detection,
    because the wild-type protein and the overexpressing mutant share the same sequence
    identity and both appear "present."
  span: s:020
- approach: Uncoordinated database curation with ad-hoc naming conventions (e.g.,
    ResFinder, ARG-ANNOT, NCBI β-lactamase catalog)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Each database assigned new names to every sequence variant found
    in the literature without standardized nomenclature, resulting in large content
    differences between databases and annotation imprecision in downstream tools like
    RGI.
  span: s:009
operator_interface:
  requires:
  - Raw molecular sequences (nucleotide or protein) from genomic or metagenomic samples
  - A controlled vocabulary with at least four orthogonal classification axes (gene
    family, mechanism, drug class, target)
  - Expert-curated reference determinants with experimentally validated phenotype
    evidence (e.g., elevated MIC)
  - Sequence alignment infrastructure supporting bit-score thresholding and mutation-position
    lookup
  produces:
  - Standardized, ontology-tagged resistance predictions (gene family, mechanism,
    drug class, specific antibiotic) from raw sequence input
  - Harmonized, machine-readable resistance determinant graph with typed semantic
    relations (is_a, part_of, confers_resistance_to)
  - Reproducible, database-agnostic resistance annotations comparable across independent
    tools and labs
  conflicts_with:
  - Novel resistance mechanisms lacking peer-reviewed experimental phenotype evidence
    are excluded (blind spot)
  - Highly divergent homologs falling below curated bit-score thresholds are missed
    despite conferring resistance
  - Overexpression driven by uncurated promoter or regulatory mutations outside curated
    model parameters is undetected
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A heterogeneous, unstandardized data landscape is reduced to a unified
    detection interface by enforcing a strict expert-curated controlled vocabulary
    with orthogonal classification axes and typed semantic relations, then applying
    a conjunction of homology-threshold matching and specific-mutation verification
    against curated reference determinants to map raw inputs to standardized, interpretable
    outputs.

    '
  before_state: 'A chaotic collection of sequence variants with inconsistent naming,
    missing reference sequences, conflicting annotations across independent databases,
    and no standardized mapping from raw molecular sequences to validated phenotype
    labels.

    '
  obstacle: 'Unstandardized nomenclature and annotation imprecision across independent
    databases prevent reliable cross-database comparison and reproducible phenotype
    prediction; automated predictions include unvalidated determinants, and the biological
    complexity of resistance mechanisms (e.g., overexpression via regulatory mutations)
    cannot be captured by simple presence/absence detection.

    '
  transformation: '(1) Enforce a strict curation filter requiring peer-reviewed experimental
    phenotype evidence (e.g., elevated MIC over controls) to admit a determinant.
    (2) Organize admitted determinants into a controlled ontology with four orthogonal
    classification axes and typed semantic relations (is_a, part_of, confers_resistance_to).
    (3) Apply classification tagging so every determinant carries a unique ontological
    path. (4) Build detection models (homology-threshold models, variant models, overexpression
    models) parameterized by curated bit-score cutoffs and specific mutation positions.
    (5) At inference time, predict resistance via conjunction: sequence homology above
    threshold AND presence of required mutation(s).

    '
  invariant_exploited: 'The ontological hierarchy guarantees that every admitted determinant
    occupies a unique, unambiguous path through orthogonal classification axes, making
    the mapping from input sequence to phenotype label deterministic and reproducible
    across independent analyses—provided the determinant has been experimentally validated
    and curated.

    '
  cost_paid: '(1) High expert-curation cost: every determinant requires manual review
    against peer-reviewed experimental evidence. (2) Coverage blind spot: biologically
    real but unpublished or unvalidated mechanisms are excluded. (3) Threshold sensitivity:
    highly divergent homologs below curated bit-score cutoffs are missed. (4) Taxonomy
    maintenance burden: external taxonomy updates must be tracked and propagated.

    '
  preconditions:
  - A domain with sufficient peer-reviewed experimental evidence to build a curated
    reference set
  - Ability to define at least two orthogonal classification axes that partition the
    determinant space
  - Sequence alignment infrastructure capable of bit-score computation and mutation-position
    lookup
  - Expert curators available to enforce strict admission criteria and resolve cross-database
    conflicts
  failure_modes:
  - Novel mechanisms without experimental phenotype evidence are systematically excluded,
    creating a coverage blind spot
  - Evolutionarily distant homologs falling below curated bit-score thresholds are
    missed despite conferring the phenotype
  - Overexpression or regulatory mechanisms driven by mutations outside curated model
    parameters escape detection
  - External taxonomy changes not propagated to the ontology cause mapping failures
    in downstream prevalence calculations
sources:
- id: PMC-7145624
  title: 'CARD 2020: antibiotic resistome surveillance with the comprehensive antibiotic
    resistance database'
  url: https://doi.org/10.1093/nar/gkz935
solves:
- P-card-2020-antibiotic-resistome-surveillance-with-the-com
uses:
- expert-curated-strict-curation-filter
- controlled-vocabulary-ontological-tagging
- homology-threshold-plus-mutation-conjunction
breaks_obstacle:
- unstandardized-nomenclature-fragmentation
- annotation-imprecision-across-databases
- raw-sequence-to-phenotype-mapping-gap
depends_on: []
combines_with:
- W3001897055
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 63.09
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** CARD solves the problem of chaotic, unstandardized antimicrobial resistance (AMR) data by enforcing a strict, expert-curated ontological framework (the ARO) that links molecular sequences directly to clinical resistance phenotypes via standardized detection models [s:004][s:009].
- **The Trick:** The system employs a "Classification Tagging" paradigm where every curated AMR determinant is forced to have an ontological path including four primary tags: AMR Gene Family, Resistance Mechanism, Drug Class, and specific Antibiotic, transforming a complex graph into an interpretable hierarchy [s:012][s:015].
- **Counterfactual:** Without this controlled vocabulary and "Strict" curation requiring experimental evidence of elevated MIC, the field would suffer from "annotation imprecision" where historical variants (like β-lactamases) lack standardized names, leading to conflicting data between databases and unreliable clinical predictions [s:009][s:012].

## 1. What Was the Problem?
The primary bottleneck in combating antimicrobial resistance (AMR) is the lack of a harmonized, high-quality reference database for molecular sequences [s:003]. With AMR publications exceeding 5000 per year, the sheer volume of data creates a "withered antibiotic discovery pipeline" exacerbated by poor stewardship and misuse [s:003][s:017]. Existing databases often lacked clear nomenclature for AMR gene families, making it difficult to standardize surveillance of resistance determinants [s:003].

Specifically, the "ResFinder, ARG-ANNOT and NCBI's catalog of β-lactamase alleles" comparison revealed a "large number of historical β-lactamases without associated peer-reviewed publication" [s:009]. This led to a situation where every sequence variant was given a new name in the literature, and reference sequences were missing from central databases [s:009]. This fragmentation resulted in "annotation imprecision" by tools like the Resistance Gene Identifier (RGI) and significant content differences between databases [s:009]. The problem was not just data scarcity, but data chaos—preventing the reliable "molecular epidemiology" needed for global health security [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches failed because they could not handle the complexity of the "Antibiotic Resistance Ontology" (ARO) without expert human curation [s:004]. Automated or purely computational predictions often included "AMR genes predicted by in silico methods, but not experimentally characterized," which CARD explicitly excludes from its primary curation to ensure reliability [s:009]. This lack of a "gold standard" meant that different tools produced different results for the same genome [s:009].

Furthermore, the biological reality of resistance mechanisms—such as "protein overexpression" caused by mutations in regulatory proteins—was difficult to model with simple presence/absence detection [s:020]. Previous models struggled to distinguish between wild-type proteins with basal expression and mutant complexes with "clinical resistance" due to overexpression [s:020]. The bottleneck was the inability to map "raw DNA sequence" to "clinical phenotype" (MIC elevation) reliably across diverse pathogens without a standardized "controlled vocabulary" [s:004][s:019].

## 3. What Solution Worked
The solution implemented by CARD is the integration of "molecular biology, biochemistry and bioinformatics within an ontological framework" [s:004]. The core of this solution is the "Antibiotic Resistance Ontology (ARO)," which organizes data using controlled vocabularies like the "CARD Model Ontology (MO)" and "Relations Ontology (RO)" [s:004]. This ensures that every data point has a defined semantic relationship, such as `confers_resistance_to_drug_class` or `has_part` [s:006].

To make this usable, CARD introduced "AMR detection models" including "Protein Homolog Models (PHM)," "Protein Variant Models (PVM)," "rRNA gene variant models (RVM)," and "Protein Overexpression Models (POM)" [s:019][s:020]. These models use "curated BLAST(P/N) bit score cut-offs" and specific mutation parameters to predict resistance [s:019]. The "Resistance Gene Identifier (RGI) software version 5" utilizes these models to predict resistomes from genomic and metagenomic data, supporting "Perfect, Strict and Loose" annotation paradigms [s:016][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Strict Curation Standard:** CARD enforces a rule that AMR determinants must be described in "peer-reviewed scientific publication" with "clear experimental evidence of elevated minimum inhibitory concentration (MIC) over controls" [s:009]. This filters out noise and ensures high confidence [s:009].
2. **Ontological Structuring:** Data is organized using the ARO, where terms are linked via relationships like `is_a` or `part_of` [s:006]. This creates a machine-readable graph of resistance mechanisms [s:004].
3. **Classification Tagging:** To solve the complexity issue, curators apply "seven types of classification tags," specifically four primary tags: "AMR Gene Family," "Drug Class," "Resistance Mechanism," and "Antibiotic" [s:012][s:015]. This allows for "easy interpretation of resistome predictions" [s:015].
4. **Model Expansion:** The database expanded its detection logic to include "Protein Overexpression Models (POM)" for efflux complexes where "key mutations result in overexpression and clinical resistance," and "rRNA gene variant models (RVM)" [s:020].
5. **Software Integration:** The RGI software v5 was updated to use these models, employing "open reading frame prediction with Prodigal" and "sequence alignment with BLAST or DIAMOND" to generate predictions [s:022].
6. **Global Harmonization:** CARD engaged in data harmonization with "NCBI National Database of Antibiotic Resistant Organisms" and established the "AMR_Curation" repository to resolve conflicts with other databases like Resfinder and MEGARes [s:028][s:029].

## 5. Concrete Walkthrough / Core Equation
We can model the "Strict" prediction logic of the RGI software using a set-based approach. The paper states that RGI uses "curated BLAST(P/N) bit score cut-offs" and "mutations known to predict AMR" [s:016][s:019].

For a "Protein Variant Model" (PVM), a prediction is valid only if the sequence matches the reference (via bit score) AND contains the specific resistance mutation [d:toy_check].

**Toy Example:**
Consider a "Protein Variant Model" for a gene `gyrA` (fluoroquinolone resistance) [d:toy_check].
*   **Reference Sequence:** `Ref_GyrA` [d:toy_check]
*   **Bit Score Threshold:** $T_{bit} = 100.0$ [d:toy_check]
*   **Required Mutation:** $M_{res} = "S83L"$ (Serine to Leucine at position 83) [d:toy_check]

We simulate two query proteins: [d:toy_check]
1.  **Query A (Resistant):** High similarity to `Ref_GyrA`, contains mutation `S83L` [d:toy_check]
2.  **Query B (Susceptible):** High similarity to `Ref_GyrA`, but has wild-type `S83` (no mutation) [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def predict_resistance_pvm(query_bit_score, query_mutation, threshold_bit, required_mutation):
    """
    Simulates CARD's Protein Variant Model (PVM) logic described in [s:019] and [s:016].
    Logic: Prediction = (BitScore >= Threshold) AND (Mutation == Required)
    """
    # Condition 1: Sequence Homology (BLAST bit score cut-off)
    # [s:019] mentions "curated BLAST(P/N) bit score cut-off"
    is_homologous = query_bit_score >= threshold_bit

    # Condition 2: Specific Mutation Check
    # [s:019] mentions "detection of specific curated non-synonymous mutations"
    has_resistance_mutation = (query_mutation == required_mutation)

    # Strict Prediction Logic
    is_resistant = is_homologous and has_resistance_mutation

    return is_resistant

# Parameters from "Curated Model"
THRESHOLD = 100.0
REQUIRED_MUT = "S83L"

# Case 1: Resistant Strain (High score, correct mutation)
score_res = 150.0
mut_res = "S83L"
pred_res = predict_resistance_pvm(score_res, mut_res, THRESHOLD, REQUIRED_MUT)

# Case 2: Susceptible Strain (High score, wild-type mutation)
score_sus = 145.0
mut_sus = "S83"  # Wild type
pred_sus = predict_resistance_pvm(score_sus, mut_sus, THRESHOLD, REQUIRED_MUT)

# Verification
assert pred_res == True, "Resistant strain should be detected"
assert pred_sus == False, "Susceptible strain (wild type) should NOT be detected as resistant"
print(f"Resistant Prediction: {pred_res}")
print(f"Susceptible Prediction: {pred_sus}")
```

## 6. Verification & Where It Breaks
The validity of CARD's predictions relies heavily on the "Strict" curation paradigm, which requires "experimental evidence of elevated minimum inhibitory concentration (MIC) over controls" [s:009]. If a resistance mechanism exists biologically but has not been published in a peer-reviewed journal with MIC data, it is excluded from the primary CARD database [s:009]. This creates a "blind spot" for novel or poorly studied resistance mechanisms in environmental or non-clinical samples [s:009].

The system also faces challenges with "taxonomy updates." CARD must "detect microbial name changes at NCBI" (e.g., *Enterobacter aerogenes* to *Klebsiella aerogenes*) to maintain accuracy [s:010]. If the underlying taxonomy in NCBI changes and CARD has not updated, or if a pathogen is misidentified in the input genome, the "NCBITaxon" mapping [s:004] will fail, leading to incorrect prevalence calculations in the "Resistomes & Variants" module [s:024].

Furthermore, while the "Protein Overexpression Models (POM)" address efflux pumps, they rely on "mutations often associated with regulatory proteins" [s:020]. If a resistance mechanism involves overexpression driven by a promoter mutation that is not yet curated or understood (not in the "POM" parameters), the RGI software will likely miss it, as it primarily scans for "non-synonymous substitutions" in the provided models [s:022]. The reliance on "BLAST bit score cut-offs" [s:019] also means that highly divergent homologs (evolutionarily distant variants) might fall below the threshold and be missed, despite conferring resistance [s:019].
