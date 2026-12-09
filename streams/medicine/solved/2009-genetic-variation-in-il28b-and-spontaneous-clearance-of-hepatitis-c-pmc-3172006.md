---
schema_version: '2.1'
id: PMC-3172006
kind: solved_problem
title: Genetic variation in IL28B and spontaneous clearance of hepatitis C virus
year: 2009
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e4a8f4658faef1cf9078c2f01293af0841fd5c9fda9dedd5cd812defcba2fdfd
one_sentence_insight: A single upstream SNP (rs12979860) near the IL28B gene, whose
  C/C genotype triples the odds of spontaneously clearing hepatitis C without treatment,
  was confirmed across six independent natural-history cohorts.
the_trick: The authors genotyped rs12979860 in 1,008 individuals from six independent
  cohorts, splitting them into 388 who spontaneously cleared HCV and 620 with persistent
  infection, thereby directly testing whether the variant governs innate clearance
  rather than drug response. They then verified Hardy-Weinberg equilibrium, ruled
  out confounders (HIV, HBV, route of acquisition), and mapped global allele frequencies
  across 51 populations to reveal a dramatic geographic gradient consistent with historical
  selection pressure.
counterfactual: Without the natural-history cohort design, the protective C allele
  would have remained a secondary observation from treatment-response GWAS, never
  establishing its role in unassisted viral clearance. The striking allele-frequency
  gradient (near fixation in East Asia, minor allele in Africa) suggesting past selection
  would also have gone unidentified.
enabling_conditions:
- Six independent natural-history cohorts totaling 1,008 individuals with known clearance
  or persistence status
- Prior GWAS identification of rs12979860 on chromosome 19q13 as a treatment-response
  signal, providing the candidate variant
- Strong linkage disequilibrium (r² > 0.85) between rs12979860 and a nonsynonymous
  coding variant in IL28B, narrowing the causal gene
- Availability of global population genotype data across 51 populations for allele-frequency
  characterization
problem_structure:
  objects: Binary SNP genotype (rs12979860, C/T alleles) at a locus 3 kb upstream
    of IL28B; binary infection outcome (spontaneous clearance vs. persistent HCV);
    covariates including HIV status, HBV coinfection, ethnicity, and route of acquisition.
  unknown: The odds ratio associating the C/C recessive genotype with spontaneous
    HCV clearance, and whether the association is independent of known confounders
    and other host genetic factors.
  constraints: Genotypes must be in Hardy-Weinberg equilibrium within each ethnic
    group; the effect must survive multivariate adjustment for HIV, HBV, and other
    known clearance-associated loci; the variant must show consistent directionality
    across independent cohorts and ethnic groups.
  objective: Establish a statistically robust, confounder-independent association
    between rs12979860 genotype and spontaneous HCV clearance in a natural-history
    setting, distinct from treatment-response contexts.
  regime: Moderate-sample multi-cohort genetic epidemiology (N ≈ 1,000 across 6 cohorts);
    population-level allele frequencies spanning 51 global populations; recessive
    genetic model with strong effect size (OR ≈ 3, p < 10⁻¹²).
  invariants: The C allele frequency gradient across geographic populations (high
    in East Asia, low in Africa) is stable and consistent with known population structure;
    the recessive mode of inheritance (C/C vs. C/T+T/T) holds uniformly across ethnic
    groups with no significant C/T vs. T/T difference.
failed_attempts:
- approach: Genome-wide association study of treatment response (pegylated interferon
    alpha + ribavirin) in chronically infected individuals, which identified rs12979860
    as associated with sustained virological response but did not test natural clearance.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The GWAS signal came from a treatment-response context, so it could
    not distinguish whether the variant affects drug efficacy or the body's innate
    ability to resolve infection without therapy, leaving the biological mechanism
    and natural-history relevance untested.
  span: s:004
- approach: Studying the impact of acute-phase viral load on spontaneous clearance
    using standard cohort designs.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Very few HCV-infected individuals are identified and studied during
    the early acute phase, making it practically impossible to assess the impact of
    viral load dynamics during acute infection on spontaneous clearance outcomes.
  span: s:008
- approach: Attributing the genetic association solely to the regulatory variant rs12979860
    without considering the linked nonsynonymous coding variant (213A>G, K70R) in
    IL28B.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Because rs12979860 is in strong linkage disequilibrium (r² > 0.85)
    with a nonsynonymous coding variant, it was impossible to determine from association
    data alone whether the regulatory change or the amino acid substitution (K70R)
    was the true causal variant, and functional data were lacking.
  span: s:011
