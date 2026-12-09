---
schema_version: '2.1'
id: PMC-4732001
kind: solved_problem
title: 'MetFrag relaunched: incorporating strategies beyond in silico fragmentation'
year: 2016
streams:
- chemistry
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6fd20bb9a176bece20932dddec5624624afa3f34408e2cd2bf50c37fbacb4ab4
one_sentence_insight: MetFrag2.2 boosted compound identification from 22% to 89% top-rank
  accuracy by fusing fragmentation scores with reference counts, retention-time predictions,
  and suspect-list screening into a single weighted ranking function.
the_trick: Rather than relying solely on in-silico bond-dissociation fragment matching,
  MetFrag2.2 introduced a weighted-sum scoring function that normalizes each evidence
  term—fragmentation score, reference/patent count, retention-time deviation, substructure
  match, and suspect-list flag—to a maximum of 1 within the candidate list, then combines
  them with tunable weights. This lets orthogonal evidence sources compensate for
  each other's blind spots, so a candidate that scores poorly on fragmentation can
  still rank highly if it has strong literature support or consistent retention time.
counterfactual: Without the additional reference and retention-time terms, MetFrag2.2
  achieved only 105 Top 1 ranks (22%) on the 473-spectrum dataset using ChemSpider,
  and only 30 (6%) using PubChem with fragmentation alone, demonstrating that fragment
  prediction in isolation is insufficient for reliable identification.
enabling_conditions:
- Access to large compound databases (PubChem, ChemSpider, KEGG) with reference/patent
  counts retrievable via web services
- Availability of at least ten analytical standards measured under identical LC conditions
  to calibrate the log P–retention-time linear model
- InChIKey first-block filtering to collapse stereoisomer redundancy that MS/MS cannot
  distinguish
- Normalization of each score term to a maximum of 1 within the candidate list so
  that heterogeneous evidence sources are comparable
- User-defined weighting scheme allowing inclusion or exclusion of individual score
  terms
problem_structure:
  objects: Candidate molecular structures retrieved from compound databases, each
    associated with a set of in-silico predicted MS/MS fragment ions, reference/patent
    counts, predicted log P values, and suspect-list membership flags.
  unknown: The correct molecular identity (structure) among a ranked candidate list
    for each observed tandem mass spectrum.
  constraints: Precursor mass must match within a given ppm tolerance; adduct types
    must be accounted for in both precursor and product ions; stereoisomers are indistinguishable
    by MS/MS and must be collapsed; mass spectra dominated by a single fragment carry
    insufficient information to discriminate candidates.
  objective: Maximize the number of spectra for which the correct compound is ranked
    first (Top 1 rank) by combining multiple normalized evidence terms into a single
    weighted score.
  regime: High-throughput metabolomics and environmental screening with hundreds to
    thousands of candidate structures per spectrum from databases containing millions
    of compounds.
  invariants: The molecular formula or exact precursor mass is conserved across all
    candidates; the set of observed product-ion m/z values is fixed; normalized score
    terms are bounded to [0, 1] and weights sum to 1.
failed_attempts:
- approach: In-silico fragmentation alone (MetFrag2010) using bond-dissociation fragment
    matching against PubChem or ChemSpider
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Mass spectra dominated by one or a few fragments—such as a water
    loss—can be explained by most candidates, meaning the spectrum simply does not
    contain enough information to distinguish between them, and no refinement of the
    fragmentation algorithm alone can resolve this fundamental ambiguity.
  span: s:008
- approach: Candidate selection by molecular formula to narrow the search space before
    fragmentation scoring
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Candidate selection by molecular formula risks discarding the correct
    candidate entirely if the formula prediction is uncertain, making exact mass search
    more appropriate when multiple formulas are possible.
  span: s:008
- approach: Scaling up database size (e.g., PubChem 2009 vs 2006) without adding orthogonal
    evidence
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The original MetFrag2010 achieved a median rank of only 8 with an
    average of 338 candidates per compound on a 2006 PubChem version, degrading to
    31.5 on a 2009 PubChem with more candidates, showing that simply enlarging the
    candidate pool worsens ranking without additional discriminating evidence.
  span: s:006
