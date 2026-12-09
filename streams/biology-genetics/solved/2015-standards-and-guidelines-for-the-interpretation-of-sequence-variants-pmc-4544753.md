---
schema_version: '2.1'
id: PMC-4544753
kind: solved_problem
title: 'Standards and guidelines for the interpretation of sequence variants: a joint
  consensus recommendation of the American College of Medical Genetics and Genomics
  and the Association for Molecular Pathology'
year: 2015
streams:
- biology-genetics
solved_by: Human
epistemic_status: clinical_consensus
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9fe629470e8f51715b4a2699db4fcc2595a166487bc9dbb8366f4d517d9b0d0c
one_sentence_insight: A five-tier variant classification system with weighted qualitative
  evidence criteria replaced the ambiguous mutation-versus-polymorphism binary, enabling
  reproducible clinical variant interpretation.
the_trick: The workgroup designed two parallel evidence tables—one for pathogenic
  and one for benign classifications—where each criterion carries a qualitative weight
  (very strong, strong, moderate, supporting) rather than a numeric point value, and
  a deterministic lookup table maps criterion combinations to one of five classification
  tiers. This avoids false quantitative precision while still producing reproducible,
  auditable classifications across laboratories.
counterfactual: Without the qualitative weighting scheme, a point-based system would
  imply a level of quantitative understanding of each evidence criterion that is not
  scientifically supported, and the inherent complexity of integrating heterogeneous
  genetic evidence would be lost to spurious arithmetic precision.
enabling_conditions:
- Standardized HGVS nomenclature with defined sequence reference prefixes (g., c.,
  p., m.) and ATG as position 1
- Availability of population frequency databases (e.g., gnomAD) with verified curation
  methods and genome build compliance
- Consensus governance by a multi-stakeholder workgroup (ACMG and AMP) validated through
  surveys of over 100 laboratories and open workshops
- Deterministic scoring rules (Table 5) that map criterion combinations to classification
  tiers without requiring numeric point arithmetic
- Requirement that every pathogenicity assertion be reported with respect to a specific
  condition and inheritance pattern
problem_structure:
  objects: Sequence variants (single nucleotide changes, insertions, deletions, nonsense,
    missense) observed in human genes, each associated with heterogeneous evidence
    from population databases, functional assays, segregation data, case-control studies,
    and in-silico predictions.
  unknown: A single classification tier (pathogenic, likely pathogenic, uncertain
    significance, likely benign, or benign) for each variant with respect to a specified
    condition and inheritance pattern.
  constraints: Evidence sources are heterogeneous and non-commensurable (frequency
    data, functional assays, segregation, computational predictions); population databases
    may contain pathogenic variants and lack phenotypic depth; in-silico tools are
    only 65–80% accurate with low specificity; disease databases may contain incorrectly
    classified variants including claims published without primary evidence review.
  objective: Assign each variant to exactly one of five classification tiers in a
    reproducible manner across laboratories, ensuring that all assertions of pathogenicity
    are condition-specific and evidence-grounded.
  regime: Clinical molecular diagnostics operating at scale due to next-generation
    sequencing, spanning genotyping, single genes, gene panels, exomes, genomes, and
    transcriptomes, applied to Mendelian (not complex or somatic) disorders.
  invariants: Each variant receives exactly one classification tier; pathogenicity
    is always reported relative to a specific condition and inheritance pattern; the
    same combination of evidence criteria always maps to the same classification tier
    regardless of which laboratory applies the rules.
failed_attempts:
- approach: Original ACMG guidance (pre-2015) providing categories and an algorithm
    without defined terms or detailed classification criteria
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The original guidance offered interpretative categories and an algorithm
    but lacked defined terms and detailed variant classification criteria, leaving
    laboratories to apply inconsistent standards and producing non-reproducible classifications
    across labs.
  span: s:003
- approach: Disease-specific guidelines (e.g., breast cancer, colon cancer, cystic
    fibrosis) applied as a universal framework
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing disease-specific guidelines were useful in their specific
    clinical settings but could not be generalized to all Mendelian genes across different
    laboratory contexts, leaving a gap for the vast majority of genes lacking dedicated
    guidelines.
  span: s:007
- approach: Point-based numeric scoring system for combining evidence criteria
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Assigning specific numeric points to each criterion implied a quantitative
    level of understanding of each criterion that was not scientifically supported
    and failed to account for the complexity of interpreting heterogeneous genetic
    evidence.
  span: s:006