operator_interface:
  requires:
  - A binary outcome variable (clearance vs. persistence) observed in naturally occurring
    conditions, not under intervention
  - A candidate genetic variant with known linkage-disequilibrium structure relative
    to functional variants
  - Multiple independent cohorts spanning at least two distinct ancestry strata to
    enable replication and allele-frequency gradient analysis
  - Hardy-Weinberg equilibrium verifiable within each ancestry stratum
  produces:
  - A recessive-model odds ratio quantifying the protective (or risk) effect of a
    homozygous genotype on a binary outcome, with confidence intervals stratified
    by ancestry
  - A global allele-frequency map enabling inference of historical selection pressure
    via FST outlier analysis
  - Ruled-out confounding status for specified covariates (coinfection, route of exposure,
    other host loci)
  conflicts_with:
  - When the candidate variant is in near-perfect LD with a functional coding variant,
    the regulatory-vs-coding mechanism cannot be disentangled without functional assays
  - When cohort-level assay heterogeneity masks true quantitative correlations (e.g.,
    viral load), the binary-outcome design loses resolution
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'A naturally occurring genetic variant is used as a quasi-random
    instrument to test whether a candidate locus causally influences a binary outcome
    in the absence of intervention, by exploiting population-level allele-frequency
    variation across ancestry strata and verifying robustness to measured confounders.

    '
  before_state: 'A binary outcome (e.g., clearance vs. persistence) exhibits unexplained
    heterogeneity across individuals and populations, with a candidate variant identified
    from a separate interventional context but never tested in the natural-outcome
    setting.

    '
  obstacle: 'The candidate variant''s association was established only in a treatment-response
    context; no direct evidence existed that it governs the endogenous, untreated
    outcome, and the variant''s LD with a functional coding change left the causal
    locus ambiguous.

    '
  transformation: 'Genotype the candidate variant in multiple independent natural-history
    cohorts, dichotomize by genotype under a recessive model, compute stratified odds
    ratios for the binary outcome, and verify that the association survives adjustment
    for all measured confounders and replicates across ancestry strata with divergent
    allele frequencies.

    '
  invariant_exploited: 'Mendelian randomization logic: genotype is fixed at conception
    and therefore independent of postnatal confounders (behavioral, environmental,
    treatment-related), so a robust genotype-outcome association in the untreated
    setting implies a causal upstream role of the locus in the endogenous outcome
    pathway.

    '
  cost_paid: 'Cannot distinguish the causal variant from variants in tight LD (r²
    > 0.85) without functional assays; binary-outcome design sacrifices quantitative
    resolution (e.g., viral load trajectories); requires large multi-cohort samples
    to achieve power for recessive-model detection in minority-allele strata.

    '
  preconditions:
  - Candidate variant must be in Hardy-Weinberg equilibrium within each ancestry stratum
    (validating population-genetic assumptions)
  - Multiple independent cohorts must be available to prevent single-cohort confounding
    or ascertainment bias
  - The outcome must be naturally binary (or dichotomizable) in the absence of intervention
  - Measured confounders must be identifiable and adjustable (e.g., coinfection status,
    route of exposure)
  failure_modes:
  - If the variant is in perfect LD with the true causal variant, the operator identifies
    the locus but not the molecular mechanism (regulatory vs. coding)
  - If ancestry-stratified allele frequencies are too similar, the design loses power
    to detect recessive effects in the minority-genotype stratum
  - If unmeasured confounders are correlated with both genotype (via population structure)
    and outcome, the quasi-randomization assumption is violated
  - If the outcome is not truly binary but continuous with a natural threshold, dichotomization
    discards information and may produce spurious significance at the threshold
sources:
- id: PMC-3172006
  title: Genetic variation in IL28B and spontaneous clearance of hepatitis C virus
  url: https://doi.org/10.1038/nature08463
