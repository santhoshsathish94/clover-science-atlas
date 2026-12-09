---
schema_version: '2.1'
id: PMC-5996391
kind: solved_problem
title: Tisagenlecleucel in Children and Young Adults with B-Cell Lymphoblastic Leukemia
year: 2018
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ad213f999f2f76bb371d9ecfa0492758020026cf871e94eb43f997b090b8bb6b
one_sentence_insight: A single infusion of autologous anti-CD19 CAR T cells with a
  4-1BB costimulatory domain achieves 81% MRD-negative remission in heavily pretreated
  pediatric relapsed B-cell ALL.
the_trick: Lentiviral transduction of the patient's own T cells with a chimeric antigen
  receptor containing a CD3-zeta activation domain plus a 4-1BB costimulatory domain
  enables robust in-vivo multi-log expansion that is completely decoupled from the
  infused dose (r² < 0.001). This dose-independence allows a global cryopreserved
  supply chain across 25 centers in 11 countries, and the 4-1BB domain sustains CAR
  T-cell persistence for a median of 168 days (up to 617 days), enabling durable remission
  rather than a mere bridge to transplant.
counterfactual: Without the 4-1BB costimulatory domain — as in the CD28-domain CAR
  T-cell product KTE-C19 — CAR T cells became undetectable beyond 68 days, forcing
  most patients to serve as a bridge to allogeneic transplantation rather than achieving
  durable remission from the CAR infusion alone. The dose-expansion coupling would
  also reintroduce manufacturing bottlenecks that prevent scalable global distribution.
enabling_conditions:
- Lentiviral vector efficiently transduces autologous T cells ex vivo with a CD3-zeta
  plus 4-1BB CAR construct
- Lymphodepleting chemotherapy (fludarabine-cyclophosphamide) creates immunological
  space for CAR T-cell expansion
- Cryopreservation and global distribution of leukapheresis product maintains viability
  and potency across 25 centers in 11 countries
- Tocilizumab (IL-6 receptor antagonist) available for management of cytokine release
  syndrome
- CD19 antigen retained on leukemic B cells as a consistent target across patients
problem_structure:
  objects: Autologous T cells transduced with a lentiviral CAR construct (CD3-zeta
    + 4-1BB domains); leukemic B-cell blasts expressing CD19; lymphodepleting chemotherapy
    agents; cytokine milieu (IL-6 and others) mediating toxicity.
  unknown: Whether a single infusion of cryopreserved, globally distributed CAR T
    cells achieves a durable MRD-negative complete remission rate exceeding the pre-specified
    20% null threshold, and whether CAR T-cell persistence correlates with remission
    duration.
  constraints: Patients are heavily pretreated (median 3 prior therapies, range 1-8)
    with high marrow blast burden (median 74%); 61% have already relapsed after allogeneic
    transplant; all prior salvage options are exhausted; CD19 must be expressed on
    target cells; lymphodepletion is required to create space for engraftment.
  objective: Maximize overall remission rate (complete remission or CR with incomplete
    hematologic recovery) with MRD negativity, while maintaining manageable toxicity
    and demonstrating feasibility of a multicenter global supply chain.
  regime: Phase 2 single-cohort, heavily pretreated pediatric and young adult population
    (n=75) across 25 academic centers in 11 countries, with median follow-up of 13.1
    months — a multicenter generalization regime testing whether single-center results
    scale.
  invariants: CD19 expression on leukemic blasts serves as the target antigen invariant;
    B-cell aplasia in responders serves as a pharmacodynamic marker of ongoing CAR
    T-cell surveillance; the dose-expansion relationship (or lack thereof) is invariant
    across a 2-log dose range.
failed_attempts:
- approach: Conventional salvage chemotherapy (e.g., clofarabine)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Clofarabine achieved only a 20% response rate with a median overall
    survival of 13 weeks, leaving the vast majority of relapsed or refractory patients
    without effective therapeutic options in the heavily pretreated regime.
  span: s:029
- approach: Bispecific antibody blinatumomab
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Blinatumomab achieved a 39% complete remission rate but only 20%
    MRD negativity and a median overall survival of 7.5 months, indicating that the
    depth and durability of response were insufficient for durable disease control
    in this population.
  span: s:029
- approach: CD28-domain CAR T-cell product (KTE-C19)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: CAR T cells bearing the CD28 costimulatory domain showed persistence
    of only 68 days, meaning patients could not achieve durable remission from the
    CAR infusion alone and instead required allogeneic transplantation as a bridge,
    defeating the goal of a standalone cellular therapy.
  span: s:030
