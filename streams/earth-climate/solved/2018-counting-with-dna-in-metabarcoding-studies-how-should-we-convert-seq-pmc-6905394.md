---
schema_version: '2.1'
id: PMC-6905394
kind: solved_problem
title: 'Counting with DNA in metabarcoding studies: How should we convert sequence
  reads to dietary data?'
year: 2018
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 547ee590919d6cb3b3516408e58b83f73106f628039034d34b470b50df1adff9
one_sentence_insight: Converting DNA read counts to binary presence/absence in dietary
  metabarcoding systematically inflates rare taxa and contaminants while flattening
  true diet rank-abundance curves.
the_trick: Relative read abundance (RRA) preserves the proportional structure of sequencing
  counts by converting each sample's taxon counts into within-sample percentages and
  averaging across samples, rather than collapsing counts to binary presence/absence.
  Simulations with known ground-truth diets showed RRA yields lower Bray–Curtis dissimilarity
  to true diet than occurrence-based metrics, even under moderate taxa-specific recovery
  biases up to 20×.
counterfactual: Without RRA, population diet estimates consistently overestimate minor
  prey items and contaminants at the expense of dominant food sources, as demonstrated
  in killer whale and harbour seal case studies where occurrence-based metrics dramatically
  reshuffled diet importance rankings. The field would have continued treating a biased,
  threshold-sensitive summary as the conservative default.
enabling_conditions:
- Taxa-specific sequence recovery biases are moderate (within roughly 5% for controlled
  mixtures, up to 4×–20× tolerable for RRA accuracy)
- Faecal samples contain a manageable number of food taxa (fewer than ~20 per sample)
- A minimum sequence percentage threshold (e.g., 1%) is applied when occurrence data
  is unavoidable, to suppress contamination artifacts
- Mock community or captive feeding experiments are available to characterize taxa-specific
  recovery biases for the study system
problem_structure:
  objects: Sets of DNA sequence read counts assigned to food taxa per faecal or stomach
    sample, forming a count matrix of samples × taxa; each row is a sample's observed
    sequence distribution across detected taxa.
  unknown: The true population-level diet composition (proportional biomass or numerical
    contribution of each food taxon) that the consumer population actually consumed.
  constraints: Sequence recovery varies by taxon due to PCR primer mismatches, genome
    size, and tissue density; sequencing depth varies across samples; digestion introduces
    additional post-ingestion biases; contaminants and secondary predation add spurious
    low-level signals.
  objective: Minimize dissimilarity (e.g., Bray–Curtis) between the estimated diet
    summary and the true population diet, choosing the summary metric (RRA vs. occurrence)
    that best preserves proportional information under realistic bias conditions.
  regime: Finite-sample regime with moderate taxa-specific recovery biases (up to
    ~20×) and sample sizes of 50–100+ scat samples per population; breaks down when
    per-sample taxon richness exceeds ~20 or recovery biases exceed ~100×.
  invariants: RRA preserves the ratio structure of input counts within each sample;
    the total proportion across taxa sums to 1 by construction; averaging sample-level
    percentages gives each sample equal population weight regardless of sequencing
    depth.
failed_attempts:
- approach: Frequency of occurrence (presence/absence) as the default diet summary
    metric
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Collapsing continuous sequence counts to binary presence/absence
    destroys proportional information and creates a discontinuous jump at the detection
    threshold, causing rare taxa and contaminants to receive equal weight with dominant
    prey items; this artificially flattens rank-abundance curves and inflates minor
    taxa regardless of actual consumption quantity.
  span: s:019
- approach: Uncritical adoption of occurrence data as inherently conservative and
    bias-neutralizing
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The field assumed occurrence summaries neutralized taxa-specific
    PCR and sequencing biases, but this ignored that occurrence metrics are highly
    sensitive to arbitrary count thresholds (0.1% vs. 1%), making diet estimates non-identifiable
    without documenting threshold choices and their distortion of rare taxa.
  span: s:008
