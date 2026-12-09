---
schema_version: '2.1'
id: PMC-4506746
kind: solved_problem
title: Dynamic profiling of the protein life cycle in response to pathogens
year: 2015
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 8fa54eddd74b69da48b94a037444f8cc5a8c7d096c18ef2d61ab8989d7763054
one_sentence_insight: mRNA abundance changes dominate most dynamic protein fold changes,
  while preexisting proteome remodeling through synthesis and degradation accounts
  for over half of absolute protein molecule changes.
the_trick: The authors combine a modified pulsed-SILAC labeling scheme with RNA-Seq
  to simultaneously measure mRNA dynamics, newly synthesized protein (heavy label),
  and preexisting protein (medium-heavy label) over time in LPS-stimulated dendritic
  cells. They fit an ODE model (dP/dt = T·R − D·P) per gene using an empirical Bayes
  strategy that shares information across genes to prevent overfitting of noisy mass-spectrometry
  data, thereby deconvolving per-mRNA translation rates from protein degradation rates
  at each time point.
counterfactual: Without deconvolving interdependencies of the data and comprehensively
  accounting for experimental measurement errors, prior studies could not determine
  how changes in each individual process—mRNA abundance, translation rate, and protein
  degradation—contribute to differential protein expression during dynamic responses.
enabling_conditions:
- Modified pulsed-SILAC with three labeling states (medium-heavy, heavy) enabling
  simultaneous tracking of newly synthesized and preexisting protein pools over time
- Empirical Bayes shrinkage strategy that shares information across genes to regularize
  noisy MS-based rate estimates and prevent overfitting
- Temporal resolution via multiple time points post-LPS stimulation allowing ODE fitting
  of time-varying translation and degradation rates
- High-quality RNA-Seq data providing mRNA abundance trajectories as a known input
  to the ODE model
problem_structure:
  objects: Per-gene protein abundance trajectories P(t), mRNA abundance trajectories
    R(t), per-mRNA translation rates T(t), and protein degradation rates D(t) for
    ~3,147 genes in mouse bone-marrow-derived dendritic cells, measured via pulsed-SILAC
    mass spectrometry and RNA-Seq.
  unknown: The relative and absolute contributions of mRNA abundance changes, per-mRNA
    translation rate changes, and protein degradation rate changes to observed protein
    expression fold changes at each time point during an immune stimulation response.
  constraints: Mass-spectrometry measurements are noisy and subject to false positives/negatives;
    the ODE model assumes linear changes in translation and degradation rates over
    the observation window; empirical Bayes shrinkage introduces conservative bias
    (low false positives but potential false negatives); data are from post-mitotic
    cells so dilution by cell division is absent.
  objective: Quantitatively decompose the variance in protein expression levels and
    fold changes into additive contributions from mRNA abundance, translation rate,
    and degradation rate, and identify which proteins and functional categories are
    regulated primarily through each process.
  regime: Dynamic (non-steady-state) response regime in post-mitotic mammalian cells
    (dendritic cells) over approximately 24 hours following TLR stimulation, with
    proteome-wide scale (~3,000+ genes).
  invariants: The steady-state identity P_ss = T·R / D holds at equilibrium; total
    protein pool is partitioned into newly synthesized (heavy-labeled) and preexisting
    (medium-heavy-labeled) fractions whose decay kinetics reflect degradation rates;
    mRNA and protein measurements are linked through the same per-gene ODE structure.
failed_attempts:
- approach: Steady-state comparison of mRNA and protein abundances across species
    or conditions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Comparing steady-state mRNA and protein abundances revealed considerable
    discrepancy but could not disentangle the specific contributions of translation
    rate changes versus protein degradation rate changes, because at steady state
    the three variables are confounded in the single ratio P = T·R/D.
  span: s:003
- approach: Metabolic pulse labeling in asynchronously proliferating mammalian cell
    lines (e.g., NIH3T3 fibroblasts)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: That study was conducted in proliferating cells rather than post-mitotic
    cells like dendritic cells and did not address dynamic responses, so its conclusions
    about the relative contributions of synthesis versus degradation could not be
    extrapolated to immune-stimulation contexts where protein turnover is the primary
    regulatory lever.
  span: s:003
