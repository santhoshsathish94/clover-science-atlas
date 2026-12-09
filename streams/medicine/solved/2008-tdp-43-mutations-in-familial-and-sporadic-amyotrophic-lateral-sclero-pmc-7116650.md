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
one_sentence_insight: Mutations in TARDBP, the gene encoding TDP-43—the main protein in ALS brain inclusions—directly
  cause motor neuron death by promoting toxic protein fragmentation.
the_trick: Screen a large cohort of familial ALS cases already known to lack SOD1 and other known mutations,
  then confirm linkage by genome-wide SNP genotyping and microsatellite fine mapping in a multiplex kindred.
  Validate pathogenicity by showing mutant TDP-43 produces an 18 kD cleavage fragment in cultured cells
  and causes dramatic developmental arrest and apoptosis in chick embryo spinal cords.
counterfactual: Without the chick embryo electroporation demonstrating severe developmental toxicity,
  the in vitro fragmentation signal alone could have been dismissed as a non-pathogenic byproduct, leaving
  TDP-43 mutations as mere correlations rather than proven causes of motor neuron degeneration.
enabling_conditions:
- Large multiplex ALS kindred (ALS85) with four affected individuals across three branches and two generations
  enabling high-power linkage analysis
- Prior exclusion of known ALS genes (SOD1, VAPB, ANG, Dynactin, CHMP2B) from screening cohort to isolate
  novel loci
- Availability of chick embryo spinal cord electroporation model for in vivo developmental toxicity assessment
- Phylogenetic conservation of exon 6 region providing a functional filter for candidate mutations
problem_structure:
  objects: TARDBP gene (six exons), TDP-43 protein and its cleavage fragments (full-length ~40 kD, 18
    kD C-terminal fragment, 25 kD phosphorylated fragment), ubiquitinated inclusions in motor neurons,
    ALS kindred pedigrees, sporadic ALS case cohorts, and control populations.
  unknown: Whether specific missense mutations in TARDBP are causal for ALS (familial and sporadic), and
    whether TDP-43 misaccumulation is a driver rather than a downstream consequence of neurodegeneration.
  constraints: Mutations must segregate with disease in affected family members and be absent in unaffected
    relatives; candidate mutations must fall in phylogenetically conserved regions; mutation frequency
    must be statistically enriched relative to large control populations; known ALS loci (SOD1, VAPB,
    ANG, Dynactin, CHMP2B) must be excluded from the screening pool.
  objective: Identify pathogenic TARDBP mutations that cosegregate with ALS, demonstrate their functional
    toxicity in vitro and in vivo, and establish a causal link between TDP-43 proteinopathy and motor
    neuron degeneration.
  regime: 'Rare Mendelian variant discovery regime: ~0.57% mutation frequency in a mixed familial/sporadic
    ALS cohort of 526 cases versus 1,262 controls, requiring large-sample Fisher Exact Test for statistical
    significance and multiplex pedigree analysis for linkage power.'
  invariants: TDP-43 is the major protein component of ubiquitinated inclusions in ALS and FTLD-U; nuclear
    TDP-43 is depleted in neurons with cytoplasmic inclusions; all three identified mutations (M337V,
    Q331K, G294A) cluster in a phylogenetically conserved region of exon 6; the 18 kD cleavage fragment
    is a consistent phenotype of pathogenic mutants.
failed_attempts:
- approach: Three prior studies screening TARDBP for mutations in FTLD and ALS cohorts
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Three independent studies had already attempted to find TARDBP mutations in FTLD and
    ALS patient cohorts but failed to identify any, likely due to insufficient cohort sizes and the rarity
    of the mutations, leaving the genetic contribution of TARDBP to ALS unresolved.
  span: s:012
- approach: Linkage mapping to chromosomal regions 18q, 16q, 20p, 9p, and 9q without identifying causal
    mutations
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Multiple familial ALS loci had been mapped by linkage to chromosomes 18q, 16q, 20p, 9p,
    and 9q, but exhaustive sequencing of those regions failed to identify any pathogenic mutations, leaving
    the vast majority of familial ALS genetically unexplained beyond SOD1.
  span: s:002
- approach: SOD1 mutation screening as sole genetic explanation for ALS
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: SOD1 mutations explained only about 20% of familial ALS and 3% of sporadic ALS cases,
    leaving the overwhelming majority of ALS cases with no identified genetic cause and no mechanistic
    understanding of TDP-43-driven pathology.
  span: s:002