operator_interface:
  requires:
  - A candidate set of size >= 2 generated from a retrieval database or prior filter
  - At least two mutually orthogonal evidence sources whose score vectors are not
    perfectly rank-correlated
  - Each evidence source must produce a scalar score per candidate that can be normalized
    to [0, 1] within the candidate list
  - A tunable weight vector (non-negative, summing to 1) over the evidence sources
  produces:
  - A single ranked candidate list ordered by fused weighted score
  - A guarantee that any evidence source whose score vector is rank-uncorrelated with
    the dominant source can shift the top-1 candidate away from the dominant source's
    sole preference
  conflicts_with:
  - When all evidence sources are rank-correlated (collinear score vectors), fusion
    provides no discrimination gain over the single best source
  - When the candidate set is size 1, normalization is undefined and fusion degenerates
  - When one evidence source has near-zero variance across candidates, its normalized
    scores are noise-dominated and inflate the effective weight of other sources
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Multiple heterogeneous scalar evidence functions over a finite candidate
    set are each normalized to a common [0,1] scale within the candidate list, then
    fused via a tunable convex-combination weighted sum whose weights are selected
    by random sampling over the simplex, reducing a multi-source identification problem
    to a single ranked ordering.

    '
  before_state: 'A finite candidate set C = {c_1, ..., c_n} retrieved from a database,
    with one or more evidence functions f_k: C -> R (k = 1..K) each producing a raw
    score per candidate, but no principled way to combine them into a single ranking.
    Each f_k alone is insufficient to reliably identify the correct candidate.

    '
  obstacle: 'Any single evidence function f_k has structural blind spots: its score
    vector may be near-constant or rank-degenerate over subsets of C (e.g., many candidates
    produce identical scores under f_k), making it impossible to distinguish the correct
    candidate from its peers using f_k alone. No single source provides enough discriminative
    power for reliable top-1 identification.

    '
  transformation: '(1) Normalize each evidence function f_k over the candidate list
    to f_k''(c) = f_k(c) / max_{c'' in C} f_k(c''), mapping all scores into [0,1]
    with the list maximum at 1. (2) Define a weight vector w in the probability simplex
    Delta^K (w_k >= 0, sum w_k = 1). (3) Compute the fused score S(c) = sum_k w_k
    * f_k''(c) for each candidate c in C. (4) Rank candidates by S(c) descending.
    (5) Select w by random sampling over Delta^K (e.g., 1000 Dirichlet-like draws
    summing to 1) and evaluate top-1 accuracy to identify the optimal weight configuration.

    '
  invariant_exploited: 'Orthogonality of evidence sources: the score vectors of distinct
    evidence functions are assumed to be rank-uncorrelated (or weakly correlated)
    over the candidate set, so that a convex combination can compensate for any single
    source''s blind spots. The normalization to a common [0,1] scale ensures that
    no source dominates purely by scale magnitude, making the weight vector the sole
    degree of freedom for relative influence.

    '
  cost_paid: '(1) Computational overhead of querying K external evidence sources per
    candidate (network or database lookups for reference counts, retention-time predictions,
    substructure matches). (2) A hyperparameter search over the K-dimensional simplex
    (sampled stochastically rather than solved analytically), requiring evaluation
    of top-1 accuracy for each sampled weight vector. (3) Dependence on external database
    coverage and quality: if a source''s database is stale or incomplete, its normalized
    scores are systematically biased, and the fusion amplifies rather than corrects
    this bias.

    '
  preconditions:
  - At least two evidence sources whose per-candidate score vectors are not perfectly
    rank-correlated (non-collinear score vectors)
  - Each evidence source must produce a well-defined scalar score for every candidate
    in the set (no missing values after normalization)
  - The candidate set must be finite and of size >= 2 for within-list normalization
    to be meaningful
  - Weights must be non-negative and sum to 1 (convex combination) to preserve score
    interpretability
  failure_modes:
  - When all evidence sources are rank-correlated (collinear score vectors), the fused
    ranking is identical to any single source's ranking, providing zero discrimination
    gain
  - When the correct candidate has near-zero scores on all evidence sources (e.g.,
    a novel compound absent from reference databases), fusion cannot recover it regardless
    of weight tuning
  - When one evidence source has near-zero variance across candidates, its normalized
    scores are dominated by noise, effectively wasting its weight allocation and degrading
    the fused ranking relative to optimal single-source performance
  - When the candidate set is very large and dominated by structurally similar entries,
    normalization compresses meaningful score differences into a narrow [0,1] sub-interval,
    reducing discriminative power
sources:
- id: PMC-4732001
  title: 'MetFrag relaunched: incorporating strategies beyond in silico fragmentation'
  url: https://doi.org/10.1186/s13321-016-0115-9