- approach: Model-free analysis of raw H/L and M/L ratios from dynamic pulsed-SILAC
    data
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Raw H/L and M/L ratios from pulsed-SILAC experiments confound per-mRNA
    protein production rates and protein degradation rates, making it impossible to
    separately identify each process without fitting a proper ODE model that accounts
    for mRNA dynamics and temporal decay.
  span: s:027
- approach: Prior studies that did not comprehensively account for experimental measurement
    errors or deconvolve interdependencies of the data
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: None of the prior studies comprehensively accounted for experimental
    measurement errors, nor had they de-convolved interdependencies of the data, leaving
    the quantitative contributions of mRNA abundance, translation, and degradation
    to dynamic protein expression changes undetermined.
  span: s:004
operator_interface:
  requires:
  - Time-resolved observations of at least two labeled pools (newly synthesized vs.
    pre-existing) plus an independent driver signal, sampled at multiple time points
  - A parametric ODE model linking observed driver to labeled-pool dynamics with identifiable
    production and decay rate parameters
  - Sufficient replicate measurements to enable cross-unit information sharing for
    shrinkage estimation
  produces:
  - Per-unit time-varyed production and decay rate estimates with quantified variance
    contributions to observed fold changes
  - A variance-decomposition attributing observed output changes to driver-level vs.
    rate-level regulation
  conflicts_with:
  - Systems where production and decay rates are strongly collinear across units,
    making them jointly unidentifiable without shrinkage
  - Systems where the driver signal is absent or constant, collapsing the production
    term and leaving only degradation identifiable
operator_card:
  operator_class: empirical_bayes_shrinkage
  abstract_form: 'Fit a per-unit ODE model to noisy multi-timepoint observations of
    two labeled pools driven by an independent signal, using hierarchical shrinkage
    to regularize per-unit rate parameters by borrowing information across units,
    then decompose observed output changes into contributions from the driver and
    from each rate parameter.

    '
  before_state: 'A set of N units, each observed at multiple time points, yielding
    noisy measurements of two labeled pools (new vs. pre-existing) and an independent
    driver signal. Per-unit production and decay rates are confounded in raw pool
    ratios and cannot be individually identified from noisy data without regularization.

    '
  obstacle: 'Raw pool-ratio measurements conflate production and decay into a single
    observable, and per-unit noise is high enough that unregularized fitting overfits,
    making it impossible to disentangle the individual contributions of the driver
    signal, production rate, and decay rate to observed output changes.

    '
  transformation: '(1) Specify a per-unit ODE with a production term (driver × per-unit
    production rate) and a decay term (per-unit decay rate × pool abundance). (2)
    Fit all rate parameters simultaneously via an empirical Bayes strategy that shrinks
    noisy per-unit estimates toward a shared prior, borrowing strength across units.
    (3) Decompose the variance of observed output fold changes into additive contributions
    from the driver, production rates, and decay rates using the fitted parameters.

    '
  invariant_exploited: 'The steady-state algebraic identity P_ss = T·R / D (production-to-degradation
    ratio) provides a closed-form anchor that links the ODE parameters to observable
    pool ratios, enabling identifiability of T and D separately when combined with
    temporal dynamics of the driver R(t) and two labeled pools.

    '
  cost_paid: 'Empirical Bayes shrinkage introduces a bias-variance tradeoff: it suppresses
    false positives but inflates false negatives, systematically underestimating the
    contribution of rate changes for units whose true rates deviate strongly from
    the population mean. The ODE fitting also assumes linear (or piecewise-linear)
    time dependence of rates, which is an approximation to potentially sigmoidal kinetics.

    '
  preconditions:
  - Two distinguishable labeled pools (e.g., isotopically distinct) must be measurable
    at each time point so that newly synthesized vs. pre-existing molecules can be
    tracked independently
  - The independent driver signal (e.g., mRNA abundance) must vary sufficiently over
    the observation window to provide leverage for separating production from decay
  - A population of units (genes, species, etc.) must exist with shared statistical
    structure to enable cross-unit shrinkage; a single unit provides no borrowing
    strength
  failure_modes:
  - If production and decay rates are highly correlated across units, shrinkage cannot
    break the collinearity and both rates remain jointly unidentifiable
  - If the driver signal is constant or near-constant over the observation window,
    the production term is unresolvable from the decay term
  - If the true rate dynamics are strongly nonlinear (e.g., sigmoidal switches), the
    linear-rate ODE assumption introduces systematic bias in estimated contributions
  - If the number of units is too small, empirical Bayes shrinkage has insufficient
    data to estimate the shared prior, degrading to unregularized (overfit) estimation