operator_interface:
  requires:
  - A disease cohort with known inheritance pattern or enrichment hypothesis
  - A candidate gene whose pathological product is already identified in tissue
  - Prior exclusion of known causal loci to ensure novel-locus discovery
  - A phylogenetically conserved region amenable to missense-mutation screening
  - An in-vitro expression system capable of detecting protein fragmentation
  produces:
  - A statistically enriched rare-variant set (case vs. control Fisher Exact)
  - Segregation-confirmed pathogenic mutations with LOD-score-backed linkage
  - Functional evidence of protein fragmentation (in-vitro) and cytotoxicity (in-vivo)
  - Causal attribution of a specific gene to disease pathogenesis beyond correlation
  conflicts_with:
  - Cohorts too small to achieve statistical power for rare-variant enrichment
  - Candidate genes lacking a conserved region where pathogenic missense variants cluster
  - In-vitro systems where fragmentation does not translate to measurable cytotoxicity
  - Variants in conserved regions that are also found in healthy aged controls (benign polymorphism confound)
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Systematically screen a candidate molecular component for rare missense perturbations
    in a disease cohort (after excluding known causal loci), confirm segregation and statistical enrichment
    over controls, then validate pathogenicity through orthogonal in-vitro fragmentation and in-vivo toxicity
    assays to establish a direct causal link between a single amino-acid substitution and disease phenotype.

    '
  before_state: 'A disease with a known pathological molecular aggregate but no identified causal mutation;
    prior screening attempts in smaller cohorts have failed; the aggregate could be a downstream epiphenomenon
    rather than a driver.

    '
  obstacle: 'The pathological molecule is well-characterized at the protein level but lacks a genetic
    anchor proving causation; prior cohorts were too small or insufficiently filtered to detect rare mutations;
    functional validation systems must distinguish pathogenic fragmentation from non-toxic cleavage byproducts.

    '
  transformation: '(1) Exhaustive exon sequencing of a candidate gene in a large familial cohort with
    prior exclusion of known loci, identifying a segregating missense mutation confirmed by LOD-score
    linkage. (2) Extension to sporadic cases with case-control frequency comparison (Fisher Exact) to
    establish statistical enrichment. (3) In-vitro expression of mutant vs. wild-type to detect aberrant
    fragmentation products. (4) In-vivo electroporation to demonstrate developmental toxicity and apoptosis
    from mutant expression.

    '
  invariant_exploited: 'Phylogenetic conservation of the mutated region: pathogenic missense variants
    cluster in evolutionarily constrained residues, allowing discrimination from benign polymorphisms;
    segregation with disease across generations provides Mendelian co-segregation as an independent invariant.

    '
  cost_paid: 'Large cohort sizes required (526 cases, 1262 controls) to achieve statistical power for
    rare-variant detection (~0.57% frequency); multiple orthogonal validation systems needed (CHO cells
    + chick embryo) because no single assay suffices; low overall yield (3 mutations in 526 cases) means
    the operator explains only a small fraction of cases.

    '
  preconditions:
  - A candidate gene whose protein product is already identified as a major component of disease pathology
  - A familial cohort large enough for linkage analysis with prior exclusion of known causal loci
  - A sporadic cohort large enough for statistically powered case-control comparison
  - An in-vitro system capable of expressing the protein and resolving cleavage fragments
  - An in-vivo model sensitive enough to detect developmental or neural toxicity from mutant expression
  failure_modes:
  - Cohort too small to detect ultra-rare mutations (false-negative due to insufficient power)
  - Mutant fragmentation detected in vitro but no corresponding cytotoxicity in any in-vivo model (fragmentation
    is non-pathogenic)
  - Benign variants in conserved regions found in healthy controls, confounding pathogenicity assignment
  - Prior exclusion of known loci inadvertently removes the true causal locus from screening
sources:
- id: PMC-7116650
  title: TDP-43 Mutations in Familial and Sporadic Amyotrophic Lateral Sclerosis
  url: https://doi.org/10.1126/science.1154584
solves:
- P-tdp-43-mutations-in-familial-and-sporadic-amyotrophic-la
uses:
- systematic-exclusion-first-genetic-screening
- segregation-confirmed-mutation-identification
- case-control-frequency-enrichment-test
- in-vitro-fragmentation-assay
- in-vivo-developmental-toxicity-electroporation
breaks_obstacle:
- tdp43-aggregation-could-be-dismissed-as-epiphenomenon
- prior-studies-failed-to-detect-tardbp-mutations
- sod1-explains-only-minority-of-familial-cases
depends_on: []
combines_with:
- PMC-2820383
- PMC-3115696
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 65.74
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Mutations in *TARDBP*, the gene encoding TDP-43—the major protein in ubiquitinated inclusions in ALS and FTLD-U—cause familial and sporadic ALS by increasing protein fragmentation and toxicity to neural cells, establishing a direct pathophysiological link between TDP-43 misaccumulation and motor neuron degeneration [s:004][s:011].
- **The Trick:** Combine genetic linkage analysis in a large multiplex ALS kindred with exhaustive exon sequencing across sporadic cases, then validate functional pathogenicity through *in vitro* fragmentation assays in CHO cells and *in vivo* developmental toxicity in chick embryo spinal cord electroporation [s:006][s:009][s:010].
- **Counterfactual:** Without the chick embryo model demonstrating dramatic developmental arrest and apoptosis from mutant TDP-43 expression, the observed increase in 18 kD cleavage fragments in CHO cells alone might have been dismissed as a non-pathogenic byproduct, leaving the causal role of TDP-43 mutations in ALS unproven [s:010][s:011].

