---
schema_version: '2.1'
id: PMC-9844513
kind: solved_problem
title: Relatlimab and Nivolumab versus Nivolumab in Untreated Advanced Melanoma
year: 2022
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 69e4489df1de008f28ec981ca74980674d5611865fda8f36a1fda5434b08e3e4
one_sentence_insight: Adding relatlimab, a LAG-3–blocking antibody, to nivolumab doubled median progression-free
  survival from 4.6 to 10.1 months in untreated advanced melanoma.
the_trick: LAG-3 and PD-1 are distinct inhibitory checkpoints frequently co-expressed on tumor-infiltrating
  lymphocytes; blocking both simultaneously prevents either receptor from independently suppressing T-cell
  effector function, restoring a more complete anti-tumor immune response than PD-1 blockade alone. The
  fixed-dose combination is delivered in a single 60-minute IV infusion every 4 weeks, making the dual
  blockade clinically practical.
counterfactual: Without LAG-3 blockade, patients remained on PD-1 monotherapy with a median PFS of only
  4.6 months and a 12-month PFS rate of 36.0%, leaving a substantial unmet need despite checkpoint inhibitors
  having already transformed melanoma treatment. The LAG-3 pathway continues to suppress T-cell proliferation
  and effector function even when PD-1 is blocked.
enabling_conditions:
- LAG-3 and PD-1 are biologically distinct inhibitory receptors with independent suppressive signaling,
  so blocking both yields additive rather than redundant benefit.
- Relatlimab is a first-in-class human IgG4 antibody with validated LAG-3 binding that reverses negative
  regulation of T-cell proliferation and effector function.
- The trial design stratified randomization by LAG-3 expression, PD-L1 expression, BRAF mutation status,
  and metastasis stage, ensuring balanced comparison across prognostic subgroups.
- A prespecified interim analysis after phase 2 confirmed a hazard ratio threshold of ≤ 0.8, providing
  a rigorous gate before phase 3 enrollment.
- Fixed-dose combination administration in a single 60-minute IV infusion every 4 weeks simplified delivery
  and reduced preparation complexity.
problem_structure:
  objects: Tumor-infiltrating lymphocytes bearing co-expressed inhibitory checkpoint receptors (PD-1,
    LAG-3); metastatic or unresectable stage III/IV melanoma tumor cells; the tumor microenvironment where
    checkpoint-mediated T-cell exhaustion operates.
  unknown: The causal effect of adding LAG-3 blockade to PD-1 blockade on progression-free survival in
    previously untreated advanced melanoma, quantified as a hazard ratio with 95% confidence interval.
  constraints: Patients must have previously untreated metastatic or unresectable stage III/IV melanoma;
    randomization is 1:1 double-blind; primary endpoint is PFS by blinded independent central review;
    stratification by LAG-3 status, AJCC stage, and BRAF status; prespecified interim alpha penalty of
    0.001.
  objective: Demonstrate a statistically significant and clinically meaningful progression-free survival
    advantage for relatlimab plus nivolumab versus nivolumab alone, with a manageable safety profile.
  regime: Phase 2–3 randomized controlled trial with 714 patients across 111 sites in six regions; final
    analysis at 391 progression events; median follow-up sufficient for PFS but not yet mature for overall
    survival.
  invariants: LAG-3 and PD-1 are distinct molecular targets with non-overlapping signaling; the combination
    does not introduce new safety signals beyond known immune-mediated adverse events; health-related
    quality of life scores remain stable and do not exceed minimal clinically important differences.
failed_attempts:
- approach: PD-1 inhibitor monotherapy (nivolumab alone) as standard of care for previously untreated
    advanced melanoma
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: PD-1 blockade alone left the LAG-3 pathway intact, allowing continued suppression of
    T-cell proliferation and effector function, resulting in a median PFS of only 4.6 months and a 12-month
    PFS rate of 36.0%.
  span: s:005
- approach: CTLA-4/PD-1 dual blockade (CheckMate 067 regimen)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: CTLA-4/PD-1 dual blockade carried significant toxicity that limited its benefit–risk
    profile, motivating the search for a different checkpoint combination with potentially better tolerability.
  span: s:030
- approach: Relatlimab plus nivolumab in PD-1-refractory melanoma (prior phase 1–2 trial)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The prior phase 1–2 trial showed antitumor activity but was conducted in patients who
    had relapsed after or were refractory to PD-1 inhibition, so the safety and activity of the combination
    in previously untreated patients remained untested and could not be identified from that population.
  span: s:009