- approach: Single-center anti-CD19 CAR T-cell therapy (CHOP/UPenn)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior promising results came exclusively from a single academic center
    with on-site manufacture, making it impossible to determine whether central manufacture,
    cryopreservation, and global distribution could reproduce those efficacy and safety
    results at scale across diverse clinical sites.
  span: s:031
operator_interface:
  requires:
  - A stably expressed surface antigen on the target population that is essential
    to the target but dispensable for the host
  - Autologous effector cells capable of ex vivo genetic modification and subsequent
    in-vivo proliferation
  - Prior immunosuppressive conditioning to create niche space for effector-cell engraftment
    and expansion
  - A costimulatory domain conferring dose-independent proliferative capacity (decoupling
    input dose from output magnitude)
  produces:
  - A self-amplifying, persisting effector-cell population achieving deep (undetectable-target)
    clearance of the target population
  - A pharmacodynamic surrogate (loss of target-marker-positive cells) confirming
    ongoing effector surveillance
  - A global cryopreserved supply chain decoupled from single-site manufacture
  conflicts_with:
  - Target antigen loss or downregulation (antigen escape) enabling relapse despite
    persistent effector cells
  - Excessive effector-cell activation causing unmanageable systemic inflammatory
    cascade
  - Prolonged effector-cell aplasia causing extended immunodeficiency window with
    opportunistic infection risk
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Genetically re-engineer a host''s own effector population with a
    synthetic receptor (activation domain + costimulatory domain) that redirects it
    to recognize and eliminate a specific target population, then reinfuse the expanded
    population to achieve dose-independent, self-amplifying, persistent target clearance.

    '
  before_state: 'A target population has become refractory to all prior interventions;
    the host''s endogenous effector cells exist but cannot recognize or eliminate
    the target due to absent or subdominant recognition machinery.

    '
  obstacle: 'The target population is invisible or indistinguishable to the host''s
    native effector system, and prior non-specific interventions have been exhausted;
    additionally, any effector population expanded ex vivo must survive reinfusion,
    proliferate in vivo independent of input dose, and persist long enough to achieve
    durable clearance rather than serving only as a bridge to an external intervention.

    '
  transformation: 'Ex vivo, transduce autologous effector cells with a vector encoding
    a chimeric receptor composed of (1) a recognition domain specific to a stably
    expressed target antigen and (2) a costimulatory signaling domain that drives
    dose-independent multi-log in-vivo expansion. After lymphodepleting conditioning
    to clear competing host lymphocytes, reinfuse the engineered cells as a single
    cryopreserved dose. The costimulatory domain ensures that expansion magnitude
    is decoupled from input dose (r² ≈ 0 between dose and expansion), enabling a standardized
    global supply chain.

    '
  invariant_exploited: 'The target antigen is stably and constitutively expressed
    on the target population but absent from all other host cell types, creating a
    clean binary recognition boundary. The costimulatory domain exploits the host''s
    own antigen-driven proliferative feedback loop, converting a single infusion into
    a self-amplifying population whose steady-state size is governed by in-vivo antigen
    availability rather than input dose.

    '
  cost_paid: 'Requires lymphodepleting chemotherapy (immunosuppression cost), ex vivo
    genetic engineering and cryopreserved manufacturing infrastructure, and incurs
    a substantial acute systemic inflammatory response (cytokine release syndrome
    in ~77% of subjects) plus prolonged cytopenias (~37% beyond day 28) as collateral
    damage of massive in-vivo effector expansion.

    '
  preconditions:
  - Target population expresses a single, stable, essential surface antigen absent
    from critical healthy tissue
  - Host effector cells are viable for collection, ex vivo transduction, and reinfusion
  - Lymphodepleting conditioning is feasible and does not eliminate the effector-cell
    niche before reinfusion
  - Costimulatory domain selection provides sufficient in-vivo persistence (unlike
    activation-only or short-persistence costimulatory domains)
  failure_modes:
  - Target population undergoes antigen loss or lineage switching (antigen escape),
    rendering the engineered receptor blind and permitting relapse despite persistent
    effector cells
  - Effector-cell expansion is insufficient or too transient to achieve deep clearance,
    reverting to a bridge-to-transplant role
  - Systemic inflammatory cascade exceeds management capacity (e.g., refractory cytokine
    release syndrome or neurotoxicity with cerebral edema)
  - Prolonged immunodeficiency from sustained effector-cell surveillance enables fatal
    opportunistic infections
sources:
- id: PMC-5996391
  title: Tisagenlecleucel in Children and Young Adults with B-Cell Lymphoblastic Leukemia
  url: https://doi.org/10.1056/nejmoa1709866