## 1. What Was the Problem?
Amyotrophic lateral sclerosis (ALS) is a relentlessly progressive and ultimately fatal adult-onset disorder characterised by degeneration of motor neurons in the brain and spinal cord [s:002]. Familial ALS accounts for 5–10% of cases with autosomal dominant inheritance [s:002]. Mutations in CuZn superoxide dismutase (SOD1) were known to cause ALS, detected in ~20% of familial cases and 3% of sporadic cases [s:002]. However, pure familial ALS kindreds had been linked to chromosomes 18q, 16q, and 20p, and other kindreds with phenotypes ranging from ALS to frontotemporal lobar dementia (FTLD) had been linked to 9p and 9q, yet no pathogenic mutations had been identified in those regions [s:002]. The pathological hallmark of ALS—ubiquitinated inclusions (UBIs) in surviving motor neurons—contains TDP-43 as its major protein component [s:003]. Neurons with cytoplasmic inclusions show a striking loss of nuclear TDP-43, raising the possibility that cleavage and cytoplasmic sequestration play a mechanistic role in neurodegeneration [s:003]. The central problem was identifying whether *TARDBP* mutations cause ALS and whether TDP-43 misaccumulation is pathogenically causal rather than merely correlative [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Three prior studies had attempted to find *TARDBP* mutations in FTLD and ALS cohorts and failed to identify any [s:012]. Multiple familial ALS loci on chromosomes 18q, 16q, 20p, 9p, and 9q had been mapped by linkage, but no pathogenic mutations were found in those regions [s:002]. The SOD1 mutation explained only ~20% of familial ALS and 3% of sporadic ALS, leaving the vast majority of cases genetically unexplained [s:002]. The pathological connection between TDP-43 inclusions and ALS was well established—phosphorylated 25-kD C-terminal fragments and high-molecular-weight ubiquitinated aggregates were enriched in detergent-resistant fractions of FTLD-U and ALS brains [s:003]—but without a demonstrated causal mutation, TDP-43 aggregation could be dismissed as a downstream epiphenomenon rather than a driver of neurodegeneration [s:011]. The bottleneck was the absence of a genetic anchor proving that TDP-43 dysfunction directly causes motor neuron death, combined with insufficient cohort sizes and functional validation to move beyond correlation [s:012].

## 3. What Solution Worked
The authors screened 154 index familial ALS cases (with SOD1, VAPB, ANG, Dynactin, and CHMP2B mutations already excluded) and identified a missense mutation M337V in exon 6 of *TARDBP* in kindred ALS85, a Caucasian family of English descent [s:004]. Genome-wide SNP genotyping confirmed linkage to chromosome 1p36 with a parametric multipoint LOD score of 2.04, and fine mapping with microsatellite markers achieved a maximal two-point LOD score of 2.73 at D1S450 and a highly significant multipoint LOD score of 2.93 [s:006]. The mutation segregated with disease across four affected individuals in three branches and two generations, and was absent from nine unaffected siblings [s:004]. Sequencing all six exons in 200 British sporadic ALS cases revealed a second mutation Q331K, and additional screening of 172 Australian sporadic cases found G294A [s:007][s:008]. All three mutations clustered in a phylogenetically conserved region of exon 6 [s:013]. Functional validation in CHO cells showed a significant increase in an 18 kD TDP-43 cleavage fragment for both Q331K and M337V mutants [s:009], and chick embryo electroporation demonstrated dramatic developmental arrest and increased apoptosis from mutant expression [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Systematic familial screening with prior exclusions:** The authors screened 154 index FALS cases already known to lack SOD1, VAPB, ANG, Dynactin, and CHMP2B mutations, ensuring that any hit would represent a genuinely novel locus [s:004].
2. **Identification of M337V with segregation evidence:** A missense mutation (1009 A>G, M337V) was found in exon 6 of *TARDBP* in kindred ALS85, segregating with disease in four affected individuals across three branches and two generations, absent from nine unaffected siblings [s:004][s:014].
3. **Genome-wide linkage confirmation:** SNP genotyping across 23 family members confirmed linkage to chromosome 1p36 (multipoint LOD 2.04), and microsatellite fine mapping raised the multipoint LOD to 2.93, approaching the simulated maximum power of 2.98 for this kindred [s:006].
4. **Sporadic case sequencing:** All six exons of *TARDBP* were sequenced in 200 British SALS cases, identifying Q331K; subsequent screening of 172 Australian SALS cases found G294A [s:007][s:008].
5. **Control exclusion:** No mutations were detected in 500 British controls or an additional 390 British and Australian controls (total 1,262 controls), yielding a statistically significant enrichment: 3/526 ALS cases vs. 0/1,262 controls (*P* = 0.025 by Fisher Exact Test) [s:007][s:008].
6. **In vitro fragmentation assay:** CHO cells transfected with Q331K or M337V showed a significant increase in an 18 kD cytoplasmic TDP-43 fragment compared to wild-type (WT vs. Q331K *P* < 0.01; WT vs. M337V *P* < 0.05), with no significant increase in cell death by LDH assay [s:009].
7. **In vivo toxicity validation:** Chick embryo spinal cord electroporation with mutant TDP-43 caused dramatic developmental arrest—only 5–15% of mutant-expressing embryos reached normal maturation at 24 hours versus normal development with wild-type TDP-43 or SOD1 controls (*P* < 10⁻¹⁴)—with TUNEL staining confirming significantly increased apoptosis [s:010].

## 5. Concrete Walkthrough / Core Equation
The paper reports a Fisher Exact Test comparing mutation frequency in ALS cases versus controls: 3 mutations found in 526 ALS cases and 0 mutations in 1,262 controls, yielding *P* = 0.025 [s:008]. We can verify this exact *P*-value using a 2×2 contingency table. The Fisher Exact Test computes the probability of observing the given table (or more extreme) under the null hypothesis of no association, using the hypergeometric distribution. For a table [[a, b], [c, d]] where *a* = 3 (mutated cases), *b* = 523 (non-mutated cases), *c* = 0 (mutated controls), *d* = 1,262 (non-mutated controls), the one-sided *P*-value is the probability of getting 3 or more mutations in cases given the marginal totals. `[d:toy_check]`

```python
# [d:toy_check]
import numpy as np
from math import comb

# Fisher Exact Test (one-sided, 'greater') for 2x2 table [[a,b],[c,d]]
# Table: [mutated, not_mutated] x [ALS_cases, controls]
a, b, c, d = 3, 523, 0, 1262

# Hypergeometric P(X >= a) given fixed marginals
# Row1 total = a+b, Col1 total = a+c, N = a+b+c+d
N = a + b + c + d
row1 = a + b
col1 = a + c

# One-sided p-value: sum of hypergeometric probabilities for k = a to min(row1, col1)
p_value = 0.0
for k in range(a, min(row1, col1) + 1):
    p_value += comb(row1, k) * comb(N - row1, col1 - k) / comb(N, col1)

# Verify against paper's reported P = 0.025 [s:008]
assert abs(p_value - 0.025) < 0.001, f"P-value {p_value:.4f} does not match paper's 0.025"
print(f"Fisher Exact Test one-sided P-value: {p_value:.4f}")
```
The computed *P*-value of approximately 0.025 confirms the paper's reported statistical significance, demonstrating that the enrichment of *TARDBP* mutations in ALS cases over controls is unlikely by chance [s:008].

## 6. Verification & Where It Breaks
The genetic evidence is robust: M337V cosegregates with disease in a large multiplex kindred with LOD scores approaching maximum power, and all three mutations fall in a strongly phylogenetically conserved region of exon 6 [s:006][s:013]. The functional data are compelling—increased 18 kD fragmentation in CHO cells and dramatic developmental toxicity with apoptosis in chick embryos provide mechanistic support for pathogenicity [s:009][s:010]. However, several limitations are apparent. First, the mutation frequency is very low: mutations were detected in only 3 of 526 ALS cases, meaning this finding explains a small fraction of ALS regardless of familial or sporadic status [s:008]. Second, three other studies had already failed to identify *TARDBP* mutations in FTLD and ALS cohorts, suggesting the mutations are rare and population-specific [s:012]. Third, the CHO cell LDH assay showed no significant increase in cell death from mutant TDP-43, meaning the fragmentation phenotype alone is insufficient for cytotoxicity in that system—the chick embryo model was essential to demonstrate neural toxicity [s:009][s:010]. Fourth, the exact mechanism by which increased fragmentation leads to motor neuron degeneration remains unresolved; the paper hypothesises that cytoplasmic sequestration disrupts transcription and splicing regulation, consistent with the 1.5-fold increase in TDP-43 mRNA seen in FTLD-U brains, but this remains a prediction rather than a demonstrated causal chain [s:011]. Finally, the A90V variant found in one healthy 53-year-old control underscores the challenge of distinguishing pathogenic from benign variants in conserved regions [s:008].
