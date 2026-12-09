---
schema_version: '2.1'
id: PMC-6590673
kind: solved_problem
title: Thrombectomy for Stroke at 6 to 16 Hours with Selection by Perfusion Imaging
year: 2018
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: faa6d1cb41772af0bbf631a5fb2d9d6b0ef427ecdf78959cb21cdbea20579687
one_sentence_insight: Perfusion-imaging selection of late-window stroke patients by
  penumbra-to-core ratio enables safe thrombectomy up to 16 hours after onset.
the_trick: Instead of extending the time window by brute force, the trial used quantitative
  perfusion imaging to identify patients whose brains still contained a large salvageable
  penumbra relative to a small already-infarcted core. Three imaging gates—core under
  70 ml, ischemic-to-core ratio at least 1.8, and penumbra at least 15 ml—filtered
  the heterogeneous late-window population into a subgroup where reperfusion could
  actually rescue tissue rather than reperfuse dead brain.
counterfactual: Without perfusion-based selection, many late-window patients would
  have had already infarcted tissue with little salvageable brain, making thrombectomy
  futile or harmful. The trial would have diluted its signal across patients who could
  not benefit, likely failing to demonstrate efficacy.
enabling_conditions:
- RAPID software quantifying ischemic core and penumbra volumes from CT perfusion
  or MRI diffusion-perfusion scans
- Proximal large-vessel occlusion (ICA or M1 MCA) confirmed on CTA or MRA
- Three quantitative imaging gates (core < 70 ml, ischemic-to-core ratio >= 1.8, penumbra
  >= 15 ml)
- Open-label randomized design with blinded outcome assessment at 90 days
- Femoral puncture required within 90 minutes of qualifying imaging to limit delay
problem_structure:
  objects: Patients with acute ischemic stroke due to proximal large-vessel occlusion,
    characterized by three scalar imaging volumes (core, hypoperfused tissue, penumbra)
    and a time-since-last-known-well variable.
  unknown: Whether adding endovascular thrombectomy to standard medical therapy shifts
    the 90-day modified Rankin scale distribution toward functional independence compared
    to medical therapy alone.
  constraints: Hard imaging gates (core < 70 ml, ratio >= 1.8, penumbra >= 15 ml)
    define the eligible population; time window is 6 to 16 hours; occlusion must be
    proximal ICA or M1 MCA; intraarterial t-PA is prohibited by protocol.
  objective: Demonstrate a statistically significant favorable shift in the ordinal
    modified Rankin scale at day 90, with functional independence (mRS 0-2) as the
    primary binary endpoint.
  regime: Late reperfusion window (6-16 hours) with moderate sample size (N=182),
    stopped early for efficacy; results apply only to the perfusion-selected subgroup,
    not to unselected late-window patients.
  invariants: The penumbra-to-core ratio is invariant under the selection procedure—it
    is the defining gate, not a post-hoc metric; the 90-day blinded mRS assessment
    is invariant to treatment assignment; the occlusion anatomy (proximal LVO) is
    a fixed structural precondition.
failed_attempts:
- approach: Extending the thrombectomy time window beyond 6-8 hours without perfusion-imaging
    selection
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Earlier thrombectomy trials suggested limited favorable outcomes
    when reperfusion began later than 7 or 8 hours because unselected late-window
    patients included many whose ischemic tissue had already infarcted, making the
    treatment effect indistinguishable from natural history.
  span: s:026
- approach: Applying DAWN-style clinical-clinical mismatch criteria to the broader
    late-window population
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: DAWN selection criteria were too narrow to capture the full late-window
    population; about 40% of DEFUSE 3 patients would not have met DAWN criteria, meaning
    a purely clinical-mismatch approach would have excluded many patients who could
    still benefit from perfusion-guided selection.
  span: s:029
- approach: Relying on high intravenous t-PA rates in the medical-therapy control
    arm as in earlier early-window trials
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Earlier early-window trials had intravenous t-PA given to 87% of
    medical-therapy patients, but in DEFUSE 3 only about 10% of patients in each arm
    received t-PA, so the control-arm baseline shifted and the incremental benefit
    of thrombectomy had to be demonstrated against a much cleaner medical-therapy-only
    comparator.
  span: s:028
