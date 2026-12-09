---
schema_version: '2.1'
id: W4291016468
kind: solved_problem
title: 'Management of Helicobacter pylori infection: the Maastricht VI/Florence consensus report'
year: 2022
streams:
- medicine
solved_by: Human
epistemic_status: clinical_consensus
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2122ebbcd1f62d5a41a92685cbf7517ac20b280bc64d2042196742ae052fa222
one_sentence_insight: A stratified treatment algorithm routing H. pylori patients by local antibiotic
  resistance patterns, allergy status, and clinical indication achieves high cumulative eradication rates
  where any single universal regimen fails.
the_trick: 'Instead of betting on one regimen, the consensus builds a decision tree that selects bismuth
  quadruple, concomitant, or fluoroquinolone-based therapy based on local clarithromycin resistance rates,
  penicillin allergy, and prior treatment failures. Layered rescue strategies compound success: even when
  each individual line falls below 90%, sequential application yields 98% cumulative eradication.'
counterfactual: Without stratification, clinicians default to clarithromycin triple therapy in high-resistance
  regions where it is ineffective, leaving infection unchecked and allowing gastric atrophy to progress
  toward neoplasia. Patients with penicillin allergies or multiple prior failures receive no rational
  routing and face persistently low cure rates.
enabling_conditions:
- Local antibiotic resistance epidemiology (clarithromycin, metronidazole, levofloxacin) is measurable
  or estimable at population level
- Structured Delphi consensus with 80%+ agreement threshold provides evidence-graded recommendations across
  diverse geographic settings
- Multiple mechanistically distinct regimens (bismuth quadruple, concomitant, fluoroquinolone-based, high-dose
  dual) exist as fallback layers
- Validated post-treatment confirmation tests (urea breath test, stool antigen) with defined washout periods
  distinguish true eradication from transient clearance
- Endoscopic resection protocols for early gastric cancer create a mandatory eradication checkpoint that
  prevents metachronous cancer
problem_structure:
  objects: H. pylori bacterial strains characterized by resistance profiles (clarithromycin, metronidazole,
    levofloxacin, dual-resistant); patient states defined by allergy status, prior treatment history,
    and clinical indication (dyspepsia, post-resection cancer prevention, extragastric manifestations);
    treatment regimens as ordered drug combinations with specified durations.
  unknown: The optimal mapping from (resistance context × patient history × clinical indication) to a
    treatment regimen and duration that maximizes eradication probability while minimizing unnecessary
    endoscopy and antibiotic misuse.
  constraints: Clarithromycin resistance is all-or-none with no partial efficacy; susceptibility testing
    requires culture that is slow and labour-intensive; commercial molecular kits cover only clarithromycin
    and levofloxacin; concomitant therapy drops to 79% against dual-resistant strains; IgG serology cannot
    distinguish active from prior infection; PPIs must be withheld 14 days before confirmation testing.
  objective: Maximize first-line and cumulative eradication rates above 90% across heterogeneous resistance
    landscapes while reducing metachronous gastric cancer incidence after endoscopic resection.
  regime: Real-world population-level deployment across regions with clarithromycin resistance spanning
    from low (<15%) to high (>25%), with intermediate-to-high gastric cancer incidence driving test-and-treat
    integration.
  invariants: H. pylori always causes gastritis regardless of treatment outcome; eradication is necessary
    but not always sufficient to reverse intestinal metaplasia; gastric atrophy reversal is achievable
    but metaplasia reversal is gradual and limited to the lesser curvature of the corpus; hereditary diffuse
    gastric cancer (CDH1 carriers) progresses irrespective of H. pylori status.
failed_attempts:
- approach: Empirical clarithromycin triple therapy as universal first-line
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: 'Clarithromycin resistance is all-or-none: when present, the drug has zero efficacy,
    yet resistance rates rose steadily over four decades, making empirical triple therapy unreliable in
    high-resistance regions without any gradation or partial benefit.'
  span: s:009
- approach: Routine susceptibility-guided therapy selection via culture-based testing
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Culture-based susceptibility testing is time-consuming and labour-intensive, and meta-analyses
    showed no significant difference between susceptibility-guided versus empirical therapies even after
    two or more failed treatments, undermining the rationale for routine tailored testing.
  span: s:017
