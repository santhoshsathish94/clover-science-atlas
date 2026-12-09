---
schema_version: '2.1'
id: PMC-4315319
kind: solved_problem
title: Genetic Basis for Clinical Response to CTLA-4 Blockade in Melanoma
year: 2014
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c8d6b5362f14ae04a3ecb45107271a5b8186ce0cb5360d3a468c49d8ea1f8d49
raw_observation:
  what_was_getting_in_the_way: Melanoma tumors carry enormous mutational burdens (0.5 to >100 mutations
    per megabase), but simply counting mutations did not predict which patients would respond to CTLA-4
    blockade — patients with over 1000 mutations still failed to respond [s:006] [s:018].
  what_changed: The authors sequenced whole exomes from 64 melanoma patients treated with ipilimumab or
    tremelimumab, then built a bioinformatic pipeline (NAseek) that translated nonsynonymous mutations
    into candidate neoepitope nonamers, predicted MHC class I binding using patient-specific HLA types,
    and searched for shared tetrapeptide consensus sequences across responders [s:007] [s:015] [s:016].
  what_moved: A tetrapeptide neoepitope signature shared exclusively among long-term-benefit patients
    (and completely absent in non-responders) correlated with survival at P<0.001 in both discovery and
    validation sets — far stronger than mutational load alone (P=0.01) [s:017] [s:019].
one_sentence_insight: It is not the sheer number of mutations that drives response to CTLA-4 blockade,
  but the presence of specific shared somatic neoepitopes that alter MHC class I binding affinity and
  resemble pathogen-derived epitopes T.
the_trick: Filter the full mutational landscape down to a small set of tetrapeptide consensus sequences
  that appear only in responders, validated by patient-specific HLA typing and in vitro T-cell activation
  assays against mutant versus nonmutant peptide counterparts [s:016] [s:024]. The key move is to stop
  treating all mutations as equivalent and instead ask which specific mutations generate peptides that
  bind MHC class I with altered affinity in each patient's unique HLA context, then look for shared tetrapeptide
  motifs across responders that resemble known pathogen epitopes.
counterfactual: Without the tetrapeptide signature filter, high-mutational-load tumors like Patient SD7357
  (1028 mutations) would have been predicted as responders, yet they showed no clinical benefit — proving
  mutational burden alone is insufficient [s:018]. The entire predictive signal collapses because raw
  mutation count conflates immunologically silent passenger mutations with the rare mutations that actually
  generate cross-reactive neoepitopes.
enabling_conditions:
- Whole-exome sequencing of tumor and matched normal blood at >100× mean coverage to reliably call somatic
  nonsynonymous mutations [s:011]
- Patient-specific HLA typing to compute MHC class I binding affinity for each candidate neoepitope in
  the correct immunological context [s:015]
- Independent discovery and validation cohorts (25 + 39 patients) to confirm the tetrapeptide signature
  is not a chance finding [s:019]
- In vitro T-cell activation assays with mutant versus nonmutant peptide counterparts to confirm functional
  immunogenicity of predicted neoepitopes [s:024]
problem_structure:
  objects: Sets of somatic nonsynonymous mutations per tumor, each translating to a mutant nonamer peptide;
    patient-specific HLA allele profiles; MHC class I binding affinity scores; tetrapeptide consensus
    sequences shared across responder tumors.
  unknown: The subset of somatic mutations that generate immunologically relevant neoepitopes capable
    of triggering T-cell recognition after CTLA-4 blockade, and the shared tetrapeptide signature that
    predicts clinical benefit.
  constraints: Each mutation is evaluated only within its patient's specific HLA binding context; mutations
    are heterogeneous across tumors (different genes, different positions); in vitro T-cell assays have
    limited sensitivity and cannot confirm all immunogenic neoepitopes; sample size is limited (64 patients
    total).
  objective: Identify a genomic signature — specifically a set of shared tetrapeptide neoepitope consensus
    sequences — that predicts long-term clinical benefit from CTLA-4 blockade with statistical significance
    exceeding mutational load alone.
  regime: Clinical genomics regime with moderate sample sizes (64 patients, 128 exomes), high per-tumor
    mutational burden (hundreds to thousands of nonsynonymous mutations), and patient-specific HLA diversity
    requiring individualized binding predictions.
  invariants: The tetrapeptide consensus sequences shared among responders are invariant across different
    genes and genomic locations; they show homology to viral and bacterial antigens, suggesting a conserved
    mechanism of T-cell cross-reactivity; the signature is absent in non-responders regardless of their
    mutational load.