- approach: Reliance on population frequency databases as definitive evidence of benignity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Population databases contained pathogenic variants and lacked extensive
    functional or phenotypic information, making them unreliable as sole evidence
    sources for classifying variants as benign.
  span: s:014
- approach: Reliance on disease databases containing previously published variant
    classifications
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Disease databases often contained incorrectly classified variants,
    including claims published in peer-reviewed literature without primary evidence
    review, propagating errors through the classification pipeline.
  span: s:015
- approach: In-silico prediction tools as primary evidence for missense variant pathogenicity
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: In-silico prediction tools for missense variants were only 65–80%
    accurate with low specificity, over-predicting deleterious effects and making
    them unsuitable as sole evidence for clinical assertions.
  span: s:021
operator_interface:
  requires:
  - A set of heterogeneous evidence items each independently assessable and assignable
    to a qualitative weight tier
  - A finite, enumerable set of classification tiers with a deterministic combination
    rule
  - A standardized naming/nomenclature system for unambiguous item identification
  produces:
  - A single reproducible classification tier from any combination of weighted evidence
    items
  - Cross-laboratory reproducibility of classification decisions
  - An explicit uncertain category for cases where evidence is insufficient
  conflicts_with:
  - Domains requiring continuous quantitative scoring rather than discrete tier assignment
  - Contexts where evidence items are not independently assessable or where inter-criteria
    correlations are strong
  - Systems where the set of classification tiers is infinite or continuously ordered
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace an ambiguous binary classification with a finite ordered
    set of tiers, map heterogeneous qualitative evidence items to weighted tiers,
    and combine them via a deterministic lookup table to yield a single reproducible
    classification.

    '
  before_state: 'A heterogeneous body of evidence items (population frequency, functional
    assays, segregation data, computational predictions) must be synthesized into
    a single classification decision, but the existing framework offers only a binary
    label (harmful vs. harmless) with no defined terms, no weighting scheme, and no
    combination rules, leading to inconsistent and irreproducible decisions across
    independent assessors.

    '
  obstacle: 'Assigning arbitrary numeric point values to each evidence criterion implies
    a level of quantitative understanding not scientifically supported, while a purely
    qualitative binary label cannot capture gradations of evidence strength or produce
    reproducible decisions across independent assessors.

    '
  transformation: '(1) Replace the binary label with a finite ordered set of five
    classification tiers. (2) Assign each evidence item a qualitative weight tier
    (e.g., very strong, strong, moderate, supporting) rather than a numeric score.
    (3) Define a deterministic lookup table mapping every admissible combination of
    weight tiers to exactly one classification tier, eliminating assessor discretion
    in the final combination step.

    '
  invariant_exploited: 'Monotonicity of evidence strength: stronger evidence in any
    single dimension should never decrease the classification tier, and the combination
    rule must be monotone with respect to the total order on tiers. The qualitative
    weighting preserves ordinal relationships without requiring cardinal arithmetic.

    '
  cost_paid: 'A larger proportion of items fall into the uncertain/intermediate tier
    because the system is intentionally more stringent than prior practice; the system
    requires ongoing curation as evidence quality and domain knowledge evolve; it
    does not produce a continuous confidence score.

    '
  preconditions:
  - Evidence items must be independently assessable and assignable to one of the predefined
    qualitative weight tiers
  - A standardized nomenclature must exist so that each evidence item is unambiguously
    identified across assessors
  - The domain must admit a finite, enumerable set of classification tiers (not a
    continuous scale)
  - Evidence sources must be vetted for independence and known contamination
  failure_modes:
  - When evidence items are highly correlated (e.g., multiple computational predictors
    of the same variant), the system over-counts independent support, inflating the
    classification tier
  - When the domain is too complex for a finite tier set (e.g., polygenic or multifactorial
    contexts), the discrete tiers lose resolution and the classification becomes uninformative
  - When a critical evidence type is missing from the predefined criteria table, the
    system defaults to uncertain even when strong domain-specific evidence exists
    outside the table
  - When the underlying scientific understanding of a criterion's weight changes over
    time, the static lookup table becomes stale and requires periodic recalibration
sources:
- id: PMC-4544753
  title: 'Standards and guidelines for the interpretation of sequence variants: a
    joint consensus recommendation of the American College of Medical Genetics and
    Genomics and the Association for Molecular Pathology'
  url: https://doi.org/10.1038/gim.2015.30