solves:
- P-metfrag-relaunched-incorporating-strategies-beyond-in-si
uses:
- normalized-weighted-evidence-fusion
- orthogonal-evidence-source-compensation
- candidate-list-max-normalization
breaks_obstacle:
- single-evidence-source-insufficient-discrimination
- candidate-ranking-tie-under-degenerate-signal
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6e0e20ee5c12
  domain_engineer:
    role: eng-12
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 60.78
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** MetFrag2.2 transformed a pure in-silico fragmenter into a multi-evidence candidate ranker by fusing fragmentation scores with reference counts, retention-time predictions, and suspect-list screening, achieving 420 out of 473 Top 1 ranks (89 %) on the Eawag Orbitrap XL dataset when all score terms were combined with ChemSpider [s:039].
- **The Trick:** Rather than relying solely on bond-dissociation fragment matching, MetFrag2.2 introduced a weighted-sum scoring function (Eq. 1) that normalizes each term—fragmentation score, reference/patent count, retention-time deviation, substructure match, and suspect-list flag—to a maximum of 1 within the candidate list, then combines them with tunable weights so that orthogonal evidence sources compensate for each other's blind spots [s:014][s:038].
- **Counterfactual:** Without the additional reference and retention-time terms, MetFrag2.2 achieved only 105 Top 1 ranks (22 %) on the same 473-spectrum dataset using ChemSpider, and only 30 (6 %) using PubChem with fragmentation alone—demonstrating that fragment prediction in isolation is insufficient for reliable identification [s:031][s:039].

## 1. What Was the Problem?

