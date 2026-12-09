---
schema_version: '2.1'
id: PMC-4339726
kind: solved_problem
title: 'STOPP/START criteria for potentially inappropriate prescribing in older people: version 2'
year: 2014
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 29db25a389bd55cf3fd44035298e6c87dd55e3ecb3d79fa66c9b4fa232f1e19d
one_sentence_insight: STOPP/START version 2 is a 114-criterion screening tool that catches both harmful
  over-prescriptions and beneficial under-prescriptions in older patients, reducing adverse drug reactions
  by 9.3% absolute risk.
the_trick: The authors recognised that inappropriate prescribing has a dual nature—over-prescribing (PIMs)
  and under-prescribing (PPOs)—and built a single instrument capturing both sides rather than treating
  them as separate problems. They then validated each criterion through a rigorous two-round Delphi consensus
  among 19 European experts, applying a strict Likert-scale retention threshold (median ≤ 2, 75th centile
  ≤ 2) to ensure only genuinely evidence-backed criteria survived.
counterfactual: Without the dual STOPP/START structure, clinicians would continue to flag only harmful
  prescriptions while missing beneficial omissions, and the demonstrated 9.3% absolute risk reduction
  in adverse drug reactions would remain unrealised. Without the strict Delphi threshold, the criterion
  list would accumulate obsolete or weakly-evidenced entries, degrading clinical trust and utility.
enabling_conditions:
- A thorough literature review across PubMed, Embase, and Cochrane Library grounding every proposed criterion
  in systematic reviews, RCTs, or authoritative guidelines
- A panel of 19 experts from 13 European countries with recognised geriatric pharmacotherapy expertise,
  ensuring geographic and clinical relevance
- A deterministic Delphi retention rule (median ≤ 2 AND P75 ≤ 2) that filters criteria by consensus strength
  rather than majority vote alone
- An online DropBox repository giving all panel members discretionary access to supporting evidence for
  any criterion
problem_structure:
  objects: A set of candidate prescribing criteria (drug–condition pairs), each associated with a Likert-scale
    expert consensus score, a supporting evidence base, and a classification as either STOPP (over-prescribing)
    or START (under-prescribing).
  unknown: The final validated set of criteria—both which existing criteria to retain and which new criteria
    to add—that maximises clinical coverage of inappropriate prescribing while maintaining evidence-grounded
    consensus.
  constraints: Each criterion must have supporting evidence from systematic reviews, RCTs, or authoritative
    guidelines; must achieve Delphi consensus (median ≤ 2, P75 ≤ 2); must be relevant to European formularies
    and clinical practice; and must cover both over-prescribing and under-prescribing dimensions.
  objective: Produce a revised, evidence-grounded, and clinically validated criterion list that reflects
    the current state of pharmacotherapy for older people without introducing unnecessary complexity or
    obsolete entries.
  regime: Clinical geriatric pharmacotherapy across heterogeneous European healthcare systems, with a
    criterion space of 138 candidates narrowing to 114 validated entries through iterative consensus filtering.
  invariants: The dual structure (STOPP + START) is preserved across versions; every retained criterion
    must trace to a verifiable evidence base; the Delphi threshold rule is applied uniformly to all candidates
    regardless of origin (original, Irish group, or international panel).
failed_attempts:
- approach: Beers criteria (2003) as a PIM screening tool
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Beers criteria medications were not significantly associated with adverse drug events
    in acutely ill older people, and the criteria referenced drugs largely absent from European formularies
    (guanabenz, reserpine, mesoridazine, estazolam, trimethobenzamide, metaxalone), limiting practical
    relevance outside North America.
  span: s:005
- approach: Beers criteria used as intervention with ADE as outcome measure
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Three of five published studies applying PIM criteria as an intervention used Beers criteria
    or adaptations where the intervention and the primary outcome measure were essentially the same, creating
    circular validation that could not demonstrate genuine clinical benefit.
  span: s:028
- approach: STOPP/START version 1 (2008) criteria list
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Version 1 criteria had accumulated obsolete entries, lacked coverage of new drug classes
    such as antiplatelet/anticoagulant drugs and drugs affecting renal function, and contained 12 criteria
    whose evidence base had weakened or become equivocal since 2008, while important new clinical scenarios
    had emerged entirely absent from the original list.
  span: s:006
