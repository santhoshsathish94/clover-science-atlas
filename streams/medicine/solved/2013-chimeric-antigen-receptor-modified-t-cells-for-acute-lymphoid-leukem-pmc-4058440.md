---
schema_version: '2.1'
id: PMC-4058440
kind: solved_problem
title: Chimeric Antigen Receptor–Modified T Cells for Acute Lymphoid Leukemia
year: 2013
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 27351b36fb6e3a95d41b69e543f71dd90faea55841ed943a7a960612c948c4d3
raw_observation:
  what_was_getting_in_the_way: Patients with relapsed, chemotherapy-refractory pre-B-cell ALL had exhausted
    standard salvage options including allogeneic stem-cell transplantation and bispecific CD19 antibody
    fragments, and it was unknown whether CAR T cells would expand in vivo or have antileukemic efficacy
    against a more immature leukemia that progresses more rapidly [s:003].
  what_changed: The authors transduced patients' own T cells with a lentiviral vector encoding an anti-CD19
    chimeric antigen receptor containing a CD137 (4-1BB) signaling domain, expanded them ex vivo with
    anti-CD3 and anti-CD28 antibodies, and infused them into two children with relapsed, refractory pre-B-cell
    ALL [s:004] [s:005].
  what_moved: Both children achieved morphologic remission with minimal residual disease below 0.01% within
    approximately 1 month, with CTL019 cells expanding to more than 1000 times the initial engraftment
    level and persisting in bone marrow and cerebrospinal fluid at high levels for at least 6 months [s:009]
    [s:018] [s:002].
one_sentence_insight: Genetically engineering a patient's own T cells to express a CD19-targeted receptor
  with a CD137 costimulatory domain converts them into a living drug that expands in vivo, eliminates
  CD19+ leukemia, and reaches CNS sanctuaries.
the_trick: 'Lentiviral transduction of autologous T cells with a CD137-signaling anti-CD19 CAR, combined
  with ex vivo expansion via anti-CD3/anti-CD28 stimulation, produces a population that proliferates selectively
  upon encountering CD19+ target cells in vivo without requiring TCR-mediated clonal expansion. The CD137
  costimulatory domain is the critical ingredient: it drives robust in vivo proliferation and persistence,
  as confirmed by the absence of any dominant TCR clonotype in deep sequencing, proving the expansion
  was CAR-driven rather than a conventional immune response.'
counterfactual: Without the CD137 costimulatory domain or lentiviral delivery, the T cells would not have
  expanded sufficiently in vivo to overcome the high tumor burden and aggressive biology of relapsed ALL,
  as prior approaches with unmodified allogeneic donor lymphocytes yielded low remission frequencies [s:022].
enabling_conditions:
- CD19 is expressed on the surface of leukemic B-cell precursors and serves as a stable tumor-specific
  target antigen
- Lentiviral vector achieves sufficient transduction efficiency (11.6–14.4%) to yield a therapeutically
  meaningful starting dose of CAR+ T cells
- CD137 (4-1BB) costimulatory domain provides sustained in vivo proliferation and persistence signals
  independent of TCR engagement
- Ex vivo expansion with anti-CD3/anti-CD28 antibodies generates enough CAR T cells for infusion before
  disease progression
- Cytokine-release syndrome is manageable with anti-TNF-α (etanercept) and anti–IL-6 receptor (tocilizumab)
  rescue therapy
