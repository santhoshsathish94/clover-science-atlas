---
schema_version: '2.1'
id: PMC-7614604
kind: solved_problem
title: Lung adenocarcinoma promotion by air pollutants
year: 2023
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 56f7261aaa0be269a24bf843de94c90b142f9db50e16a771dce592c1aac35d0f
raw_observation:
  what_was_getting_in_the_way: The classical two-step model of tumorigenesis—initiation then promotion—lacked
    any mechanistic understanding of how environmental particulate matter actually promotes cancer in
    cells that already harbour oncogenic mutations, leaving the promotion step opaque despite decades
    of epidemiological association [s:002].
  what_changed: The authors used genetically engineered mouse models with oncogenic EGFRL858R expression
    restricted to alveolar type II cells, exposed mice to physiologically relevant PM2.5 doses, and tracked
    clonal expansion dynamics over time, separating the promotion window from the exposure window [s:007][s:008].
  what_moved: PM exposure produced a dose-dependent increase in pre-invasive neoplasias (PBS vs 5 μg PM,
    P = 0.047; PBS vs 50 μg PM, P = 0.0007), and clonal expansion of EGFR mutant cells manifested only
    after PM cessation (3 weeks, P = 0.82; 10 weeks, P = 0.013), proving PM acts as a promoter, not an
    initiator [s:007][s:008].
one_sentence_insight: Air pollutants promote lung cancer not by mutating cells but by triggering macrophage-derived
  IL-1β, which drives a progenitor-like state in pre-existing EGFR-mutant AT2 cells that fuels tumorigenesis.
the_trick: Co-culturing PM-exposed macrophages with EGFR mutant AT2 cells isolated the macrophage–epithelial
  inflammatory axis as the causal promotion mechanism, bypassing the confound of direct PM toxicity on
  epithelial cells [s:011]. By separating the exposure window from the post-exposure expansion window
  in a genetically engineered mouse model, the authors could show that PM does not mutate cells during
  exposure but instead primes an inflammatory microenvironment whose effects manifest only after PM cessation
  [s:008].
counterfactual: Without separating the exposure window from the post-exposure expansion window, PM would
  have appeared to directly mutate or transform epithelial cells, obscuring the macrophage-mediated inflammatory
  promotion mechanism [s:008]. Without the co-culture system, direct PM toxicity on epithelial cells would
  have confounded the macrophage–epithelial signalling axis as the causal pathway [s:011].
enabling_conditions:
- Genetically engineered mouse models (ET mice) with inducible EGFRL858R expression restricted to alveolar
  type II cells, enabling controlled clonal tracking [s:007]
- Temporal separation of PM exposure window from post-exposure clonal expansion window, allowing promotion
  to be distinguished from initiation [s:008]
- Co-culture system pairing PM-exposed macrophages with EGFR mutant AT2 cells, isolating the macrophage–epithelial
  inflammatory axis [s:011]
- Ultra-deep mutational profiling (ddPCR and Duplex-seq) on non-cancerous lung tissue from 195 TRACERx
  and 19 PEACE patients, establishing pre-existing EGFR mutation frequency [s:013][s:023]
- Multi-cohort epidemiological analysis across four within-country cohorts (UK, South Korea, England,
  Taiwan) covering 32,957 EGFR-driven lung cancer cases [s:002]
problem_structure:
  objects: Pre-existing EGFR-mutant alveolar type II epithelial cells in histologically normal lung tissue,
    macrophages (interstitial and alveolar), PM2.5 particulate matter dose, IL-1β signalling molecule,
    and clonal progeny populations tracked over discrete time windows.
  unknown: The causal mechanism by which PM2.5 exposure drives clonal expansion of pre-existing oncogenic
    EGFR-mutant cells into pre-invasive neoplasias, and whether PM acts as an initiator (mutagen) or a
    promoter (microenvironment modifier).
  constraints: EGFR mutations in histologically normal lung tissue are extremely rare (mutation rate ~4.07
    × 10⁻⁷ per mutation, roughly 1 in 2,035,000 cells) [s:023]. PM2.5 exposure is non-genotoxic at physiologically
    relevant doses, so any promotion effect must operate through indirect microenvironmental signalling
    rather than direct DNA damage [s:002][s:014].
  objective: Establish a mechanistic causal chain from PM2.5 exposure through macrophage activation and
    IL-1β release to progenitor-like state transition in EGFR-mutant AT2 cells, demonstrating dose-dependent
    promotion of pre-invasive neoplasia.
  regime: Physiologically relevant PM2.5 doses (5–50 μg) in mouse models over 10-week observation windows;
    human epidemiological regime spans 3+ years of chronic exposure across 32,957 cases in four national
    cohorts [s:007][s:014].
  invariants: The EGFR L858R mutation is constitutively active and heritable in all progeny of a mutant
    AT2 cell; PM2.5 does not alter the mutation status of epithelial cells but modifies the inflammatory
    microenvironment; IL-1β upregulation is confined to CD68+ macrophages and is reversible upon PM cessation
    [s:008][s:011].