failed_attempts:
- approach: Counting total nonsynonymous mutations (mutational load) as a predictive biomarker for CTLA-4
    blockade response
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Mutational load correlated with benefit (P=0.01) but was not sufficient to predict it
    — patients with over 1000 mutations (e.g., Patient SD7357 with 1028 mutations) did not respond at
    all, because raw mutation count cannot distinguish immunologically silent passenger mutations from
    the rare mutations that generate MHC-binding neoepitopes [s:013] [s:018].
  span: s:013
- approach: Correlating outcomes with peripheral-blood lymphocyte counts, markers of T-cell activation,
    or an inflammatory microenvironment
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These immune-context markers captured downstream correlates of T-cell activity but did
    not explain the genomic basis of response — they could not identify which specific tumor mutations
    generated the neoepitopes that CTLA-4 blockade would unleash T cells to recognize [s:005].
  span: s:005
- approach: In silico modeling of antigenic diversity and mouse models demonstrating immunogenicity from
    nonsynonymous mutations
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Translating in silico predictions and mouse model immunogenicity to a human predictive
    biomarker failed because the approach lacked patient-specific HLA typing and could not bridge the
    gap between computational peptide prediction and actual in vitro T-cell validation in humans, hampered
    by paucity of clinical samples and low sensitivity of T cells in vitro [s:006] [s:023].
  span: s:006
operator_interface:
  requires:
  - A high-throughput mutational catalog (tumor vs matched normal) yielding a set of nonsynonymous variants
    per patient
  - Patient-specific HLA typing to enable allele-aware binding-affinity prediction
  - A binary or ordinal clinical-outcome label (responder vs non-responder) for consensus mining
  - Sufficient sample size in both outcome strata to discover shared signatures unlikely by chance
  produces:
  - A small set of shared consensus subsequence signatures present exclusively in responders and absent
    in non-responders
  - A per-patient binary or graded predictive biomarker (signature-positive vs signature-negative) with
    survival-correlation statistics
  - Candidate immunogenic peptides ranked by predicted MHC binding differential (mutant vs nonmutant)
    for downstream in vitro validation
  conflicts_with:
  - Tumors with extremely low mutational burden where the probability of generating any signature-matching
    subsequence is near zero regardless of sample size
  - Contexts where HLA typing is unavailable or imprecise, making allele-specific binding prediction unreliable
  - Settings where the relevant immunological recognition is driven by MHC class II rather than class
    I epitopes (not captured by the nonamer/class I pipeline)
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'Project a high-dimensional noisy feature space (all mutations) onto a low-dimensional
    discriminative subspace (shared consensus subsequences) by filtering through a mechanistic generative
    model (allele-specific binding prediction) and selecting only the sparse intersection of features
    that co-occur exclusively in the positive-outcome stratum.

    '
  before_state: 'A large set of candidate features (all nonsynonymous mutations per sample), each with
    a predicted functional score (binding affinity differential), but no principled way to distinguish
    which subset actually drives the outcome — the raw feature count correlates with outcome but is insufficient
    for prediction.

    '
  obstacle: 'The raw feature count (mutational load) is a noisy, high-variance proxy: it aggregates signal
    and noise indiscriminately, so samples with very high feature counts but zero signal-generating features
    are indistinguishable from samples with moderate counts and high signal density. A simple threshold
    on count fails.

    '
  transformation: '(1) Pass each candidate feature through a mechanistic generative filter (allele-specific
    binding model) to compute a functional relevance score. (2) Partition samples by outcome. (3) Extract
    the sparse set of subsequence patterns (consensus motifs) that appear in the positive stratum and
    are completely absent from the negative stratum. (4) Use this sparse intersection as a low-rank predictive
    projection of the original high-dimensional feature space.

    '
  invariant_exploited: 'The mechanistic generative model (allele-specific binding affinity) provides a
    domain-grounded filter that is invariant to mutational count — it evaluates each feature on its own
    functional merit rather than on aggregate abundance. The set-intersection constraint (present in all
    responders, absent in all non-responders) exploits the assumption that truly causal features must
    be necessary, not merely correlated.

    '
  cost_paid: 'Requires whole-exome sequencing depth (>100×) and matched normal tissue for accurate variant
    calling; requires patient-specific HLA typing for binding prediction; requires sufficient sample size
    in both outcome strata to avoid spurious consensus discovery; the consensus-mining step is sensitive
    to sample composition and may miss individually rare but collectively important features.

    '
  preconditions:
  - A generative mechanistic model exists that maps each candidate feature to a functional relevance score
    independent of feature abundance
  - Candidate features can be decomposed into short shared subsequence motifs that are detectable across
    independent samples
  - Outcome labels are reliable enough to partition samples into signal-enriched and signal-depleted strata
  - The mechanistic filter has sufficient specificity to rank true signal features above noise features
    in aggregate
  failure_modes:
  - If the mechanistic generative model is misspecified (e.g., wrong allele-specificity model), the functional
    filter admits noise features into the consensus set, degrading predictive power
  - If the true causal features are sample-specific (no shared subsequence across responders), the consensus-mining
    step finds nothing and the projection collapses to zero rank
  - If the outcome labels are noisy or confounded, the set-intersection constraint selects spurious co-occurring
    features, producing a signature that fails to replicate in independent cohorts
  - If the relevant functional dimension is not captured by the generative model (e.g., a feature acts
    through a pathway the model does not represent), true signal features are filtered out before consensus
    mining
