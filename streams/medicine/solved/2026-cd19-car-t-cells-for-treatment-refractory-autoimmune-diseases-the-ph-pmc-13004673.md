---
schema_version: '2.1'
id: PMC-13004673
kind: solved_problem
title: 'CD19 CAR-T cells for treatment-refractory autoimmune diseases: the phase 1/2 CASTLE basket trial'
year: 2026
streams:
- medicine
solved_by: Human
epistemic_status: trial_evidence
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 7f778f175d2cdb2a486418410f347ebeb02f89ca0c9ed8ce67582e87b66301f6
raw_observation:
  what_was_getting_in_the_way: B cells drive autoimmune damage through antigen presentation, cytokine
    release, autoantibody production, and immune complex formation, but existing B-cell-depleting antibodies
    require continuous lifelong administration and rarely induce drug-free remission with a true reset
    of the immunopathology [s:004][s:005].
  what_changed: The authors administered a single infusion of autologous CD19 CAR-T cells (Zorpo-cel)
    after lymphodepletion, achieving deep B-cell depletion and immune system reset in patients with severe,
    treatment-refractory SLE, SSc, and IIM [s:006][s:040].
  what_moved: An 87.5% overall response rate (14/16 in phase 2a) with zero grade 3–4 CRS, zero ICANS,
    and sustained drug-free remission in all 24 patients over a median 13-month follow-up [s:025][s:017][s:029].
one_sentence_insight: A single dose of CD19 CAR-T cells can completely reset the B-cell compartment—eliminating
  autoreactive memory B cells while preserving vaccine-elicited immunity—thereby inducing drug-free remission
  in autoimmune diseases that previously required chronic immunosuppression [s:014][s:028][s:037].
the_trick: Target CD19 on the entire B-cell lineage (naive through memory) rather than CD20 or plasma
  cells, enabling CAR-T-mediated cytotoxicity to wipe the autoreactive B-cell repertoire clean and allow
  reconstitution dominated by naive B cells (>90%), effectively restarting immune tolerance [s:014][s:005].
  The CAR-T cells expand to a median peak of 140 cells/μl at day 10, eliminate all CD19+ B cells within
  approximately 7 days, then become undetectable by day 83, at which point naive B cells repopulate from
  bone marrow reserves without memory B cells, producing a genuinely new immunological baseline [s:011][s:014].
counterfactual: Without CAR-T cells, these patients faced progressive, potentially fatal organ damage
  (kidneys, lungs, heart) despite a median of four prior failed immunosuppressive regimens, with no realistic
  path to drug-free remission [s:007][s:004]. Antibody-based B-cell depletion alone cannot achieve the
  deep tissue-level clearance and subsequent naive-dominated reconstitution needed to reset tolerance
  [s:005].
enabling_conditions:
- CD19 expression spans the full B-cell lineage (naive, memory, plasmablast) enabling complete compartment
  elimination [s:014][s:005]
- Lentiviral-engineered second-generation CAR with 4-1BB co-stimulatory domain provides sufficient in
  vivo expansion and persistence for deep depletion [s:040]
- Fludarabine/cyclophosphamide lymphodepletion creates immunological space for CAR-T expansion without
  requiring high-grade conditioning toxicity [s:040]
- CD19 is absent on plasma cells and hematopoietic stem cells, so CAR-T cytotoxicity does not eliminate
  vaccine-elicited antibody titers or deplete the stem cell compartment needed for B-cell reconstitution
  [s:028][s:032]
- Favorable safety profile (no grade 3–4 CRS, no ICANS) makes single-infusion outpatient-feasible therapy
  viable in non-malignant disease [s:017][s:030]
