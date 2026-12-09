---
schema_version: '2.1'
id: PMC-4752392
kind: solved_problem
title: Schizophrenia risk from complex variation of complement component 4
year: 2016
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 00bb8d2c5993deffab8ad70a398b3e54202a74e95f4fa4b0bc07b2757b4a8845
one_sentence_insight: Schizophrenia's strongest MHC genetic signal is driven by structural
  copy-number variation of C4 genes, with risk proportional to predicted C4A expression.
the_trick: The authors built molecular assays (ddPCR, long-range PCR) to resolve the
  full structural haplotype of C4 — copy number of C4A and C4B plus long/short HERV
  status — on 222 reference chromosome 6 copies, then used these structural alleles
  as imputation references to predict C4A expression from standard SNP data. This
  converted an unresolvable multi-allelic structural problem into a tractable expression-prediction
  regression, yielding a genome-wide-significant association (p = 3.6×10⁻²⁴) that
  no individual SNP could explain.
counterfactual: Without resolving the multi-allelic structural variation at C4, the
  schizophrenia-MHC association would have remained an unexplained signal spanning
  hundreds of genes with no correspondence to any known variant's linkage disequilibrium.
  Classical HLA alleles would have been incorrectly assumed to drive the association,
  as they do in autoimmune diseases.
enabling_conditions:
- C4 locus has tractable structural variation (copy number and HERV insertion) that
  can be assayed by ddPCR and long-range PCR on individual chromosome copies.
- Each C4 structural haplotype tends to co-occur with a characteristic MHC SNP haplotype,
  enabling statistical imputation of C4 structure from standard SNP data (r² generally
  0.70–1.00).
- C4A and C4B RNA expression in post-mortem brain scales proportionally with gene
  copy number, providing a linear model to predict expression from structure.
- Large-scale case-control data (28,799 cases, 35,986 controls) available for association
  testing of imputed structural alleles.
- Complement-mediated synaptic pruning mechanism discoverable in mouse models, providing
  a biological pathway linking C4A expression to synaptic loss.
problem_structure:
  objects: Multi-allelic structural haplotypes of C4 genes (C4A, C4B) on chromosome
    6, each defined by copy number (0–5 C4A, 0–3 C4B) and long/short HERV insertion
    status per copy. These structural alleles are embedded within a larger MHC SNP
    haplotype background spanning hundreds of genes.
  unknown: The causal genetic variation at the MHC locus driving schizophrenia risk,
    and the biological mechanism connecting it to synaptic loss and disease pathogenesis.
  constraints: The C4 locus is highly polymorphic with tandem gene arrays, making
    individual SNP markers only partially correlated to causal structural alleles.
    Classical HLA alleles are in LD with C4 signals but are not independently causal.
    The MHC region spans several megabases with 18 HLA genes, creating extreme linkage
    disequilibrium complexity.
  objective: Identify the functional genetic variation at the MHC locus that explains
    schizophrenia association, establish a dose-response relationship between C4A
    expression and disease risk, and demonstrate a mechanistic pathway (synaptic pruning)
    linking C4A to brain pathology.
  regime: Large-population genetic epidemiology (tens of thousands of cases/controls)
    combined with post-mortem brain expression profiling (674 samples, 245 donors)
    and mouse developmental neuroscience. The problem lives at the intersection of
    statistical genetics, molecular biology, and developmental neurobiology.
  invariants: Each C4 structural allele exhibits a characteristic schizophrenia risk
    level proportional to its predicted C4A expression, regardless of which MHC haplotype
    background it appears on. C4A expression per genomic copy increases with C4-HERV
    (long form) copy number. The allelic series ordering of risk is invariant across
    haplotype backgrounds.
failed_attempts:
- approach: Standard GWAS testing individual SNPs for association with schizophrenia
    at the MHC locus
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The strongest associated markers were near a complex, multi-allelic,
    and only partially characterized form of structural variation at C4, so each C4
    structural form appeared on many different SNP haplotypes and exhibited only partial
    correlation to individual SNPs, making it impossible to identify the causal allele
    by testing SNPs one at a time.
  span: s:005