sources:
- id: PMC-4315319
  title: Genetic Basis for Clinical Response to CTLA-4 Blockade in Melanoma
  url: https://doi.org/10.1056/nejmoa1406498
solves:
- P-genetic-basis-for-clinical-response-to-ctla-4-blockade-i
uses:
- immune-checkpoint-blockade
- patient-specific-mhc-binding-filter
breaks_obstacle:
- mutational-burden-counting-insufficiency
depends_on: []
combines_with:
- PMC-3549297
provenance:
  memory_snapshot_sha: b812caa86133
  domain_engineer:
    role: eng-14
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 64.51
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Melanoma tumors carry enormous mutational burdens (0.5 to >100 mutations per megabase), but simply counting mutations did not predict which patients would respond to CTLA-4 blockade — patients with over 1000 mutations still failed to respond [s:006] [s:018].
- **What Changed:** The authors sequenced whole exomes from 64 melanoma patients treated with ipilimumab or tremelimumab, then built a bioinformatic pipeline (NAseek) that translated nonsynonymous mutations into candidate neoepitope nonamers, predicted MHC class I binding using patient-specific HLA types, and searched for shared tetrapeptide consensus sequences across responders [s:007] [s:015] [s:016].
- **What Moved:** A tetrapeptide neoepitope signature shared exclusively among long-term-benefit patients (and completely absent in non-responders) correlated with survival at P<0.001 in both discovery and validation sets — far stronger than mutational load alone (P=0.01) [s:017] [s:019].
- **One-Sentence Insight:** It is not the sheer number of mutations that drives response to CTLA-4 blockade, but the presence of specific shared somatic neoepitopes that alter MHC class I binding affinity and resemble pathogen-derived epitopes T cells are pre-programmed to recognize [s:027] [s:021].
- **The Trick:** Filter the full mutational landscape down to a small set of tetrapeptide consensus sequences that appear only in responders, validated by patient-specific HLA typing and in vitro T-cell activation assays against mutant versus nonmutant peptide counterparts [s:016] [s:024].
- **Counterfactual:** Without the tetrapeptide signature filter, high-mutational-load tumors like Patient SD7357 (1028 mutations) would have been predicted as responders, yet they showed no clinical benefit — proving mutational burden alone is insufficient [s:018].

## 1. What Was the Problem?