- approach: Beers criteria as a standalone tool without omission detection
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Beers criteria addressed only over-prescribing and contained no mechanism for identifying
    prescribing omissions, leaving a critical blind spot where beneficial drugs wrongly withheld from
    patients went entirely undetected.
  span: s:026
operator_interface:
  requires:
  - A heterogeneous candidate set of prescriptive rules (both inclusion and exclusion types) drawn from
    an evolving evidence base
  - A panel of domain experts with independent rating capacity and a shared ordinal scale
  - A curated evidence repository (systematic reviews, RCTs, guidelines) accessible to all panel members
  - A deterministic retention threshold expressible as a conjunction of central-tendency and dispersion
    conditions on ordinal scores
  produces:
  - A pruned, evidence-grounded dual-direction rule set (both exclusion and inclusion criteria) with known
    inter-rater consensus level
  - A validated screening instrument whose flagged items are independently associated with adverse outcomes
    (not circularly validated)
  conflicts_with:
  - When the candidate set is so large that Delphi rounds become infeasible without automated pre-filtering
  - When expert panel diversity is insufficient to represent the target population's clinical context
  - When the evidence base is too sparse or contradictory for any criterion to reach the retention threshold
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: evidence_gated_dual_direction_consensus_filtering
  abstract_form: 'A two-round Delphi consensus process with a strict ordinal-Likert retention threshold
    (median ≤ k AND P75 ≤ k) filters a heterogeneous candidate rule set—spanning both exclusion and inclusion
    directions—through an evidence gate, yielding a pruned dual-direction screening instrument whose flagged
    items are independently validated against outcome measures.

    '
  before_state: 'A heterogeneous pool of candidate prescriptive rules (both "should not do X" and "should
    do Y") of varying evidence quality, some obsolete, some newly proposed, with no unified screening
    instrument covering both directions.

    '
  obstacle: 'Existing screening instruments address only one direction (exclusion) and contain entries
    whose evidence base has weakened or become obsolete; no mechanism exists to simultaneously filter,
    validate, and prune both exclusion and inclusion rules through a single evidence-grounded consensus
    process.

    '
  transformation: '(1) Assemble a diverse expert panel and collect candidate rules via open call. (2)
    Gate each candidate through a systematic evidence search (PubMed, Embase, Cochrane). (3) Present evidence-gated
    candidates to the panel for ordinal Likert rating. (4) Apply a deterministic dual-condition retention
    rule: median ∈ {1,2} AND P75 ≤ 2. (5) Run a second Delphi round on borderline candidates. (6) Assemble
    the retained set into a unified dual-direction instrument.

    '
  invariant_exploited: 'The conjunction of a central-tendency condition (median) and a dispersion condition
    (P75) on ordinal consensus scores acts as a robust filter that simultaneously requires majority agreement
    and suppresses outlier-driven retention, without requiring interval-scale assumptions on Likert data.

    '
  cost_paid: 'Two full Delphi rounds requiring 19 experts across 13 countries; extensive literature search
    infrastructure (DropBox repository of all supporting articles); the resulting 114-criterion list may
    be unwieldy for point-of-care use without software support; the evidence gate excludes criteria whose
    supporting literature is sparse even if clinically important.

    '
  preconditions:
  - A heterogeneous candidate set of rules spanning both exclusion and inclusion directions
  - Access to a systematic evidence base (systematic reviews, RCTs, clinical guidelines) for each candidate
  - A panel of experts with genuine domain expertise and independence from any single institution
  - A shared ordinal rating scale with a pre-specified deterministic retention threshold
  failure_modes:
  - When the evidence base is too thin for genuinely important but under-studied rules, the evidence gate
    silently excludes them
  - When expert panel composition is biased toward a single clinical tradition, criteria relevant to other
    traditions are lost
  - When the candidate set grows beyond what Delphi rounds can feasibly process, the process stalls without
    automated pre-screening
  - When the retention threshold is set too leniently, obsolete or weakly-evidenced criteria survive;
    too strictly, clinically important novel criteria are rejected
  - The instrument's clinical benefit (ADR reduction) is demonstrated for the version applied as intervention,
    but incremental benefit of the updated version over the prior version remains unproven by RCT
sources:
- id: PMC-4339726
  title: 'STOPP/START criteria for potentially inappropriate prescribing in older people: version 2'
  url: https://doi.org/10.1093/ageing/afu145
