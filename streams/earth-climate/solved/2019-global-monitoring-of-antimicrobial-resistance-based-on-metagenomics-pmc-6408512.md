---
schema_version: '2.1'
id: PMC-6408512
kind: solved_problem
title: Global monitoring of antimicrobial resistance based on metagenomics analyses of urban sewage
year: 2019
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 7460d89097aa32fbaa48511b6376b41c51d1f23415d31702873b457d365bede3
raw_observation:
  what_was_getting_in_the_way: Existing AMR surveillance only looks at resistance in sick patients via
    clinical lab reports, which is slow, hard to compare across countries, and misses the vast majority
    of resistance genes that live harmlessly in the gut bacteria of healthy people [s:005]. Getting fecal
    samples from healthy individuals at global scale is logistically and ethically near-impossible [s:005].
  what_changed: The authors treated untreated urban sewage as a free, population-scale biological sampler
    that captures the entire community's resistance gene pool without needing individual consent or clinical
    infrastructure [s:006][s:002]. This bypassed the bottleneck of clinical sampling entirely.
  what_moved: Socio-economic, health, and environmental factors—especially sanitation infrastructure—explained
    up to 89% of the observed variation in global AMR gene abundance, while antimicrobial consumption
    data and bacterial taxonomy explained only a minor fraction [s:025][s:020][s:021].
one_sentence_insight: Global antimicrobial resistance gene abundance is primarily driven by local sanitation
  and health infrastructure rather than by drug consumption or international travel.
the_trick: Treat sewage as a standardized, ethically neutral, population-scale metagenomic sampler that
  integrates the entire community resistome from all humans connected to a sewer network. Then correlate
  the resulting gene-abundance profiles against World Bank development indicators to identify which structural
  factors actually predict resistance levels, rather than assuming drug-use volume is the main driver.
counterfactual: Without sewage metagenomics, global AMR monitoring would remain limited to clinical isolates
  from sick patients in countries with functioning laboratories, leaving the majority of the world's resistome
  diversity and the resistance burden in healthy populations completely unmeasured [s:005][s:026].
enabling_conditions:
- Sewage from large cities integrates the fecal microbiome of predominantly healthy populations, serving
  as a proxy for the community resistome.
- Short-read next-generation sequencing (Illumina HiSeq) enables high-throughput quantification of thousands
  of resistance genes per sample via FPKM normalization.
- Resistome composition is reproducible within a country (permutation test p < 0.0001), so a single sample
  per large city represents national-level AMR profiles.
- World Bank datasets provide 1503+ socio-economic, health, and environmental variables suitable for large-scale
  correlation analysis.
problem_structure:
  objects: Metagenomic DNA fragments from untreated urban sewage, mapped against curated databases of
    antimicrobial resistance genes (ResFinder) and bacterial genomes; each sample yields a vector of FPKM-normalized
    abundances for thousands of AMR genes across antimicrobial classes.
  unknown: The global abundance and diversity of the human-associated resistome, and the set of structural
    drivers (socio-economic, health, environmental) that best predict its variation across countries.
  constraints: Single-sample-per-site design (no temporal or within-city replication at most locations);
    cross-sectional data precludes causal inference; sewage composition is confounded by environmental
    bacteria and industrial inputs; antimicrobial residue measurements are unreliable proxies for consumption
    due to rapid drug degradation [s:022][s:029].
  objective: Maximize the explanatory power (variance explained) of AMR gene abundance using available
    covariates, and identify which structural factors dominate over antimicrobial use.
  regime: Global cross-country regime with 79 sampling sites across 60 countries; sample sizes per site
    are small (single composite sample), but the aggregate dataset spans diverse development levels from
    low-income to high-income nations.
  invariants: Within-country resistome similarity is significantly higher than between-country similarity
    (permutation test p < 0.0001), making national-level aggregation valid [s:011][s:042]. FPKM normalization
    is invariant to sequencing depth and gene length, enabling cross-sample comparability [s:040].
failed_attempts:
- approach: Passive clinical surveillance reporting phenotypic lab results for specific pathogens isolated
    from symptomatic patients
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Clinical surveillance only captures resistance genes in pathogens causing active infections,
    systematically missing the vast reservoir of resistance genes in the commensal flora of healthy individuals,
    and suffers from significant time delays and incomparable data across reporting countries [s:005].
  span: s:005