solves:
- P-genetic-variation-in-il28b-and-spontaneous-clearance-of-
uses:
- recessive-genotype-dichotomization
- multi-cohort-replication-design
- confounder-residualization
breaks_obstacle:
- treatment-response-to-natural-outcome-transfer
- unexplained-host-heterogeneity-in-binary-outcome
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d60001e4ce0a
  domain_engineer:
    role: eng-14
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 68.31
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A single nucleotide polymorphism (rs12979860) located 3 kb upstream of the *IL28B* gene, which encodes the type III interferon IFN-λ3, is strongly associated with spontaneous clearance of acute hepatitis C virus infection, with C/C genotype carriers being three times more likely to clear the virus relative to C/T and T/T genotypes combined (OR = 0.33, p < 10⁻¹²) [s:006][s:002].
- **The Trick:** Rather than studying treated patients, the authors genotyped rs12979860 in 1,008 individuals from 6 independent natural-history cohorts—388 who spontaneously cleared HCV and 620 with persistent infection—directly testing whether the variant that predicted drug treatment response also governs the body's innate ability to resolve infection without therapy [s:005][s:004].
- **Counterfactual:** Without this natural-history design, the protective effect of the C allele on spontaneous clearance would have remained a secondary observation from treatment-response GWAS, and the striking population-level allele frequency gradient (near fixation in East Asia, minor allele in Africa) suggesting historical selection pressure would not have been identified [s:010][s:012].

