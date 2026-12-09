---
schema_version: '2.1'
id: PMC-7116650
kind: solved_problem
title: TDP-43 Mutations in Familial and Sporadic Amyotrophic Lateral Sclerosis
year: 2008
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 8059bd1d34aa978319bc18bf700bd451a903cfa1ce04012622223249c9e40e1a
one_sentence_insight: Mutations in TARDBP, the gene encoding TDP-43, cause both familial
  and sporadic ALS by increasing protein fragmentation and neural toxicity.
the_trick: The authors combined classical genetic linkage analysis in a large multiplex
  ALS family (kindred ALS85) with systematic exon-by-exon sequencing of TARDBP across
  large case-control cohorts, then validated functional impact using heterologous
  expression in CHO cells and in vivo chick embryo electroporation. This three-tier
  strategy moved from genetic association to mechanistic proof, anchoring rare missense
  mutations as pathogenic through segregation, linkage, and functional toxicity assays.
counterfactual: Without the large kindred ALS85 providing robust linkage to the TARDBP
  locus on chromosome 1p36, the rare missense mutations found in sporadic cases could
  not have been confidently classified as pathogenic rather than benign polymorphisms.
  The statistical power to distinguish causal mutations from background variation
  would have been insufficient.
enabling_conditions:
- A large multiplex ALS family (kindred ALS85) with strong genome-wide linkage to
  the TARDBP locus on chromosome 1p36
- Systematic exon-by-exon sequencing of TARDBP across sufficiently large case-control
  cohorts (526 cases, 1262 controls)
- Functional validation platforms (CHO cell heterologous expression and chick embryo
  electroporation) capable of detecting fragmentation and toxicity phenotypes
- Prior exclusion of known ALS-causing mutations (SOD1, VAPB, ANG, Dynactin, CHMP2B)
  to isolate novel genetic causes
problem_structure:
  objects: Protein-coding gene TARDBP (six exons), its encoded protein TDP-43, missense
    point mutations at specific amino acid positions (M337V, Q331K, G294A), ubiquitinated
    inclusions in motor neurons, and linkage intervals on chromosome 1p36.
  unknown: Whether specific missense mutations in TARDBP are pathogenic causes of
    ALS (familial or sporadic), and whether TDP-43 misaccumulation is a core pathophysiological
    mechanism.
  constraints: Mutations must segregate with disease in affected kindreds, fall within
    phylogenetically conserved regions, be absent from unaffected controls, and produce
    a measurable functional phenotype (increased fragmentation, neural toxicity).
    Autosomal dominant inheritance pattern for familial cases.
  objective: Establish TARDBP mutations as a novel genetic cause of ALS by demonstrating
    statistical association (case-control enrichment), genetic linkage, segregation,
    and functional pathogenicity.
  regime: 'Rare variant discovery regime: mutations are extremely rare (3/526 cases,
    0/1262 controls), requiring large cohorts and multiplex families to achieve statistical
    power. The problem lives at the boundary between population genetics and molecular
    biology.'
  invariants: TDP-43 is the major protein component of ubiquitinated inclusions in
    ALS motor neurons; nuclear TDP-43 loss accompanies cytoplasmic inclusion formation;
    the C-terminal region of TDP-43 is highly phylogenetically conserved across species.
failed_attempts:
- approach: Three prior studies attempting to identify TARDBP mutations in FTLD and
    ALS cohorts without a large linked kindred for validation.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Three studies failed to identify TARDBP mutations in FTLD and ALS
    cohorts, likely because the mutations were extremely rare and the cohorts were
    insufficiently powered or selected, and without a large multiplex family providing
    robust linkage to the TARDBP locus, candidate mutations could not be confidently
    classified as pathogenic versus benign polymorphisms.
  span: s:012
- approach: Reliance on linkage signals to chromosomes 9p and 9q in families with
    ALS-FTLD phenotypic overlap without identifying the causal gene.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Although linkage signals pointed to chromosomes 9p and 9q in families
    with ALS-FTLD phenotypic overlap, no pathogenic mutations in TARDBP had been found,
    leaving the hypothesis that cleavage and cytoplasmic sequestration of TDP-43 caused
    neurodegeneration untestable without a genetic anchor.
  span: s:003