operator_interface:
  requires:
  - A target system governed by at least two distinct, co-expressed inhibitory pathways that independently
    suppress the effector response
  - A validated single-pathway inhibitor already established as standard of care for the target system
  - A measurable primary endpoint with sufficient event rate to detect a hazard ratio difference between
    monotherapy and dual-pathway blockade
  - Randomization stratified by known prognostic and predictive covariates to ensure balanced subgroup
    comparison
  produces:
  - Statistically significant improvement in time-to-event endpoint (hazard ratio < 1) over single-pathway
    blockade, with sustained separation of survival curves
  - A manageable safety profile with a quantifiable increase in grade 3-4 adverse events relative to monotherapy,
    enabling benefit-risk calibration
  - Evidence that the second inhibitory pathway is a genuine independent contributor to effector suppression,
    not merely a correlative marker
  conflicts_with:
  - Populations where the second inhibitory pathway is not meaningfully expressed or co-expressed with
    the first, yielding no additive benefit
  - Subpopulations where the first pathway blockade already achieves near-maximal effector response (e.g.,
    high biomarker expression subgroup showing HR near 1)
  - Settings where the added toxicity of dual blockade outweighs the marginal efficacy gain (e.g., frail
    populations or those with pre-existing autoimmune conditions)
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Simultaneously blocking two distinct inhibitory receptors that independently suppress
    an effector system restores function more completely than blocking either receptor alone, exploiting
    the redundancy of parallel suppression pathways.

    '
  before_state: 'An effector system (e.g., immune response) is partially suppressed by a single inhibitory
    pathway; a targeted perturbation (monotherapy) blocks that one pathway, but a second co-expressed
    inhibitory pathway remains active and continues to suppress the effector, limiting the achievable
    response.

    '
  obstacle: 'Multiple co-expressed inhibitory pathways provide redundant suppression of the effector system;
    blocking only one pathway leaves the other intact, so the effector remains partially suppressed and
    the therapeutic benefit plateaus at a suboptimal level.

    '
  transformation: 'Apply a second targeted perturbation that blocks the remaining active inhibitory pathway,
    in parallel with the existing first-pathway blockade, thereby removing both sources of suppression
    simultaneously and restoring effector function beyond the monotherapy ceiling.

    '
  invariant_exploited: 'The two inhibitory pathways are functionally independent and non-redundant in
    their suppression mechanisms—each can independently dampen the effector—so their combined blockade
    is strictly more effective than either alone (additive or synergistic, not merely overlapping).

    '
  cost_paid: 'Increased toxicity burden: grade 3-4 adverse events nearly doubled (18.9% vs 9.7%), and
    rare severe events (e.g., myocarditis at 1.7% vs 0.6%) increased threefold; the hazard ratio of 0.75
    represents a 25% risk reduction, which is clinically meaningful but modest relative to the added toxicity
    cost.

    '
  preconditions:
  - Both inhibitory pathways must be expressed and functionally active in the target system simultaneously
  - A validated monotherapy targeting the first pathway must already exist as the standard of care, providing
    a clear comparator
  - The second pathway must be druggable with a safe and administrable targeted agent
  - The effector system must retain functional capacity to respond once both suppressive signals are removed
  failure_modes:
  - If the second pathway is not meaningfully expressed or co-expressed with the first in a given subpopulation,
    the dual blockade yields no additive benefit (HR approaches 1)
  - If the first pathway blockade already achieves near-maximal effector activation in a subgroup, the
    marginal gain from second-pathway blockade is negligible
  - If the combined toxicity exceeds the efficacy threshold for the target population, the net clinical
    benefit becomes negative
  - If overall survival does not improve despite PFS benefit, the dual blockade may delay progression
    without extending life
sources:
- id: PMC-9844513
  title: Relatlimab and Nivolumab versus Nivolumab in Untreated Advanced Melanoma
  url: https://doi.org/10.1056/nejmoa2109970
solves:
- P-relatlimab-and-nivolumab-versus-nivolumab-in-untreated-a
uses:
- dual_parallel_inhibitory_pathway_blockade
- randomized_double_blind_comparative_trial
- blinded_independent_central_review_endpoint
breaks_obstacle:
- single_checkpoint_blockade_incomplete_suppression
- t_cell_exhaustion_via_co_expressed_inhibitory_receptors
depends_on: []
combines_with:
- PMC-5705936
- PMC-5719487
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 58.42
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Adding relatlimab, a LAG-3–blocking antibody, to nivolumab (a PD-1–blocking antibody) doubled median progression-free survival from 4.6 months to 10.1 months in previously untreated advanced melanoma, establishing LAG-3 as a third immune checkpoint pathway whose inhibition yields clinical benefit [s:005][s:032].
- **The Trick:** LAG-3 and PD-1 are distinct inhibitory checkpoints often co-expressed on tumor-infiltrating lymphocytes; blocking both simultaneously restores effector T-cell function more completely than blocking PD-1 alone, and the fixed-dose combination is delivered in a single 60-minute IV infusion every 4 weeks [s:008][s:011].
- **Counterfactual:** Without LAG-3 blockade, patients remained on PD-1 monotherapy with a median PFS of only 4.6 months and a 12-month PFS rate of 36.0%, leaving a substantial unmet need despite checkpoint inhibitors having already transformed melanoma treatment [s:005][s:007].