solves:
- P-stopp-start-criteria-for-potentially-inappropriate-presc
uses:
- delphi_consensus_thresholding
- evidence_gated_criterion_filtering
breaks_obstacle:
- asymmetric_coverage_blindness
- stale_evidence_base_drift
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dda12ac7a83a
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 66.36
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** STOPP/START version 2 is a 114-criterion explicit screening tool—80 STOPP criteria for potentially inappropriate medications and 34 START criteria for potential prescribing omissions—that, when applied as an intervention within 72 hours of hospital admission, significantly reduces adverse drug reactions with an absolute risk reduction of 9.3% and number needed to treat = 11 [s:003][s:005].
- **The Trick:** The authors recognized that inappropriate prescribing has a dual nature—both over-prescribing (PIMs) and under-prescribing (PPOs)—and built a single instrument that captures both sides, validated through a rigorous two-round Delphi consensus among 19 European experts with a strict Likert-scale retention threshold (median ≤ 2, 75th centile ≤ 2) [s:004][s:013].
- **Counterfactual:** Without the dual STOPP/START structure, clinicians would continue to flag only harmful prescriptions while missing beneficial omissions, and the 9.3% absolute risk reduction in ADRs demonstrated in hospitalised older patients would remain unrealised [s:005][s:032].

## 1. What Was the Problem?