- approach: Correlating AMR abundance solely with antimicrobial use (AMU) sales or consumption data
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: AMU data was difficult to obtain globally and subject to limitations due to lack of effective
    prescription systems in many countries; models relying solely on AMU explained only a minor part of
    the observed AMR variation, failing to capture the dominant structural drivers [s:023][s:020].
  span: s:020
- approach: Using bacterial taxonomy composition as the primary predictor of AMR levels
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Bacterial taxonomy alone explained only a minor fraction of AMR gene abundance variation,
    because resistance genes are mobile and shared across taxonomic boundaries, making taxonomy a poor
    proxy for resistome content [s:002][s:020].
  span: s:002
- approach: Measuring antimicrobial residues in sewage as a proxy for drug consumption
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Antimicrobial residues in sewage did not correlate with sales data because certain drugs
    like beta-lactams degrade rapidly in the sewer environment, making residue analysis an unreliable
    and discontinuous proxy for short-term usage patterns [s:022][s:029].
  span: s:022
operator_interface:
  requires:
  - A population-scale aggregate medium that passively integrates outputs from all sub-populations without
    selective sampling bias
  - A normalization metric that makes measurements comparable across varying total observation depths
    or scales
  - A reference database of target features (gene, signal, or event catalogues) for quantitative mapping
  produces:
  - A normalized, cross-site-comparable abundance profile of target features in the aggregate medium
  - A validated representative sample per geographic or organizational unit (via within-unit vs. between-unit
    variance testing)
  - A set of candidate explanatory variables correlatable with the abundance profile for driver analysis
  conflicts_with:
  - When the aggregate medium is contaminated by non-target sources that alter the composition unpredictably
    (e.g., environmental influx changing the proxy's fidelity)
  - When the target features degrade or transform within the aggregate medium faster than the sampling
    interval, breaking the abundance-to-source correspondence
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Replace an inaccessible individual-level measurement channel with a calibrated aggregate-medium
    sampler that passively integrates all sub-population contributions, then normalize raw counts by a
    depth-invariant metric to produce cross-site-comparable abundance profiles.

    '
  before_state: 'A target quantity (e.g., feature abundance) exists distributed across many sub-populations,
    but direct individual-level measurement is logistically or ethically infeasible at scale, and existing
    indirect channels cover only a biased, narrow subset of the population.

    '
  obstacle: 'The measurement channel to the full population is blocked by per-unit sampling impossibility
    (logistical, ethical, or financial), while the existing indirect channel is both narrow in scope and
    non-comparable across sites due to unnormalized measurement depths.

    '
  transformation: '(1) Identify an aggregate medium that passively collects outputs from all sub-populations
    in a given domain. (2) Apply high-throughput feature mapping against a reference catalogue to quantify
    target features in the medium. (3) Normalize raw counts by a depth-invariant metric (e.g., FPKM) to
    enable cross-site comparison. (4) Validate representativeness by demonstrating that within-unit variance
    is significantly lower than between-unit variance.

    '
  invariant_exploited: 'The aggregate medium integrates contributions from all sub-populations proportionally
    to their output rate, so the relative abundance of a feature in the medium is an unbiased proxy for
    its relative abundance in the source population, provided the medium does not selectively degrade
    or amplify specific features.

    '
  cost_paid: 'Loss of individual-level resolution (cannot attribute features to specific persons or clinical
    outcomes); contamination by non-target environmental sources that dilute or distort the proxy; single-sample-per-site
    limitation that prevents temporal tracking within a site; cross-sectional design precludes causal
    inference from the correlation analysis.

    '
  preconditions:
  - An aggregate medium exists that passively integrates outputs from all sub-populations in the domain
    without selective filtering
  - A comprehensive reference catalogue of target features is available for quantitative mapping
  - A depth-normalization metric exists that makes measurements comparable across sites with different
    total observation volumes
  - Within-unit homogeneity holds sufficiently that a single sample per unit is representative (validated
    by variance decomposition)
  failure_modes:
  - The aggregate medium is contaminated by non-target sources whose contribution varies unpredictably
    across sites, breaking the proxy-to-source correspondence
  - Target features degrade or transform within the medium at rates that vary by site conditions, making
    abundance a biased proxy
  - The medium does not integrate all sub-populations equally (e.g., infrastructure gaps exclude certain
    populations), reintroducing the original sampling bias
  - Cross-sectional correlation with explanatory variables is mistaken for causal attribution without
    temporal or interventional evidence