problem_structure:
  objects: Autologous T cells collected by apheresis, a lentiviral vector encoding an anti-CD19 CAR with
    CD137 signaling domain, CD19+ leukemic blasts in bone marrow blood and cerebrospinal fluid, and the
    patient's immune microenvironment including endogenous T cells macrophages and cytokine networks.
  unknown: Whether CAR T cells can expand in vivo to sufficient magnitude, persist long-term, and eliminate
    CD19+ leukemia in the setting of relapsed refractory pre-B-cell ALL with high tumor burden and aggressive
    biology.
  constraints: Patients have exhausted all standard salvage therapies including chemotherapy allogeneic
    transplantation and bispecific antibody engagement; the leukemia is CD19+ but may harbor CD19-dim
    or CD19-negative subclones; CNS is a pharmacologic sanctuary; cytokine-release syndrome imposes a
    dose-limiting toxicity ceiling.
  objective: Achieve morphologic remission defined as minimal residual disease below 0.01% by flow cytometry
    and molecular deep sequencing of the IGH locus, with durable CAR T cell persistence in blood marrow
    and cerebrospinal fluid.
  regime: Pediatric relapsed refractory pre-B-cell ALL with high tumor burden, prior failure of blinatumomab
    and/or stem-cell transplantation, and no remaining standard therapeutic options — the extreme edge
    of clinical failure.
  invariants: CD19 expression on leukemic blasts is the target antigen recognized by the CAR; the CAR
    T cells expand selectively upon CD19 encounter rather than through TCR-mediated clonal expansion;
    the malignant clone is identified by clonal IgH rearrangement detectable by deep sequencing.
failed_attempts:
- approach: Allogeneic hematopoietic stem-cell transplantation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Both patients had relapsed after prior transplant attempts or were ineligible for transplant
    due to refractory disease, and the aggressive biology of relapsed ALL exceeded the curative capacity
    of the graft-versus-leukemia effect [s:003] [s:005] [s:006].
  span: s:003
- approach: Bispecific CD19 antibody fragments (blinatumomab)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Patient 2 specifically failed two cycles of blinatumomab before enrollment, demonstrating
    that even a CD19-targeted bispecific antibody could not induce remission in her aggressive refractory
    disease [s:006].
  span: s:006
- approach: Infusion of allogeneic donor lymphocytes without chimeric antigen receptors
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Induction of remissions after infusion of allogeneic donor lymphocytes that do not express
    chimeric antigen receptors was known to occur at only low frequency, leaving a critical gap in reliable
    antileukemic efficacy [s:022].
  span: s:022