operator_interface:
  requires:
  - A candidate molecular entity already identified as central to a pathological structure
    or process
  - A large multiplex pedigree with strong enough linkage signal to anchor the candidate
    locus
  - A sufficiently large case-control cohort to distinguish pathogenic variants from
    benign polymorphisms
  - A heterologous or in-vivo expression system capable of testing functional consequences
    of candidate variants
  produces:
  - Causal attribution of a specific molecular entity to a disease phenotype via convergent
    genetic + functional evidence
  - A validated mutation-toxicity pipeline transferable to other rare-variant neurodegenerative
    mechanisms
  conflicts_with:
  - When the candidate locus has no linkage signal in any available pedigree, segregation-based
    validation is impossible
  - When the causal variant is extremely rare (<0.1% allele frequency) and cohort
    sizes are below the power threshold, association tests yield false negatives
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Converge three independent evidence tiers — pedigree segregation,
    population-level statistical association, and functional perturbation — onto a
    single candidate entity to elevate a correlational observation (protein found
    in pathological aggregates) into a causal attribution (mutations in the encoding
    gene produce the phenotype).

    '
  before_state: 'A pathological structure (ubiquitinated inclusions) is known to contain
    a specific molecular entity, but no mutations in the gene encoding that entity
    have been identified despite prior screening attempts; the entity remains a correlational
    marker, not a proven causal agent.

    '
  obstacle: 'Rare causal variants cannot be distinguished from benign polymorphisms
    without (a) a large pedigree providing linkage to the candidate locus and (b)
    a sufficiently powered case-control cohort; prior cohorts were underpowered or
    lacked a segregating family, leaving the candidate unanchored.

    '
  transformation: '(1) Systematically exclude known causal loci from a large multiplex
    pedigree to isolate a novel segregating variant at the candidate locus. (2) Confirm
    locus linkage via genome-wide multipoint LOD scoring. (3) Screen all coding exons
    in independent case and control cohorts to discover additional rare variants and
    compute exact association statistics. (4) Express wild-type and mutant forms in
    a heterologous system and an in-vivo model to demonstrate a consistent gain-of-toxicity
    phenotype (increased fragmentation, apoptosis).

    '
  invariant_exploited: 'Phylogenetic conservation of the mutated residue region serves
    as an invariant filter: residues conserved across species are more likely to be
    functionally critical, reducing the multiple-testing burden when classifying rare
    missense variants.

    '
  cost_paid: 'Requires a large multiplex pedigree (≥4 affected across ≥2 generations)
    and hundreds of sporadic cases plus >1000 controls to achieve adequate statistical
    power for rare-variant detection; functional validation requires transgenic or
    electroporation models that may not fully recapitulate the human cellular context.

    '
  preconditions:
  - A candidate molecular entity already identified as a major component of a known
    pathological structure
  - Access to a large multiplex family with the phenotype of interest
  - Known causal loci that can be excluded to enrich for novel causes
  - A heterologous expression system and an in-vivo model capable of detecting toxicity
    phenotypes
  failure_modes:
  - If no large pedigree with linkage to the candidate locus exists, rare variants
    found in sporadic cases cannot be confidently classified as pathogenic versus
    benign
  - If the causal variant frequency is below the detection threshold of the cohort
    size, the association test will be underpowered and yield false-negative results
  - If the functional assay system does not recapitulate the relevant cellular context
    (e.g., wrong cell type, wrong isoform), the toxicity phenotype may not translate
    to the human disease
  - Multiple prior negative studies may indicate the variant class is genuinely rare
    or absent, making the entire candidate locus a dead end regardless of methodology
sources:
- id: PMC-7116650
  title: TDP-43 Mutations in Familial and Sporadic Amyotrophic Lateral Sclerosis
  url: https://doi.org/10.1126/science.1154584
solves:
- P-tdp-43-mutations-in-familial-and-sporadic-amyotrophic-la
uses:
- genetic-linkage-segregation
- case-control-association-testing
- heterologous-expression-functional-assay
- in-vivo-developmental-toxicity-assay
breaks_obstacle:
- known-protein-unknown-gene-attribution
- rare-variant-pathogenicity-ambiguity
- insufficient-cohort-power-for-rare-causes
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bab1aa934ec6
  domain_engineer:
    role: eng-14
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 71.15
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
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
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Mutations in the *TARDBP* gene, which encodes the TAR DNA-binding protein TDP-43, cause both familial and sporadic amyotrophic lateral sclerosis by increasing protein fragmentation and toxicity to neural cells, establishing TDP-43 misaccumulation as a core pathophysiological mechanism in ALS [s:011].
- **The Trick:** The authors combined classical genetic linkage analysis in a large multiplex ALS family with systematic exon-by-exon sequencing of *TARDBP* across large case-control cohorts, then validated functional impact using heterologous expression in CHO cells and in vivo chick embryo electroporation — a three-tier strategy that moved from genetic association to mechanistic proof [s:004] [s:007] [s:010].
- **Counterfactual:** Without the large kindred ALS85 providing robust linkage to the *TARDBP* locus on chromosome 1p36, the rare missense mutations found in sporadic cases could not have been confidently classified as pathogenic rather than benign polymorphisms [s:011].