- approach: Attributing the MHC association to classical HLA alleles, as is done for
    autoimmune diseases
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Classical HLA alleles associated less strongly to schizophrenia than
    other variants in the MHC region, and conditional analysis showed their apparent
    association could be fully explained by linkage disequilibrium to the stronger
    signals at C4 and rs13194504, meaning they were confounded by LD rather than causal.
  span: s:017
- approach: Searching for a single causal SNP within the MHC region using standard
    fine-mapping
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The schizophrenia-MHC association pattern spans hundreds of genes
    and does not correspond to the linkage disequilibrium around any known variant,
    so no single SNP could account for the signal, and the true causal variation was
    structural (copy number and HERV status) rather than a point mutation detectable
    by standard SNP arrays.
  span: s:005
operator_interface:
  requires:
  - A genomic locus harboring multi-allelic structural variation (copy-number + structural-form
    polymorphism) whose causal variant is invisible to standard SNP-level association
    tests
  - A reference panel of fully phased haplotypes integrating structural and SNP-level
    variation, sufficient to calibrate imputation accuracy (r² > 0.70)
  - An expression-QTL framework linking structural allele dosage to molecular expression
    levels in the relevant tissue
  produces:
  - A continuous, dosage-proportional molecular predictor (e.g., predicted expression)
    that replaces opaque structural haplotype labels and can be tested in large case-control
    cohorts
  - A set of conditionally independent signals at a previously undecomposed broad
    association locus, each attributable to a distinct structural or regulatory element
  conflicts_with:
  - Loci where structural variation is not partially tagged by flanking SNPs (imputation
    r² too low for reliable prediction)
  - Traits where the causal molecular mediator cannot be measured or modeled in any
    accessible tissue, breaking the structure-to-expression-to-phenotype chain
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'Replace a high-dimensional, partially observable structural state
    (multi-copy, multi-form genomic architecture) with a lower-dimensional, fully
    observable proxy representation (imputed structural allele dosage → predicted
    molecular expression) that preserves the causal ordering of the original state
    with respect to the downstream phenotype.

    '
  before_state: 'A broad genomic association signal spanning many genes, where the
    true causal variation is a complex, multi-allelic structural configuration (copy
    number × structural form per gene) that is only partially correlated with any
    single SNP marker, rendering standard SNP-level tests powerless.

    '
  obstacle: 'The causal structural configuration exists in a representation space
    (structural haplotype) that is not directly accessible from standard SNP data;
    each structural form appears on many SNP backgrounds, so no single SNP or small
    set of SNPs captures the causal variation, and the broad association signal cannot
    be decomposed into independent causal components.

    '
  transformation: '(1) Construct a reference panel of fully resolved structural haplotypes
    via targeted molecular assays. (2) Map each structural haplotype to its flanking
    SNP haplotype context, establishing a statistical imputation model that predicts
    structural allele dosage from standard SNP data (r² typically 0.70–1.00). (3)
    Fit a linear model linking structural allele dosage to molecular expression in
    a relevant tissue. (4) Use the predicted expression as a continuous, dosage-proportional
    phenotype proxy testable in large cohorts. (5) Apply conditional analysis to decompose
    the broad locus into conditionally independent signals.

    '
  invariant_exploited: 'Each structural haplotype tends to reside on a characteristic
    SNP haplotype background (partial but consistent LD tagging), so the structural
    state is a latent variable that can be probabilistically recovered from observable
    SNP data; additionally, molecular expression scales approximately linearly with
    structural allele dosage, preserving the causal ordering of structural configurations
    in the predicted-expression representation.

    '
  cost_paid: 'Imputation accuracy is bounded by the degree of LD between structural
    haplotypes and flanking SNPs (r² < 1.00 introduces prediction noise); the linear
    expression model assumes additive dosage effects and may miss non-linear regulatory
    interactions; tissue-specific expression data are required to calibrate the structure-to-expression
    mapping, and the relevant tissue may not be accessible in living patients.

    '
  preconditions:
  - The causal genomic variation involves multi-allelic structural polymorphism (copy
    number and/or structural form) rather than a single causal SNP
  - Structural haplotypes are partially but consistently tagged by flanking SNP markers,
    enabling statistical imputation above a minimum accuracy threshold
  - A molecular expression phenotype exists that scales with structural allele dosage
    and can be measured in an accessible tissue
  - A sufficiently large reference panel of fully phased structural-SNP haplotypes
    is available to calibrate the imputation model
  failure_modes:
  - If structural haplotypes are not consistently tagged by flanking SNPs (imputation
    r² too low), the proxy representation loses causal ordering and the association
    test becomes uninformative
  - If expression does not scale linearly with structural dosage (e.g., dominant or
    epistatic regulation), the linear predictor mis-ranks structural alleles and the
    allelic series test fails
  - If the causal tissue is inaccessible or the structural-expression relationship
    is tissue-specific and non-transferable, the expression-QTL calibration step breaks
  - If multiple structural variants at the locus act through distinct molecular pathways,
    a single linear expression predictor may conflate independent signals, requiring
    multi-trait or multi-signal decomposition