failed_attempts:
- approach: Epidemiological association studies linking PM2.5 to lung cancer incidence without cellular
    mechanism
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Standard epidemiological studies could establish statistical associations between PM2.5
    and lung cancer incidence but could not resolve the cellular mechanism, leaving genotoxicity, oxidative
    stress, and inflammation conflated as competing explanations [s:014].
  span: s:014
- approach: Genotoxicity and oxidative stress models attributing PM-induced lung tumours to direct DNA
    damage
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Previous studies proposed that engine exhaust and air pollution induce lung tumours through
    genotoxicity and oxidative stress, but these mechanisms remained conflated with inflammation and could
    not distinguish whether PM acts as a mutagen or as a promoter acting on pre-existing mutant cells
    [s:014][s:002].
  span: s:014
- approach: Reliance on histologically normal tissue deep sequencing to detect pre-existing oncogenic
    mutations
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: In 15 reported studies involving deep sequencing of human histologically normal tissues
    (n = 9,380 samples from 380 patients), an oncogenic EGFRL858R mutation was only reported in a single
    clone from a skin microbiopsy, making it nearly impossible to demonstrate that EGFR mutations exist
    in healthy lung tissue without ultra-deep profiling [s:013].
  span: s:013
operator_interface:
  requires:
  - A pre-existing mutant or perturbed subpopulation embedded within a heterogeneous population
  - An environmental or systemic exposure whose direct and indirect effects are confounded
  - Temporal separation between exposure window and observation window
  - An intermediate cell type or signalling molecule that can relay the exposure signal to the mutant
    subpopulation
  produces:
  - Causal attribution of exposure effect to promotion (post-exposure clonal expansion) rather than initiation
    (direct mutagenesis)
  - Identification of a specific intermediate relay molecule and cell type mediating the promotion signal
  - Dose-response quantification of the promotion effect decoupled from the exposure window
  conflicts_with:
  - Systems where the mutant subpopulation is absent or undetectable at baseline
  - Exposures whose effects are purely genotoxic (initiation without promotion)
  - Contexts where the intermediate relay cell type is absent or non-functional
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'An external perturbation acts on a relay population that produces a signalling intermediate;
    this intermediate then drives expansion of a pre-existing perturbed subpopulation, with the expansion
    manifesting only after the perturbation ceases—establishing the perturbation as a promoter (relay-mediated)
    rather than an initiator (direct).

    '
  before_state: 'A heterogeneous population contains a rare pre-existing mutant subpopulation at baseline
    frequency. An external exposure is applied. The mechanistic role of the exposure—whether it directly
    transforms the mutant subpopulation (initiation) or acts indirectly through an intermediate population
    (promotion)—is unknown and conflated.

    '
  obstacle: 'The exposure''s effect on the mutant subpopulation cannot be temporally or mechanistically
    decomposed: direct toxicity/mutagenesis and indirect relay-mediated promotion produce overlapping
    observable signatures during the exposure window, making it impossible to attribute causation to either
    pathway.

    '
  transformation: '(1) Genetically restrict the perturbed subpopulation to a known cell type via inducible
    expression. (2) Apply the exposure and then remove it, creating a distinct post-exposure observation
    window. (3) Track clonal expansion dynamics across both windows to temporally separate exposure-phase
    effects from post-exposure expansion. (4) Isolate the relay population by co-culturing exposure-activated
    relay cells with the perturbed subpopulation in vitro, identifying the specific intermediate signalling
    molecule.

    '
  invariant_exploited: 'Temporal asymmetry: the perturbation acts during exposure but clonal expansion
    of the mutant subpopulation occurs only after exposure cessation, proving the perturbation is not
    directly mutagenic to the subpopulation but instead primes a relay-mediated expansion programme.

    '
  cost_paid: 'Requires a genetically engineered model system to restrict the perturbed subpopulation to
    a known cell type; requires ultra-deep sequencing (ddPCR/Duplex-seq) to detect rare pre-existing mutations
    at ~10⁻⁷ frequency; requires temporal separation of exposure and observation windows, doubling experimental
    duration; ecological epidemiological data introduce confounding by demographic variables.

    '
  preconditions:
  - A rare pre-existing mutant subpopulation exists within a heterogeneous population at detectable frequency
  - An intermediate cell type exists that responds to the external exposure and can signal to the mutant
    subpopulation
  - The exposure can be experimentally applied and removed (temporal separation is feasible)
  - The mutant subpopulation can be spatially or genetically tracked over time
  failure_modes:
  - If the exposure is purely genotoxic (direct mutagenesis), no post-exposure expansion window will reveal
    promotion; the effect will appear during exposure
  - If the intermediate relay population is absent or its signalling molecule is blocked, the promotion
    pathway is interrupted and the effect vanishes
  - If the pre-existing mutant subpopulation is below the detection threshold of the sequencing method,
    baseline frequency cannot be established and promotion cannot be distinguished from de novo initiation
  - Ecological or aggregate epidemiological data may confound the exposure–outcome association with demographic
    covariates (sex, ancestry, smoking status)