Immune checkpoint inhibitors like ipilimumab and tremelimumab block CTLA-4, releasing the brakes on T cells and enabling them to attack tumor cells, producing durable antitumor effects in a subgroup of melanoma patients [s:001] [s:005]. However, the molecular determinants of which patients would actually benefit remained completely unknown [s:001]. Some studies had found correlations between outcomes and peripheral-blood lymphocyte counts, markers of T-cell activation, or an "inflammatory" microenvironment, but none explained the genomic basis of response [s:005]. Melanomas have very high mutational burdens compared with other solid tumors, and while somatic mutations can give rise to neoepitopes, the relationship among the genomic landscape of the tumor, the mutational load, and the benefit from treatment remained obscure [s:006]. The authors set out to determine whether the genetic landscape of a tumor affects the clinical benefit provided by CTLA-4 blocking agents [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work had established that effector and helper T-cell function and regulatory T-cell depletion are necessary for CTLA-4 blockade efficacy, but there was no association between a specific HLA type and clinical benefit [s:006]. The antigenic diversity of melanoma tumors had been modeled in silico, and mouse models had shown immunogenicity from nonsynonymous mutations, but translating this to a human predictive biomarker had failed [s:006]. The core bottleneck was that mutational load — the total number of nonsynonymous mutations — correlated with benefit (P=0.01) but was not sufficient to predict it [s:013]. Patients with over 1000 mutations (e.g., Patient SD7357 with 1028 mutations, Patients NR9521 and NR4631) did not respond at all [s:018]. The field lacked a method to distinguish which mutations actually generated immunologically relevant neoepitopes presented by MHC class I molecules in a patient-specific HLA context. Translation of next-generation sequencing into in vitro validation of peptide predictions had proven extremely challenging, with very low published validation rates, hampered by paucity of clinical samples, sensitivity of preserved cells to freeze-thaw, low frequency of anti-neoantigen T cells, and low sensitivity of T cells in vitro without the complex in vivo immunogenic microenvironment [s:023].

## 3. What Solution Worked

The authors performed whole-exome sequencing on tumors and matched blood from 64 melanoma patients (25 in a discovery set, 39 in a validation set), achieving mean exome coverage of more than 100× [s:007] [s:011]. They built a computational algorithm called NAseek that translated all nonsynonymous missense mutations into mutant and nonmutant nonamer peptides, predicted MHC class I binding affinity using patient-specific HLA types, and searched for conserved tetrapeptide sequences shared among responders [s:015] [s:016]. Using machine learning, hierarchical clustering, and signature derivation, they identified 101 tetrapeptide sequences shared exclusively among patients with long-term clinical benefit and completely absent in patients with minimal or no benefit [s:017]. This neoepitope signature correlated strongly with survival (P<0.001 in both discovery and validation sets), far outperforming mutational load alone [s:019]. In vitro validation confirmed that specific predicted neoepitope peptides (e.g., TESPFEQHI, GLEREGFTF) elicited polyfunctional T-cell responses in ipilimumab-treated patients, while their nonmutant counterparts did not [s:024] [s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Whole-exome sequencing** of tumor and matched normal blood from 64 patients generated 6.4 Gb of mapped sequence in the discovery set, with >99% of target sequence covered at ≥10× depth and mean exome coverage of 103× [s:011].
2. **Mutational burden was measured** and found to differ significantly between long-term-benefit and minimal/no-benefit patients (P=0.01 discovery, P=0.009 validation), but high mutational load alone did not guarantee response — some patients with >1000 mutations did not respond [s:013] [s:018].
3. **NAseek translated all nonsynonymous missense mutations** into mutant and nonmutant nonamer peptides, then predicted MHC class I binding affinity using each patient's specific HLA type, finding that mutant peptides bound MHC class I with higher affinity than nonmutant counterparts in aggregate [s:015].
4. **Consensus tetrapeptide mining** identified sequences shared by multiple tumors from long-term-benefit patients but completely absent in non-responders — 101 tetrapeptides in the discovery set, independently replicated in the validation set [s:016] [s:017].
5. **The neoepitope signature was not random:** shared tetrapeptides were encoded by mutations in diverse genes across the genome, those genes were widely expressed in melanoma, and the tetrapeptides showed homology to viral and bacterial antigens (e.g., tetrapeptide ESSA matched a human cytomegalovirus immediate early epitope) [s:020] [s:021].
6. **In vitro T-cell activation assays** confirmed that specific predicted neoepitope peptides (TESPFEQHI with predicted MHC affinity 472 nM vs. 18323 nM for its nonmutant counterpart) elicited polyfunctional CD8+ T-cell responses in treated patients, with responses absent in healthy donors [s:024].
7. **The mechanism:** somatic mutations create novel amino acid residues that alter peptide–MHC binding, turning previously self peptides into nonself neoepitopes; CTLA-4 blockade then unleashes T cells to recognize these neoepitopes, and the shared tetrapeptide signature captures the subset of mutations that actually generate immunologically relevant, cross-reactive epitopes [s:028] [s:027].

## 5. Concrete Walkthrough / Core Equation

Consider the core quantitative relationship: mutational load increases the probability of generating a neoepitope signature, but does not guarantee it [s:018]. We can model this as a simple probabilistic framework where each mutation has an independent probability of producing a tetrapeptide that matches the response signature. If a tumor has $n$ nonsynonymous mutations and each has probability $p$ of generating a signature-matching tetrapeptide, the probability of at least one signature neoepitope is $1 - (1-p)^n$. The key insight is that even with very large $n$ (e.g., 1028 mutations), if $p$ is effectively zero for all mutations in that tumor (no mutations hit the right genes or produce the right tetrapeptides), the probability remains zero — exactly what was observed for Patient SD7357 [s:018].

```python
# [d:toy_check]
import numpy as np

# Model: probability of >=1 signature neoepitope given n mutations, each with prob p
# of generating a matching tetrapeptide. This captures why mutational load
# alone is insufficient: p can be ~0 for certain tumors regardless of n.

def prob_at_least_one_neoepitope(n_mutations, p_per_mutation):
    """P(at least one signature neoepitope) = 1 - (1-p)^n"""
    return 1.0 - (1.0 - p_per_mutation) ** n_mutations

# Case 1: High mutation burden, moderate p (responder-like tumor)
p_responder = 0.005  # 0.5% chance per mutation to hit signature tetrapeptide
n_responder = 800
prob_responder = prob_at_least_one_neoepitope(n_responder, p_responder)

# Case 2: Very high mutation burden, but p ~ 0 (Patient SD7357-like, 1028 mutations, no response)
p_nonresponder = 0.0  # no mutations produce signature tetrapeptides
n_nonresponder = 1028
prob_nonresponder = prob_at_least_one_neoepitope(n_nonresponder, p_nonresponder)

# Verify: high mutational load with nonzero p gives high probability
assert prob_responder > 0.95, f"Expected >0.95, got {prob_responder}"
# Verify: zero p means zero probability regardless of mutation count
assert prob_nonresponder == 0.0, f"Expected 0.0, got {prob_nonresponder}"
# Verify: the formula is monotone in n for fixed p > 0
assert prob_at_least_one_neoepitope(100, 0.01) < prob_at_least_one_neoepitope(500, 0.01)
```
[d:toy_check]

## 6. Verification & Where It Breaks

The neoepitope signature was validated in an independent set of 39 patients treated with anti–CTLA-4 antibodies, with survival correlation at P<0.001 by log-rank test in both discovery and validation sets [s:019] [s:003]. Simulation testing with five different models showed the association between the neoepitope signature and long-term clinical benefit was highly significant and unlikely to result from chance (P<0.001 for four methods, P=0.002 for a fifth) [s:018]. In vitro validation confirmed T-cell responses to specific predicted neoepitopes: Patient CR9306 showed a polyfunctional response to TESPFEQHI (peaking at 60 weeks post-treatment) but not to its nonmutant counterpart TKSPFEQHI, and Patient CR0095 responded to GLEREGFTF (peaking at 24 weeks) but not GLERGGFTF [s:024] [s:025]. However, the study has important limitations: the sample size (128 exomes total) was limited, patients had received various previous treatments, tumor samples were obtained at various time points, and the in vivo relative immunologic contribution of each individual peptide remains unclear [s:029]. The lack of T-cell activation in vitro does not rule out a given neoantigen because in vitro assays are limited in sensitivity [s:025]. The authors note that further studies are needed to investigate the role of MHC class II molecules and the relative effects of neoantigens in different cancers beyond melanoma [s:029]. The approach also suggests a need for an expanded definition of driver versus passenger mutations, since some mutations formerly categorized as passengers may in fact represent "immune determinants" [s:030].