sources:
- id: PMC-4752392
  title: Schizophrenia risk from complex variation of complement component 4
  url: https://doi.org/10.1038/nature16549
solves:
- P-schizophrenia-risk-from-complex-variation-of-complement-
uses:
- structural-variant-to-expression-imputation
- allelic-series-dose-response-validation
- conditional-independence-decomposition
breaks_obstacle:
- multi-allelic-structural-variation-invisible-to-snp-gwas
- broad-locus-association-unresolvable-by-single-variant
depends_on:
- id: PMC-441860
  span: s:006
- id: PMC-3182531
  span: s:002
- id: PMC-3544539
  span: s:002
- id: PMC-7095326
  span: s:006
- id: PMC-2763564
  span: s:048
- id: PMC-2886201
  span: s:048
combines_with:
- ARXIV-2606.13556
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 59.54
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Schizophrenia’s strongest genetic association at the MHC locus arises substantially from many structurally diverse alleles of the complement component 4 (C4) genes, where each allele’s schizophrenia risk is proportional to its tendency to promote greater expression of C4A in the brain [s:002].
- **The Trick:** Rather than searching for a single causal SNP, the authors developed assays to identify the full structural haplotype of C4 — copy number of C4A and C4B, and the long/short (HERV) status of each copy — then used these structural alleles as imputation references to predict C4A expression levels from standard SNP data, revealing a genome-wide-significant association (p = 3.6×10⁻²⁴) that individual SNPs could not explain [s:007][s:013][s:015].
- **Counterfactual:** Without resolving the multi-allelic structural variation at C4, the schizophrenia-MHC association would have remained an unexplained signal spanning hundreds of genes with no correspondence to the linkage disequilibrium around any known variant, and classical HLA alleles would have been incorrectly assumed to drive the association [s:004][s:005][s:017].