sources:
- id: PMC-4506746
  title: Dynamic profiling of the protein life cycle in response to pathogens
  url: https://doi.org/10.1126/science.1259038
solves:
- P-dynamic-profiling-of-the-protein-life-cycle-in-response-
uses:
- ode-parameter-inference
breaks_obstacle:
- confounded-rate-identification
- noisy-observation-overfitting
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f9b8bd7b1073
  domain_engineer:
    role: eng-12
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 64.48
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Changes in mRNA abundance play a dominant role in determining most dynamic fold changes in protein levels, while the preexisting proteome of proteins performing basic cellular functions is remodeled primarily through changes in protein production or degradation, accounting for over half of the absolute change in protein molecules in the cell [s:002].
- **The Trick:** The authors combine measurements of protein production and degradation and mRNA dynamics to build a quantitative genomic model of the differential regulation of gene expression in LPS-stimulated mouse dendritic cells, using a modified pulsed-SILAC approach to track newly synthesized and previously labeled proteins over time [s:005].
- **Counterfactual:** Without deconvolving interdependencies of the data and comprehensively accounting for experimental measurement errors, prior studies could not determine how changes in each of the processes determine differential protein expression during dynamic responses [s:004].

## 1. What Was the Problem?
Mammalian gene expression is tightly controlled through the interplay between the RNA and protein life cycles, but the quantitative contribution of each process to changes in protein expression levels remains largely unknown and much debated [s:003]. Protein expression is regulated by production and degradation of mRNAs and proteins, but their specific relationships remain unknown [s:002]. Many studies have attempted to address this question in the context of steady state protein levels, and comparing steady state mRNA and protein abundances has indicated a considerable discrepancy between mRNA and protein levels [s:003]. Furthermore, protein expression is more conserved across species than mRNA expression, both suggesting a substantial contribution of the protein life cycle [s:003]. Understanding the contributions of each step of gene expression to a dynamic response on a systems scale is essential for both deciphering how cells deploy regulatory processes to accomplish physiological changes, and for discovering key molecular regulators controlling each process [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Only a few studies had attempted to shed light on how changes in each of these processes determine differential protein expression—either relative (ratios) or absolute (differences)—during dynamic responses, and only one recent report had attempted to quantitate each process [s:004]. None of these prior studies comprehensively accounted for experimental measurement errors, nor had they de-convolved interdependencies of the data [s:004]. A recent study using metabolic pulse labeling of proteins and mRNA in an asynchronously proliferating mammalian cell line concluded that gene-to-gene differences in protein synthesis rates contributed most to final protein levels (~55%), followed by mRNA abundance (40%), whereas mRNA and protein degradation played only minor roles [s:003]. However, that study was in proliferating cells, not post-mitotic cells like dendritic cells, and did not address dynamic responses [s:003]. The analytical model also needed to distinguish per-mRNA protein production and protein degradation rates that were confounded in previous, model-free analyses of raw H/L and M/L ratios from dynamic pulsed-SILAC data [s:027].

## 3. What Solution Worked
The authors devised a computational strategy to infer per-mRNA translation rates T(t) and protein degradation rates D(t) at each time point from temporal transcriptional profiles R(t) and H/L and M/L protein ratios H(t) and M(t) [s:007]. They used an ordinary differential equations model describing, for each gene i, the changes in Mi(t) and Hi(t) as a function of a production term governed by mRNA abundance Ri(t) and a per-mRNA molecule translation rate constant Ti(t), and a degradation term modeled as an exponential decay function governed by a protein degradation rate constant Di(t) [s:007]. They fitted the parameters using an empirical Bayes strategy, which prevents over-fitting of noisy MS data by sharing information across genes [s:008]. This approach ensures a low rate of false positives but may result in false negatives, hence in some underestimation of the contribution of protein synthesis and degradation [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. DCs were cultured for 9 days in medium-heavy labeled (M) SILAC medium, then substituted with heavy-labeled (H) SILAC medium and immediately stimulated with LPS or medium (MOCK), so newly-synthesized proteins were labeled with heavy (H) amino acids as a proxy for protein synthesis, while proteins with medium-heavy (M) amino acids decayed over time, reflecting cellular half-lives [s:005].
2. An ODE model was fitted to RNA-Seq and mass spectrometry data for 3,147 genes that passed filtering criteria, separately for each replicate, finding good reproducibility of LPS/MOCK ratios of key fitted values, with Pearson r = 0.68 for relative differences in per-mRNA translation rates and r = 0.62 for degradation rates [s:009].
3. For steady-state protein levels in unstimulated DCs, considering all 3 variables together accounted for nearly 79% of the variance of independently measured protein levels, of which mRNA levels explained 59–68%, per-mRNA translation rates 18–26%, and degradation rates 8–22% [s:012].
4. For protein fold changes at 12 hours post-stimulation, mRNA levels explained ~87–92%, per-mRNA translation rates ~4–7%, and degradation rates ~3–6% of protein fold changes, with mRNA fold changes contributing at least eight times as much as the protein life cycle combined [s:014].
5. Protein synthesis and degradation rates changed significantly for 357 proteins (~11% of consistently detected proteins), in particular for proteins performing essential cellular functions including cytoskeletal, metabolic, ribosomal and mitochondrial proteins [s:018].
6. Upon LPS stimulation, a substantial decrease in the level of mitochondrial proteins was associated with increased degradation rates, accompanied by a significant decrease in mRNA levels and per-mRNA translation rates, with a significant ~25% reduction in mitochondrial-to-nuclear DNA ratio at 24h post stimulation (P=0.016, t-test), consistent with mitophagy [s:021].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example where we model the ODE for protein dynamics: dP/dt = T·R − D·P, where T is the per-mRNA translation rate, R is mRNA abundance, and D is the protein degradation rate [s:007]. At steady state, dP/dt = 0, so P_ss = T·R / D [d:toy_check]. We can verify this algebraic identity with sympy:

```python
# [d:toy_check]
import sympy as sp

# Define symbols
T, R, D, P = sp.symbols('T R D P', positive=True)

# Steady-state ODE: dP/dt = T*R - D*P = 0
# Solve for P_ss
P_ss = sp.solve(T*R - D*P, P)[0]

# Verify: P_ss should equal T*R/D
assert P_ss == T*R/D, f"Expected T*R/D, got {P_ss}"

# Numerical check with fixed values
T_val, R_val, D_val = 2.0, 5.0, 1.0
P_ss_val = T_val * R_val / D_val
assert abs(P_ss_val - 10.0) < 1e-10, f"Expected 10.0, got {P_ss_val}"

# Verify ODE derivative is zero at steady state
dP_dt = T_val * R_val - D_val * P_ss_val
assert abs(dP_dt) < 1e-10, f"Expected 0, got {dP_dt}"
```

This confirms that at steady state, the protein level is determined by the ratio of production (T·R) to degradation (D), which is the core relationship the paper's ODE model uses to infer per-mRNA translation rates and protein degradation rates from experimental data [s:007][d:toy_check].

## 6. Verification & Where It Breaks
The robustness of the results was supported by fair correlation of translation and protein degradation rate estimates in resting cells with previous estimates in mouse fibroblasts (NIH3T3) based on a similar pulsed-SILAC approach (r(Ti(0))= 0.35; r(Di(0)) = 0.58) or on estimates of translation rate efficiency values based on ribosome profiling (r(Ti(0)) = 0.37) [s:009]. There was also a good correlation between per-mRNA translation rates and independent measurement of TE values in DCs using ribosome profiling at t=0h (r = 0.5) [s:009]. The authors make some simplifying assumptions in their model, such as linear changes in per-mRNA translation rates and degradation rates, that may be refined in the future with sigmoidal functions, which would require finer-resolution data such as from ribosome profiling, puromycin-associated nascent chain proteomics, or combining pulsed-SILAC labeling with pulse-labeling using the methionine analogue azidohomoalanine [s:027]. The empirical Bayes strategy ensures a low rate of false positives but may result in false negatives, and hence in some underestimation of the contribution of protein synthesis and degradation [s:008]. The extent to which the two-part regulatory strategy applies in other dynamic settings remains to be determined [s:025].
