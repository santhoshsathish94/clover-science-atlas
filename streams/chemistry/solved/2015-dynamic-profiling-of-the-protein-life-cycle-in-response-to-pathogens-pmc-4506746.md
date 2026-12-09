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
one_sentence_insight: mRNA abundance changes dominate relative protein fold changes during immune responses,
  but protein synthesis and degradation rate changes dominate absolute protein molecule counts.
the_trick: A modified pulsed-SILAC scheme culturing cells in medium-heavy labeled medium then switching
  to heavy labeled medium at stimulation simultaneously tags newly synthesized proteins (H/L ratio) and
  pre-existing proteins (M/L ratio), enabling concurrent tracking of production and decay. These dual
  signals are fed into an ODE model with empirical Bayes shrinkage that deconvolves per-mRNA translation
  rates and protein degradation rates from noisy proteomics data, separating contributions that raw ratios
  confound.
counterfactual: Without separating production from degradation via dual SILAC labeling and ODE fitting,
  one cannot distinguish whether a protein's fold change is driven by transcriptional induction or by
  altered protein turnover, leaving the dominant regulatory strategy invisible. Raw H/L and M/L ratios
  alone confound mRNA degradation with protein synthesis and recycled labeled amino acids with pre-existing
  protein decay.
enabling_conditions:
- Post-mitotic cell system (bone marrow-derived dendritic cells) that synchronizes upon stimulation, eliminating
  confounding proliferation-driven dilution
- Dual SILAC labeling (medium-heavy then heavy) enabling simultaneous measurement of synthesis and degradation
  in one experiment
- Empirical Bayes shrinkage across genes to control noise in mass spectrometry parameter estimates
- ODE model with explicit label-recycling term to deconvolve confounded SILAC signals
- Sequential variance decomposition exploring all parameter orderings for additive contribution assignment
problem_structure:
  objects: Per-gene time-varying mRNA abundance R(t), per-mRNA translation rate T(t), protein degradation
    rate D(t), global label recycling rate γ(t), and two isotopically labeled protein pools (medium-heavy
    Mi and heavy Hi) measured over time by mass spectrometry.
  unknown: The additive contributions of mRNA abundance changes, translation rate changes, and protein
    degradation rate changes to both steady-state protein levels and dynamic fold changes during an immune
    stimulus.
  constraints: Raw SILAC ratios confound production and degradation because mRNA degradation contributes
    to the H/L signal and recycled labeled amino acids contribute to the M/L signal. Mass spectrometry
    data are noisy, requiring information sharing across genes to avoid overfitting. Translation and degradation
    rates are assumed linear in time, a simplifying assumption.
  objective: Quantitatively decompose the variance in protein abundance changes into additive contributions
    from each regulatory step (mRNA, translation, degradation) and identify which step dominates under
    different conditions (fold change vs. absolute molecule count).
  regime: Dynamic (non-steady-state) regime in a post-mitotic mammalian cell system over approximately
    24 hours following immune stimulation, measured at discrete time points by mass spectrometry across
    ~3,147 genes.
  invariants: At steady state, protein level P* = R·T/D holds algebraically. The total protein pool is
    conserved as production minus degradation. The empirical Bayes framework preserves a low false-positive
    rate by shrinking noisy estimates toward the pan-genome median.
failed_attempts:
- approach: Steady-state comparison of mRNA and protein abundances across conditions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Steady-state snapshots cannot resolve the dynamic contributions of each regulatory step
    during a response, and considerable discrepancies between mRNA and protein abundances at steady state
    suggested unquantified roles for the protein life cycle but could not isolate them.
  span: s:003
- approach: Metabolic pulse labeling in asynchronously proliferating cell lines to estimate synthesis
    rate contributions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: That study examined steady-state levels in dividing cells rather than dynamic fold changes
    during a stimulus, and cell proliferation introduced confounding dilution effects that obscured the
    regulatory contributions of translation and degradation during an immune response.
  span: s:003
- approach: Raw H/L and M/L SILAC ratios used directly as proxies for synthesis and degradation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Raw SILAC ratios confound protein production and degradation because mRNA degradation
    contributes to the H/L signal and recycled labeled amino acids from degraded M-labeled proteins contribute
    to the M/L signal, making it impossible to attribute changes to specific regulatory steps without
    an explicit ODE model.
  span: s:027