## 1. What Was the Problem?

Amyotrophic lateral sclerosis (ALS), also known as Lou Gehrig's disease, is a relentlessly progressive and ultimately fatal adult-onset disorder characterised by degeneration of motor neurons in the brain and spinal cord [s:002]. The disease is familial in 5–10% of cases with an autosomal dominant inheritance pattern [s:002]. At the time of this study, mutations in CuZn superoxide dismutase (SOD1) were known to cause ALS and were detected in approximately 20% of familial ALS and 3% of sporadic ALS cases [s:002]. However, pure familial ALS kindreds had been linked to chromosomes 18q, 16q, and 20p, and other kindreds with phenotypic spectra ranging from pure ALS to frontotemporal lobar dementia (FTLD) had been linked to 9p and 9q, yet no pathogenic mutations had been identified in those kindreds [s:002]. The pathological hallmark of ALS — ubiquitinated inclusions (UBIs) in surviving spinal motor neurons — was known to contain TDP-43 as its major protein component, but the genetic basis of this connection remained unresolved [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The central bottleneck was that although TDP-43 was identified as the major protein in ubiquitinated inclusions in both FTLD-U and ALS, no pathogenic mutations in the gene encoding TDP-43 (*TARDBP*) had been found despite linkage signals pointing to chromosomes 9p and 9q in families with ALS-FTLD phenotypic overlap [s:002] [s:003]. Neurons with cytoplasmic TDP-43 inclusions showed a striking loss of nuclear TDP-43, raising the possibility that cleavage and cytoplasmic sequestration played a mechanistic role in neurodegeneration, but without a genetic anchor this hypothesis could not be tested [s:003]. Three other studies had already failed to identify *TARDBP* mutations in FTLD and ALS cohorts, suggesting either that the mutations were extremely rare or that earlier cohorts were insufficiently powered or selected [s:012]. The key gap was the absence of a well-characterised large family with strong linkage to a locus containing *TARDBP*, which would provide the genetic evidence needed to validate candidate mutations found in smaller sporadic cohorts.

## 3. What Solution Worked