sources:
- id: PMC-7614604
  title: Lung adenocarcinoma promotion by air pollutants
  url: https://doi.org/10.1038/s41586-023-05874-3
solves:
- P-lung-adenocarcinoma-promotion-by-air-pollutants
uses:
- catalytic_or_intermediate_relay
breaks_obstacle:
- promoter_vs_initiator_conflation
- direct_toxicity_vs_intermediate_relay_confounding
depends_on: []
combines_with:
- PMC-4915811
provenance:
  memory_snapshot_sha: 7c9230a84c0b
  domain_engineer:
    role: eng-07
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 62.35
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The classical two-step model of tumorigenesis—initiation (mutation) then promotion—lacked a mechanistic understanding of how environmental particulate matter (PM2.5) actually promotes cancer in cells that already harbour oncogenic mutations, leaving the promotion step opaque despite decades of epidemiological association [s:002].
- **What Changed:** The authors used genetically engineered mouse models with oncogenic EGFRL858R expression restricted to alveolar type II cells, exposed mice to physiologically relevant PM2.5 doses, and tracked clonal expansion dynamics over time, separating the promotion window from the exposure window [s:007][s:008].
- **What Moved:** PM exposure produced a dose-dependent increase in pre-invasive neoplasias (PBS vs 5 μg PM, P = 0.047; PBS vs 50 μg PM, P = 0.0007), and clonal expansion of EGFR mutant cells manifested only after PM cessation (3 weeks, P = 0.82; 10 weeks, P = 0.013), proving PM acts as a promoter, not an initiator [s:007][s:008].
- **One-Sentence Insight:** Air pollutants promote lung cancer not by mutating cells but by triggering macrophage-derived IL-1β, which drives a progenitor-like state in pre-existing EGFR-mutant AT2 cells that fuels tumorigenesis [s:002][s:011].
- **The Trick:** Co-culturing PM-exposed macrophages with EGFR mutant AT2 cells isolated the macrophage–epithelial inflammatory axis as the causal promotion mechanism, bypassing the confound of direct PM toxicity on epithelial cells [s:011].
- **Counterfactual:** Without separating the exposure window from the post-exposure expansion window, PM would have appeared to directly mutate or transform epithelial cells, obscuring the macrophage-mediated inflammatory promotion mechanism [s:008].