operator_interface:
  requires:
  - A continuous quantitative biomarker measurable in vivo that partitions a heterogeneous
    population into salvageable and non-salvageable sub-regions
  - A fixed temporal or spatial exclusion boundary that currently prevents intervention
    on a subset of cases
  - A validated computational pipeline to derive the quantitative biomarker from raw
    sensor or imaging data
  produces:
  - A stratified eligibility criterion that converts a blanket temporal exclusion
    into a quantitative inclusion gate, expanding the treatable population without
    degrading per-patient outcome
  - A randomized controlled comparison demonstrating efficacy of the expanded-window
    intervention relative to standard care
  conflicts_with:
  - When the quantitative biomarker cannot be reliably computed within the operational
    time window, the selection gate becomes infeasible
  - When the target population has near-uniform biomarker values (no heterogeneity),
    the selection gate provides no enrichment and the intervention reverts to unselected
    application
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: quantitative_biomarker_gate_for_temporal_window_expansion
  abstract_form: 'Replace a fixed temporal exclusion boundary with a quantitative
    biomarker-based eligibility gate that partitions a heterogeneous population into
    a salvageable subgroup, then apply the intervention selectively to that subgroup
    under randomized comparison.

    '
  before_state: 'A heterogeneous population is subject to a blanket exclusion rule
    based solely on elapsed time or position, preventing intervention on all cases
    beyond a fixed boundary regardless of individual state.

    '
  obstacle: 'The fixed boundary treats all post-boundary cases as uniformly non-benefiting,
    but the population is in fact heterogeneous: a computable biomarker reveals that
    a substantial subgroup retains actionable structure (salvageable tissue) that
    the blanket rule discards.

    '
  transformation: 'Define a multi-criterion quantitative eligibility gate from the
    biomarker (e.g., ratio of affected-to-already-lost quantity >= threshold, affected
    quantity < upper bound, affected quantity >= lower bound), apply the gate to select
    a salvageable subgroup from the post-boundary population, and deliver the intervention
    to that subgroup under randomized controlled comparison against standard care.

    '
  invariant_exploited: 'The biomarker preserves a monotone relationship between its
    quantitative value and the probability of benefit from intervention, so that a
    threshold on the biomarker reliably separates responders from non-responders even
    when the temporal boundary cannot.

    '
  cost_paid: 'Requires rapid acquisition and computational processing of the biomarker
    within the operational window; introduces a multi-parameter eligibility gate that
    narrows the eligible population and may exclude borderline cases; trial is open-label
    (blinding limited to outcome assessors), risking performance and ascertainment
    bias.

    '
  preconditions:
  - A validated computational pipeline exists to derive the quantitative biomarker
    from raw in-vivo or in-situ measurements within the operational time window
  - The biomarker exhibits sufficient inter-individual variance to meaningfully partition
    the post-boundary population
  - The intervention remains feasible and safe when applied to the selected subgroup
    at the later time point
  failure_modes:
  - Biomarker computation is unavailable or unreliable within the operational window,
    collapsing the gate back to the original blanket exclusion
  - The biomarker threshold is miscalibrated, admitting non-salvageable cases (false-positive
    gate) or excluding salvageable cases (false-negative gate)
  - The intervention's benefit is contingent on the early-window context (e.g., co-administered
    therapy available only early), so late application to the selected subgroup yields
    no improvement or harm
  - The eligible population under the gate is too small to power a definitive trial,
    leaving efficacy unresolved
sources:
- id: PMC-6590673
  title: Thrombectomy for Stroke at 6 to 16 Hours with Selection by Perfusion Imaging
  url: https://doi.org/10.1056/nejmoa1713973
solves:
- P-thrombectomy-for-stroke-at-6-to-16-hours-with-selection-
uses:
- randomized-controlled-parallel-arm-assignment
- perfusion-imaging-based-tissue-viability-stratification
breaks_obstacle:
- temporal-window-exclusion-by-fixed-cutoff
depends_on: []
combines_with:
- PMC-4356534
provenance:
  memory_snapshot_sha: 00090290309b
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 57.34
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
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
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Endovascular thrombectomy 6 to 16 hours after last known well, combined with standard medical therapy, produced better 90-day functional outcomes than medical therapy alone in patients with large-vessel occlusion and salvageable ischemic tissue identified by perfusion imaging [s:004]. [s:031]
- **The Trick:** The key trick was not simply treating later, but selecting later patients whose perfusion imaging showed a large penumbra relative to a small ischemic core, with eligibility requiring core volume under 70 ml, ischemic-to-core ratio of 1.8 or more, and penumbra volume of 15 ml or more [s:009]. [s:025]
- **Counterfactual:** Without perfusion-based selection, many late-window patients might have had already infarcted tissue and little salvageable brain, whereas the trial enriched for patients with ischemic but not yet infarcted tissue [s:002]. [s:026]

## 1. What Was the Problem?

Thrombectomy was recommended for eligible acute ischemic stroke patients treated within 6 hours after symptom onset, leaving a major clinical question about whether selected patients could benefit later [s:001]. [s:005] The DEFUSE 3 trial tested whether patients 6 to 16 hours after last known well, who still had remaining ischemic brain tissue not yet infarcted, would have better functional outcomes with endovascular therapy plus standard medical therapy than with standard medical therapy alone [s:002]. [s:006] Eligibility required proximal middle-cerebral-artery or internal-carotid-artery occlusion, initial infarct size under 70 ml, and an ischemic-tissue-to-infarct-volume ratio of 1.8 or more [s:002]. [s:009] The primary outcome was the modified Rankin scale at day 90, with higher scores indicating greater disability [s:002]. [s:013]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was time-window selection rather than lack of a mechanical device, because earlier thrombectomy trials suggested limited favorable outcomes when reperfusion began later than 7 or 8 hours after stroke onset [s:026]. [s:027] A major difference in DEFUSE 3 was that only patients with perfusion-imaging evidence of a potentially salvageable penumbral region were included [s:026]. [s:009] The trial also enrolled a broader population than DAWN, because about 40% of DEFUSE 3 patients would not have met DAWN selection criteria [s:029]. [s:029] Another bottleneck was the medical-control context, since earlier early-window trials had intravenous t-PA given to 87% of medical-therapy patients, while only 10 of 92 endovascular-therapy patients and 8 of 90 medical-therapy patients received intravenous t-PA in DEFUSE 3 [s:028]. [s:038]