operator_interface:
  requires:
  - A two-channel labeling scheme that independently tags pre-existing vs newly synthesized molecular
    units
  - Time-series measurements of at least one upstream abundance variable (e.g., transcript level) and
    downstream abundance in each label channel
  - A parametric ODE model linking upstream abundance, production rate, and degradation rate to downstream
    abundance
  - Sufficient replicate measurements to estimate per-unit noise for shrinkage calibration
  produces:
  - Per-unit deconvolved production-rate and degradation-rate trajectories from confounded ratio signals
  - Additive variance decomposition attributing downstream change to each regulatory parameter
  - Shrinkage-calibrated confidence that suppresses false-positive rate changes for poorly measured units
  conflicts_with:
  - Systems where the upstream abundance variable is unavailable or uninformative (ODE model underdetermined)
  - Systems where production and degradation are not separable by any labeling or temporal scheme (e.g.,
    no distinguishable pre-existing pool)
  - Regimes where regulatory parameters change non-monotonically (sigmoidal or oscillatory) beyond the
    linear-in-time assumption of the ODE
operator_card:
  operator_class: empirical_bayes_shrinkage
  abstract_form: 'Fit a parametric dynamic model to noisy two-channel ratio measurements by sharing statistical
    strength across units via hierarchical shrinkage, then decompose observed output changes additively
    into contributions from each independently estimated regulatory parameter.

    '
  before_state: 'A set of N units, each observed through two confounded ratio signals (pre-existing-pool
    decay and new-pool synthesis) plus one upstream abundance trajectory, with no ability to distinguish
    whether output-level changes are driven by upstream abundance shifts, altered production rates, or
    altered degradation rates.

    '
  obstacle: 'The two ratio channels are algebraically coupled through the ODE: upstream-abundance changes
    leak into the synthesis channel, and recycled label from degradation leaks into the pre-existing-pool
    channel, so raw ratios cannot be read as independent estimates of production and degradation. Additionally,
    per-unit parameter estimation from noisy measurements is severely underdetermined without regularization.

    '
  transformation: '(1) Write an ODE system whose state variables are the two labeled pools and whose parameters
    are per-unit production rate, degradation rate, and a global label-recycling rate. (2) Fit all parameters
    simultaneously by empirical Bayes: each unit''s parameters are drawn from a shared prior whose hyperparameters
    are estimated from the full ensemble, shrinking noisy estimates toward the population mean. (3) Perform
    sequential variance decomposition by substituting each fitted parameter with its population median
    one at a time (exploring all orderings) to assign additive contributions of each regulatory parameter
    to observed output changes.

    '
  invariant_exploited: 'The algebraic identity at steady state (output = production / degradation) is
    linear in each parameter multiplicatively, so varying one parameter while holding others fixed yields
    an exact additive decomposition of the log-fold-change; the empirical Bayes prior exploits the assumption
    that most units share similar regulatory kinetics, so cross-unit information sharing reduces variance
    without introducing systematic bias for well-measured units.

    '
  cost_paid: 'Empirical Bayes shrinkage introduces a bias-variance trade-off: well-measured units retain
    accurate estimates, but genuinely extreme units are pulled toward the population mean, producing false
    negatives (underestimated regulatory changes). The linear-in-time parameterization of production and
    degradation rates is an approximation that breaks for sigmoidal or oscillatory dynamics. Sequential
    variance decomposition is order-dependent; averaging over all orderings mitigates but does not eliminate
    interaction effects between parameters.

    '
  preconditions:
  - Two distinguishable isotopic or chemical labels must tag pre-existing vs newly synthesized molecular
    pools independently
  - An upstream abundance variable (e.g., transcript level) must be measurable over the same time course
  - The ODE model must be identifiable given the two-channel ratio data and upstream abundance (i.e.,
    the number of independent observations per unit must exceed the number of free parameters per unit)
  - The population of units must be large enough to estimate a meaningful shared prior for shrinkage
  failure_modes:
  - If production and degradation rates change non-monotonically (e.g., sigmoidal or oscillatory), the
    linear-in-time ODE parameterization produces biased estimates
  - If the upstream abundance variable is flat or unmeasured, the ODE becomes underdetermined and production
    vs degradation cannot be separated
  - If the population is highly heterogeneous (bimodal regulatory kinetics), the single shared prior is
    inappropriate and shrinkage introduces large bias
  - If label recycling is not accounted for, the pre-existing-pool decay signal is contaminated, inflating
    apparent degradation rates
sources:
- id: PMC-4506746
  title: Dynamic profiling of the protein life cycle in response to pathogens
  url: https://doi.org/10.1126/science.1259038