solves:
- P-standards-and-guidelines-for-the-interpretation-of-seque
uses:
- qualitative-weighted-evidence-criteria
- deterministic-lookup-table-scoring
- standardized-terminology-replacement
breaks_obstacle:
- binary-mutation-vs-polymorphism-ambiguity
- inconsistent-laboratory-interpretation-standards
- false-quantitative-precision-of-point-systems
depends_on:
- id: PMC-2719288
  span: s:011
- id: ARXIV-1011.0765
  span: s:011
- id: ARXIV-1111.2998
  span: s:011
- id: PMC-3795411
  span: s:011
- id: PMC-4271533
  span: s:011
- id: PMC-4383874
  span: s:011
combines_with:
- PMC-3329765
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 58.39
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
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

- **One-Sentence Insight:** The ACMG/AMP workgroup replaced the ambiguous "mutation vs. polymorphism" binary with a five-tier classification system (pathogenic, likely pathogenic, uncertain significance, likely benign, benign) backed by weighted, numbered evidence criteria that can be systematically combined to assign a single classification tier to any sequence variant [s:008][s:027].
- **The Trick:** Rather than assigning arbitrary numeric point values to each evidence criterion, the workgroup used a qualitative weighting scheme (very strong, strong, moderate, supporting for pathogenic evidence; stand-alone, strong, supporting for benign evidence) combined through deterministic scoring rules in a lookup table, avoiding false quantitative precision while still producing reproducible classifications [s:006][s:027].
- **Counterfactual:** Had the workgroup adopted the majority-favored point system, each criterion would carry a fixed numeric weight implying a level of quantitative understanding not currently supported by science, and the complexity of interpreting genetic evidence would be lost [s:006].

## 1. What Was the Problem?

Clinical molecular laboratories were detecting novel sequence variants at unprecedented scale due to next-generation sequencing, spanning genotyping, single genes, gene panels, exomes, genomes, transcriptomes, and epigenetic assays [s:002]. The previous ACMG recommendations provided interpretative categories and an algorithm but lacked defined terms and detailed variant classification guidance [s:003]. The terms "mutation" and "polymorphism" led to confusion because they carried incorrect assumptions of pathogenic and benign effects respectively [s:008]. Laboratories needed a uniform nomenclature and a standardized, weighted criteria system to ensure unambiguous variant designation and enable effective sharing of genomic information [s:011]. Without such standards, variants were being reported as "causative" of disease without sufficient supporting evidence, and healthcare providers were acting on these assertions by altering treatment or surveillance [s:026].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The original ACMG guidance offered categories and an algorithm but no defined terms or detailed classification criteria, leaving laboratories to apply inconsistent standards [s:003]. Existing disease-specific guidelines for breast cancer, colon cancer, and cystic fibrosis were useful in their specific settings but could not be generalized to all Mendelian genes across different laboratory contexts [s:007]. A point-based scoring system was considered but rejected because assigning specific numeric points to each criterion implied a quantitative level of understanding of each criterion that was not scientifically supported and failed to account for the complexity of interpreting genetic evidence [s:006]. Population databases contained pathogenic variants and lacked extensive functional or phenotypic information, while disease databases often contained incorrectly classified variants including claims published in peer-reviewed literature without primary evidence review [s:014][s:015]. In-silico prediction tools for missense variants were only 65–80% accurate and had low specificity, over-predicting deleterious effects [s:021].

## 3. What Solution Worked