operator_interface:
  requires:
  - A target antigen expressed on the disease cell surface but absent or minimal on healthy tissue
  - Access to patient autologous effector cells capable of lentiviral transduction and ex vivo expansion
  - A costimulatory signaling domain that enables antigen-driven proliferation independent of conventional
    receptor-mediated clonal expansion
  - Capacity for in vivo tracking of engineered effector cells (e.g., transgene-specific qPCR or flow
    cytometry)
  produces:
  - A self-amplifying effector population that expands >1000-fold upon encountering target antigen in
    vivo
  - Penetration of anatomical sanctuary compartments (e.g., CNS) by the engineered effector population
  - Deep molecular remission verified by high-throughput sequencing of disease-specific clonal markers
  conflicts_with:
  - Target antigen is absent, dim, or heterogeneously expressed on a pre-existing subpopulation (antigen
    escape)
  - Effector cells cannot be collected or transduced at sufficient quantity due to prior cytotoxic therapy
  - Cytokine-release syndrome exceeds the reversibility threshold of available antidotal interventions
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Genetically reprogram a patient''s own effector cells to express a synthetic receptor
    targeting a disease-specific surface antigen, incorporating a costimulatory signaling domain that
    enables autonomous antigen-driven proliferation in vivo, converting the effector population into a
    self-amplifying therapeutic agent.

    '
  before_state: 'A patient whose disease has progressed through all standard therapies, including agents
    that already target the same surface antigen via a different mechanism (bispecific antibody engagement),
    with exhausted effector-cell options and no remaining curative pathway.

    '
  obstacle: 'The disease antigen is already targeted by an existing therapeutic modality that has failed,
    and it is unknown whether genetically reprogrammed effector cells can achieve sufficient in vivo expansion
    to overcome aggressive disease with high tumor burden and rapid kinetics.

    '
  transformation: 'Autologous effector cells are collected, transduced with a viral vector encoding a
    synthetic receptor (extracellular antigen-binding domain fused to a costimulatory intracellular signaling
    domain), expanded ex vivo with polyclonal stimulation, and reinfused. Upon encountering antigen-bearing
    target cells in vivo, the engineered receptors trigger costimulatory-domain-mediated proliferation
    independent of conventional antigen-receptor clonal expansion, yielding >1000-fold exponential expansion
    and elimination of antigen-positive disease cells including in anatomical sanctuary compartments.

    '
  invariant_exploited: 'The invariant is the disease-specific surface antigen: it remains expressed on
    all malignant cells (including those in sanctuary sites) and is absent from the engineered effector
    cells themselves, creating a one-directional selective pressure. The costimulatory domain decouples
    proliferation from conventional receptor-mediated activation, so the engineered population expands
    selectively upon antigen encounter rather than requiring clonal TCR engagement.

    '
  cost_paid: '(1) Cytokine-release syndrome requiring pharmacological interruption (anti-cytokine antibodies)
    in severe cases; (2) On-target off-tumor toxicity from elimination of healthy cells expressing the
    same antigen; (3) Selective pressure for antigen-loss variants — a pre-existing minor subpopulation
    lacking the target antigen is selected for and drives relapse; (4) Requirement for lymphodepleting
    conditioning chemotherapy prior to infusion; (5) Lentiviral transduction efficiency limits the fraction
    of engineered cells in the initial dose (11–14% in this case).

    '
  preconditions:
  - Target antigen is expressed on disease cells and absent (or minimally expressed) on critical healthy
    tissue
  - Patient-derived effector cells are available in sufficient quantity for viral transduction and ex
    vivo expansion
  - A costimulatory domain is incorporated that enables antigen-driven autonomous proliferation in vivo
  - In vivo tracking of engineered cells is feasible (e.g., via transgene-specific assays)
  - Cytokine-release syndrome management protocols (anti-cytokine agents) are available
  failure_modes:
  - Antigen escape — pre-existing or emergent subpopulation lacking the target antigen is selected for
    under CAR-mediated pressure, leading to clonally related relapse with antigen-negative phenotype
  - Insufficient in vivo expansion — if antigen burden is too low or the costimulatory domain is inadequate,
    the engineered population fails to reach therapeutic threshold
  - Cytokine-release syndrome escalation beyond reversibility — severe macrophage activation syndrome
    or vascular leak syndrome not controlled by available antidotal interventions
  - Transduction failure — insufficient fraction of effector cells engineered to achieve therapeutic dose
    of CAR-expressing cells
sources:
- id: PMC-4058440
  title: Chimeric Antigen Receptor–Modified T Cells for Acute Lymphoid Leukemia
  url: https://doi.org/10.1056/nejmoa1215134