- approach: Dismissal of RRA due to uncharacterized taxa-specific recovery biases
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: RRA was rejected because taxa-specific sequence recovery biases were
    considered unmeasurable, yet mock community and captive feeding experiments demonstrated
    these biases are often moderate (within 5% for fish mixtures) and that RRA correlates
    well with known diet proportions in controlled settings, making the bias observable
    and correctable.
  span: s:032
operator_interface:
  requires:
  - Raw count vector per sample with known total (denominator for normalization)
  - Moderate taxa-specific recovery bias (within ~5× of uniform) across categories
  - Sample size large enough that per-sample proportional estimates average to stable
    population estimate
  produces:
  - Proportional diet/composition estimate preserving rank-abundance structure of
    true underlying distribution
  - Per-sample normalized weight vector summing to unity, amenable to cross-sample
    averaging
  conflicts_with:
  - Taxa-specific recovery bias exceeds ~20× or is uncharacterized
  - Number of categories per sample is very high (20+), causing bias interactions
    across taxa
  - Downstream method requires binary presence/absence input (e.g., species richness
    estimators)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: ratio_preserving_projection
  abstract_form: 'Replace a many-to-one binarization (count → presence/absence) with
    a proportional normalization (count → within-sample fraction), preserving the
    ratio structure of the original measurement while discarding absolute scale.

    '
  before_state: 'A vector of non-negative integer counts per category per sample,
    where categories span several orders of magnitude in abundance, and a choice must
    be made about how to summarize across samples into a population-level composition
    estimate.

    '
  obstacle: 'Binarizing counts to presence/absence destroys proportional information,
    assigning equal weight to dominant and rare categories, thereby systematically
    inflating rare-category importance and flattening the true rank-abundance distribution;
    the resulting estimate is highly sensitive to arbitrary detection thresholds.

    '
  transformation: 'For each sample, divide each category''s count by the sample''s
    total count to obtain a normalized proportion vector; then average proportion
    vectors across samples with equal per-sample weight to produce the population-level
    composition estimate.

    '
  invariant_exploited: 'The ratio structure of the count vector is invariant under
    uniform scaling (sequencing depth normalization) and is preserved under proportional
    normalization, whereas binarization is not a ratio-preserving map and destroys
    the ordering information encoded in relative magnitudes.

    '
  cost_paid: 'Higher variance in the proportional estimate when taxa-specific recovery
    biases are large (bias is multiplicative rather than eliminated); requires assumption
    that biases are moderate or characterized, and does not protect against contamination
    artifacts without additional thresholding.

    '
  preconditions:
  - Each sample must have a nonzero total count to normalize
  - Taxa-specific recovery biases must be moderate (within ~5×) or at least bounded
    and characterized
  - Categories per sample should be moderate in number (few to ~10) for proportional
    estimates to remain informative
  failure_modes:
  - When recovery bias exceeds ~20× for some categories, proportional estimates become
    dominated by bias rather than true abundance
  - When categories per sample is very high (20+), rare-category biases interact with
    the proportional normalization context, degrading accuracy
  - When contamination or secondary signals are present at low levels, proportional
    normalization still assigns them nonzero weight, though far less than binarization
    would
sources:
- id: PMC-6905394
  title: 'Counting with DNA in metabarcoding studies: How should we convert sequence
    reads to dietary data?'
  url: https://doi.org/10.1111/mec.14734
solves:
- P-counting-with-dna-in-metabarcoding-studies-how-should-we
uses:
- within-sample-proportional-normalization
- cross-sample-equal-weight-averaging
breaks_obstacle:
- binary-collapse-ratio-annihilation
- threshold-sensitivity-of-discretized-presence
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f9ff78fbcbe7
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 54.77
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Converting DNA sequence read counts to simple presence/absence (occurrence) data in dietary metabarcoding is not a conservative choice—it systematically inflates the importance of rare food taxa and contaminants while flattening true diet rank-abundance curves [s:002][s:023].
- **The Trick:** Relative read abundance (RRA) preserves proportional information from sequencing counts and, under moderate taxa-specific recovery biases, yields more accurate population-level diet estimates than occurrence-based summaries, as demonstrated through controlled simulations with known ground-truth diets [s:019][s:022].
- **Counterfactual:** Had researchers continued treating occurrence data as the safe default, population diet estimates would have consistently overestimated minor prey items and contaminants at the expense of dominant food sources, as shown in killer whale and harbour seal case studies where POO dramatically reshuffled diet importance rankings [s:023][s:024][s:025].