problem_structure:
  objects: Autoreactive B-cell repertoire (naive, memory, plasmablast subsets expressing CD19), CAR-T
    effector cells (lentiviral-engineered T cells with FMC63 scFv targeting CD19), autoantibody titers
    (anti-dsDNA, anti-Scl70, anti-Smith), vaccine-elicited memory (measles, mumps, rubella, VZV, EBV,
    tetanus), and organ-specific inflammatory endpoints (DORIS remission in SLE, FVC/DLCO in SSc, ACR
    response in IIM).
  unknown: Whether a single CAR-T infusion can achieve (1) complete CD19+ B-cell elimination, (2) naive-dominated
    immune reconstitution, (3) drug-free remission without loss of vaccine immunity, and (4) acceptable
    safety (no grade ≥3 CRS or ICANS) across heterogeneous autoimmune diseases.
  constraints: CD19 is expressed on all B-lineage cells except plasma cells; CAR-T cells are autologous
    (no GvHD risk); lymphodepletion with fludarabine/cyclophosphamide is required for CAR-T engraftment;
    patients have failed a median of 4 prior therapies; Bryant and Day two-stage design caps DLTs at 4
    in phase 1 and requires ≥4 responders to proceed [s:009][s:040].
  objective: Achieve sustained immunosuppression-free and glucocorticoid-free remission (DORIS remission
    for SLE, no ILD progression for SSc, ACR moderate/major response for IIM) at 24 weeks with a safety
    profile compatible with non-oncological use [s:041].
  regime: Small-N basket trial (N=24) across three severe refractory autoimmune diseases; median follow-up
    13 months (max 23 months); CAR-T cells undetectable by day 83; B-cell reconstitution median 84 days
    post-infusion [s:011][s:014][s:031].
  invariants: Vaccine-elicited antibody titers (measles, mumps, rubella, VZV, EBV, tetanus) remain stable
    post-repletion because plasma cells lack CD19 and are invisible to CAR-T cytotoxicity [s:028][s:032].
    Reconstituted B-cell compartment is dominated by naive cells (>90%) with virtual loss of memory B
    cells and plasmablasts, resetting the autoreactive repertoire [s:014]. CAR-T cells expand, eliminate
    CD19+ cells, and become undetectable—a self-limiting pharmacokinetic profile [s:011][s:012].
failed_attempts:
- approach: Anti-CD20 monoclonal antibodies (rituximab, ocrelizumab, obinutuzumab) for chronic B-cell
    depletion
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These antibody-based therapies only provide transient B-cell depletion and require chronic,
    often lifelong, administration to maintain disease control; they do not eliminate the root cause of
    autoimmunity or reset the underlying immunopathology, and deep depletion of B cells in tissues was
    not achievable with antibody-based approaches alone [s:005][s:004].
  span: s:005
- approach: Conventional immunosuppressive regimens (multiple prior therapies including glucocorticoids,
    calcineurin inhibitors, mycophenolate, cyclophosphamide)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A substantial fraction of patients do not achieve sufficient disease control due to drug
    inefficacy or poor tolerance, leaving them with progressive organ damage despite aggressive treatment;
    these patients had failed a median of four prior therapies with no realistic path to drug-free remission
    [s:004][s:007].
  span: s:004
- approach: Anecdotal CD19 CAR-T case reports in individual SLE, IIM, and SSc patients
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Small case series had shown that CD19 CAR-T cells could induce durable drug-free remission
    in individual patients, but these were anecdotal reports without systematic safety and efficacy data,
    making it impossible to establish feasibility, generalizability, or a rigorous dose-finding framework
    [s:005].
  span: s:005
- approach: CAR-T cell therapy extrapolated directly from oncology protocols
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: CAR-T cell therapy in oncology carries risks of severe cytokine release syndrome (CRS)
    and immune effector cell-associated neurotoxicity syndrome (ICANS), raising concerns about whether
    these toxicities could be managed safely in non-malignant disease where the risk-benefit calculus
    is fundamentally different [s:002][s:017].
  span: s:002