- approach: Concomitant (non-bismuth quadruple) therapy as universal first-line
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Concomitant therapy achieves only 79% success against dual-resistant strains (clarithromycin
    plus metronidazole), falling below the 90% threshold considered clinically adequate, making it unsuitable
    as a blanket first-line in high dual-resistance areas.
  span: s:014
- approach: Extended-duration PPI-amoxicillin-metronidazole triple therapy (7, 10, or 14 days)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Varying duration from 7 to 14 days yielded modified intention-to-treat eradication rates
    of 80.8%, 85.7%, and 80% respectively, never reaching the 90% adequacy threshold, demonstrating that
    duration alone cannot overcome the fundamental efficacy ceiling of this regimen.
  span: s:016
- approach: Molecular resistance prediction via commercial PCR or whole-genome sequencing kits
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Commercial molecular diagnostic kits remain limited to detecting clarithromycin and levofloxacin
    resistance mutations only, leaving metronidazole and other antibiotic resistance profiles undetected
    and insufficient for comprehensive regimen selection.
  span: s:017
operator_interface:
  requires:
  - A heterogeneous evidence base with conflicting or competing solution strategies
  - A measurable resistance or failure-rate gradient that varies across subpopulations or contexts
  - A binary or graded risk marker (e.g., cancer risk) that mandates intervention upon detection
  produces:
  - A context-stratified decision algorithm routing inputs to one of several validated solution branches
  - A cumulative success guarantee via sequential rescue cascade exceeding any single-branch rate
  - A mandatory-intervention trigger tied to a confirmed risk marker
  conflicts_with:
  - Contexts where all solution branches fail (multi-drug resistance beyond all tested regimens)
  - Subpopulations where the target pathology is independent of the treated condition (e.g., hereditary
    form)
  - Settings where the diagnostic test cannot distinguish active from resolved state
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A heterogeneous evidence base with competing solution strategies is reduced to a

    context-stratified decision algorithm that routes each input to one of several

    validated solution branches based on measurable local failure rates, patient-specific

    constraints, and a mandatory-intervention trigger tied to a confirmed risk marker.

    '
  before_state: 'A fragmented landscape of competing solution strategies with no principled routing

    criterion; each strategy has context-dependent efficacy that degrades as a measurable

    resistance or failure parameter increases, and no unified framework exists to select

    among them.

    '
  obstacle: 'Rising resistance or failure rates across subpopulations render any single empirical

    strategy sub-threshold; susceptibility testing is costly and its guided advantage over

    empirical routing is unproven; competing protocols lack a common decision interface.

    '
  transformation: '(1) Stratify the input space by local resistance/failure rates, patient-specific

    constraints (e.g., allergy history, prior failures), and clinical indication severity.

    (2) Map each stratum to a preferred solution branch with a validated efficacy threshold.

    (3) Chain branches as a sequential rescue cascade so cumulative success = 1 − ∏(1 − pᵢ)

    exceeds any individual branch rate.

    (4) Attach a mandatory-intervention trigger to a confirmed binary risk marker,

    overriding discretionary routing.

    '
  invariant_exploited: 'Multiplicative independence of sequential rescue success probabilities: cumulative

    eradication P = 1 − (1 − p₁)(1 − p₂) guarantees that layered branches exceed any

    single-branch ceiling, even when each branch individually falls short of the target

    threshold.

    '
  cost_paid: 'Consensus-level evidence (Delphi voting) rather than individual RCT proof for each

    routing branch; requires local epidemiological calibration of resistance rates to

    select the correct first-line branch; sequential rescue adds treatment duration,

    cumulative side-effect exposure, and risk of compounding resistance to rescue agents.

    '
  preconditions:
  - Measurable or estimable local resistance/failure rates to stratify the input space
  - At least two solution branches with complementary efficacy profiles across strata
  - A confirmable binary risk marker that justifies mandatory intervention
  - A diagnostic test that distinguishes active from resolved state for post-treatment verification
  failure_modes:
  - All available branches fail simultaneously (pan-resistance or multi-drug resistance beyond all tested
    regimens)
  - The target pathology is independent of the treated condition in a subpopulation (e.g., hereditary
    form where 75% of cases occur without the target pathogen)
  - Susceptibility-guided routing shows no significant advantage over empirical routing, negating the
    cost of testing
  - Cumulative rescue cascade degrades because each successive branch faces cross-resistance induced by
    prior branches