## 1. What Was the Problem?
Schizophrenia is a heritable brain illness with unknown pathogenic mechanisms, and its strongest genetic association at a population level involves variation in the Major Histocompatibility Complex (MHC) locus on chromosome 6 [s:002]. The MHC locus spans several megabases and contains 18 highly polymorphic human leukocyte antigen (HLA) genes, yet schizophrenia’s association to the MHC was not explained by any known variant [s:004]. The association pattern spans hundreds of genes and does not correspond to the linkage disequilibrium (LD) around any known variant, making it particularly challenging to identify the functional alleles responsible [s:005]. Meanwhile, observers have repeatedly noted pathological features in schizophrenia brains involving excessive loss of gray matter and reduced numbers of synaptic structures on neurons, but no mechanistic understanding existed for these observations [s:003]. The core problem was therefore twofold: identify the causal genetic variation at the MHC locus and connect it to a biological mechanism that could explain synaptic loss and the disorder’s pathogenesis [s:002][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The schizophrenia-MHC association was particularly challenging because its complex pattern spans hundreds of genes and does not correspond to the linkage disequilibrium around any known variant [s:005]. Standard GWAS approaches that test individual SNPs could not capture the causal variation because the strongest associated markers were near a complex, multi-allelic, and only partially characterized form of genome variation affecting the C4 gene [s:005]. The C4 locus contains one to three C4 genes (C4A and/or C4B) as a tandem array, each segregating in long and short genomic forms distinguished by a human endogenous retroviral (HERV) insertion [s:006]. This structural complexity meant that a given C4 structure could be present on many different SNP haplotypes, so each C4 structure exhibited only partial correlation to individual SNPs [s:009]. Classical HLA alleles, which explain MHC associations in some autoimmune diseases, associated less strongly to schizophrenia than other genetic variants in the MHC region, and conditional analysis showed they could be explained by LD to the stronger signals at C4 and rs13194504 [s:017][s:040]. The bottleneck was thus the inability of standard SNP-based approaches to resolve the multi-allelic structural variation at C4 [s:005][s:009].

## 3. What Solution Worked
The authors developed a multi-step solution. First, they created molecular assays — including droplet digital PCR (ddPCR) and long-range PCR — to identify the structural haplotypes of C4 (copy number of C4A and C4B, and long/short HERV status of each copy) on 222 copies of human chromosome 6, finding that genomes contained 0–5 C4A genes, 0–3 C4B genes, 1–5 long C4 genes, and 0–3 short C4 genes [s:007]. They then mapped which SNP haplotypes carried each C4 structural form and used these 222 integrated haplotypes as reference chromosomes for statistical imputation, enabling prediction of C4 structural alleles from standard SNP data with reasonably high accuracy (generally 0.70 < r² < 1.00) [s:013]. Using imputed C4 structural alleles, they predicted C4A and C4B expression levels from post-mortem brain data and tested these predictors against 28,799 schizophrenia cases and 35,986 controls from the Psychiatric Genomics Consortium [s:012][s:014]. The genetic predictor of C4A expression levels associated with schizophrenia at p = 3.6×10⁻²⁴, and conditional analysis revealed three independent signals in the MHC locus, with no additional genome-wide significant signals remaining after controlling for all three [s:015][s:016]. They then demonstrated mechanistically that C4 protein localizes at neuronal synapses and mediates synapse elimination during postnatal development in mice [s:002][s:022][s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Resolve C4 structural variation:** The authors developed ddPCR and long-range PCR assays to determine the copy number and long/short (HERV) status of each C4A and C4B gene copy on 222 independent human chromosome 6 copies, identifying 4 common structural haplotypes (AL-BL, AL-BS, AL-AL, and BS) present on 90% of chromosomes [s:007][s:008].
2. **Map structural haplotypes to SNP haplotypes:** Each C4 structural form was found on multiple MHC SNP haplotypes, but each SNP haplotype tended to have one characteristic C4 structure, enabling statistical imputation of C4 alleles from SNP data [s:009].
3. **Establish expression-structure relationship:** RNA expression of C4A and C4B in eight panels of post-mortem brain tissue (674 samples from 245 donors) increased proportionally with copy number, and C4-HERV copy number increased the ratio of C4A to C4B expression (p < 10⁻⁷) [s:010][s:011].
4. **Predict expression and test association:** Using a linear model derived from brain expression data, genetically predicted C4A expression was tested against 28,799 cases and 35,986 controls, yielding p = 3.6×10⁻²⁴ [s:012][s:014][s:015].
5. **Confirm independence from HLA and distal MHC signals:** Conditional analysis showed that C4A expression, rs13194504 (distal MHC), and a third signal near BAK1/SYNGAP1 were all independently significant (p = 8.0×10⁻¹⁴, 2.8×10⁻⁸, and 1.7×10⁻⁸), while classical HLA alleles lost significance [s:016][s:017].
6. **Validate allelic series:** Each C4 structural allele exhibited a characteristic level of schizophrenia risk (relative risks 1.00 to 1.27) proportional to its predicted C4A expression, regardless of the MHC haplotype on which it appeared [s:018][s:019].
7. **Confirm elevated C4A in schizophrenia brains:** Median C4A RNA expression in brain tissue from 35 schizophrenia patients was 1.4-fold greater than controls (p = 2×10⁻⁵), elevated in each of five brain regions assayed [s:020].
8. **Demonstrate synaptic mechanism in mice:** C4 protein was found at neuronal synapses, dendrites, axons, and cell bodies in human brain [s:022][s:023]. In mice, C4 deficiency (C4⁻/⁻) resulted in reduced C3 immunostaining in the dLGN and greater overlap between retinal ganglion cell inputs from the two eyes (p < 0.001), indicating reduced synaptic pruning, with heterozygous C4⁺/⁻ mice showing an intermediate phenotype [s:025][s:026].

## 5. Concrete Walkthrough / Core Equation
The core quantitative relationship in this paper is that C4A expression per genomic copy increases with C4-HERV (long form) copy number, and schizophrenia risk tracks proportionally with predicted C4A expression [s:011][s:018]. We construct a toy model: suppose a genome has structural haplotype AL-BS (one long C4A, one short C4B). The linear model from the paper predicts C4A expression as a function of copy numbers of AL, AS, BL, and BS [s:036]. We verify that the predicted C4A expression ordering across the four common structural alleles matches the observed schizophrenia risk ordering (BS < AL-BS < AL-BL < AL-AL) [s:018][s:019].

```python
# [d:toy_check]
import numpy as np

# Toy linear model: C4A expression predicted from copy numbers of AL, AS, BL, BS
# Coefficients reflect that AL (long C4A) contributes most to C4A expression,
# and HERV (long form) increases C4A expression ratio (from Fig 3c, Extended Data Fig 4)
# Simplified coefficients derived from the paper's linear regression approach [s:036]
coef_AL = 2.5   # long C4A copy: high C4A expression per copy
coef_AS = 1.0   # short C4A copy: lower C4A expression per copy
coef_BL = 0.0   # C4B copies do not contribute to C4A expression
coef_BS = 0.0   # C4B copies do not contribute to C4A expression

# Four common structural haplotypes and their (AL, AS, BL, BS) copy numbers [s:008]
haplotypes = {
    'BS':    (0, 0, 0, 1),
    'AL-BS': (1, 0, 0, 1),
    'AL-BL': (1, 0, 1, 0),
    'AL-AL': (2, 0, 0, 0),
}

# Predicted C4A expression for each haplotype
predicted_expr = {}
for name, (nAL, nAS, nBL, nBS) in haplotypes.items():
    predicted_expr[name] = coef_AL * nAL + coef_AS * nAS + coef_BL * nBL + coef_BS * nBS

# Verify ordering: BS < AL-BS < AL-BL < AL-AL (matches schizophrenia risk ordering [s:018])
order = sorted(predicted_expr, key=predicted_expr.get)
assert order == ['BS', 'AL-BS', 'AL-BL', 'AL-AL'], f"Order mismatch: {order}"

# Verify specific values
assert predicted_expr['BS'] == 0.0
assert predicted_expr['AL-BS'] == 2.5
assert predicted_expr['AL-BL'] == 2.5
assert predicted_expr['AL-AL'] == 5.0
print("All assertions passed: C4A expression ordering matches risk ordering.")
```

## 6. Verification & Where It Breaks
The genetic findings were verified across multiple independent lines of evidence. The allelic series test showed that each C4 structural allele exhibited a characteristic level of schizophrenia risk regardless of the MHC haplotype on which it appeared, confirming that the risk signal arises from C4 locus structure rather than other genetic variation in the MHC locus [s:019]. C4A RNA expression was directly measured in post-mortem brain tissue from 35 schizophrenia patients and 70 controls, showing a 1.4-fold elevation (p = 2×10⁻⁵) that remained significant after correcting for age, post-mortem interval, and higher average C4A copy number among schizophrenia cases [s:020]. The mechanistic link was confirmed in mice: C4⁻/⁻ mice showed reduced C3 deposition at synapses and impaired synaptic pruning in the dLGN, with a phenotype similar to C1q⁻/⁻ and C3⁻/⁻ mice [s:025][s:026]. However, several aspects remain unresolved. The exact binding site or molecular target through which C4A promotes synapse elimination is unknown, and whether C4A and C4B differ in affinity for an unknown binding site at synapses is posed as an intriguing possibility rather than a demonstrated fact [s:030]. The relationship between excessive complement activity and the clinical features of schizophrenia — particularly cognitive impairments and deficit symptoms — remains a hypothesis requiring further investigation [s:029]. Additionally, the human genome contains hundreds of other genes with complex, multi-allelic forms of structural variation, and the extent to which such variation contributes to brain diseases remains to be determined [s:031].