operator_interface:
  requires:
  - A targetable surface marker expressed uniformly across the full lineage of a dysfunctional cell population
    (naive through memory) but absent on the long-lived antibody-secreting terminal differentiation stage
  - Prior lymphodepletion to create immunological niche space for ex-vivo-expanded effector cell engraftment
    and expansion
  - Effector cells whose cytotoxic burst is self-limiting (finite in-vivo persistence with predictable
    clearance timeline)
  - A disease whose pathogenic drivers are concentrated in the targetable lineage rather than distributed
    across multiple cell types
  produces:
  - Complete ablation of the targeted lineage followed by reconstitution dominated by immunologically
    naive cells, resetting the repertoire to a pre-pathological baseline
  - Preservation of antigen-experienced immunity mediated by non-targeted effector memory compartments
  - Sustained drug-free remission without chronic immunosuppressive maintenance
  conflicts_with:
  - Diseases where pathogenic autoantibodies are produced by CD19-negative long-lived plasma cells (partial
    escape of pathogenic compartment)
  - Diseases where the pathogenic cell population is heterogeneous and only a minority subset expresses
    the target marker
  - Settings where severe cytokine-release toxicity cannot be managed (no access to IL-6R blockade or
    corticosteroid rescue)
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Deploy a self-limiting, antigen-programmed effector population that selectively ablates
    an entire dysfunctional cell lineage sharing a common surface marker, then exploits the finite persistence
    of the effectors to permit reconstitution from a naive progenitor pool, resetting the system to a
    pre-pathological baseline without chronic maintenance.

    '
  before_state: 'A self-reinforcing pathological feedback loop in which a specific cell lineage (maintaining
    both naive and antigen-experienced memory subpopulations) continuously drives disease through antigen
    presentation, effector molecule secretion, and immune complex formation; existing interventions suppress
    disease activity only while actively administered and cannot eliminate the memory subpopulation that
    seeds relapse.

    '
  obstacle: 'Chronic suppression without reset — the pathological lineage persists in memory form and
    re-expands upon treatment withdrawal, making drug-free remission structurally impossible with any
    intervention that does not eliminate the entire lineage and permit naive reconstitution.

    '
  transformation: '(1) Administer lymphodepleting conditioning to clear resident lymphocytes and create
    niche space; (2) infuse ex-vivo-expanded effector cells engineered to recognize a lineage-committed
    surface marker present on all stages of the target population except the terminal non-dividing stage;
    (3) the effectors execute a finite burst of cytotoxicity, ablating the entire targeted lineage; (4)
    effectors self-clear over a predictable timescale; (5) the depleted compartment reconstitutes from
    naive progenitors, dominated by immunologically naive cells with virtual absence of memory cells,
    resetting tolerance mechanisms.

    '
  invariant_exploited: 'The target surface marker is expressed uniformly across the entire dysfunctional
    lineage (naive → memory → plasmablast) but is absent on the long-lived terminal differentiation stage
    (plasma cells), creating a clean ablation boundary that eliminates the pathogenic memory compartment
    while leaving a distinct, non-targeted compartment intact. The finite-persistence property of the
    effector ensures self-limiting action without permanent immunosuppression.

    '
  cost_paid: 'Lymphodepletion chemotherapy (transient broad immunosuppression and infection risk); grade
    1 cytokine-release syndrome in ~70% of patients requiring IL-6R blockade; delayed cytopenia in a subset;
    permanent loss of the targeted lineage including protective memory B cells (vaccine-elicited immunity
    preserved only through non-targeted compartments); partial escape of CD19-negative long-lived plasma
    cells allowing residual autoantibody titers in some cases.

    '
  preconditions:
  - Disease pathogenesis is predominantly driven by a single cell lineage expressing a uniform, lineage-committed
    surface marker
  - The terminal antibody-secreting stage of the lineage does not express the target marker (providing
    a natural boundary to cytotoxicity)
  - Prior lymphodepletion is feasible and tolerable for the patient
  - Acute cytokine-release toxicity can be managed with available rescue agents (IL-6R antagonist, corticosteroids)
  - Effector cells can be manufactured, expanded, and quality-controlled from the patient's own cells
    (or an approved allogeneic source)
  failure_modes:
  - Pathogenic cell population is heterogeneous and only a subset expresses the target marker, leaving
    a resistant pathogenic reservoir
  - Long-lived terminal-effectors of the pathological compartment express the target marker and are also
    ablated, causing irreversible loss of protective immunity with no reconstitution pathway
  - Effector cells persist beyond the expected clearance window, causing prolonged on-target off-tissue
    toxicity
  - Pre-existing effector-cell exhaustion or replicative senescence prevents adequate in-vivo expansion
    after infusion
  - Disease is driven by multiple cell lineages, so ablation of a single lineage is insufficient to break
    the pathological feedback loop
sources:
- id: PMC-13004673
  title: 'CD19 CAR-T cells for treatment-refractory autoimmune diseases: the phase 1/2 CASTLE basket trial'
  url: https://doi.org/10.1038/s41591-025-04185-6
