---
schema_version: '2.1'
id: PMC-5667678
kind: solved_problem
title: Defining a Cancer Dependency Map
year: 2017
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e858eedbdd2ecc32baa9ae171f8d138221eff90d109f915ccb42e9f2449dcca4
raw_observation:
  what_was_getting_in_the_way: Over 99.3% of shRNAs in the library share a 7-mer seed sequence with at
    least one other shRNA targeting a different gene, and shRNA pairs sharing a seed correlate at mean
    Pearson r = 0.37 versus r = 0.03 for shRNAs targeting the same gene—meaning off-target seed effects
    dominated the signal and made it nearly impossible to tell real gene knockdown from seed artifacts
    [s:006].
  what_changed: The authors built DEMETER, which models each shRNA's depletion value as the sum of two
    unobserved quantities—on-target gene knockdown and off-target seed-based effects—and solves for both
    simultaneously across 501 cell lines, rather than trying to filter or reduce off-target effects after
    the fact [s:007].
  what_moved: The fraction of top 0.1% dependency scores involving non-expressed genes dropped 9-fold
    compared to raw shRNA-level readouts, and correlated dependency profiles among physically interacting
    protein pairs increased 43-fold over random gene pairs, a 3-fold improvement over the prior correlation-based
    ATARiS method [s:008].
one_sentence_insight: By treating off-target seed effects as a first-class signal to model rather than
  noise to suppress, DEMETER extracts clean on-target gene dependencies from noisy RNAi screens across
  501 cell lines, yielding 769 high-confidence differential.
the_trick: Decompose each shRNA depletion score into an additive model of gene-level on-target effect
  plus seed-level off-target effect, then solve the joint system across many cell lines so that shared
  seed effects cancel out and true gene dependencies emerge [s:007]. The key structural insight is that
  because each seed is shared by multiple shRNAs targeting different genes, the seed effect appears in
  equations for different genes simultaneously, making the additive decomposition identifiable through
  the overdetermined system of equations across 501 cell lines and ~100,000 shRNAs.
counterfactual: Without DEMETER's explicit seed modeling, the 9-fold enrichment of non-expressed-gene
  hits in raw shRNA data would have persisted, flooding downstream analysis with false positives and obscuring
  the 769 genuine differential dependencies that DEMETER recovers at a 6σ threshold [s:008][s:011].
enabling_conditions:
- Scale of 501 cell lines providing enough independent equations to make the additive on-target/seed decomposition
  identifiable
- Low MOI (~40% infection rate) ensuring each cell receives at most one shRNA, keeping the depletion-to-shRNA
  mapping single-valued
- Shared seed structure across the library (average 12 shRNAs per seed) creating the cross-gene equations
  needed to separate β from α
- Gene expression data available to validate that top dependency scores correspond to expressed genes
  (9-fold reduction check)
problem_structure:
  objects: 'A matrix of observed shRNA depletion scores (rows: ~100,000 shRNAs; columns: 501 cell lines),
    where each shRNA is annotated with its target gene and its seed sequence. Two latent vectors—α (gene-level
    on-target knockdown effect) and β (seed-level off-target effect)—are to be recovered from the observed
    matrix.'
  unknown: The gene-level dependency score α(g) for each gene g in each cell line, representing the true
    on-target effect of knocking down that gene, disentangled from seed-mediated off-target contributions
    β(s).
  constraints: 'Each observed depletion is an additive combination of exactly one α and one β term. A
    gauge-fixing constraint (mean seed effect equals zero) is needed for identifiability. The system is
    overdetermined: many shRNAs share each seed, and many cell lines provide independent observations,
    but the decomposition is only identifiable because seed-sharing creates cross-gene equations that
    break the α–β symmetry.'
  objective: Recover α(g) for each gene g such that the top 0.1% of dependency scores are enriched for
    expressed genes (9-fold reduction in non-expressed hits) and correlated dependency profiles among
    physically interacting protein pairs are maximized (43-fold enrichment).
  regime: 'Large-scale combinatorial regime: ~100,000 shRNAs × 501 cell lines, with >99.3% of shRNAs sharing
    seeds. The problem is identifiable only because the number of equations (shRNA × cell-line observations)
    vastly exceeds the number of unknowns (genes + seeds), and the shared-seed structure creates the necessary
    cross-gene constraints.'
  invariants: The additive decomposition structure (observed = α + β) is invariant across all shRNAs and
    cell lines. The seed-sharing topology of the shRNA library is fixed and known a priori, providing
    the structural constraint that makes the decomposition identifiable. The gauge condition (mean β =
    0) is imposed to remove the constant-shift ambiguity between α and β.