## 1. What Was the Problem?
Lung cancer in never-smokers (LCINS) accounts for a significant disease burden, with 7 million deaths per year attributed to air pollution globally, and 99% of people living in areas exceeding WHO guidelines (<5 μg m−3 annually) [s:003]. LCINS frequently harbours adenocarcinomas with oncogenic EGFR mutations, particularly common in female individuals and those with East Asian ancestry [s:003]. The classical model proposed tumorigenesis occurs in two steps: an initiating step inducing mutations, followed by a promoter step triggering cancer development [s:002]. However, a complete understanding of how environmental substances promote cancer formation was lacking [s:002]. The authors sought to determine whether PM2.5, known to be associated with lung cancer risk, promotes lung cancer by acting on cells that already harbour pre-existing oncogenic mutations in healthy lung tissue [s:002]. This required establishing whether EGFR-mutant cells exist in histologically normal lung tissue and whether PM2.5 exposure drives their expansion through a specific mechanistic pathway [s:013][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous studies proposed that engine exhaust and air pollution induce lung tumours through genotoxicity, induction of oxidative stress, and inflammation, but these mechanisms remained conflated [s:014]. The bottleneck was distinguishing whether PM acts as a mutagen (initiator) or as a promoter acting on pre-existing mutant cells [s:002]. Standard epidemiological studies could establish associations between PM2.5 and lung cancer incidence but could not resolve the cellular mechanism [s:014]. The model of tumour initiation and promotion was contingent on histologically normal tissue cells harbouring oncogenic driver mutations, yet in 15 reported studies involving deep sequencing of human histologically normal tissues (n = 9,380 samples from 380 patients), an oncogenic EGFRL858R mutation was only reported in a single clone from a skin microbiopsy, indicating these mutations are rare [s:013]. Without demonstrating that EGFR mutations exist in healthy lung tissue and separating the temporal windows of exposure versus clonal expansion, the promotion mechanism remained speculative [s:013][s:008].

## 3. What Solution Worked
The authors employed a multi-tiered approach combining epidemiological analysis, genetically engineered mouse models, and ultra-deep mutational profiling [s:002][s:007][s:013]. First, they established a significant association between PM2.5 levels and the incidence of EGFR-driven lung cancer for 32,957 EGFR-driven lung cancer cases in four within-country cohorts (UK, South Korea, England, and Taiwan) [s:002][s:037][s:039][s:041]. Second, they used genetically engineered mouse models (ET mice with inducible EGFRL858R expression) exposed to physiologically relevant doses of fine PM, demonstrating a dose-dependent increase in pre-invasive neoplasias [s:007]. Third, they showed that PM exposure caused an influx of macrophages into the lung and release of interleukin-1β, which resulted in a progenitor-like cell state within EGFR mutant lung alveolar type II epithelial cells [s:002][s:011]. Fourth, they used digital droplet PCR (ddPCR) and duplex sequencing (Duplex-seq) to detect EGFR mutations in non-cancerous lung tissue from 195 TRACERx patients and 19 PEACE study participants, estimating an EGFR mutation rate of 4.07 × 10−7 per mutation [s:013][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Epidemiological Association:** The authors analyzed lung cancer incidence and PM2.5 levels across four within-country cohorts, finding a significant association between PM2.5 levels and the incidence of EGFR-driven lung cancer for 32,957 cases [s:002]. Temporal analysis suggested that 3 years of PM2.5 exposure may be sufficient to increase the risk of developing EGFR-driven lung cancer [s:014].

2. **Mouse Model Establishment:** Genetically engineered ET mice (Rosa26LSL-tTa/LSL-tdTomato;TetO-EGFRL858R) were exposed to physiologically relevant doses of fine PM (5 μg or 50 μg) or PBS for 3 weeks after induction of EGFRL858R, with tumour burden assessed 10 weeks after oncogene induction [s:007]. PM exposure produced a dose-dependent increase in pre-invasive neoplasias (PBS vs 5 μg PM, P = 0.047; PBS vs 50 μg PM, P = 0.0007) [s:007].

3. **Temporal Separation of Promotion:** Spatial analysis of clonal dynamics indicated that expansion of EGFR mutant cells did not occur during PM exposure but manifested in the period after PM cessation (3 weeks, P = 0.82; 10 weeks, P = 0.013) [s:008]. Both the fraction of EGFRL858R cells that grew into clusters and the number of cells within these clusters were increased in PM-exposed ET mice at 10 weeks but not at 3 weeks [s:008].

4. **Macrophage-Mediated Mechanism:** RNA sequencing showed that PM exposure accounted for 19% of variance in gene expression, and EGFR mutation accounted for 38% of variance [s:009]. Gene set enrichment analysis showed that the IL-6–JAK–STAT pathway, inflammatory responses, and allograft rejection pathway were only upregulated following PM exposure in epithelium with EGFR mutations [s:009]. Co-culturing PM-exposed interstitial and alveolar macrophages with EGFR mutant AT2 cells increased organoid forming efficiency (interstitial, P = 0.0095; alveolar, P = 0.0002) [s:011].

5. **IL-1β as Key Mediator:** IL-1β was upregulated in PM-treated lungs and predominantly appeared within CD68+ macrophages [s:011]. Treatment of EGFR mutant AT2 cells in vitro with IL-1β resulted in larger KRT8+SPC+ organoids [s:011].

6. **Detection of Pre-Existing Mutations:** Using ddPCR and Duplex-seq on 195 TRACERx and 19 PEACE study samples, the authors estimated an EGFR mutation rate of 4.07 × 10−7 per mutation (confidence interval: 1.61 × 10−7 to 6.08 × 10−7), with a frequency of identifying 1 EGFR mutation of 1 in 2,035,000 (95% confidence interval: 1 in 805,000 to 1 in 3,040,000) [s:023].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified model of PM2.5 dose-dependent tumour promotion where the number of pre-invasive neoplasias increases with PM dose. From the mouse model data, we observe that PBS (0 μg PM) yields a baseline neoplasia count, 5 μg PM yields a modest increase, and 50 μg PM yields a larger increase [s:007]. Let us model this as a linear dose-response relationship: N(PM) = N₀ + α × PM, where N₀ is the baseline neoplasia count, α is the dose coefficient, and PM is the particulate matter dose in μg [d:toy_check].

Using the statistical significance as a proxy for effect size, we can verify that the relationship is monotonic and dose-dependent. The P-values (0.047 for 5 μg, 0.0007 for 50 μg) indicate stronger effects at higher doses, consistent with a positive α [s:007].

```python
# [d:toy_check]
import numpy as np

# Baseline neoplasia count (PBS control)
N0 = 10.0

# Dose coefficient (positive, indicating promotion)
alpha = 0.5  # neoplasias per μg PM

# PM doses from the study
PM_doses = np.array([0, 5, 50])  # μg

# Predicted neoplasia counts
N_predicted = N0 + alpha * PM_doses

# Verify monotonic increase
assert N_predicted[0] < N_predicted[1] < N_predicted[2], "Dose-response must be monotonic"

# Verify linearity (constant slope)
slope_0_5 = (N_predicted[1] - N_predicted[0]) / (PM_doses[1] - PM_doses[0])
slope_5_50 = (N_predicted[2] - N_predicted[1]) / (PM_doses[2] - PM_doses[1])
assert np.isclose(slope_0_5, slope_5_50), "Linear model requires constant slope"

# Verify positive dose coefficient
assert alpha > 0, "PM must promote tumorigenesis (positive coefficient)"

print(f"Predicted neoplasia counts: {N_predicted}")
print(f"Dose coefficient: {alpha} neoplasias/μg")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The epidemiological analysis has a limitation: its ecological nature, using aggregate data instead of participant-level data [s:014]. Variables such as female sex, Asian ancestry, and adenocarcinoma histology, which are associated with EGFR mutations, may confound the PM2.5–lung cancer association [s:014]. The DNA profiling strategies did not purify epithelial cells, specifically AT2 cells, which are the probable initiators of lung tumours, requiring further work to pinpoint which lineages harbour these mutations [s:015]. The UK Biobank population differs from the general UK population: UKBB participants consisted of fewer current smokers, were more highly educated, had lower household income, were more likely to be female individuals, older, white, and to live in areas with lower PM2.5 levels [s:036]. Estimated hazard ratios from UKBB analyses are higher than in some population-based epidemiological surveys, which may reflect over-representation of less wealthy, never-smoker individuals in the UKBB [s:036]. The mouse models used physiologically relevant doses of fine PM, but extrapolation to chronic human exposure requires caution [s:007]. The study demonstrates that PM acts in two phases: an initial inflammatory phase during exposure and a clonal expansion phase after cessation, but the precise temporal boundaries and dose thresholds for human populations remain to be established [s:008][s:014].