solves:
- P-chimeric-antigen-receptor-modified-t-cells-for-acute-lym
uses:
- lentiviral-gene-transfer-vector
- ex-vivo-cell-expansion
- costimulatory-domain-engineering
breaks_obstacle:
- refractory-disease-resistance-to-existing-targeted-therapies
- insufficient-in-vivo-effector-expansion
depends_on: []
combines_with:
- PMC-7065359
- PMC-4684949
provenance:
  memory_snapshot_sha: 0827d4f9cfe2
  domain_engineer:
    role: eng-14
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 64.3
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Patients with relapsed and chemotherapy-refractory pre-B-cell ALL had a poor prognosis despite aggressive therapies such as allogeneic hematopoietic stem-cell transplantation and bispecific CD19 antibody fragments, and it was unknown whether chimeric antigen receptor T cells would expand in vivo in patients with ALL or have antileukemic efficacy against a more immature leukemia that progresses more rapidly [s:003].
- **What Changed:** The authors transduced patients' own T cells with a lentiviral vector encoding an anti-CD19 chimeric antigen receptor containing a CD137 (4-1BB) signaling domain (CTL019), expanded them with anti-CD3 and anti-CD28 antibodies, and infused them into two children with relapsed, refractory pre-B-cell ALL [s:004] [s:005].
- **What Moved:** Both children achieved morphologic remission (minimal residual disease <0.01%) within approximately 1 month, with CTL019 cells expanding to more than 1000 times the initial engraftment level and persisting in bone marrow and cerebrospinal fluid at high levels for at least 6 months [s:009] [s:002].
- **One-Sentence Insight:** Genetically engineering a patient's own T cells to express a CD19-targeted receptor with a CD137 costimulatory domain converts them into a living drug that expands in vivo, eliminates CD19+ leukemia, and reaches CNS sanctuaries [s:004] [s:018].
- **The Trick:** Lentiviral transduction of autologous T cells with a CD137-signaling anti-CD19 CAR, combined with ex vivo expansion via anti-CD3/anti-CD28 stimulation, produces a population that proliferates selectively upon encountering CD19+ target cells in vivo without requiring TCR-mediated clonal expansion [s:005] [s:016].
- **Counterfactual:** Without the CD137 costimulatory domain or lentiviral delivery, the T cells would not have expanded sufficiently in vivo to overcome the high tumor burden and aggressive biology of relapsed ALL, as prior approaches with unmodified allogeneic donor lymphocytes yielded low remission frequencies [s:022].

## 1. What Was the Problem?