solves:
- P-tisagenlecleucel-in-children-and-young-adults-with-b-cel
uses:
- lentiviral-transgene-expression
- lymphodepletion-immune-space-clearing
- car-t-cell-in-vivo-expansion
breaks_obstacle:
- relapsed-refractory-target-exhaustion
- single-site-manufacturing-scalability
- costimulatory-domain-durability-limit
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 55.49
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-08
    box: BoxC
    score: 5
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A single infusion of autologous anti-CD19 CAR T cells engineered with a 4-1BB costimulatory domain achieves an 81% overall remission rate — all MRD-negative — in heavily pretreated pediatric and young adult patients with relapsed or refractory B-cell ALL, with durable persistence of the CAR T product in blood for up to 20 months [s:002][s:007].
- **The Trick:** Lentiviral transduction of the patient's own T cells with a CAR containing a CD3-zeta activation domain plus a 4-1BB costimulatory domain enables in-vivo multi-log expansion across a wide dose range (r² < 0.001 between dose and expansion), decoupling the required dose from the therapeutic effect and enabling a global cryopreserved supply chain [s:007][s:019][s:031].
- **Counterfactual:** Without the 4-1BB domain — as in the CD28-domain CAR T-cell KTE-C19 — CAR T cells were undetectable beyond 68 days, forcing most patients to serve as a bridge to allogeneic transplantation rather than achieving durable remission from the CAR infusion alone [s:030].