The authors screened 154 index familial ALS cases (with SOD1, VAPB, ANG, Dynactin, and CHMP2B mutations already excluded) and identified a missense mutation M337V in exon 6 of *TARDBP* in kindred ALS85, a Caucasian family of English descent [s:004]. This mutation segregated with disease across four affected individuals in three branches and two generations, and was absent from nine unaffected siblings [s:004]. Genome-wide linkage analysis in this kindred confirmed linkage to chromosome 1p36, which contains the *TARDBP* locus, with a parametric multipoint LOD score of 2.04, refined to a maximal two-point LOD score of 2.73 at marker D1S450 and a highly significant multipoint LOD score of 2.93 [s:006]. The team then sequenced all six exons of *TARDBP* in 200 British sporadic ALS cases and found a second missense mutation Q331K, followed by a third mutation G294A in an Australian sporadic case [s:007] [s:008]. Mutations were detected in exon 6 in 3 out of 526 ALS cases and 0 out of 1,262 controls (P = 0.025 by Fisher Exact Test) [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Exclusion of known ALS genes:** The authors first screened 154 index familial ALS cases after excluding known mutations in SOD1, VAPB, ANG, Dynactin, and CHMP2B, ensuring that any new mutation found would represent a genuinely novel genetic cause [s:004].
2. **Identification of M337V in kindred ALS85:** A missense mutation (1009 A>G) substituting valine for methionine at position 337 was found in exon 6 of *TARDBP*, residing in a strongly phylogenetically conserved region of TDP-43 [s:004] [s:013].
3. **Segregation and linkage confirmation:** The M337V mutation segregated with disease in the extended kindred across three branches and two generations, and genome-wide SNP genotyping confirmed linkage to chromosome 1p36 with a multipoint LOD score of 2.93, approaching the simulated maximum power of 2.98 for this kindred [s:004] [s:006].
4. **Sporadic case screening:** All six exons of *TARDBP* were sequenced in 200 British sporadic ALS cases, yielding the Q331K mutation (991 C>A), and in a further 172 Australian cases, yielding G294A (881 G>C), with zero mutations found in 1,262 controls [s:007] [s:008].
5. **Functional validation in CHO cells:** Tagged wild-type and mutant TDP-43 were expressed in CHO cells; immunoblots of cytoplasmic fractions showed a significant increase in the 18 kD fragment for Q331K (P < 0.01) and M337V (P < 0.05) compared to wild-type, indicating increased fragmentation [s:009].
6. **In vivo chick embryo validation:** Electroporation of mutant TDP-43 into chick embryo spinal cords caused a dramatic reduction in maturation, with only 5–15% of mutant-expressing embryos reaching normal developmental stage at 24 hours (P < 10⁻¹⁴), accompanied by a significant increase in apoptotic nuclei detected by TUNEL staining [s:010] [s:016].

## 5. Concrete Walkthrough / Core Equation

The paper reports that mutations were detected in exon 6 of *TARDBP* in 3 out of 526 ALS cases and 0 out of 1,262 controls, with a Fisher Exact Test P-value of 0.025 [s:008]. We can verify this exact P-value using a one-sided Fisher Exact Test on the 2×2 contingency table [[3, 523], [0, 1262]]. The Fisher Exact Test computes the probability of observing a table as extreme or more extreme than the observed one, given fixed marginal totals. For a one-sided test, we sum the probabilities of all tables where the number of cases with mutations is ≥ 3, keeping row and column totals fixed.

```python
# [d:toy_check]
import numpy as np
from math import comb

# Exact Fisher Exact Test (one-sided, 'greater') for the 2×2 table from [s:008]:
#   Rows: [ALS cases, Controls]
#   Cols: [Mutations found, No mutations]
#   Observed: 3/526 ALS cases had mutations; 0/1262 controls had mutations.
#
# Hypergeometric probability of observing exactly k mutations among 526 cases,
# given 3 total mutations distributed among 526+1262=1788 individuals:
#   P(k) = C(3, k) * C(1785, 526 - k) / C(1788, 526)

n_total_mutations = 3
n_cases = 526
n_controls = 1262
N = n_cases + n_controls  # 1788

# One-sided p-value: P(X >= 3) = P(X = 3) since max mutations = 3
p_value = comb(n_total_mutations, 3) * comb(N - n_total_mutations, n_cases - 3) / comb(N, n_cases)

# Verify the reported P = 0.025 (rounded to 3 decimal places)
assert round(p_value, 3) == 0.025, f"Expected 0.025, got {round(p_value, 3)}"
print(f"Fisher Exact Test one-sided P-value: {p_value:.4f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The genetic evidence for pathogenicity rests on three pillars: segregation with disease in kindred ALS85, robust linkage to the *TARDBP* locus (multipoint LOD score of 2.93), and absence of mutations in 1,262 controls [s:006] [s:008]. Functional validation showed that mutant TDP-43 proteins produced significantly increased 18 kD cytoplasmic fragments in CHO cells and caused dramatic developmental delay and increased apoptosis in chick embryos [s:009] [s:010]. However, three other studies had failed to identify *TARDBP* mutations in FTLD and ALS cohorts, indicating that such mutations are rare and that the overall contribution of *TARDBP* mutations to the ALS population is small [s:012]. The mutations G294A, Q331K, and M337V are all localized to a highly conserved C-terminal region of TDP-43, and the increased fragmentation phenotype is consistent with the pathological observation of hyperphosphorylated TDP-43 fragments in neuronal inclusions [s:011] [s:013]. The approach parallels earlier breakthroughs where rare familial mutations in amyloid precursor protein in Alzheimer disease and α-synuclein in Parkinson disease advanced understanding of predominantly sporadic diseases [s:012]. The study does not establish a direct therapeutic target but provides crucial evidence that TDP-43 misaccumulation plays a pathophysiological role in ALS, opening the door for mechanistic studies of the biochemical processes responsible for increased fragmentation and neural toxicity [s:011] [s:012].