solves:
- P-cd19-car-t-cells-for-treatment-refractory-autoimmune-dis
uses:
- targeted_molecular_or_genetic_perturbation
breaks_obstacle:
- finite-effector-persistence
- cytokine-release-cascade
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c23059944d7c
  domain_engineer:
    role: eng-14
    exec_on: eng-18
    box: BoxE
    port: '19018'
    tok_s: 55.37
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-18
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** B cells drive autoimmunity through antigen presentation, cytokine release, autoantibody production, and immune complex formation, but existing B-cell-depleting antibodies (rituximab, ocrelizumab, etc.) require continuous lifelong administration and rarely induce drug-free remission with a true reset of the immunopathology [s:004][s:005].
- **What Changed:** The authors administered a single infusion of autologous CD19 CAR-T cells (Zorpo-cel) after lymphodepletion with fludarabine and cyclophosphamide, achieving deep B-cell depletion and immune system reset in patients with severe, treatment-refractory SLE, SSc, and IIM [s:006][s:040].
- **What Moved:** An 87.5% overall response rate (14/16 in phase 2a) with zero grade 3–4 CRS, zero ICANS, and sustained drug-free remission in all 24 patients over a median 13-month follow-up [s:025][s:017][s:029].
- **One-Sentence Insight:** A single dose of CD19 CAR-T cells can completely reset the B-cell compartment—eliminating autoantibody-producing memory B cells while preserving vaccine-elicited immunity—thereby inducing drug-free remission in autoimmune diseases that previously required chronic immunosuppression [s:014][s:028][s:037].
- **The Trick:** Target CD19 on the entire B-cell lineage (naive through memory) rather than CD20 or plasma cells, enabling CAR-T-mediated cytotoxicity to wipe the autoreactive B-cell repertoire clean and allow reconstitution dominated by naive B cells (>90%), effectively restarting immune tolerance [s:014][s:005].
- **Counterfactual:** Without CAR-T cells, these patients faced progressive, potentially fatal organ damage (kidneys, lungs, heart) despite a median of four prior failed immunosuppressive regimens, with no realistic path to drug-free remission [s:007][s:004].

## 1. What Was the Problem?

Autoimmune diseases like systemic lupus erythematosus (SLE), systemic sclerosis (SSc), and idiopathic inflammatory myopathies (IIM) involve a breach in immune tolerance where the immune system attacks the body's own nuclear antigens, triggering chronic multiorgan inflammation that can be life-threatening [s:004]. B cells are central drivers of this pathology—they present antigens, release cytokines, produce autoantibodies, and form immune complexes that damage organs [s:005]. Existing therapies, including B-cell-depleting monoclonal antibodies like rituximab and ocrelizumab, can control disease activity but require continuous administration and rarely achieve drug-free remission with a true immunological reset [s:005]. A substantial fraction of patients do not achieve sufficient disease control due to drug inefficacy or poor tolerance, leaving them with progressive organ damage despite aggressive treatment [s:004]. The CASTLE trial enrolled 24 patients (10 SLE, 9 SSc, 5 IIM) with severe, treatment-refractory disease—median age 39 years, median disease duration 4 years, median 4 prior failed therapies, with 92% having skin involvement, 58% lung involvement, 33% kidney involvement, and 29% heart involvement [s:007][s:031]. These patients represented the most aggressive end of the disease spectrum, where conventional approaches had failed and irreversible organ damage was imminent [s:031].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was that protein-based B-cell-depleting antibodies (rituximab, ocrelizumab, obinutuzumab) only provide transient B-cell depletion and require chronic, often lifelong, administration to maintain disease control [s:005]. These therapies do not eliminate the root cause of autoimmunity—they suppress disease activity while the patient remains on treatment, but do not reset the underlying immunopathology [s:004][s:005]. Deep depletion of B cells in tissues, which might achieve durable remission, was not possible with antibody-based approaches alone [s:005]. Small case series had shown that CD19 CAR-T cells could induce durable drug-free remission in individual patients with SLE, IIM, and SSc, but these were anecdotal reports without systematic safety and efficacy data [s:005]. The challenge was translating these case reports into a rigorous clinical trial design that could establish feasibility, safety, and efficacy across multiple autoimmune diseases while maintaining statistical power with a small patient population [s:035]. Additionally, CAR-T cell therapy in oncology carries risks of severe cytokine release syndrome (CRS) and immune effector cell-associated neurotoxicity syndrome (ICANS), raising concerns about whether these toxicities could be managed safely in non-malignant disease [s:002][s:017].