## 1. What Was the Problem?
Hepatitis C virus infection is the most common blood-borne infection in the United States, with approximately 4 million HCV-infected individuals in the U.S. and 170 million worldwide [s:002]. The majority of infections (70%–80%) persist into chronic disease, and about 30% of those with persistent infection develop cirrhosis and hepatocellular carcinoma [s:002]. Approximately 30 percent of individuals spontaneously clear acute HCV infection, but the biological basis for this heterogeneity in clearance was poorly understood [s:003]. Host genetic variation was assumed to explain differences in clearance because such differences occur even after exposure to the same HCV inoculum and because there are marked ethnic differences in clearance frequency—clearance occurs in 36.4% of HCV infections in nonblacks but only 9.3% in blacks [s:003][s:009]. While variation in immune response genes had already been linked to outcome of acute HCV infection, most variability in spontaneous HCV clearance remained unexplained [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
A recent genome-wide association study of over 1,600 chronically infected individuals participating in a clinical treatment trial with pegylated interferon alpha and ribavirin had identified rs12979860 on chromosome 19q13 as strongly associated with sustained virological response (SVR) [s:004]. However, this finding came from a treatment-response context, not from studying natural infection outcomes [s:004]. The critical bottleneck was that no one had directly tested whether this variant influenced the body's innate capacity to clear HCV without antiviral therapy [s:005]. Additionally, very few HCV-infected individuals are identified and studied during the early acute phase, making it difficult to assess the impact of viral load during acute infection on spontaneous clearance [s:008]. The mechanism by which the variant might operate was also unclear: rs12979860 is in strong linkage disequilibrium (r² > 0.85) with a nonsynonymous coding variant in *IL28B* (213A>G, K70R; rs8103142), so it was possible that the coding change rather than the regulatory variant explained the genetic association, but functional data were lacking [s:011].

## 3. What Solution Worked
The authors genotyped rs12979860 in 1,008 individuals from 6 independent HCV cohorts composed of individuals who cleared virus (N = 388) and individuals with persistent infection (N = 620), providing a direct test of the variant's role in natural clearance [s:005]. They found that patients with the C/C genotype were three times more likely to clear HCV relative to patients with the C/T and T/T genotypes combined (OR = 0.33, p < 10⁻¹² for combined ethnic groups) [s:006]. The protective effect was primarily recessive, as no significant difference was observed between C/T and T/T genotypes for clearance in any ethnic group [s:006]. To rule out confounding, multivariate models included hepatitis B surface antigen status as a covariate and stratification by HIV status, and neither chronic viral coinfection altered the effect of this locus [s:007]. Additionally, adjusting for other host genetic factors that associate with HCV clearance did not alter the protection conferred by the C/C genotype [s:007]. The authors also genotyped 2,371 individuals from 51 populations worldwide to characterize the geographic distribution of the protective C allele [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify the variant and its genomic context:** rs12979860 maps 3 kb upstream of the *IL28B* gene, which encodes the type III interferon IFN-λ3; type III interferons are induced by viral infections, signal through the JAK-STAT pathway, and exhibit anti-viral activity in vitro [s:004][s:011].
2. **Assemble natural-history cohorts:** Six independent cohorts (ALIVE, MHCS, HGDS, REVELL, Portland clinic, UK injection drug users) provided 388 individuals who cleared HCV and 620 with persistent infection, with matching on HIV status, gender, and ethnicity for most subjects [s:013][s:014].
3. **Genotype and verify Hardy-Weinberg equilibrium:** Genotypes were in Hardy-Weinberg equilibrium in both blacks (p = 0.47) and whites (p = 0.77), confirming population-level genetic validity [s:005].
4. **Demonstrate allele frequency differences:** The C allele frequency was significantly greater among whites than blacks in both clearance (p = 3×10⁻¹⁰) and persistence groups (p = 1×10⁻²¹), and within each ethnic group, C allele frequency was higher in the clearance group than in the persistence group (80.3% vs. 66.7% in whites, p = 7×10⁻⁸; 56.2% vs. 37% in blacks, p = 1×10⁻⁵) [s:005].
5. **Establish recessive protective genotype effect:** C/C carriers were three times more likely to clear HCV (OR = 0.33, p < 10⁻¹² combined; OR = 0.32, p = 1×10⁻⁴ in blacks; OR = 0.38, p = 1×10⁻⁷ in whites), with no significant difference between C/T and T/T genotypes [s:006][s:021].
6. **Rule out confounders:** HBV coinfection, HIV status, route of HCV acquisition (plasma products vs. injection drug use), and other host genetic factors did not alter the protective effect of C/C [s:007].
7. **Characterize global allele frequency distribution:** The C allele is nearly fixed throughout East Asia (e.g., 97.9% in Cambodians, 97.5% in Chinese-San Francisco), intermediate in Europe (e.g., 76.5% in Danish, 65.2% in Finns), and the minor allele in Africa (e.g., 23.5% in Biaka Pygmies, 31.2% in Yoruba), with FST = 0.23 placing it in the upper 12.5 percentile of genome-wide differentiation [s:010][s:023].

## 5. Concrete Walkthrough / Core Equation
We verify the odds ratio calculation for the recessive model of rs12979860 on HCV clearance using the combined ethnic group data from Table 2 [d:toy_check]. The paper reports that for C/C vs. C/T+T/T combined: clearance frequency was 53% (227 clearers out of 429 C/C individuals) and persistence was 47% (202 persisters), while for C/T+T/T combined: clearance was 28% (161 clearers out of 579) and persistence was 72% (418 persisters) [s:021]. The odds ratio for clearance in C/C relative to C/T+T/T is computed as (227/202) / (161/418) ≈ 2.94, which corresponds to OR = 0.33 when expressed as the odds of persistence (the inverse direction) [s:021].

```python
# [d:toy_check]
import numpy as np

# Data from Table 2, combined ethnic groups [s:021]
# C/C genotype: 227 cleared, 202 persisted
# C/T + T/T combined: 161 cleared, 418 persisted

# Odds of clearance for C/C
odds_clear_CC = 227 / 202

# Odds of clearance for C/T + T/T
odds_clear_nonCC = 161 / 418

# Odds ratio (C/C vs C/T+T/T) for clearance
OR_clearance = odds_clear_CC / odds_clear_nonCC

# The paper reports OR = 0.33 for persistence (inverse direction)
# So OR for clearance should be 1/0.33 ≈ 3.03
# Verify our computed OR is approximately 3.0
assert abs(OR_clearance - 3.03) < 0.15, f"OR mismatch: {OR_clearance}"

# Verify the inverse (persistence OR) matches paper's 0.33
OR_persistence = 1 / OR_clearance
assert abs(OR_persistence - 0.33) < 0.02, f"Persistence OR mismatch: {OR_persistence}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The study's findings were verified across 6 independent cohorts with 1,008 individuals, with genotypes in Hardy-Weinberg equilibrium and robust to adjustment for HIV status, HBV coinfection, route of acquisition, and other host genetic factors [s:005][s:007][s:013]. The protective effect of C/C was consistent in both blacks (OR = 0.32, p = 1×10⁻⁴) and whites (OR = 0.38, p = 1×10⁻⁷) [s:006]. However, the precise biological mechanism remains unresolved: rs12979860 is in strong linkage disequilibrium (r² > 0.85) with a nonsynonymous coding variant (213A>G, K70R) in *IL28B*, so it is possible that this coding change alters IFN-λ3 function rather than the regulatory variant itself, and functional data will be essential to defining the precise mechanism [s:011]. The study also found no correlation between rs12979860 genotype and HCV viral load, though differences in viral load assays across cohorts may mask a small correlation [s:008]. The high frequencies of the C allele in North and Eastern Asian populations are not reflected in correspondingly high frequencies in their American relatives, suggesting that if this locus has been under selection pressure, changes in the selective force likely occurred after the colonization of the New World [s:010]. The full range of viruses affected by these IL28B-mediated mechanisms remains to be determined [s:012].