sources:
- id: PMC-6408512
  title: Global monitoring of antimicrobial resistance based on metagenomics analyses of urban sewage
  url: https://doi.org/10.1038/s41467-019-08853-3
solves:
- P-global-monitoring-of-antimicrobial-resistance-based-on-m
uses:
- population-aggregate-proxy-sampling
- depth-normalized-abundance-quantification
breaks_obstacle:
- individual-sampling-logistical-impossibility
- cross-national-proxy-incomparability
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2a399b2c74ec
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 58.84
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Current AMR surveillance relies on passive reporting of phenotypic laboratory results for specific pathogens isolated from human clinical infections, which leads to significant time delays, incomparable data, and a narrow pathogen spectrum that misses the major part of AMR genes present in the commensal bacterial flora of healthy individuals; obtaining fecal samples from healthy humans is logistically difficult [s:005].
- **What Changed:** The authors used metagenomic analysis of untreated urban sewage collected from 79 sites in 60 countries as a proxy for the resistome of the predominantly healthy human population, bypassing the need for individual fecal sampling and informed consent [s:006][s:002].
- **What Moved:** AMR gene abundance strongly correlated with socio-economic, health, and environmental factors (explaining up to 89% of observed variation), while antimicrobial use data and bacterial taxonomy explained only a minor part of the variation; air travel had no significant effect on AMR abundance [s:025][s:020][s:021].
- **One-Sentence Insight:** Global AMR gene abundance is primarily driven by local sanitation and health infrastructure rather than by antimicrobial consumption or international travel [s:030].
- **The Trick:** Treat sewage as a standardized, ethically neutral, population-scale metagenomic sampler that integrates the entire community resistome, then correlate its gene abundance with World Bank development indicators to predict global AMR levels [s:006][s:025].
- **Counterfactual:** Without sewage metagenomics, global AMR monitoring would remain limited to clinical isolates from sick patients in countries with functioning laboratories, leaving the majority of the world's resistome diversity and the resistance burden in healthy populations completely unmeasured [s:005][s:026].