Adverse drug reactions in older people represent a serious and growing public health problem, driven substantially by polypharmacy and inappropriate prescribing [s:004]. Inappropriate prescribing encompasses two distinct but related failures: potentially inappropriate medications (PIMs) that should not be prescribed, and potential prescribing omissions (PPOs) where beneficial drugs are wrongly withheld [s:004]. The original STOPP/START criteria, published in 2008, contained 87 criteria but were built on a therapeutics evidence base that had since expanded significantly [s:001][s:033]. Several version 1 criteria were found to lack robust or consistent supporting evidence, 12 criteria were considered of less clinical importance or prevalence, and important new drug classes and clinical scenarios had emerged since 2008 that were entirely absent from the original list [s:006][s:017]. The challenge was to produce an updated, evidence-grounded, and clinically validated revision that reflected the current state of pharmacotherapy for older people without introducing unnecessary complexity [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The Beers criteria, the dominant alternative PIM screening tool, had a critical blind spot: STOPP criteria medications were significantly associated with adverse drug events, unlike Beers 2003 criteria medications [s:005]. Beers criteria also referenced drugs largely absent from European formularies—guanabenz, reserpine, mesoridazine, estazolam, trimethobenzamide, and metaxalone—limiting their practical relevance outside North America [s:026]. Crucially, Beers criteria addressed only over-prescribing and contained no mechanism for identifying prescribing omissions [s:026]. Among the five published studies that applied PIM criteria as an intervention tool, three used Beers criteria or adaptations where the intervention and the primary outcome measure were essentially the same, creating circular validation [s:028]. Only the Gallagher et al. study used STOPP/START criteria as an intervention distinct from the outcome measure, providing genuine evidence of clinical benefit [s:028]. The version 1 STOPP/START criteria themselves had accumulated obsolete entries, lacked coverage of new drug classes such as antiplatelet/anticoagulant drugs and drugs affecting renal function, and contained criteria whose evidence base had weakened or become equivocal [s:006][s:017].

## 3. What Solution Worked

The solution was a systematic, multi-stage revision process producing STOPP/START version 2 with 114 criteria—a 31% increase over version 1 [s:003][s:033]. The authors recruited 19 experts from 13 European countries with recognised expertise in Geriatric Medicine and pharmacotherapy in older people [s:008]. They conducted a thorough literature review across PubMed, Embase, and Cochrane Library databases, searching for systematic reviews, RCTs, and reviews to underpin each proposed criterion [s:009]. Starting from 138 proposed criteria (87 original plus 37 from the Irish group plus 14 from the international panel), 127 had sufficient supporting evidence to enter Delphi Round 1, which retained 107 criteria meeting the strict Likert threshold [s:016]. A second Delphi round resolved the remaining 17 criteria, achieving consensus on 7, eliminating the need for a third round [s:016]. New STOPP categories were created for antiplatelet/anticoagulant drugs, drugs affecting or affected by renal function, and drugs increasing anticholinergic burden, while new START categories covered urogenital system drugs, analgesics, and vaccines [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Expert recruitment and open call for criteria:** Nineteen experts from 13 European countries were recruited, each asked to comment on the 2008 criteria, propose new ones, and flag obsolete entries [s:008].
2. **Evidence-base construction:** For every proposed criterion—old and new—the team searched PubMed, Embase, and Cochrane Library for systematic reviews, RCTs, and reviews, supplemented by textbooks, the British National Formulary, and NICE/SIGN guidelines [s:009].
3. **Reference repository provision:** All supporting articles were made available to panel members via an online DropBox repository, giving each expert discretionary access to evidence for any criterion they wished to verify [s:010].
4. **Delphi Round 1:** Using SurveyMonkey, each of the 127 evidence-supported criteria was presented as a statement; experts rated agreement on a 0–5 Likert scale, with criteria having a median of 1 or 2 and a 75th centile not exceeding 2 being retained [s:012][s:013]. This yielded 107 retained criteria [s:016].
5. **Delphi Round 2:** The remaining 17 criteria (7 STOPP, 10 START) underwent a second consensus round, resolving 7 for inclusion; no third round was needed [s:016].
6. **Final assembly:** The result was 80 STOPP criteria and 34 START criteria, totalling 114—a 31% increase over version 1—with 15 version 1 criteria removed for weak evidence and additional criteria rejected by panel consensus [s:003][s:017][s:020].

## 5. Concrete Walkthrough / Core Equation

The Delphi retention rule is a deterministic threshold on Likert-scale consensus: a criterion survives if its median score is 1 or 2 (strongly agree or agree) AND its 75th percentile (P75) does not exceed 2 [s:013]. We can verify this algebraically with a small fixed array representing expert scores for a hypothetical criterion. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Simulated Likert scores from 19 experts for one criterion
# Scale: 0=don't know, 1=strongly agree, 2=agree, 3=neutral, 4=disagree, 5=strongly disagree
scores_retained = np.array([1,1,1,2,2,1,2,1,2,1,1,2,1,2,1,1,2,1,2])  # median=1, P75=2 → RETAIN
scores_rejected = np.array([2,2,3,3,3,2,3,3,4,3,3,3,2,3,3,4,3,3,3])  # median=3, P75=3 → REJECT

# Compute median and 75th percentile
median_r = np.median(scores_retained)
p75_r = np.percentile(scores_retained, 75)

median_j = np.median(scores_rejected)
p75_j = np.percentile(scores_rejected, 75)

# Retention rule: median in {1,2} AND P75 <= 2
retain_r = (median_r in (1, 2)) and (p75_r <= 2)
retain_j = (median_j in (1, 2)) and (p75_j <= 2)

assert retain_r == True, "Retained criterion should pass"
assert retain_j == False, "Rejected criterion should fail"
assert median_r == 1.0 and p75_r == 2.0
assert median_j == 3.0 and p75_j == 3.0
```

The retained criterion has a median of 1 and P75 of 2, satisfying both conditions; the rejected criterion has a median of 3 and P75 of 3, failing both [s:013].

## 6. Verification & Where It Breaks

STOPP/START criteria medications have been shown to be significantly associated with adverse drug events in acutely ill older people, a property that Beers 2003 criteria medications lack [s:005][s:032]. When applied as a single-time-point intervention during hospitalisation for acute illness, STOPP/START significantly improved medication appropriateness, with the effect maintained at 6 months post-intervention [s:005]. Applied within 72 hours of admission, the criteria reduced ADRs with an absolute risk reduction of 9.3% (NNT = 11) and reduced average length of stay by 3 days [s:005]. The criteria have been applied in research and clinical practice across 24 countries and 74 published articles as of late 2013 [s:022]. However, the authors acknowledge that it remains unproven whether version 2 offers further ADR/ADE prevention benefits beyond what version 1 already demonstrated, and a European Commission Seventh Framework Programme project (SENATOR) was designed to test this via a multi-centre RCT with ADR incidence as the primary outcome [s:031]. The 114-criterion list may be considered unwieldy for busy clinical practice, though software applications are being developed to address this [s:024]. The authors deliberately chose not to hierarchically prioritise criteria, arguing that nearly all instances of inappropriate prescribing in the lists are potentially serious [s:025][s:027].