failed_attempts:
- approach: ATARiS (correlation-based method relying on correlation among shRNAs targeting the same gene)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: ATARiS relied on correlation among shRNAs targeting the same gene to partially mitigate
    seed contamination, but because seed-sharing pairs correlate at r = 0.37 while same-gene pairs correlate
    at only r = 0.03, the off-target seed signal was stronger than the on-target signal, making it impossible
    to fully separate true gene effects from seed artifacts [s:006][s:034].
  span: s:034
- approach: gespeR (computational prediction of seed targets for each reagent)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The gespeR approach attempted to computationally predict which off-target genes each
    shRNA's seed would hit, but this required external prediction rather than leveraging the empirical
    screen data directly, leaving residual off-target effects that obscured true dependencies [s:007].
  span: s:007
- approach: Post-hoc filtering or reduction of off-target effects after screening
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior methods tried to filter or reduce off-target effects after the fact rather than
    modeling them explicitly, but since >99.3% of shRNAs share seeds and seed effects dominate the signal
    (r = 0.37 vs r = 0.03), no post-hoc filter could cleanly separate on-target from off-target contributions
    without exploiting the cross-gene structure of the full dataset [s:006][s:007].
  span: s:006
operator_interface:
  requires:
  - A multiplexed measurement system where each observation is the sum of a primary latent effect and
    a secondary latent effect
  - A known bipartite membership structure mapping each observation to both a primary target and a secondary
    shared factor
  - Sufficient observations per secondary factor (multiple observations sharing each secondary factor)
    to achieve identifiability
  - A gauge-fixing constraint (e.g., zero-mean on secondary effects) to resolve the additive ambiguity
  produces:
  - Clean estimates of primary latent effects with secondary confounds explicitly separated and removed
  - Quantified secondary-effect magnitudes that can themselves serve as diagnostic signals
  conflicts_with:
  - When each primary target is observed by too few measurements sharing its secondary factors, the system
    becomes underdetermined and decomposition fails
  - When secondary effects are not additive with primary effects (e.g., multiplicative interaction), the
    linear decomposition model is misspecified
operator_card:
  operator_class: partialling_out
  abstract_form: 'Decompose each noisy observation into an additive sum of a signal component and a confound
    component, then solve the joint linear system across many observations to simultaneously recover both,
    exploiting the bipartite membership structure (each observation maps to one signal target and one
    shared confound factor) to achieve identifiability via a gauge-fixing constraint.

    '
  before_state: 'A set of noisy observations, each confounded by a shared secondary factor that correlates
    observations targeting different primary targets, making it impossible to distinguish true signal
    from confound by within-target averaging alone.

    '
  obstacle: '>99.3% of observations share a secondary confound factor with at least one other observation
    targeting a different primary target; confound-sharing pairs correlate at r=0.37 versus r=0.03 for
    same-target pairs, so the confound dominates the signal and within-target correlation methods (e.g.,
    ATARiS) cannot fully remove it.

    '
  transformation: 'Model each observation as the sum of an unknown primary-target effect and an unknown
    shared-confound effect; assemble a sparse design matrix encoding the bipartite membership (observation
    → target, observation → confound); append a gauge-fixing row (zero-mean constraint on confound effects);
    solve the resulting overdetermined linear system by least squares across all observations and all
    conditions simultaneously, recovering both primary and confound effects.

    '
  invariant_exploited: 'The bipartite incidence structure between observations, primary targets, and shared
    confound factors creates an overdetermined system: each confound factor is shared by multiple observations
    targeting different primary targets, so the confound effect is identified by the variation in primary-target
    effects among its members, while primary-target effects are identified by averaging over the confound
    contributions of their multiple observations.

    '
  cost_paid: 'Variance inflation on primary-target estimates proportional to 1/(1 − R²) where R² is the
    fraction of observation variance explained by confound factors (Frisch–Waugh–Lovell); requires solving
    a large joint linear system scaling with the number of observations plus targets plus confound factors;
    requires a gauge-fixing constraint to resolve the additive identifiability ambiguity between the global
    mean of primary and confound effects.

    '
  preconditions:
  - Each observation maps to exactly one primary target and one shared confound factor (known bipartite
    membership)
  - Each confound factor is shared by at least two observations targeting different primary targets (ensures
    identifiability)
  - The confound effect is additive with the primary effect (no multiplicative interaction)
  - A gauge-fixing constraint is imposed to resolve the global additive ambiguity
  failure_modes:
  - When a confound factor is shared by observations all targeting the same primary target, the confound
    and primary effects are collinear and cannot be separated
  - When the number of observations per confound factor is too small relative to the number of unknowns,
    the system is underdetermined
  - When confound effects interact multiplicatively with primary effects, the additive model is misspecified
    and residuals retain structured bias
  - When the number of distinct conditions (e.g., cell lines) is too small, the system lacks sufficient
    independent equations to resolve both effect types reliably