solves:
- P-dynamic-profiling-of-the-protein-life-cycle-in-response-
uses:
- dual-channel-isotopic-labeling
- ode-constrained-parameter-deconvolution
- empirical-bayes-cross-unit-shrinkage
- sequential-variance-decomposition
breaks_obstacle:
- confounded-production-and-degradation-signals
- noisy-per-unit-parameter-estimation
- interdependent-regulatory-step-attribution
depends_on: []
combines_with:
- PMC-5210571
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 59.66
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** mRNA abundance changes dominate relative (fold) changes in protein levels during an immune response, but changes in protein synthesis and degradation rates dominate absolute changes in protein molecule counts, especially for abundant housekeeping proteins like mitochondrial and ribosomal proteins [s:002][s:024].
- **The Trick:** A modified pulsed-SILAC scheme—culturing cells in medium-heavy (M) labeled medium, then switching to heavy (H) labeled medium at stimulation—simultaneously tracks newly synthesized proteins (H/L ratio) and pre-existing protein decay (M/L ratio), which are then fed into an ODE model with empirical Bayes shrinkage to deconvolve per-mRNA translation rates and protein degradation rates from noisy proteomics data [s:005][s:007][s:008].
- **Counterfactual:** Without separating production from degradation via dual SILAC labeling and ODE fitting, one cannot distinguish whether a protein's fold change is driven by transcriptional induction or by altered protein turnover, leaving the dominant regulatory strategy invisible [s:004][s:027].

## 1. What Was the Problem?