sources:
- id: W4291016468
  title: 'Management of Helicobacter pylori infection: the Maastricht VI/Florence consensus report'
  url: https://doi.org/10.1136/gutjnl-2022-327745
solves:
- P-management-of-helicobacter-pylori-infection-the-maastric
uses:
- resistance-stratified-regimen-routing
- sequential-rescue-cascade
- mandatory-intervention-upon-risk-marker
breaks_obstacle:
- empirical-regimen-failure-under-rising-resistance
- fragmented-competing-protocol-landscape
depends_on: []
combines_with:
- W3016555942
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 57.45
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The Maastricht VI/Florence consensus report resolves the fragmented landscape of *H. pylori* management by establishing that eradication is mandatory for reducing metachronous gastric cancer risk after endoscopic resection, that test-and-treat is the optimal strategy for uninvestigated dyspepsia in low-prevalence areas, and that bismuth quadruple therapy for 14 days is the preferred empirical first-line regimen when clarithromycin resistance is high [s:003][s:005][s:004].
- **The Trick:** Rather than relying on a single universal regimen, the consensus stratifies treatment by local antibiotic resistance patterns, patient history (prior failures, penicillin allergy), and clinical indication (dyspepsia versus cancer prevention), using a decision algorithm that routes patients to bismuth quadruple, concomitant, or levofloxacin-based regimens based on susceptibility data or empirical local efficacy rates [s:013][s:014].
- **Counterfactual:** Without this stratified algorithm, clinicians would default to clarithromycin triple therapy in regions where resistance renders it ineffective, leading to persistent infection, unchecked progression of gastric atrophy toward neoplasia, and missed opportunities to reverse mucosal damage through timely eradication [s:021][s:012].