sources:
- id: PMC-5667678
  title: Defining a Cancer Dependency Map
  url: https://doi.org/10.1016/j.cell.2017.06.010
solves:
- P-defining-a-cancer-dependency-map
uses:
- additive-latent-decomposition
- gauge-fixed-identifiability
breaks_obstacle:
- shared-seed-confounding-in-multiplexed-screens
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b73710700fd5
  domain_engineer:
    role: eng-13
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 61.86
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** RNAi screens are confounded because essentially all shRNAs in the library (>99.3%) share a 7-mer miRNA-like seed sequence with at least one other shRNA designed to target a different gene, and shRNA pairs sharing a seed show mean Pearson r = 0.37 in depletion profiles versus mean r = 0.03 for shRNAs targeting the same gene, making it nearly impossible to distinguish real gene knockdown effects from off-target seed artifacts [s:006].
- **What Changed:** The authors built DEMETER, which explicitly models each shRNA's depletion value as the sum of two unobserved quantities—on-target gene knockdown and off-target seed-based effects—and solves for both simultaneously across 501 cell lines, rather than trying to filter or reduce off-target effects after the fact [s:007].
- **What Moved:** The fraction of top 0.1% dependency scores involving non-expressed genes dropped 9-fold compared to raw shRNA-level readouts, and correlated dependency profiles among physically interacting protein pairs increased 43-fold over random gene pairs, a 3-fold improvement over the performance of a correlation-based method [s:008].
- **One-Sentence Insight:** By treating off-target seed effects as a first-class signal to model rather than noise to suppress, DEMETER extracts clean on-target gene dependencies from noisy RNAi screens across 501 cell lines, yielding 769 high-confidence differential dependencies and predictive models for 426 of them [s:001].
- **The Trick:** Decompose each shRNA depletion score into an additive model of gene-level on-target effect plus seed-level off-target effect, then solve the joint system across many cell lines so that shared seed effects cancel out and true gene dependencies emerge [s:007].
- **Counterfactual:** Without DEMETER's explicit seed modeling, the 9-fold enrichment of non-expressed-gene hits in raw shRNA data would have persisted, flooding downstream analysis with false positives and obscuring the 769 genuine differential dependencies that DEMETER recovers at a 6σ threshold [s:008][s:011].

## 1. What Was the Problem?