## 1. What Was the Problem?
High-throughput sequencing (HTS) in dietary metabarcoding produces counts of DNA sequences from food taxa in faecal or stomach samples, but the meaning of these counts for estimating true diet composition was unclear [s:002][s:003]. Researchers could summarize data as frequency of occurrence (presence/absence of taxa) or as relative read abundance (proportional sequence counts), yet the field widely promoted occurrence data as more reliable due to taxa-specific biases in sequence recovery [s:008][s:010]. This assumption went largely untested, even though occurrence-based summaries are sensitive to arbitrary count thresholds and can amplify low-level contaminants and secondary predation signals [s:013][s:028]. The core problem was determining which summary method—occurrence or RRA—better reconstructs the actual diet of a consumer population, especially when sequence recovery varies substantially across food taxa [s:010][s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The field treated occurrence data as inherently conservative because it appeared to neutralize taxa-specific PCR and sequencing biases, but this ignored a critical trade-off: occurrence summaries artificially inflate rare taxa by giving each detected taxon equal weight regardless of quantity consumed [s:019][s:023]. Simulations showed that when samples contain many food taxa, occurrence-based metrics like percent of occurrence (POO) flatten the natural rank-abundance distribution, making low-level contaminants and secondary predation appear as important prey items [s:022][s:028]. Meanwhile, RRA summaries were dismissed despite evidence from mock communities and captive feeding experiments showing that sequence recovery biases are often moderate (within 5% for fish mixtures) and that RRA correlates well with known diet proportions in controlled settings [s:032][s:034]. The bottleneck was the uncritical adoption of occurrence data without quantifying how threshold choices and taxa-specific biases distort population-level diet estimates [s:008][s:013].

## 3. What Solution Worked
The solution was to use relative read abundance (RRA) as the primary diet summary metric, converting sequence counts to percentages within each sample and then averaging across samples, rather than collapsing counts to binary presence/absence [s:017][s:018]. Simulations with known population diets (40 food taxa in exponentially declining abundance, 100 scat samples) demonstrated that RRA summaries were on average more accurate than POO summaries, even when moderate taxa-specific recovery biases (up to 4× or 20×) were present [s:020][s:022]. The key insight was that RRA's higher variance is acceptable because it preserves proportional information, whereas POO's consistency comes at the cost of systematic bias toward rare taxa [s:022]. For studies with limited bias characterization, the recommendation was to use RRA when faecal samples contain few food taxa, or to apply a minimum sequence percentage threshold (e.g., 1%) before converting to occurrence data to limit contamination artifacts [s:040][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Sequence counts are converted to within-sample percentages (RRA):** For each faecal sample, the number of sequences assigned to each food taxon is divided by the total food sequences in that sample, normalizing for variable sequencing depth across samples [s:017][s:018].
2. **Population-level RRA is calculated by averaging sample-specific percentages:** Each sample contributes equally to the population diet estimate, preventing samples with high sequencing depth from dominating the summary [s:018].
3. **Simulations with controlled biases validated RRA accuracy:** Using 40 food taxa with exponentially declining abundance and 100 simulated scat samples, RRA summaries showed lower Bray–Curtis dissimilarity to true diet compared to POO, even under low (4×) and high (20×) taxa-specific recovery biases [s:020][s:021][s:022].
4. **Occurrence summaries were shown to inflate rare taxa:** In killer whale diet data, POO with a 1% threshold elevated other salmon species and halibut to major prey status, whereas RRA correctly identified Chinook salmon as ~80% of the diet [s:023][s:024].
5. **Threshold choice for occurrence data matters critically:** Lower thresholds (e.g., 0.1% vs. 1%) increase the apparent importance of rare taxa and contaminants, making occurrence summaries highly sensitive to arbitrary bioinformatic decisions [s:024][s:041].
6. **RRA performs best when samples contain few food taxa:** With 3 taxa per sample, both RRA and POO were accurate; with 20 taxa per sample, RRA remained more accurate while POO became increasingly biased toward rare items [s:022].
7. **Mock community and captive feeding experiments confirmed RRA validity:** Fish DNA mixtures showed RRA within 5% of expected values, and sheep fed known plant ratios showed good correlation between RRA and consumed biomass [s:032][s:034].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified population with 3 food taxa (A, B, C) and true diet proportions of 70%, 20%, 10% [d:toy_check]. In a sample containing only these three taxa, suppose we recover 700, 200, and 100 sequences respectively [d:toy_check]. The RRA for each taxon is simply the proportion of total sequences: Taxon A = 700/1000 = 0.70, Taxon B = 200/1000 = 0.20, Taxon C = 100/1000 = 0.10, which exactly matches the true diet [d:toy_check]. Now suppose we apply a 1% threshold for occurrence: all three taxa exceed 10 sequences (1% of 1000), so all are recorded as present, and POO assigns each 33.3% weight, dramatically overestimating Taxon C [d:toy_check]. If we introduce a 2× recovery bias favoring Taxon C (recovering 200 sequences instead of 100), RRA becomes 0.70, 0.20, 0.10 → 0.70, 0.20, 0.20 normalized to 0.583, 0.167, 0.250, which is still closer to truth than POO's uniform 0.333 [d:toy_check]. The algebraic identity is that RRA preserves the ratio structure of the input, while POO destroys it by binarizing presence/absence [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# True diet proportions
true_diet = np.array([0.70, 0.20, 0.10])

# Simulated sequence counts (unbiased)
counts_unbiased = np.array([700, 200, 100])
rra_unbiased = counts_unbiased / counts_unbiased.sum()

# Simulated sequence counts (2× bias on Taxon C)
counts_biased = np.array([700, 200, 200])
rra_biased = counts_biased / counts_biased.sum()

# POO with 1% threshold (all taxa present)
poo = np.array([1/3, 1/3, 1/3])

# Verify RRA matches truth when unbiased
assert np.allclose(rra_unbiased, true_diet), "RRA should match true diet"

# Verify RRA is closer to truth than POO even with bias
bray_curtis_rra = np.sum(np.abs(rra_biased - true_diet)) / 2
bray_curtis_poo = np.sum(np.abs(poo - true_diet)) / 2
assert bray_curtis_rra < bray_curtis_poo, "RRA should be more accurate than POO"

# Verify POO overestimates rare taxon
assert poo[2] > true_diet[2], "POO should overestimate rare taxon C"
```

## 6. Verification & Where It Breaks
RRA's accuracy depends on taxa-specific sequence recovery biases being moderate; in insect communities, recovery can vary by 100× or more, making RRA unreliable without bias correction [s:033]. Mock community studies show that purified DNA mixtures may have little biological meaning because cell density and genome size confound results, whereas tissue-based mixtures better reflect real dietary scenarios [s:030]. Digestion introduces additional biases beyond tissue-level recovery differences, though seal studies found digestion bias was generally smaller than tissue bias [s:035]. RRA also breaks down when faecal samples contain many food taxa (e.g., 20+ per sample), because biases are expressed in the context of other taxa present, and rare taxa consumed sporadically may be genuinely important despite low RRA [s:022][s:026]. For studies with extremely diverse diets or poorly characterized biases, occurrence data with a carefully chosen threshold (0.01%–1%) may be preferable, but the threshold must be documented and its impact on rare taxa explicitly evaluated [s:041][s:042]. Cross-validation with independent methods (stable isotopes, hard parts analysis) provides the strongest support for any diet reconstruction, as all methods have biases [s:036][s:037].