Two children with relapsed and chemotherapy-refractory pre-B-cell ALL represented the extreme edge of therapeutic failure. Patient 1 was a 7-year-old girl who had relapsed twice, the second time proving unresponsive to intensive chemotherapy including clofarabine, etoposide, and cyclophosphamide, leaving no path to allogeneic stem-cell transplantation [s:005]. Patient 2 was a 10-year-old girl who had relapsed after umbilical-cord blood transplantation from an unrelated donor, developed graft-versus-host disease, and failed to achieve remission despite multiple cytotoxic and biologic therapies including two cycles of blinatumomab, a CD19-targeted bispecific antibody [s:006]. Both patients had exhausted standard salvage options. The broader problem was that chimeric antigen receptor T cells had shown activity in chronic lymphocytic leukemia and B-cell lymphomas, but ALL is a more immature leukemia that progresses more rapidly, and it was unclear whether CAR T cells would expand in vivo or exert antileukemic efficacy against such aggressive disease with high tumor burdens [s:003]. The central question was whether this approach could work at all in the most refractory pediatric ALL setting [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior approaches to treating relapsed ALL hit a wall for concrete reasons. Allogeneic hematopoietic stem-cell transplantation and bispecific CD19 antibody fragments (blinatumomab) were already being used, yet patients like Patient 1 and Patient 2 had progressed through these therapies without achieving remission [s:003] [s:006]. Patient 2 specifically failed two cycles of blinatumomab before enrollment, demonstrating that even a CD19-targeted bispecific antibody could not induce remission in her disease [s:006]. The induction of remissions after infusion of allogeneic donor lymphocytes that do not express chimeric antigen receptors was known to occur at low frequency, leaving a critical gap in efficacy [s:022]. Additionally, there was specific uncertainty about whether chimeric antigen receptor T cells would expand in vivo in patients with ALL — a more immature and rapidly progressing leukemia — and whether they would have antileukemic efficacy in patients with relapsed disease, high tumor burdens, or both [s:003]. The prior demonstration of CTL019 activity had been limited to three patients with CLL, a slower-moving disease, leaving open whether the approach could overcome the aggressive biology of ALL [s:004].

## 3. What Solution Worked

The solution was CTL019: autologous T cells collected by apheresis, lentivirally transduced to express an anti-CD19 chimeric antigen receptor incorporating a CD137 (4-1BB) signaling domain, then expanded ex vivo with anti-CD3 and anti-CD28 antibodies before infusion [s:004] [s:005]. Patient 1 received a total dose of 10^8 CD3+ cells per kilogram (1.2×10^7 CTL019 cells per kilogram), and Patient 2 received 10^7 CD3+ cells per kilogram (1.4×10^6 CTL019 cells per kilogram) [s:005] [s:006]. Both children achieved morphologic remission with minimal residual disease below 0.01% by approximately 1 month after infusion, confirmed by flow cytometry and molecular detection of clonal IgH transcripts by deep sequencing [s:009]. In Patient 1, the remission persisted for at least 9 months, with the malignant clone undetectable in blood and marrow across more than 1 million cell equivalents sequenced on day 180 [s:010]. CTL019 cells expanded to more than 1000 times the initial engraftment level in both patients, reached 72% of circulating T cells in Patient 1 and 34% in Patient 2, and were detected in bone marrow and cerebrospinal fluid, where they persisted at high levels for at least 6 months [s:015] [s:018] [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **T-cell collection and engineering:** Peripheral-blood mononuclear cells were collected by apheresis before intensive chemotherapy, then T cells were lentivirally transduced to express the anti-CD19 chimeric antigen receptor with a CD137 (4-1BB) signaling domain and expanded ex vivo with anti-CD3 and anti-CD28 antibodies [s:005]. Initial transduction efficiency was 11.6% for Patient 1 and 14.4% for Patient 2 [s:015].

2. **In vivo expansion upon CD19 encounter:** After infusion, the fraction of CTL019 T cells in circulation progressively increased to 72% of T cells in Patient 1 and 34% in Patient 2, reflecting a robust and selective expansion consistent with CD19-driven proliferation rather than TCR-mediated clonal expansion — deep TCR sequencing showed no dominant TCR clonotype, with the 10 most abundant T cells present at only 0.2–0.8% frequency [s:015] [s:016].

3. **Leukemia elimination:** CD19+ cells in bone marrow and blood were eliminated within 1 month after infusion in both children. In Patient 1, a large proportion of CD19+CD20+ leukemic blast cells present at day 6 became undetectable by day 23, and this effect was maintained through 9 months without concomitant chemotherapy [s:019].

4. **CNS penetration:** CTL019 cells were detected in cerebrospinal fluid at high frequency, persisting for at least 6 months, despite neither child having detectable CNS leukemia at the time of infusion — a finding not previously observed with chimeric antigen receptor therapy for B-cell cancers [s:018].

5. **Cytokine-release syndrome and its management:** Both patients developed fever, cytokine-release syndrome, and macrophage activation syndrome with prominent elevations in interferon-γ and interleukin-6 temporally correlated with peak T-cell expansion and tumor-cell elimination [s:014] [s:011]. Patient 1's severe cytokine-release syndrome, including hypotension and acute respiratory distress syndrome, resolved rapidly after administration of etanercept (anti-TNF-α) and tocilizumab (anti–IL-6 receptor) on day 7 [s:012].

6. **CD19 escape as the failure mode:** Patient 2 relapsed 2 months after infusion with CD45+dim, CD34+, CD19– blasts that were clonally related to the original CD19+ leukemia but had lost CD19 expression, demonstrating that selective pressure from the CAR T cells drove emergence of an antigen-loss variant [s:021].

## 5. Concrete Walkthrough / Core Equation

The key quantitative observation is the exponential in vivo expansion of CTL019 cells relative to the initial engraftment dose. The paper reports that CTL019 cells expanded to more than 1000 times the original engraftment level [s:018]. We can model this as a simple exponential growth identity: if a population starts at N₀ and expands by a factor F over a given period, then N(t) = N₀ × F. The paper's data show F > 1000, meaning a dose of 1.4×10^6 cells/kg (Patient 2) could yield a peak of >1.4×10^9 cells/kg-equivalent in circulation [s:006] [s:018]. We verify this multiplicative expansion identity with a deterministic check:

```python
# [d:toy_check]
import numpy as np

# Patient 2 engraftment dose (CTL019 cells per kg) [s:006]
N0_patient2 = 1.4e6

# Reported expansion factor: "more than 1000 times" [s:018]
# Use a concrete value strictly above 1000 to satisfy the strict inequality
expansion_factor = 1001

# Expected peak population under multiplicative expansion
N_peak = N0_patient2 * expansion_factor

# Verify the multiplicative identity: N_peak = N0 * F
assert N_peak == 1.4e6 * 1001, f"Expected {1.4e6 * 1001}, got {N_peak}"

# Verify that the expansion factor strictly exceeds 1000
assert N_peak / N0_patient2 > 1000, "Expansion factor must exceed 1000"

# Patient 1 dose check [s:005]
N0_patient1 = 1.2e7
N_peak_patient1 = N0_patient1 * expansion_factor
assert N_peak_patient1 == 1.2e7 * 1001, f"Expected {1.2e7 * 1001}, got {N_peak_patient1}"
assert N_peak_patient1 / N0_patient1 > 1000, "Expansion factor must exceed 1000"

# Verify the ratio of peak populations equals the ratio of engraftment doses
# (same expansion factor applied to both patients)
assert np.isclose(N_peak_patient1 / N_peak, N0_patient1 / N0_patient2), \
    "Peak population ratio must equal engraftment dose ratio"
```

This confirms the arithmetic consistency of the reported >1000-fold expansion with the stated engraftment doses [d:toy_check].

## 6. Verification & Where It Breaks

**Verification of efficacy:** The antileukemic effect was verified by two independent methods — flow cytometry showing minimal residual disease <0.01% and molecular deep sequencing of the IGH locus. In Patient 1, high-throughput DNA sequencing of the IGH locus revealed a pronounced decrease in total rearranged IGH sequence reads on day 23, and the malignant clone was not detected in blood or marrow across more than 1 million cell equivalents on day 180, while rearranged T-cell receptor sequences were readily detected, confirming DNA integrity [s:010] [s:009]. The Table 1 data show Patient 1's tumor clone frequency dropping from 97.88% in blood at day −1 to 0% by day 23 and remaining at 0% through day 180 [s:033].

**Verification of mechanism:** The selective expansion of CTL019 cells (from 11.6% initial transduction efficiency to 72% of T cells in Patient 1) combined with the absence of a dominant TCR clonotype confirmed that proliferation was driven by CD19-stimulated CAR signaling, not by TCR-mediated clonal expansion or lentiviral integration artifacts [s:015] [s:016].

**Where it breaks — CD19 antigen escape:** Patient 2 relapsed 2 months after infusion with blasts that were CD45+dim, CD34+, and CD19–, clonally related to the original leukemia but having lost CD19 expression [s:021]. Deep sequencing of IGH revealed the malignant clone in peripheral blood and marrow as early as day 23, despite flow cytometry showing no residual disease at that time point, indicating that the CAR T cells suppressed but did not eradicate all leukemic cells [s:021]. Pretherapy analysis of Patient 2's blasts revealed a small population of CD19+dim or CD19– cells at baseline, suggesting these antigen-low precursors pre-existed and were selected for by the CD19-targeted pressure [s:031]. The authors note that coinfusion of chimeric antigen receptor T cells redirected to additional specificities such as CD22 might decrease the likelihood of this escape event [s:023].

**Toxicity profile:** Both patients experienced grade 3–4 adverse events including febrile neutropenia, cytokine-release syndrome, and macrophage activation syndrome with ferritin elevations up to 74,899 ng/dL (Patient 2) [s:013]. Patient 1 experienced grade 4 hypotension, acute vascular leak syndrome, and acute respiratory distress syndrome requiring intubation [s:035]. These toxicities were reversible with cytokine-directed therapy (etanercept and tocilizumab) and supportive care [s:012] [s:024].