## 1. What Was the Problem?
Antimicrobial resistance (AMR) is a serious threat to global public health that threatens to undermine decades of progress in treating infectious diseases [s:004]. Reliable information describing the global occurrence and transmission of AMR is essential for priority setting and public health actions [s:004]. However, obtaining representative data on AMR for healthy human populations is difficult because current surveillance focuses on a few pathogens based on passive reporting of clinical infections [s:002][s:005]. This procedure leads to significant time delays, often incomparable data, and a narrow pathogen spectrum that fails to capture all relevant AMR genes, where the major part might be present in the commensal bacterial flora of healthy individuals [s:005]. Obtaining fecal samples from healthy humans is logistically difficult, creating a massive blind spot in understanding the global reservoir of resistance genes [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was the logistical and ethical impossibility of sampling the "healthy" resistome at scale [s:005]. Clinical surveillance only captures resistance in pathogens causing active infections, missing the vast reservoir of resistance genes in the commensal flora of healthy people [s:005]. While sewage had been used for pathogen surveillance (e.g., polio), its potential for comprehensive global resistome monitoring was unexploited [s:006]. Furthermore, understanding the drivers of AMR was stalled because antimicrobial use (AMU) data was difficult to obtain globally and subject to limitations due to lack of effective prescription systems in many countries [s:023]. Previous models relying solely on AMU or bacterial taxonomy failed to explain the majority of observed AMR variation [s:002][s:020].

## 3. What Solution Worked
The authors implemented a global monitoring strategy using metagenomic analysis of untreated urban sewage from 79 sites in 60 countries [s:002]. They utilized short-read next-generation sequencing (Illumina HiSeq) to quantify thousands of transmissible resistance genes in single samples [s:007][s:010]. The study characterized the bacterial resistome, finding systematic differences in abundance and diversity between regions (Europe/North-America/Oceania vs. Africa/Asia/South-America) [s:002]. Crucially, they correlated these metagenomic data with 1503 variables from World Bank datasets, identifying that socio-economic, health, and environmental factors (specifically sanitation) were strong predictors of AMR abundance, explaining up to 89% of the variation [s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Sampling Strategy:** Collected untreated domestic sewage samples (2 L) from main pipelines prior to treatment plants in 74 cities across 60 countries, ensuring representation from diverse geographical regions [s:034][s:010].
2. **Sequencing & Processing:** Processed samples using Illumina HiSeq sequencing (>1.4 Tb data), mapping reads against ResFinder (AMR genes) and bacterial genome databases using MGmapper to calculate Fragments Per Kilo base per Million fragments (FPKM) [s:010][s:036][s:040].
3. **Data Normalization:** Calculated FPKM to account for sequencing depth differences and gene length, aggregating data to antimicrobial class levels to explore trends across countries [s:040][s:014].
4. **Reproducibility Check:** Verified that samples from the same country showed significantly less variance (permutation test, p < 0.0001) than samples from different countries, confirming that a single sample from a large city represents the national occurrence [s:011][s:042].
5. **Driver Analysis:** Applied generalized linear mixed-effects models to test associations with Antimicrobial Use (AMU) and residues, finding that AMU explained only a minor part of AMR variation [s:020][s:023].
6. **Predictive Modeling:** Correlated AMR abundance with World Bank variables (Health, Nutrition, Population), identifying sanitation and health indicators as the primary drivers, and used these to predict AMR levels in 259 countries and territories [s:025].

## 5. Concrete Walkthrough / Core Equation
The core quantitative metric used to compare AMR abundance across samples with different sequencing depths is the **FPKM** (Fragments Per Kilo base per Million fragments) calculation [s:040]. This formula normalizes the raw count of reads mapped to a specific gene by the gene's length and the total sequencing depth of the sample [d:toy_check].

**Toy Example:**
Imagine two sewage samples, Sample A and Sample B [d:toy_check].
* **Sample A:** Total 10 million fragments. Gene $X$ is 1000 bp long. We found 50 fragments mapped to Gene $X$ [d:toy_check].
* **Sample B:** Total 20 million fragments. Gene $X$ is 1000 bp long. We found 80 fragments mapped to Gene $X$ [d:toy_check].

We calculate FPKM for both to see which sample has a higher relative abundance of Gene $X$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def calculate_fpkm(fragments, gene_length_bp, total_fragments_millions):
    """
    Calculates FPKM: Fragments Per Kilo base per Million fragments.
    Formula: fragments / (gene_length_kb * total_fragments_millions)
    """
    gene_length_kb = gene_length_bp / 1000.0
    if gene_length_kb == 0 or total_fragments_millions == 0:
        return 0.0
    fpkm = fragments / (gene_length_kb * total_fragments_millions)
    return fpkm

# Parameters from Toy Example
# Sample A
frag_A = 50
len_bp = 1000
total_A_millions = 10.0

# Sample B
frag_B = 80
total_B_millions = 20.0

# Calculation
fpkm_A = calculate_fpkm(frag_A, len_bp, total_A_millions)
fpkm_B = calculate_fpkm(frag_B, len_bp, total_B_millions)

# Verification
# Sample A: 50 / (1.0 * 10.0) = 5.0
# Sample B: 80 / (1.0 * 20.0) = 4.0

assert np.isclose(fpkm_A, 5.0), "Sample A FPKM calculation failed"
assert np.isclose(fpkm_B, 4.0), "Sample B FPKM calculation failed"
assert fpkm_A > fpkm_B, "Sample A should have higher relative abundance despite lower raw count"
```

This calculation ensures that Sample B, despite having a higher raw count (80 vs 50), is not actually more abundant when normalized for the deeper sequencing (20M vs 10M) [d:toy_check].

## 6. Verification & Where It Breaks
The study verified its findings through rigorous statistical controls and reproducibility checks [s:041]. Duplicate samples taken 2 days apart from eight sites showed a high degree of within-site reproducibility, with samples clustering with their own replicates even after 2 years of storage [s:041]. Permutation tests confirmed that resistome dissimilarities were significantly higher between countries than within countries (p < 0.0001), validating that a single sample per city is representative of the country's AMR profile [s:011][s:042]. The study relied on a single sample per site, which is a limitation [s:027]. Additionally, while correlations with World Bank variables were strong, the study could not fully disentangle causality from the cross-sectional data [s:025]. The method assumes sewage composition reflects the human fecal microbiome; however, the presence of environmental bacteria (e.g., *Acidovorax*) indicates that sewage composition is complex and changes in the sewer [s:012]. Furthermore, antimicrobial residues in sewage did not correlate with sales data (AMU), likely due to rapid degradation of certain drugs like beta-lactams, making residue analysis an unreliable proxy for short-term usage [s:022][s:029].