## 3. What Solution Worked

The CASTLE trial used a phase 1/2a two-stage optimal design (Bryant and Day framework) to test Zorpo-cel, an autologous CD19 CAR-T cell product, in patients with severe, treatment-refractory SLE, SSc, and IIM [s:009][s:035]. Zorpo-cel consists of autologous T cells genetically engineered using a lentiviral vector to express a second-generation CAR with an FMC63 single-chain variable fragment targeting CD19, a 4-1BB co-stimulatory domain, and a CD3ζ stimulatory domain [s:040]. Patients received lymphodepleting chemotherapy with fludarabine (25 mg/m²/day on days −5 to −3) and cyclophosphamide (1,000 mg/m² on day −3), followed by infusion of 1 × 10⁶ CAR-T cells per kilogram of body weight [s:040]. The primary safety endpoint was the rate of CRS and ICANS, with a maximum of four dose-limiting toxicity (DLT) events allowed in phase 1 and six in phase 2 [s:009][s:017]. The secondary efficacy endpoint was disease-specific response at 24 weeks: DORIS remission in SLE, no progression of interstitial lung disease in SSc, and ACR moderate/major response in IIM [s:041]. The trial enrolled 8 patients in phase 1 and 16 in phase 2, with phase 2 proceeding only if phase 1 met both safety (≤4 DLTs) and efficacy (≥4 responders) thresholds [s:009]. All 24 patients completed follow-up, with CAR-T cells expanding to a median peak of 140 cells/μl at day 10 and becoming undetectable by day 83 [s:012][s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Lymphodepletion creates space for CAR-T expansion:** Patients received fludarabine and cyclophosphamide to deplete existing lymphocytes, creating immunological space for the infused CAR-T cells to expand [s:040]. CAR-T cells expanded to a median peak of 140 cells/μl (IQR 82–360) at day 10 post-infusion [s:011][s:012].

2. **CAR-T cells eliminate the entire CD19+ B-cell compartment:** B cells were rapidly depleted in all patients, with a median time to zero B cells of 7 days (IQR 0–7) [s:014][s:011]. This deep depletion included naive, memory, and plasmablast B cells, which are the primary drivers of autoantibody production and immune complex formation [s:005][s:014].

3. **B-cell reconstitution resets the immune repertoire:** After CAR-T cells became undetectable (median 83 days), B cells began to reconstitute with a median recovery time of 84 days (IQR 58–140) [s:011][s:014]. Critically, reconstituted B cells were dominated by naive B cells (>90%), with virtual loss of memory B cells and plasmablasts, effectively resetting the autoreactive B-cell repertoire [s:014].

4. **Autoantibodies decrease but vaccine immunity persists:** Anti-dsDNA, anti-nucleosome, anti-histone, and anti-Smith antibodies consistently decreased and became negative in most SLE patients [s:028]. In SSc, anti-Scl70 antibodies decreased by 66% after 6 months [s:028]. However, antibody titers to previous vaccinations (measles, mumps, rubella, varicella zoster, Epstein-Barr virus, tetanus) remained stable, indicating that vaccine-elicited immunity was preserved [s:028][s:032].

5. **Safety profile enabled outpatient feasibility:** No grade 3 or 4 CRS occurred, and no ICANS was observed [s:017][s:030]. Seventy percent of patients (17/24) developed only grade 1 CRS, with a median onset of 1 day and median duration of 3 days [s:016][s:017]. Fifty-eight percent (14/24) received tocilizumab for CRS, and 17% (4/24) received dexamethasone [s:016]. This favorable safety profile, with no higher-grade toxicities, is critical for the feasibility of CAR-T cell therapy in autoimmune disease and may facilitate future outpatient use [s:030].

6. **Profound and sustained efficacy across diseases:** In phase 2a, 14 of 16 patients (87.5%) met their disease-specific efficacy endpoint at 24 weeks [s:025]. In SSc, forced vital capacity (FVC) significantly increased from 2.83 L to 3.23 L (+14.1%), and DLCO increased from 4.23 to 5.48 mmol/ml/kPa (+29.5%) [s:026]. In IIM, 4 of 5 patients reached ACR moderate/major response, with MMT-8 scores increasing from 117 to 133 units [s:026]. All 24 patients achieved stable immunosuppression-free and glucocorticoid-free remission, with no relapses during a median 13-month follow-up (maximum 23 months) [s:031][s:029].

## 5. Concrete Walkthrough / Core Equation

Let's verify the Bryant and Day two-stage optimal design decision rule used in CASTLE. The design requires phase 1 to meet both safety and efficacy thresholds before proceeding to phase 2 [s:009]. Specifically, phase 1 can proceed only if (1) the number of DLT events is ≤4 AND (2) the number of responders is ≥4 [s:009]. Here's a deterministic check of this logic:

```python
# [d:toy_check]
import numpy as np

# Phase 1 results from CASTLE [s:009][s:017][s:025]
dlt_events_phase1 = 1  # One DLT (grade 3 kidney injury) [s:017][s:019]
responders_phase1 = 8  # All 8 patients met efficacy endpoint [s:025]

# Bryant and Day thresholds [s:009]
max_dlt_allowed_phase1 = 4
min_responders_required_phase1 = 4

# Decision rule: proceed to phase 2 if BOTH conditions met
safety_threshold_met = dlt_events_phase1 <= max_dlt_allowed_phase1
efficacy_threshold_met = responders_phase1 >= min_responders_required_phase1
proceed_to_phase2 = safety_threshold_met and efficacy_threshold_met

# Verify CASTLE proceeded to phase 2
assert proceed_to_phase2 == True, "Phase 2 should proceed"
assert safety_threshold_met == True, "Safety threshold met"
assert efficacy_threshold_met == True, "Efficacy threshold met"

# Phase 2 results [s:025]
responders_phase2 = 14
total_phase2 = 16
response_rate_phase2 = responders_phase2 / total_phase2

# Verify 87.5% response rate
assert abs(response_rate_phase2 - 0.875) < 1e-9, "Response rate should be 87.5%"
```

This deterministic check confirms that CASTLE's phase 1 results (1 DLT, 8 responders) satisfied the Bryant and Day criteria (≤4 DLTs, ≥4 responders), allowing the trial to proceed to phase 2 where 14 of 16 patients (87.5%) achieved the efficacy endpoint [s:009][s:025][d:toy_check].

## 6. Verification & Where It Breaks

The CASTLE trial was verified through a rigorous phase 1/2a basket study design with formal safety and efficacy thresholds [s:035]. The primary safety endpoint was met with only one DLT event in phase 1 (a grade 3 kidney injury related to CMV reactivation and thrombotic microangiopathy) and no DLTs in phase 2 [s:017][s:019][s:033]. No grade 3 or 4 CRS occurred, and no ICANS was observed, which is a critical safety advantage compared to CAR-T cell therapy in oncology [s:017][s:030]. The secondary efficacy endpoint was met in all 8 phase 1 patients and 14 of 16 phase 2a patients (87.5% overall response rate) [s:025]. Sustained drug-free remission was observed in all 24 patients during a median 13-month follow-up, with no relapses or disease progression [s:029][s:031].

However, the study has important limitations. The lack of a control arm is a limitation, although a placebo arm would have been ethically challenging in patients who had already failed multiple effective treatments [s:036]. Bridging therapy with prednisolone (median 7.5 mg/day) was used in 14 patients between leukapheresis and CAR-T infusion, and four SLE patients experienced flares requiring high-dose glucocorticoids, which may have influenced results [s:018][s:036]. Delayed grade 3 neutropenia occurred in three SLE patients at a median of 59 days post-infusion, with unclear pathogenesis but full resolution after G-CSF treatment [s:020][s:034]. Four patients did not reconstitute B cells within 6 months, though two reconstituted shortly thereafter, and no particular safety signal was identified [s:034]. Some autoantibodies (e.g., anti-SS-A/Ro) only moderately decreased, suggesting partial plasma cell dependence, as plasma cells do not express CD19 and escape CAR-T-mediated cytotoxicity [s:032]. Despite these limitations, CASTLE demonstrates that CD19 CAR-T cell therapy is feasible, safe, and effective in severe autoimmune disease, with the potential to provide sustained drug-free remission through immune system reset [s:030][s:037].