## 1. What Was the Problem?
*H. pylori* infection always causes gastritis and is an infectious disease, yet clinical management was fragmented across competing regimens, uncertain durations, and conflicting resistance patterns [s:003]. The bacterium is associated with increased, decreased, or unchanged gastric acid secretion depending on the anatomical distribution of gastritis, making blanket acid-suppression strategies unreliable [s:003]. Eradication is superior to placebo or acid suppression for long-term dyspepsia relief, but the magnitude of benefit is small, requiring careful patient selection [s:003]. The core bottleneck was rising antibiotic resistance—particularly to clarithromycin and metronidazole—which steadily increased over four decades and undermined empirical first-line therapies [s:009]. Additionally, the relationship between *H. pylori* and extragastric manifestations (iron deficiency anaemia, immune thrombocytopenic purpura, vitamin B12 deficiency) required evidence-based confirmation before recommending eradication for these indications [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Clarithromycin resistance is all-or-none: if present, clarithromycin has no role in eradication, yet susceptibility testing requires culture that is time-consuming and labour-intensive [s:012][s:009]. Molecular methods (real-time PCR, whole-genome sequencing, digital PCR) can detect resistance mutations but commercial kits remain limited to clarithromycin and levofloxacin [s:009][s:017]. Meta-analyses showed no significant difference between susceptibility-guided versus empirical therapies, even after two or more failed treatments, undermining the rationale for routine tailored testing [s:017]. Concomitant therapy achieves only 79% success against dual-resistant strains (clarithromycin plus metronidazole), falling below the 90% threshold considered clinically adequate [s:014]. Treatment duration itself was a confounder: 7-day, 10-day, and 14-day PPI-amoxicillin-metronidazole triple therapy achieved 80.8%, 85.7%, and 80% modified intention-to-treat eradication rates respectively, never reaching ≥90% [s:016]. Prior consensus reports lacked the granular resistance stratification needed for real-world deployment across diverse geographic settings.

## 3. What Solution Worked
The Maastricht VI/Florence consensus established a tiered empirical algorithm: bismuth quadruple therapy (PPI, bismuth, tetracycline, metronidazole) for 14 days is first-line in areas of high dual resistance; concomitant therapy (PPI, amoxicillin, clarithromycin, nitroimidazole) is preferred where clarithromycin resistance is low due to proven reproducible effectiveness and less complexity than sequential or hybrid alternatives [s:004][s:013]. For penicillin-allergic patients, bismuth quadruple therapy is the preferred first-line regimen, especially in high-resistance areas [s:019]. After failure of non-bismuth quadruple therapy, bismuth quadruple or fluoroquinolone-containing quadruple (or triple) therapy is recommended, with high-dose PPI-amoxicillin dual therapy as an alternative [s:018]. High-dose PPI twice daily increases triple therapy efficacy, though its benefit for quadruple therapies remains unclear [s:004]. Population-based test-and-treat programmes should be integrated into healthcare priorities in regions with intermediate to high gastric cancer incidence [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Diagnosis first:** Test-and-treat is appropriate for uninvestigated dyspepsia; endoscopy is unnecessary in low-prevalence areas, but required for dyspeptic patients older than 50 (range 45–55) years [s:003][s:008].
2. **Confirm eradication:** Urea breath test, stool antigen test, or IgG serology confirm active infection; IgG cannot distinguish active from prior infection and is unsuitable for post-treatment verification [s:008].
3. **Washout period:** No antibiotics or bismuth for 4–6 weeks post-treatment; PPIs stopped 14 days before testing to avoid false negatives from bacterial "clearance" versus true "eradication" [s:010].
4. **Select regimen by resistance context:** In low clarithromycin-resistance areas, bismuth quadruple or clarithromycin triple therapy may be first-line if proven locally effective; in high-resistance areas, bismuth quadruple is preferred [s:004][s:013].
5. **Duration matters:** 14 days is the recommended duration for both non-bismuth quadruple (concomitant) and PPI-clarithromycin triple therapy [s:004].
6. **Manage failures systematically:** After non-bismuth quadruple failure, switch to bismuth quadruple or fluoroquinolone-based rescue; rifabutin-based regimens are effective but carry risk of bone marrow suppression [s:018][s:014].
7. **Eradication prevents cancer progression:** Eradication reduces gastric atrophy and may partially reverse intestinal metaplasia, halting progression from chronic atrophic gastritis to neoplastic lesions in a subset of patients [s:021].
8. **Mandatory post-resection eradication:** Eradication is mandatory to reduce metachronous gastric cancer risk after curative endoscopic resection or subtotal resection of early gastric cancer [s:005].

## 5. Concrete Walkthrough / Core Equation
Consider a toy model of sequential first-line and second-line eradication success rates. Suppose first-line bismuth quadruple therapy achieves an eradication rate of 90% [d:toy_check]. Among the 10% who fail, second-line fluoroquinolone-containing therapy achieves 80% success [d:toy_check]. The cumulative eradication probability after two sequential lines is: P(total) = 1 − (1 − p₁)(1 − p₂) = 1 − (0.10)(0.20) = 0.98, meaning 98% cumulative success [d:toy_check]. This mirrors the consensus logic that layered rescue strategies can achieve high overall cure rates even when individual regimens fall short of 90% in isolation [s:018][s:014].

```python
# [d:toy_check]
import numpy as np

# First-line eradication probability (bismuth quadruple, 14 days)
p1 = 0.90

# Second-line eradication probability (fluoroquinolone rescue)
p2 = 0.80

# Cumulative eradication after two sequential lines
cumulative = 1 - (1 - p1) * (1 - p2)

# Verify the algebraic identity: cumulative = p1 + p2*(1-p1)
assert np.isclose(cumulative, p1 + p2 * (1 - p1)), "Identity failed"
assert np.isclose(cumulative, 0.98), "Expected 98% cumulative eradication"
print(f"Cumulative eradication rate: {cumulative:.2%}")
```

## 6. Verification & Where It Breaks
The consensus achieved 80%+ agreement across all statements through structured Delphi voting with evidence-based discussions [s:002]. Key evidence anchors include meta-analyses confirming eradication benefits for iron deficiency anaemia (especially in children) and immune thrombocytopenic purpura (especially in adults) [s:007]. Eradication reverses gastric atrophy but intestinal metaplasia reversal is gradual and limited, observed only at the lesser curvature of the corpus after 6 years [s:021]. The approach breaks down in several scenarios: (1) hereditary diffuse gastric cancer (CDH1 carriers) where cancer develops irrespective of *H. pylori*—in one series, 75% of cancers occurred without *H. pylori* infection [s:020]; (2) dual-resistant strains where concomitant therapy drops to 79% success [s:014]; (3) patients who fail two or more therapies where tailored versus empirical therapy shows no significant difference and mean third-line eradication is only 72% [s:017]; and (4) molecular biomarkers cannot yet reliably predict non-hereditary gastric cancer risk [s:011]. Population-based test-and-treat programmes must be tailored to regional requirements including screening tool selection, eradication regimen choice, and surveillance protocols [s:005].