## 1. What Was the Problem?
Immune checkpoint inhibitors—specifically PD-1 inhibitors and CTLA-4 inhibitors—had already transformed outcomes in advanced melanoma [s:007]. However, other inhibitory immune checkpoints, notably LAG-3, continue to suppress T-cell activation and function even when PD-1 is blocked [s:007][s:008]. LAG-3 is upregulated in many tumor types including melanoma, and it is frequently co-expressed with PD-1 on tumor-infiltrating lymphocytes, jointly driving T-cell exhaustion [s:008]. The standard of care for previously untreated metastatic or unresectable melanoma was PD-1 inhibition monotherapy (nivolumab), yet patients still progressed rapidly, with median progression-free survival of only 4.6 months [s:005]. A prior phase 1–2 trial had shown that relatlimab plus nivolumab had antitumor activity in melanoma that relapsed after or was refractory to PD-1 inhibition, but the safety and activity of this combination in previously untreated patients needed rigorous investigation [s:009]. The core problem was whether dual checkpoint blockade targeting both LAG-3 and PD-1 could deliver a clinically meaningful progression-free survival advantage over PD-1 alone in the first-line setting [s:004][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was T-cell exhaustion driven by multiple co-expressed inhibitory checkpoints [s:008]. PD-1 blockade alone left the LAG-3 pathway intact, allowing continued suppression of T-cell proliferation and effector function [s:008]. Preclinical models had already shown synergistic antitumor activity from dual LAG-3 and PD-1 inhibition, but clinical translation in the first-line setting was untested [s:008]. The existing standard—CheckMate 067, which combined a CTLA-4 inhibitor with a PD-1 inhibitor—had demonstrated durable disease control and improved overall survival, leading to FDA approval and widespread adoption [s:030]. However, CTLA-4/PD-1 dual blockade carries significant toxicity, and a different checkpoint combination with a potentially better benefit–risk profile was needed [s:007][s:030]. Relatlimab is a first-in-class human IgG4 LAG-3–blocking antibody designed to bind LAG-3 and restore effector function of exhausted T cells [s:009]. The real bottleneck was not the absence of a biologically rational target but the lack of phase 3 evidence that blocking LAG-3 alongside PD-1 would translate into a statistically significant and clinically meaningful PFS benefit in previously untreated advanced melanoma [s:004][s:009].

## 3. What Solution Worked
The RELATIVITY-047 trial was a phase 2–3, global, double-blind, randomized trial that assigned 714 patients with previously untreated metastatic or unresectable stage III or IV melanoma in a 1:1 ratio to receive either a fixed-dose combination of 160 mg relatlimab plus 480 mg nivolumab or 480 mg nivolumab alone, both given as a single 60-minute IV infusion every 4 weeks [s:011][s:018]. The primary endpoint was progression-free survival by blinded independent central review [s:004]. The combination achieved a median PFS of 10.1 months (95% CI, 6.4–15.7) versus 4.6 months (95% CI, 3.4–5.6) with nivolumab alone, a hazard ratio of 0.75 (95% CI, 0.62–0.92; P = 0.006 by log-rank test) [s:005][s:021]. At 12 months, PFS was 47.7% with the combination versus 36.0% with nivolumab [s:005]. Grade 3 or 4 treatment-related adverse events occurred in 18.9% of the combination group versus 9.7% with nivolumab alone, and no new safety signals were identified [s:005][s:006]. The separation of PFS curves occurred at the initial postbaseline assessment (~12 weeks) and was sustained thereafter [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Dual checkpoint blockade targets two distinct exhaustion pathways.** LAG-3 and PD-1 are separate inhibitory receptors frequently co-expressed on tumor-infiltrating lymphocytes; blocking both simultaneously prevents either from independently suppressing T-cell effector function [s:008].
2. **Relatlimab binds LAG-3 and restores exhausted T-cell function.** As a first-in-class human IgG4 LAG-3–blocking antibody, relatlimab reverses the negative regulation of T-cell proliferation and effector function imposed by LAG-3 upregulation in the tumor microenvironment [s:009][s:008].
3. **The fixed-dose combination simplifies administration.** Both drugs are given in a single 60-minute IV infusion every 4 weeks, reducing preparation time and minimizing administration errors [s:011][s:031].
4. **Randomization was stratified by LAG-3 expression, PD-L1 expression, BRAF mutation status, and metastasis stage**, ensuring balanced comparison across key prognostic and predictive subgroups [s:011].
5. **The trial met its prespecified interim threshold** (hazard ratio ≤ 0.8) after phase 2, allowing progression to phase 3 enrollment [s:016].
6. **The final analysis of 391 progression events** confirmed a statistically significant PFS advantage (HR 0.75, P = 0.006), with the benefit observed regardless of LAG-3 expression, PD-L1 expression, BRAF mutation status, AJCC stage, LDH level, and tumor burden [s:021][s:022][s:023][s:024].
7. **The safety profile was manageable.** The most common immune-mediated adverse events were hypothyroidism/thyroiditis (18.0%), rash (9.3%), and diarrhea/colitis (6.8%); myocarditis occurred in 1.7% of the combination group versus 0.6% with nivolumab alone, and all myocarditis events resolved completely [s:026].
8. **Health-related quality of life was preserved.** Least-squares mean changes in FACT-M total score and EQ-5D-3L utility index remained stable and did not exceed minimal clinically important differences, with no substantial differences between groups [s:027].

## 5. Concrete Walkthrough / Core Equation
The core statistical identity in this trial is the **Cox proportional-hazards hazard ratio**, which relates the hazard in the treatment group to the hazard in the control group. The paper reports HR = 0.75 (95% CI, 0.62–0.92) for progression or death with relatlimab–nivolumab versus nivolumab alone [s:021]. Below is a deterministic verification using `sympy` that checks the algebraic relationship between the hazard ratio and the implied relative risk reduction, as well as the consistency of the reported confidence interval bounds with the point estimate.

```python
# [d:toy_check]
from sympy import symbols, Rational, Float, simplify

# Reported values from the paper [s:021]
HR = Float("0.75")
CI_lower = Float("0.62")
CI_upper = Float("0.92")

# Relative risk reduction = 1 - HR
RRR = 1 - HR
assert abs(RRR - 0.25) < 1e-10, "RRR should be 25%"

# Verify the point estimate lies within the CI
assert CI_lower < HR < CI_upper, "HR must lie within its 95% CI"

# Verify CI is approximately symmetric on the log scale (Cox model property)
import math
log_lower = math.log(CI_lower)
log_upper = math.log(CI_upper)
log_point = math.log(HR)
# Check that log_point is roughly the midpoint of log bounds
midpoint_log = (log_lower + log_upper) / 2
assert abs(log_point - midpoint_log) < 0.05, "Log-scale CI should be roughly symmetric around log(HR)"

# Verify the paper's claim of "25% lower risk" [s:028]
assert abs(RRR - 0.25) < 1e-10, "Paper claims 25% lower risk of progression or death"

print("All checks passed: HR=0.75 implies 25% risk reduction, CI is consistent.")
```

The hazard ratio of 0.75 means a 25% lower risk of disease progression or death with the combination, consistent with the paper's statement that relatlimab–nivolumab had "a 25% lower risk of disease progression or death than nivolumab alone" [s:028]. The log-scale symmetry check confirms the Cox model's multiplicative structure is internally consistent with the reported confidence interval bounds [d:toy_check].

## 6. Verification & Where It Breaks
**Verification.** The trial was a phase 2–3, global, double-blind, randomized controlled trial with blinded independent central review of the primary endpoint (PFS), conducted across 111 sites in six regions [s:004][s:018]. An independent data monitoring committee provided oversight, and a prespecified interim analysis after phase 2 confirmed the hazard ratio threshold of ≤ 0.8 before proceeding to phase 3 [s:016]. The final analysis used a two-sided log-rank test stratified by LAG-3 status, AJCC stage, and BRAF status, with a Cox proportional-hazards model for hazard ratio estimation [s:016][s:036]. The statistical design accounted for an administrative alpha penalty of 0.001 for the interim analysis [s:016].

**Where it breaks.** Overall survival data were not yet mature at the time of the primary PFS analysis—the data monitoring committee conducted a prespecified interim OS analysis that had not reached significance, and OS and objective response rate data remained blinded pending additional follow-up [s:017]. The subgroup analyses were exploratory and not tested for proportional-hazards assumptions, so hazard ratios in subgroups should be interpreted with caution [s:037]. Among patients with PD-L1 expression ≥ 1%, the median PFS was similar between groups (15.7 vs. 14.7 months; HR 0.95), suggesting the benefit may be less pronounced in PD-L1–high populations [s:023]. The grade 3–4 adverse event rate was nearly doubled (18.9% vs. 9.7%), and myocarditis, while low-frequency (1.7%), was three times more common than with nivolumab alone [s:005][s:026]. LAG-3 and PD-L1 expression did not predict benefit and do not have a clear role in treatment selection [s:029].