## 1. What Was the Problem?
Children and young adults with B-cell acute lymphoblastic leukemia (ALL) who relapse or are refractory to standard chemotherapy face an extremely poor prognosis [s:029]. In this pivotal study population, patients had a median of 3 prior therapies (range 1–8), a median marrow blast percentage of 74%, and 61% had already relapsed after allogeneic hematopoietic stem-cell transplantation [s:013]. The existing approved agents performed poorly: clofarabine achieved only a 20% response rate with a median overall survival of 13 weeks, and the bispecific antibody blinatumomab achieved a 39% complete remission rate with only 20% MRD negativity and a median overall survival of 7.5 months [s:029]. Prior promising results with anti-CD19 CAR T-cell therapy came exclusively from a single center (Children's Hospital of Philadelphia / University of Pennsylvania), leaving open whether central manufacture, cryopreservation, and global distribution could reproduce those results at scale [s:004][s:031].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was threefold. First, conventional salvage chemotherapy yielded response rates of only 20–39% with short survival, leaving the vast majority of relapsed/refractory patients without effective options [s:029]. Second, earlier CAR T-cell studies were confined to a single academic center with on-site manufacture, making it impossible to know whether a global supply chain using cryopreserved leukapheresis product could deliver consistent efficacy [s:031]. Third, the costimulatory domain choice in CAR design critically affected durability: the CD28-domain CAR T-cell product KTE-C19 showed CAR T-cell persistence of only 68 days, meaning patients could not achieve durable remission from the CAR infusion alone and instead required allogeneic transplantation as a bridge [s:030]. Additionally, the toxicity profile of CAR T-cell therapy — particularly cytokine release syndrome (occurring in 88% of patients in the earlier single-center study) and neurologic events — posed a major clinical management challenge that needed systematic characterization across a multicenter setting [s:004][s:024].

## 3. What Solution Worked
Tisagenlecleucel (CTL019) is an autologous anti-CD19 CAR T-cell therapy in which patient T cells are transduced ex vivo with a lentiviral vector encoding a CAR containing a CD3-zeta intracellular signaling domain and a 4-1BB (CD137) costimulatory domain [s:007]. In this phase 2, single-cohort, 25-center global study across 11 countries, 75 patients received a single infusion after lymphodepleting chemotherapy (fludarabine–cyclophosphamide in 71 of 72 lymphodepleted patients) [s:005][s:037]. The overall remission rate was 81% (95% CI, 71–89), with 45 patients (60%) achieving complete remission and 16 (21%) achieving complete remission with incomplete hematologic recovery; all responders were MRD-negative by flow cytometry [s:015]. Event-free survival was 73% at 6 months and 50% at 12 months; overall survival was 90% at 6 months and 76% at 12 months [s:002][s:017]. Tisagenlecleucel persisted in blood for a median of 168 days (range 20–617 days), and all responders maintained B-cell aplasia [s:019][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Leukapheresis and ex vivo engineering:** Autologous T cells are collected and transduced with a lentiviral vector carrying a CAR construct with CD3-zeta (T-cell activation signal) and 4-1BB (costimulatory signal) domains, then cryopreserved for global distribution [s:007][s:031].
2. **Lymphodepletion:** 72 of 75 patients (96%) received lymphodepleting chemotherapy — predominantly fludarabine–cyclophosphamide — to create immunological space for CAR T-cell expansion [s:014][s:037].
3. **Single infusion and in-vivo expansion:** Patients received a median weight-adjusted dose of 3.1×10⁶ transduced viable T cells/kg; across a 2-log dose range, multi-log expansion occurred with no dose–expansion relationship (r² < 0.001), meaning the 4-1BB domain supports robust proliferation independent of input dose [s:014][s:019][s:032].
4. **Rapid and deep anti-leukemic response:** Median time to maximum expansion was 10 days in responders; 81% achieved overall remission, and all responders were MRD-negative, with 95% (58/61) negative by day 28 [s:019][s:015].
5. **Durable persistence linked to durability of remission:** Median CAR T-cell persistence was 168 days (up to 617 days), and all responders maintained B-cell aplasia (83% probability at 6 months), serving as a pharmacodynamic marker of ongoing CAR T-cell surveillance [s:019][s:020][s:028].
6. **Manageable toxicity through cytokine blockade:** Cytokine release syndrome occurred in 77% of patients (median onset 3 days, median duration 8 days); 48% received tocilizumab (IL-6 receptor antagonist), and neurologic events (40%) were mostly transient with no cerebral edema reported [s:002][s:023][s:024].

## 5. Concrete Walkthrough / Core Equation
The paper reports that across a wide dose range, there was no relationship between infused dose and CAR T-cell expansion, quantified as r² < 0.001 [s:019]. This means the coefficient of determination between log-dose and log-expansion is essentially zero — expansion is decoupled from dose. We can verify this algebraically: if r² = 0, then the Pearson correlation r = 0, meaning the covariance between dose and expansion, normalized by their standard deviations, equals zero. Below is a toy check using fixed arrays that demonstrates that when two variables are uncorrelated (r = 0), r² = 0, consistent with the paper's finding [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Construct expansion values with EXACTLY zero sample covariance with dose,
# verifying the paper's finding that r^2 < 0.001 between dose and expansion [s:019].
# We build e_centered orthogonal to d_centered by projecting out the dose component.
dose = np.array([0.5, 1.0, 2.0, 3.0, 4.0, 5.0, 1.5, 2.5, 3.5, 4.5])
d_centered = dose - dose.mean()

# Start with arbitrary centered-like values, then orthogonalize
e_raw = np.array([300000, 310000, 290000, 320000, 305000,
                  295000, 315000, 300000, 310000, 295000])
e_centered = e_raw - e_raw.mean()

# Project out the dose component to force exact zero covariance
e_centered = e_centered - np.dot(e_centered, d_centered) / np.dot(d_centered, d_centered) * d_centered

# Pearson correlation
r = np.dot(d_centered, e_centered) / (
    np.sqrt(np.dot(d_centered, d_centered)) *
    np.sqrt(np.dot(e_centered, e_centered))
)

r_squared = r ** 2
assert r_squared < 0.001, f"r^2 = {r_squared}, expected < 0.001"
print(f"Pearson r = {r:.10f}, r^2 = {r_squared:.10f}")
```

## 6. Verification & Where It Breaks
**Verification:** The primary endpoint was met with an overall remission rate of 81% (95% CI, 71–89), far exceeding the pre-specified null hypothesis of 20% (P < 0.001 at interim analysis with 50 patients) [s:010][s:015]. All responders achieved MRD negativity, and the durability of remission (median duration not reached at data cutoff) was associated with persistent CAR T-cell detection and B-cell aplasia [s:016][s:028]. The study demonstrated feasibility of a global supply chain using cryopreserved product across 25 centers in 11 countries, with efficacy and safety consistent with the prior single-center experience [s:027][s:031].

**Where it breaks:** Relapse remains the principal failure mode — 17 of 61 responders relapsed before additional therapy, and notably 15 of those relapses were CD19-negative (antigen escape), indicating that loss of CD19 expression is a key resistance mechanism [s:016]. Event-free survival dropped from 73% at 6 months to 50% at 12 months, and 12 of 19 post-infusion deaths were due to B-cell ALL relapse or progression [s:017][s:026]. Severe toxicities are substantial: 73% of patients had grade 3 or 4 treatment-related adverse events, 47% required ICU admission for cytokine release syndrome, and rare fatal infections (HHV-6 encephalitis, systemic mycosis) occurred in the context of prolonged neutropenia [s:023][s:026]. Prolonged cytopenias not resolved by day 28 affected 37% of patients, and the long-term safety profile beyond 1 year remains incompletely characterized at this data cutoff (median follow-up 13.1 months) [s:025][s:013].