The identification of unknown small molecules from tandem mass spectrometry data is one of the most commonly cited bottlenecks across metabolomics, forensics, environmental science, and pharmaceutical research [s:005]. High-resolution accurate-mass spectrometry coupled with chromatography generates enormous peak inventories, yet the vast majority of detected peaks remain unidentified because reference standards are unavailable for the hundreds to thousands of substances present in complex samples [s:005]. Mass spectral libraries are growing but still cover only a small fraction of the compounds that could appear in typical samples [s:005]. The original MetFrag, launched in 2010, addressed this by retrieving candidate structures from databases like PubChem, ChemSpider, or KEGG, fragmenting them via bond dissociation, and scoring candidates by matching predicted fragments to observed product ions using m/z, intensity, and bond dissociation energy [s:006]. However, this approach relied entirely on in-silico fragmentation and exact mass matching, leaving significant room for improvement in ranking accuracy [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Several fundamental limitations prevented in-silico fragmentation alone from solving the identification problem. First, mass spectra dominated by one or a few fragments—such as a water loss—can be explained by most candidates, meaning the spectrum simply does not contain enough information to distinguish between them [s:008]. Second, candidate selection by molecular formula risks discarding the correct candidate if the formula prediction is uncertain, making exact mass search more appropriate when multiple formulas are possible [s:008]. Third, lessons from the CASMI critical assessment contests showed that winners gathered information from many different sources rather than relying on in-silico fragmentation alone, and that using smaller, specific databases greatly improved the chance of correct high-ranking answers [s:008]. The original MetFrag2010 achieved a median rank of only 8 (with an average of 338 candidates per compound) on a Feb. 2006 PubChem version, degrading to 31.5 on a 2009 PubChem with more candidates [s:006]. On the 473-spectrum Orbitrap dataset, MetFrag2010 managed only 73 Top 1 ranks (15 %) with ChemSpider [s:031]. The bottleneck was not the fragmentation algorithm itself but the absence of orthogonal evidence to break ties and filter implausible candidates [s:008][s:009].

## 3. What Solution Worked

MetFrag2.2 incorporated multiple orthogonal information sources into a unified weighted scoring framework [s:014]. New features included: (1) retrieval of reference, data source, and patent counts via PubChem and ChemSpider web services to score candidates by literature prominence [s:002][s:022][s:023]; (2) InChIKey first-block filtering to collapse stereoisomer redundancy [s:019]; (3) element and substructure inclusion/exclusion filters using SMARTS patterns [s:020][s:021]; (4) suspect-list screening against databases like KEGG, HMDB, STOFF-IDENT, MassBank, and NORMAN [s:009][s:024]; (5) retention-time scoring via log P–RT linear regression (Eq. 9) using user-provided standards [s:010][s:025]; and (6) a user-defined scoring function for importing external predictions [s:027]. The final candidate score is a weighted sum of all normalized terms (Eq. 1), where each weight is set to 0 or 1 to include or exclude a term [s:014]. When all three major score terms—fragmentation, retention time, and references—were combined, MetFrag2.2 achieved 420 Top 1 ranks (89 %) on the 473-spectrum dataset with ChemSpider, compared to 105 (22 %) with fragmentation alone [s:038][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Candidate retrieval:** Candidates are selected from databases (PubChem, ChemSpider, KEGG, or local SDF/CSV) based on neutral monoisotopic precursor mass with a given ppm tolerance, or by molecular formula, or by accession numbers [s:012]. Adduct types ([M + Na], [M + K], [M + Cl], etc.) are now handled in both precursor and product ions [s:013].

2. **InChIKey filtering:** The first block of the InChIKey (encoding molecular skeleton/connectivity) is used to collapse stereoisomer duplicates, retaining only the highest-scoring stereoisomer per first-block group, since MS/MS usually cannot distinguish stereoisomers [s:019].

3. **Element and substructure filtering:** Users can restrict candidates by requiring or excluding specific elements (e.g., Cl, S from MS1 isotope data) or by including/excluding SMARTS-encoded substructures, which can also contribute a scored term (Eq. 3–4) based on match counts [s:020][s:021].

4. **In-silico fragmentation:** A top-down bond-dissociation approach generates fragments by successively removing bonds, stored efficiently as indices of removed bonds and atoms, enabling higher tree depths with lower memory usage [s:016]. The fragmentation score (Eq. 2) accounts for relative mass deviation, intensity, and sum of cleaved bond dissociation energies, with optimized weights [s:017].

5. **Reference scoring:** PubChem provides patent counts (PNP) and PubMed reference counts (PPC); ChemSpider provides data source, reference, PubMed, RSC, and external reference counts. These are combined into cumulative reference scores (Eqs. 5–8) and normalized within the candidate list [s:022][s:023].

6. **Retention-time scoring:** A linear model (Eq. 9) is fitted between user-provided retention times and their log P values (via CDK XlogP or PubChem XLOGP3). The predicted log P for each candidate is compared to the observed RT-derived log P, and lower deviations yield higher scores [s:025].

7. **Final weighted combination:** All normalized score terms are combined via a weighted sum (Eq. 1). Random weight sampling (1000 combinations summing to 1) identified optimal weights: for ChemSpider, the best result used fragmentation weight 0.49, reference weight 0.19, and RT weight 0.32, yielding 420 Top 1 ranks [s:039][s:042].

## 5. Concrete Walkthrough / Core Equation

Consider a toy scenario with 3 candidates and 3 score terms (fragmentation $f$, reference $r$, retention time $t$), each normalized to [0, 1] within the candidate list. The final score for candidate $C$ is the weighted sum from Eq. 1: $S(C) = w_f \cdot f(C) + w_r \cdot r(C) + w_t \cdot t(C)$, where $w_f + w_r + w_t = 1$ [s:014]. We verify that the weighted-sum formula correctly ranks candidates when weights sum to 1 and scores are normalized. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Three candidates with normalized scores for fragmentation, reference, RT
# Candidate 0: strong fragmentation, weak reference, medium RT
# Candidate 1: medium fragmentation, strong reference, strong RT
# Candidate 2: weak fragmentation, medium reference, weak RT
scores = np.array([
    [0.9, 0.2, 0.5],  # candidate 0
    [0.5, 0.9, 0.8],  # candidate 1
    [0.3, 0.5, 0.2],  # candidate 2
])

# Weights from the best ChemSpider result: wf=0.49, wr=0.19, wt=0.32
weights = np.array([0.49, 0.19, 0.32])

# Verify weights sum to 1
assert np.isclose(weights.sum(), 1.0), "Weights must sum to 1"

# Compute weighted scores (Eq. 1)
final_scores = scores @ weights

# Candidate 1 should rank highest given these weights
assert np.argmax(final_scores) == 1, "Candidate 1 should be top-ranked"

# Verify normalization: each column max should be <= 1
assert np.all(scores.max(axis=0) <= 1.0), "Scores must be normalized to max 1"

# Verify that changing weights can change ranking (orthogonality matters)
weights_frag_heavy = np.array([0.8, 0.1, 0.1])
alt_scores = scores @ weights_frag_heavy
assert np.argmax(alt_scores) == 0, "Fragment-heavy weights should favor candidate 0"
```

## 6. Verification & Where It Breaks

The MetFrag2.2 improvements were validated on multiple datasets. On the Gerlich and Neumann dataset, the median rank improved from 18.5 (MetFrag2010) to 14.5 (MetFrag2.2), with Top 1 ranks improving from 8 to 9, Top 3 from 20 to 24, and Top 5 from 28 to 34 [s:030]. On the 473-spectrum Eawag Orbitrap XL dataset, MetFrag2.2 with ChemSpider achieved 105 Top 1 ranks (22 %) versus MetFrag2010's 73 (15 %), and combining MetFrag2.2 with CFM-ID improved this to 61 Top 1 ranks with PubChem fragmentation alone [s:031][s:036]. Adding retention time and reference information pushed ChemSpider results to 420 Top 1 ranks (89 %) and PubChem results to 336 (71 %) [s:039]. However, the approach has clear limitations. Mass spectra dominated by a single fragment (e.g., water loss) that most candidates can explain simply lack the information needed to distinguish candidates, regardless of scoring refinements [s:008]. Retention-time scoring requires a minimum of ten analytical standards measured under identical LC conditions, and log P prediction errors can exceed 1 log unit or several minutes of retention time [s:010][s:025]. The reference-count scoring assumes that substances with more publications or patents are more likely to be environmental contaminants, which may not hold for novel transformation products with low reference counts [s:009][s:029]. Finally, CFM-ID generally outperformed MetFrag2.2 in pure fragmentation ranking (43 vs. 30 Top 1 ranks on PubChem), though at much higher computational cost [s:035].