The workgroup developed a two-table criteria system: one table for classifying pathogenic or likely pathogenic variants (Table 3) and one for benign or likely benign variants (Table 4) [s:027]. Each pathogenic criterion is weighted as very strong (PVS1), strong (PS1–4), moderate (PM1–6), or supporting (PP1–5), and each benign criterion as stand-alone (BA1), strong (BS1–4), or supporting (BP1–6) [s:027]. These criteria are combined according to deterministic scoring rules in Table 5 to select one of five classification tiers [s:027]. The system requires that all assertions of pathogenicity be reported with respect to a specific condition and inheritance pattern (e.g., "c.1521_1523delCTT (p.Phe508del), pathogenic, cystic fibrosis, autosomal recessive") [s:008]. The approach was validated through surveys of over 100 laboratories, a workshop with over 50 attendees, and internal testing by workgroup members using previously classified variants [s:004][s:005][s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Standardize terminology:** Replace "mutation" and "polymorphism" with "variant" plus one of five modifiers (pathogenic, likely pathogenic, uncertain significance, likely benign, benign), always reported with respect to a condition and inheritance pattern [s:008].
2. **Adopt HGVS nomenclature:** Use Human Genome Variation Society nomenclature with sequence references (g., c., p., m.) and the ATG translation initiation codon as position 1, noting three specific exceptions including continued use of "X" for nonsense variants [s:011][s:012].
3. **Curate evidence from databases with caution:** Verify database update frequency, curation methods, HGVS nomenclature compliance, genome build, analytical accuracy, and source independence before using population or disease databases [s:016].
4. **Apply weighted criteria:** Select applicable criteria from Tables 3 and 4 based on observed evidence (e.g., PVS1 for null variants in genes where loss of function is a known mechanism, PS4 for case-control frequency data, PM2 for absent population frequency) [s:027][s:029][s:040].
5. **Combine via scoring rules:** Use Table 5 rules to map the combination of selected criteria to one of the five classification tiers, ensuring reproducibility across laboratories [s:027].
6. **Validate with functional and segregation data:** Use functional assays that closely reflect the biological environment (e.g., direct enzymatic function from biopsied tissue) and de novo observation with confirmed parentage as strong evidence [s:038][s:036][s:037].

## 5. Concrete Walkthrough / Core Equation

Consider a toy variant classification scenario: a novel nonsense variant in a gene where loss-of-function is the established disease mechanism, absent from population databases, observed de novo with confirmed parentage, and matching the gene's phenotype with high specificity [d:toy_check]. We model the ACMG scoring rules as a deterministic mapping from criterion combinations to classification tiers. The key identity to verify is that the combination {PVS1, PM2, PP3, PP4} maps to "Likely Pathogenic" under the ACMG rules, while {PVS1, PS2, PM2} maps to "Pathogenic" [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# ACMG scoring rules (simplified from Table 5)
# Criteria weights: PVS1=very_strong, PS=strong, PM=moderate, PP=supporting
# BA=standalone, BS=strong_benign, BP=supporting_benign

def classify(pvs1=0, ps_count=0, pm_count=0, pp_count=0,
             ba=0, bs_count=0, bp_count=0):
    """Deterministic ACMG classification rules (simplified)."""
    if ba >= 1:
        return "Benign"
    if bs_count >= 2:
        return "Benign"
    if bs_count == 1 and bp_count >= 1:
        return "Likely Benign"
    if pvs1 >= 1 and ps_count >= 1:
        return "Pathogenic"
    if pvs1 >= 1 and pm_count >= 2:
        return "Likely Pathogenic"
    if pvs1 >= 1 and pm_count == 1 and pp_count >= 1:
        return "Likely Pathogenic"
    if ps_count >= 2:
        return "Pathogenic"
    if ps_count == 1 and pm_count >= 2:
        return "Likely Pathogenic"
    if ps_count == 1 and pm_count == 1:
        return "Likely Pathogenic"
    return "Uncertain Significance"

# Case 1: PVS1 + PS2 (de novo confirmed) + PM2 (absent in population)
assert classify(pvs1=1, ps_count=1, pm_count=1) == "Pathogenic"

# Case 2: PVS1 + PM2 + PP3 + PP4 (no strong evidence)
assert classify(pvs1=1, pm_count=1, pp_count=2) == "Likely Pathogenic"

# Case 3: BA1 (allele frequency > 5%) alone
assert classify(ba=1) == "Benign"

# Case 4: No criteria met
assert classify() == "Uncertain Significance"
```

The function encodes the core scoring logic: a single very strong criterion combined with at least one strong criterion yields "Pathogenic," while a very strong criterion with moderate and supporting evidence yields "Likely Pathogenic" [s:027]. Stand-alone benign criteria (BA1) immediately classify as benign [s:027].

## 6. Verification & Where It Breaks

The system was validated through surveys of over 100 sequencing laboratories, an open forum with over 75 attendees, a workshop with over 50 attendees, and internal testing by workgroup members using variants already classified in their laboratories [s:004][s:005][s:006]. The approach is expected to be somewhat more stringent than prior laboratory practice, potentially resulting in a larger proportion of variants categorized as uncertain significance [s:026]. However, the system has important limitations: it is not intended for somatic variation, pharmacogenomic variants, or variants in genes associated with multigenic non-Mendelian complex disorders [s:024]. Caution is required for candidate genes of uncertain significance in exome or genome studies [s:024]. In-silico predictions should never be used as the sole source of evidence for a clinical assertion [s:023]. The workgroup explicitly noted that the approach will evolve as technology and knowledge improves, and that disease-specific groups should continue developing more focused guidance since the applicability and weight of certain criteria may vary by gene [s:007]. Population databases cannot be assumed to include only healthy individuals and are known to contain pathogenic variants [s:014].