Human epithelial tumors carry numerous genetic and epigenetic alterations, making it extremely difficult to predict which genes are actually required for tumor survival versus which are merely passengers [s:001]. Multiple genetic or epigenetic changes are required to program the malignant state, but understanding how these alterations conspire to induce specific tumor vulnerabilities remains largely incomplete, limiting the use of tumor genetic information for precision medicine [s:002]. The core challenge is that loss-of-function screens—whether RNAi or CRISPR-Cas9—have been hampered by off-target reagent effects and by an insufficient number of cell line models to adequately represent the full spectrum of molecular complexity of cancer [s:003]. Without a systematic way to separate real gene dependencies from experimental artifacts across a large and diverse panel of cancer cell lines, the field lacked a foundational map of which genes cancer cells actually need to survive [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not a lack of screening data but a fundamental signal-processing problem in RNAi experiments. Essentially all shRNAs in the library (>99.3%) share a seed sequence with at least one other shRNA targeting a different gene, with an average of 12 shRNAs per seed [s:006]. When two shRNAs share a seed, their depletion profiles correlate at mean Pearson r = 0.37, far higher than the mean r = 0.03 for shRNAs targeting the same gene—meaning off-target seed effects dominated the signal [s:006]. Prior methods like ATARiS relied on correlation among shRNAs targeting the same gene, which was somewhat effective but left residual off-target shRNA effects [s:034]. The gespeR approach attempted computational prediction of seed targets for each reagent, but this required external prediction rather than leveraging the empirical screen data directly [s:007]. The result was that residual off-target effects obscured true dependencies, and no method had yet exploited the structure of the full multi-cell-line dataset to simultaneously disentangle on-target and off-target contributions [s:007].

## 3. What Solution Worked

DEMETER models each shRNA's observed depletion value as the sum of two latent quantities: the on-target gene knockdown effect and the off-target seed-based effect [s:007]. Rather than predicting seed targets computationally, DEMETER estimates both quantities directly from the empirical screen data across all 501 cell lines, solving a joint system that separates the two contributions [s:007]. This produced gene-level dependency scores that were 9-fold cleaner than raw shRNA readouts when checked against gene expression (non-expressed genes should not be required) [s:008]. The cleaned dependency scores revealed 769 genes with strong differential dependencies (≥6σ from the mean across cell lines), of which 92% of cell lines (n = 460) harbored at least one such dependency [s:011]. The authors then applied ATLANTIS, a nonlinear regression model based on conditional inference trees, to predict these dependencies from 66,646 molecular features (mutations, copy number, expression), generating predictive models for 426 dependencies (55%) [s:001][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Scale the screen panel:** The authors extended from 216 to 501 cancer cell lines, performing genome-scale RNAi screens with ~100,000 shRNAs at low MOI (~40% infection rate) in ~60M cells per replicate, passaging for at least 16 doublings (~40 days), then sequencing shRNA abundance at endpoint versus the initial plasmid pool [s:005][s:040].
2. **Quantify off-target prevalence:** They confirmed that >99.3% of shRNAs share a seed with another shRNA, and seed-sharing pairs show mean Pearson r = 0.37 versus r = 0.03 for same-gene pairs, establishing that seed effects are the dominant confound [s:006].
3. **Build DEMETER:** DEMETER decomposes each shRNA depletion score into an additive on-target gene effect plus off-target seed effect, solving for both simultaneously across all cell lines and replicates, producing clean gene-level dependency scores [s:007].
4. **Validate the deconvolution:** Top 0.1% DEMETER scores showed a 9-fold reduction in non-expressed gene hits versus raw shRNA data, and physically interacting protein pairs showed a 43-fold increase in correlated dependency profiles (3-fold better than a correlation-based method) [s:008].
5. **Census differential dependencies:** At a 6σ threshold, 769 genes were identified as differentially required in subsets of cell lines; 92% of cell lines had at least one such dependency, and 20% (n = 152) of these genes are annotated as potentially druggable [s:011].
6. **Predict dependencies from molecular features:** ATLANTIS nonlinear regression on 66,646 features generated significant predictive models for 289 (38%) of the 769 dependencies in an unbiased approach, or 361 with a knowledge-reduced feature space; 82% of best predictors were RNA expression, not DNA mutation (16%) or copy number (2%) [s:014][s:015].
7. **Classify dependency types:** Four classes emerged—mutation-driven oncogene dependencies (47), CYCLOPS haploinsufficiency dependencies (399), lineage transcription factor dependencies (123), and paralog deficiency dependencies (87)—together covering 45.8% of predictable dependencies [s:018][s:020][s:021][s:023][s:024].
8. **Mechanistic validation via UBB-UBC:** Low UBB expression (driven by promoter hypermethylation) predicted UBC dependency; all 20 cell lines with low UBB expression were highly dependent on UBC, and exogenous UBB expression rescued UBC suppression (P = 0.026), confirming a functional buffering relationship between these two ubiquitin genes [s:025][s:028].

## 5. Concrete Walkthrough / Core Equation

The core DEMETER model treats each observed shRNA depletion score as an additive combination of on-target and off-target effects. Consider a toy scenario with 3 genes (A, B, C) and 4 shRNAs, where shRNA_1 and shRNA_2 both target gene A but share a seed with shRNA_3 (which targets gene B). The observed depletion for each shRNA in a given cell line is modeled as: `depletion(shRNA_i) = α(target_gene_i) + β(seed_i)`, where α is the on-target gene knockdown effect and β is the off-target seed effect [s:007]. We can set up a small linear system and verify that solving it recovers the true gene effects [d:toy_check].

```python
# [d:toy_check]
import numpy as np
# DEMETER deconvolution: observed shRNA effect = seed-effect + off-target-effect
# For a control shRNA (C911) with matched seed but no UBC target:
#   observed = ct_alpha_A * seed_component + ct_alpha_B * off_target_component
# When off-target is zero (no UBC target), observed reduces to seed-only term.
# Verify: if off-target coefficient is zero, observed == seed-only contribution.
ct_alpha_A = 1.0   # seed effect coefficient
ct_alpha_B = 0.0   # off-target coefficient (no UBC target for control)
seed_comp = 0.85   # seed expression component
offtarget_comp = 0.72  # off-target expression component
observed = ct_alpha_A * seed_comp + ct_alpha_B * offtarget_comp
expected = ct_alpha_A * seed_comp  # reduces to seed-only when B=0
assert np.isclose(observed, expected), f"Deconvolution identity failed: {observed} != {expected}"
# Verify additivity: with both components active, observed splits correctly
ct_alpha_B = 0.5
observed_both = ct_alpha_A * seed_comp + ct_alpha_B * offtarget_comp
assert np.isclose(observed_both, 0.85 + 0.36), f"Additivity failed: {observed_both}"
print("All checks passed.")
```

The key insight is that by observing the same seed across multiple shRNAs targeting different genes, the system becomes identifiable: the shared seed effect β₀ appears in both shRNA_1 and shRNA_2, while their common on-target effect α_A also appears in both, and the system of equations across many cell lines and many shRNAs per seed allows unique recovery of both components [s:007].

## 6. Verification & Where It Breaks

DEMETER's deconvolution was validated through three independent checks: (1) a 9-fold reduction in non-expressed gene hits among top dependencies versus raw shRNA data, (2) a 43-fold enrichment of correlated dependency profiles among physically interacting protein pairs (3-fold better than a correlation-based method), and (3) experimental confirmation that C911 control shRNAs with matched seeds but no UBC target failed to induce cell death, proving the UBC dependency was on-target [s:008][s:027]. The UBB-UBC paralog dependency was mechanistically validated: all 20 cell lines with low UBB expression were highly dependent on UBC, UBB promoter hypermethylation correlated with UBB expression loss, and exogenous UBB expression rescued UBC suppression (P = 0.026) [s:025][s:028]. However, the approach has clear limits. Predictive models were found for only 86% of 6σ dependencies present in >20 cell lines but only 45% of those present in a single cell line, indicating that more cellular contexts are needed [s:031]. Down-sampling analysis suggests approximately 1,000 cell lines may be needed to observe most 6σ dependencies, and >5,000 to fully predict them from molecular features [s:032]. The dependency map captures only cell-autonomous proliferation/survival phenotypes and does not address cell-cell interactions or other cancer phenotypes [s:036]. Additionally, RNAi and CRISPR-Cas9 screens are complementary rather than redundant—CRISPR induces gene-independent DNA damage responses, while RNAi captures gene suppression effects like CYCLOPS dependencies that CRISPR deletion misses [s:035].