Mammalian gene expression is controlled at multiple stages—mRNA transcription, mRNA degradation, protein translation, and protein degradation—but the quantitative contribution of each stage to dynamic changes in protein levels during a cellular response remained unknown and much debated [s:003]. Steady-state comparisons between mRNA and protein abundances showed considerable discrepancies, and protein expression was more conserved across species than mRNA expression, suggesting a substantial but unquantified role for the protein life cycle [s:003]. Prior studies had not comprehensively accounted for experimental measurement errors or deconvolved interdependencies among the regulatory steps [s:004]. Understanding these contributions on a systems scale is essential for deciphering how cells deploy regulatory processes to accomplish physiological changes and for discovering key molecular regulators controlling each process [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous studies comparing steady-state mRNA and protein levels could not resolve the dynamic contributions of each regulatory step during a response [s:003]. A recent study using metabolic pulse labeling in an asynchronously proliferating cell line concluded that gene-to-gene differences in protein synthesis rates contributed most to final protein levels (~55%), followed by mRNA abundance (40%), with mRNA and protein degradation playing only minor roles [s:003]. However, that study examined steady-state levels in dividing cells, not dynamic fold changes during a stimulus [s:003]. Crucially, no prior study had comprehensively accounted for experimental measurement errors or deconvolved interdependencies among mRNA levels, translation rates, and degradation rates from dynamic data [s:004]. Raw H/L and M/L ratios from pulsed-SILAC data confound protein production and degradation because mRNA degradation contributes to the H/L signal and recycled labeled amino acids contribute to the M/L signal [s:027].

## 3. What Solution Worked

The authors combined measurements of protein production and degradation with mRNA dynamics in LPS-stimulated mouse bone marrow-derived dendritic cells (DCs)—a post-mitotic system that synchronizes upon stimulation—to build a quantitative genomic model of differential gene expression regulation [s:002][s:005]. They used a modified pulsed-SILAC approach: DCs were cultured for 9 days in medium-heavy (M) SILAC medium, then switched to heavy (H) SILAC medium at the moment of LPS or MOCK stimulation, with a light (L) reference sample spiked in [s:005]. An ODE model described changes in M-labeled and H-labeled protein pools as a function of mRNA abundance R(t), per-mRNA translation rate T(t), protein degradation rate D(t), and a global M-label recycling rate γ(t) [s:007]. Parameters were fitted using an empirical Bayes strategy that shares information across genes to prevent overfitting of noisy MS data [s:008]. This model was applied to 3,147 genes passing filtering criteria, with reproducibility validated across replicates (Pearson r = 0.68 for translation rate changes, r = 0.62 for degradation rate changes) [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Dual SILAC labeling captures two independent signals simultaneously.** Newly synthesized proteins carry heavy (H) labels (proxy for synthesis), while pre-existing medium-heavy (M) labeled proteins decay over time (proxy for degradation), enabling concurrent measurement of both processes in the same experiment [s:005].
2. **An ODE model deconvolves confounded signals.** The model describes dMi(t)/dt and dHi(t)/dt as functions of mRNA abundance, translation rate, degradation rate, and label recycling, separating contributions that raw H/L and M/L ratios confound [s:007][s:027].
3. **Empirical Bayes shrinkage controls noise.** Information is shared across genes so that well-quantified genes yield reliable parameter estimates while poorly measured proteins are not falsely assigned changes, ensuring a low false-positive rate [s:008].
4. **Sequential variance decomposition assigns additive contributions.** By setting one regulatory parameter to its per-gene value and others to pan-genome medians, then exploring every possible ordering, the authors assigned additive contributions of mRNA, translation, and degradation to both steady-state protein levels and dynamic fold changes [s:011].
5. **Two distinct regulatory strategies emerge.** For relative fold changes, mRNA levels explain ~87–92% of protein changes at 12 hours post-LPS, contributing at least eight times as much as the protein life cycle combined [s:014]. For absolute changes in protein molecule numbers, the protein life cycle's contribution increases substantially, particularly for abundant housekeeping proteins like mitochondrial and ribosomal proteins [s:018][s:024].
6. **Mitophagy is identified as a concrete mechanism.** Increased degradation rates of mitochondrial proteins post-LPS are accompanied by a ~25% reduction in mitochondrial-to-nuclear DNA ratio at 24 hours, consistent with global loss of mitochondria through mitophagy rather than selective enzyme degradation alone [s:020][s:021].

## 5. Concrete Walkthrough / Core Equation

Consider a toy gene with mRNA level R, per-mRNA translation rate T, and protein degradation rate D. The ODE model states that the rate of change of protein mass P(t) equals production minus degradation: dP/dt = R·T − D·P [s:007]. At steady state (dP/dt = 0), the protein level is P* = R·T / D. We can verify this algebraic identity with a simple numerical check. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy parameters for a single gene
R = 50.0    # mRNA abundance (arbitrary units)
T = 0.3     # per-mRNA translation rate constant (1/h)
D = 0.1     # protein degradation rate constant (1/h)

# Steady-state protein level from ODE: dP/dt = R*T - D*P = 0 => P* = R*T/D
P_steady = R * T / D

# Verify by simulating ODE to steady state using Euler method
dt = 0.01
P = 0.0
for _ in range(100000):
    dP = R * T - D * P
    P += dP * dt

# Check convergence to analytical steady state
assert np.isclose(P, P_steady, rtol=1e-4), f"ODE did not converge: {P} vs {P_steady}"

# Verify fold-change decomposition: if R doubles, fold change in P* = 2
R2 = 2 * R
P_steady_2 = R2 * T / D
fold_change = P_steady_2 / P_steady
assert np.isclose(fold_change, 2.0), f"Fold change should be 2.0, got {fold_change}"

# Verify that if D doubles, P* halves
D2 = 2 * D
P_steady_D2 = R * T / D2
assert np.isclose(P_steady_D2, P_steady / 2.0), "Doubling D should halve P*"

print("All assertions passed. Steady-state identity P* = R*T/D confirmed.")
```

This identity underpins the entire variance decomposition: by independently varying each parameter and measuring the resulting change in predicted protein levels, the authors could assign additive contributions of mRNA, translation, and degradation to observed protein changes [s:011][s:012].

## 6. Verification & Where It Breaks

The model's parameter estimates were validated through multiple independent checks: translation rates correlated with ribosome profiling translation efficiency measurements (Pearson r = 0.5), and baseline estimates correlated with prior measurements in mouse fibroblasts (r(Ti(0)) = 0.35, r(Di(0)) = 0.58) [s:009]. Reproducibility across biological replicates was confirmed with Pearson r = 0.68 for translation rate changes and r = 0.62 for degradation rate changes [s:009]. The authors also corrected for RNA-Seq reproducibility, intra-library protein expression reproducibility, and library-dependent biases, noting that raw data without correction attributed only 27% of gene-to-gene protein variation to mRNA levels, whereas the corrected model attributed nearly two-thirds [s:026]. However, the model makes simplifying assumptions—linear changes in translation and degradation rates over time—that may need refinement with sigmoidal functions and finer-resolution data such as ribosome profiling or puromycin-associated nascent chain proteomics [s:027]. The empirical Bayes approach ensures low false positives but may produce false negatives, potentially underestimating the contribution of protein synthesis and degradation [s:008]. The study's conclusions about the dominance of mRNA for fold changes may not extend to longer time scales where protein life cycle changes could become more important for turning over key regulatory and signaling proteins [s:023].