## 3. What Solution Worked

The working solution was endovascular thrombectomy plus standard medical therapy for carefully selected patients 6 to 16 hours after last known well [s:004]. [s:031] The trial randomized 182 patients at 38 U.S. centers, with 92 assigned to endovascular therapy plus medical therapy and 90 to medical therapy alone [s:003]. [s:018] Endovascular therapy plus medical therapy produced a favorable shift in the modified Rankin scale distribution at 90 days, with an odds ratio of 2.77 and P<0.001 [s:003]. [s:019] Functional independence occurred in 45% of the endovascular-therapy group and 17% of the medical-therapy group, with a risk ratio of 2.67 and P<0.001 [s:019]. [s:040] Mortality at 90 days was 14% in the endovascular-therapy group and 26% in the medical-therapy group, with P = 0.05 [s:003]. [s:020]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Patients were enrolled between 6 and 16 hours after last known well, including patients who awakened with stroke symptoms, and qualifying perfusion imaging had to be performed at the treating hospital [s:008]. [s:009]
2. RAPID software estimated ischemic core and penumbra from CT perfusion or MRI diffusion and perfusion scans, with penumbra defined by delayed tracer arrival exceeding 6 seconds [s:009]. [s:038]
3. Eligibility required occlusion of the cervical or intracranial internal carotid artery or proximal middle cerebral artery on CTA or MRA, core volume under 70 ml, ischemic-to-core ratio of 1.8 or more, and penumbra volume of 15 ml or more [s:009]. [s:002]
4. Randomization was 1:1 and stratified by age, core infarct volume, time from symptom onset to enrollment, baseline NIHSS score, and trial site [s:010]. [s:018]
5. The endovascular procedure used any FDA-approved thrombectomy device, and femoral puncture was required within 90 minutes after qualifying imaging [s:012]. [s:021]
6. Reperfusion and recanalization were much higher with endovascular therapy, with reperfusion greater than 90% in 79% versus 18% and complete recanalization in 78% versus 18% [s:023]. [s:040]
7. The clinical benefit appeared despite no significant between-group difference in symptomatic intracranial hemorrhage, which occurred in 7% and 4% of patients, respectively [s:003]. [s:020]

## 5. Concrete Walkthrough / Core Equation

A tiny deterministic example uses the trial’s eligibility inequality: ischemic-tissue volume divided by infarct volume must be at least 1.8 [s:009]. [d:toy_check] For a toy patient with 23 ml core and 128 ml hypoperfused tissue, the ratio is 128/23, which is about 5.565217391304348 and passes the threshold [s:032]. [d:toy_check] The same patient’s core is under 70 ml, and the hypoperfused tissue is far above 15 ml, so the toy profile satisfies the three stated imaging gates [s:009]. [d:toy_check] The check below verifies only the exact ratio inequality, not a clinical simulation or stochastic model [d:toy_check]

```python
# [d:toy_check]
import numpy as np

core_ml = np.float64(23.0)
hypoperfused_ml = np.float64(128.0)
ratio_threshold = np.float64(1.8)
core_limit_ml = np.float64(70.0)
penumbra_floor_ml = np.float64(15.0)

ratio = hypoperfused_ml / core_ml
eligible_ratio = ratio >= ratio_threshold
eligible_core = core_ml < core_limit_ml
eligible_penumbra = hypoperfused_ml >= penumbra_floor_ml

assert np.isclose(ratio, np.float64(128.0) / np.float64(23.0))
assert eligible_ratio and eligible_core and eligible_penumbra
```

## 6. Verification & Where It Breaks

Verification came from a multicenter randomized open-label trial with blinded outcome assessment, conducted at 38 U.S. centers and stopped early for efficacy after 182 patients were randomized [s:002]. [s:003] [s:018] The primary outcome was assessed at day 90 by certified raters unaware of trial-group assignments, and functional independence was defined as a modified Rankin score of 0 to 2 [s:013]. [s:015] The trial was halted after the prespecified efficacy boundary P<0.0025 was exceeded, and adjusted ordinal-regression analysis gave an odds ratio of 3.36 with 95% CI 1.96 to 5.77 [s:017]. [s:019] It breaks outside the studied population, because eligibility required proximal large-vessel occlusion, core under 70 ml, ischemic-to-core ratio of 1.8 or more, and penumbra of 15 ml or more [s:002]. [s:009] It also does not support intraarterial t-PA, because the protocol did not allow intraarterial t-PA, and protocol violations included two patients who received it [s:012]. [s:022]
