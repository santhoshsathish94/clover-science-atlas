---
schema_version: '2.1'
id: PMC-4834717
kind: solved_problem
title: 'Phase I Study of Single-Agent Anti–Programmed Death-1 (MDX-1106) in Refractory
  Solid Tumors: Safety, Clinical Activity, Pharmacodynamics, and Immunologic Correlates'
year: 2010
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2139d4f6ded5472d5cb68dde577b1a4a7007bd78a38756206281d6e4e5d429f4
one_sentence_insight: Blocking the PD-1 inhibitory checkpoint on activated T cells
  with a fully human IgG4 antibody is safe in heavily pretreated cancer patients and
  produces durable tumor regressions.
the_trick: Rather than trying to boost T cell numbers or affinity, the investigators
  simply blocked an existing inhibitory signal—PD-1 engagement by its ligand B7-H1—thereby
  reinvigorating T cells already present in the tumor microenvironment. This released
  the "brakes" on endogenous antitumor immunity without triggering the severe autoimmune
  toxicity seen with CTLA-4 blockade, because PD-1 knockout mice show only modest
  late-onset autoimmunity unlike the early lethality of CTLA-4 knockouts.
counterfactual: Without PD-1 blockade, these 39 patients with treatment-refractory
  disease (median four prior therapies) had no remaining standard options and no mechanism
  to convert a fully immunosuppressive tumor microenvironment into one permissive
  for immune-mediated tumor regression. Without the safety advantage of PD-1 over
  CTLA-4 targeting, the dose-escalation would have been constrained by unacceptable
  autoimmune toxicity, preventing the sustained >70% receptor occupancy needed for
  durable responses.
enabling_conditions:
- PD-1 is expressed on antigen-activated and exhausted T cells within the tumor microenvironment,
  providing a pre-existing but suppressed antitumor T cell population to reinvigorate.
- B7-H1, the predominant PD-1 ligand, is highly upregulated in many human tumors,
  confirming the PD-1:B7-H1 axis is actively exploited by tumors to suppress immunity.
- PD-1 knockout mice show only modest late-onset strain- and organ-specific autoimmunity
  (not early lethality), establishing a preclinical safety margin for therapeutic
  blockade.
- MDX-1106 IgG4 with S228P hinge mutation minimizes complement-mediated and cellular
  cytolytic functions, preventing antibody-mediated destruction of PD-1-expressing
  T cells.
- Sustained >70% PD-1 receptor occupancy on circulating T cells is achievable with
  a single infusion despite a serum half-life of only 12–20 days, enabling durable
  checkpoint release.
problem_structure:
  objects: A fully human IgG4 monoclonal antibody (MDX-1106) targeting the PD-1 inhibitory
    receptor on T lymphocytes; the PD-1:B7-H1 and PD-1:B7-DC ligand-receptor pairs;
    circulating CD3+ and CD8+ T cell subsets; tumor-infiltrating lymphocytes; tumor
    cells expressing B7-H1 on their surface.
  unknown: The maximum tolerated dose, safety profile (dose-limiting toxicities, autoimmune
    events), pharmacodynamic receptor occupancy duration, and clinical objective response
    rate of single-agent PD-1 blockade in heavily pretreated patients with solid tumors.
  constraints: Patients must be refractory to all standard therapies (median four
    prior regimens). The antibody must not deplete PD-1+ T cells (IgG4 S228P hinge
    chosen to avoid ADCC/CDC). Receptor occupancy must exceed ~70% to achieve functional
    checkpoint blockade. Toxicity must remain below the threshold seen with anti-CTLA-4
    therapy.
  objective: Demonstrate that a single infusion of anti-PD-1 antibody is safe (no
    dose-limiting toxicity), achieves sustained PD-1 receptor occupancy, and produces
    durable tumor regressions in treatment-refractory cancers, thereby validating
    PD-1 as a therapeutic immune checkpoint target.
  regime: Phase I dose-escalation in heavily pretreated (median four prior therapies)
    patients with advanced metastatic solid tumors; small sample (N=39) not powered
    for efficacy; single-agent monotherapy without combination partners.
  invariants: PD-1 expression on activated and exhausted tumor-infiltrating T cells
    is conserved across tumor types. The PD-1:B7-H1 interaction is the dominant inhibitory
    axis exploited by tumors. Tumor B7-H1 membranous expression correlates with response,
    identifying a biomarker-enriched subpopulation.
failed_attempts:
- approach: Cancer vaccine strategies designed to actively boost endogenous antitumor
    T cell responses
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Active immunotherapeutic strategies such as cancer vaccines had been
    far less successful than passive immunotherapies like monoclonal antibodies directed
    against tumor or vascular cell surface molecules, failing to generate sufficient
    antitumor T cell responses in advanced cancer patients.
  span: s:005
- approach: Anti-CTLA-4 inhibitory checkpoint blockade
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Anti-CTLA-4 therapy produced objective tumor regressions including
    durable complete responses, but was associated with a significant frequency of
    severe autoimmune toxicities, as anticipated from the uncontrolled lymphoproliferation
    observed in CTLA-4 null mice, making it unsuitable as a broadly safe monotherapy.
  span: s:006
operator_interface:
  requires:
  - A target-bound inhibitory receptor expressed on effector cells within the lesion
    microenvironment
  - A high-affinity blocking agent (KD ≪ physiological ligand concentration) that
    sterically occludes both known ligand-binding interfaces
  - Sustained receptor occupancy (>70%) achievable with a single or limited number
    of administrations
  - Pre-existing tissue-resident effector cells specific to the target system (not
    requiring de novo recruitment)
  produces:
  - Reinvigoration of pre-existing effector cells at the target site, converting an
    immunosuppressive microenvironment to a permissive one
  - Durable regression of established structures via endogenous effector mechanisms
    rather than exogenous cytotoxicity
  - Biomarker-stratifiable response signal (ligand expression on target structures
    predicts responder status)
  conflicts_with:
  - Target structures lacking expression of the cognate ligand for the blocked receptor
    (no response observed when ligand is absent)
  - Systems where effector cells have been depleted or exhausted beyond reinvigoration
    capacity
  - Contexts requiring rapid cytoreduction (single-agent checkpoint blockade acts
    too slowly for acute crises)
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Selectively block a single inhibitory receptor–ligand interaction
    on effector elements within a target system, releasing endogenous corrective activity
    without adding exogenous effector mass.

    '
  before_state: 'A target system (e.g., a structured mass) is embedded in a microenvironment
    where pre-existing effector elements are present but held in a suppressed state
    by an active inhibitory receptor–ligand signal, preventing them from acting on
    the target despite retained specificity.

    '
  obstacle: 'The system''s own regulatory architecture contains a high-affinity inhibitory
    checkpoint that suppresses effector activity; prior attempts to boost effector
    quantity or affinity (e.g., activating signals, vaccines) failed because the dominant
    bottleneck is the inhibitory signal, not effector insufficiency.

    '
  transformation: 'Apply a high-affinity blocking agent that occupies the inhibitory
    receptor, sterically occluding its ligand-binding interface(s), thereby removing
    the suppressive signal from pre-existing effector elements without depleting them
    or triggering the broader systemic activation that would result from blocking
    a more broadly acting regulatory node.

    '
  invariant_exploited: 'The inhibitory pathway is selectively upregulated at the target
    site (ligand overexpression on target structures) and the inhibitory receptor
    is restricted to antigen-experienced effector cells, creating a spatial and cellular
    selectivity that spares systemic homeostatic regulation mediated by parallel inhibitory
    pathways.

    '
  cost_paid: 'Loss of one layer of peripheral tolerance (autoimmune risk, though lower
    than blocking a more broadly acting checkpoint); requirement for sustained receptor
    occupancy over months; inability to achieve rapid cytoreduction; dependence on
    pre-existing effector specificity (no de novo clonal expansion guaranteed).

    '
  preconditions:
  - Inhibitory receptor is expressed on effector cells physically present at the target
    site
  - Target structures express the cognate ligand at sufficient density to engage the
    receptor
  - Effector cells retain functional specificity for target antigens (not terminally
    exhausted beyond reinvigoration)
  - Blocking agent achieves and sustains high receptor occupancy (>70%) with acceptable
    selectivity relative to parallel inhibitory pathways
  failure_modes:
  - Target structures do not express the cognate ligand, leaving the inhibitory axis
    unengaged and no reinvigoration triggered
  - Effector cells are depleted or exhausted beyond the capacity of checkpoint release
    to restore function
  - Parallel inhibitory pathways compensate, re-suppressing effectors despite single-node
    blockade
  - Autoimmune toxicity from loss of peripheral tolerance becomes dose-limiting when
    occupancy is extended to multidose regimens
sources:
- id: PMC-4834717
  title: 'Phase I Study of Single-Agent Anti–Programmed Death-1 (MDX-1106) in Refractory
    Solid Tumors: Safety, Clinical Activity, Pharmacodynamics, and Immunologic Correlates'
  url: https://doi.org/10.1200/jco.2009.26.7609
solves:
- P-phase-i-study-of-single-agent-anti-programmed-death-1-md
uses:
- immune-checkpoint-blockade
breaks_obstacle:
- targeted-panel-blindness-to-novel-agent
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bee6463f877f
  domain_engineer:
    role: eng-14
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 58.02
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-11
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-05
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
    score: 5
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Blocking the PD-1 inhibitory checkpoint on activated T cells with a fully human IgG4 antibody (MDX-1106) is safe in heavily pretreated cancer patients and produces durable tumor regressions, proving that releasing the "brakes" on endogenous antitumor immunity can eliminate established metastatic cancers [s:001][s:004].
- **The Trick:** Rather than trying to boost T cell numbers or affinity, the investigators simply blocked an existing inhibitory signal—PD-1 engagement by its ligand B7-H1—thereby reinvigorating T cells already present in the tumor microenvironment without triggering the severe autoimmune toxicity seen with CTLA-4 blockade [s:006][s:007].
- **Counterfactual:** Without PD-1 blockade, these 39 patients with treatment-refractory disease (median four prior therapies) had no remaining standard options; the trial demonstrated that even a single antibody infusion achieving sustained >70% PD-1 receptor occupancy could convert a fully immunosuppressive tumor microenvironment into one permissive for immune-mediated tumor regression [s:003][s:016].

## 1. What Was the Problem?
Patients with advanced metastatic melanoma, colorectal cancer, castrate-resistant prostate cancer, non–small-cell lung cancer, or renal cell carcinoma who had progressed through multiple prior therapies faced essentially no curative options [s:009][s:016]. The tumors had developed mechanisms to evade the adaptive immune response, and the inhibitory coreceptor PD-1, expressed on antigen-activated and exhausted T cells, was one such mechanism exploited by tumors [s:007]. B7-H1, the predominant ligand for PD-1, is highly upregulated in many human tumors and its expression is associated with poor outcome for patients with certain epithelial cancers [s:007]. The challenge was to safely block this PD-1:B7-H1 interaction in humans to release the brakes on antitumor immunity without causing uncontrolled autoimmune toxicity [s:006][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Active immunotherapeutic strategies designed to enhance endogenous antitumor responses, such as cancer vaccines, had been far less successful than passive immunotherapies like monoclonal antibodies directed against tumor or vascular cell surface molecules [s:005]. The most extensively studied inhibitory T cell coreceptor, CTLA-4, had been evaluated in patients with advanced cancers and resulted in objective tumor regressions including durable complete responses [s:006]. However, anti–CTLA-4 therapy was associated with significant frequency of severe autoimmune toxicities, as anticipated from the uncontrolled lymphoproliferation observed in CTLA-4 null mice [s:006]. PD-1 knockouts demonstrate only modest late-onset strain- and organ-specific autoimmunity, in contrast to early lethality in CTLA-4 knockout mice, suggesting that PD-1 blockade might provide antitumor efficacy with a safer toxicity profile [s:007]. The bottleneck was translating this preclinical safety advantage into demonstrated clinical activity in treatment-refractory human patients [s:007].

## 3. What Solution Worked
MDX-1106, a genetically engineered fully human IgG4 monoclonal antibody specific for human PD-1, was administered as a single intravenous infusion in dose-escalating cohorts (0.3, 1, 3, or 10 mg/kg) to 39 patients with advanced metastatic cancers [s:002][s:008]. The antibody binds PD-1 with high affinity (KD = 2.6 nmol/L), blocks its interactions with both B7-H1 and B7-DC, and enhances tumor antigen-specific T cell proliferation and cytokine secretion in vitro [s:008]. Anti–PD-1 was well tolerated: no dose-limiting toxicities were observed after a single dose, and only one serious adverse event (inflammatory colitis) occurred among all treated patients [s:017][s:025]. One durable complete response in colorectal cancer and two partial responses in melanoma and renal cell carcinoma were observed, along with significant lesional tumor regressions in two additional patients [s:003][s:019]. Pharmacodynamic analysis showed sustained mean occupancy of >70% of PD-1 molecules on circulating T cells for ≥2 months following infusion, regardless of dose [s:003][s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Target identification and antibody design:** MDX-1106 was engineered to bind human PD-1 with high affinity (KD = 2.6 nmol/L) and block interactions with both B7-H1 and B7-DC ligands, using an IgG4 isotype with an S228P hinge mutation to minimize cellular and complement-mediated cytolytic functions [s:008].
2. **Dose escalation and safety assessment:** Thirty-nine patients received single infusions at 0.3, 1, 3, or 10 mg/kg in six-patient cohorts, with toxicity evaluation weekly for 8 weeks; no dose-limiting toxicities occurred and no human antihuman antibodies developed [s:010][s:017].
3. **Pharmacodynamic validation:** Flow cytometric analysis of serially collected blood demonstrated that PD-1 occupancy on circulating CD3+ T cells reached mean peak occupancy of 85% (range, 70% to 97%) at 4 to 24 hours and maintained a mean plateau occupancy of 72% (range, 59% to 81%) at ≥57 days post-infusion, despite serum half-life of only 12 to 20 days [s:024].
4. **Clinical response assessment:** Patients were restaged by RECIST 1.0 at 8 and 12 weeks; one colorectal cancer patient achieved complete response persisting 21+ months, and two patients (melanoma, RCC) achieved partial responses lasting 3+ and 16+ months respectively [s:011][s:019].
5. **Mechanistic confirmation:** Tumor biopsies from a responding melanoma patient revealed a moderate post-treatment infiltration of CD8+ T cells not present pre-treatment, confirming that tumor regression was accompanied by immune cell infiltration [s:021][s:035].
6. **Biomarker correlation:** Among nine patients with available tumor biopsies, four exhibited membranous B7-H1 staining on tumor cells; three of these four experienced tumor regressions, while none of the five patients whose tumors failed to express B7-H1 at the cell surface showed clinical response [s:020].

## 5. Concrete Walkthrough / Core Equation
Consider the PD-1 receptor occupancy model: if MDX-1106 binds PD-1 with high affinity and the in vitro data show that 0.04 µg/mL MDX-1106 is sufficient to occupy >70% PD-1 molecules on T cells, we can verify the occupancy relationship using a simple binding equation [d:toy_check]. The occupancy follows a saturable binding curve where occupancy = [Ab] / ([Ab] + KD), with KD = 2.6 nmol/L. Converting to mass concentration using typical molecular weights, we can check that the reported threshold concentration yields the stated occupancy.

```python
# [d:toy_check]
import numpy as np

# Given: KD = 2.6 nmol/L, threshold concentration = 0.04 µg/mL
# Convert 0.04 µg/mL to nmol/L (IgG4 MW ≈ 150 kDa)
MW_IgG4 = 150000  # g/mol
conc_ug_per_mL = 0.04
conc_nmol_per_L = (conc_ug_per_mL * 1e-3) / (MW_IgG4 * 1e-9) * 1e6  # µg/mL to nmol/L

KD_nmol = 2.6  # nmol/L

# Calculate occupancy using binding equation
occupancy = conc_nmol_per_L / (conc_nmol_per_L + KD_nmol)

# Verify occupancy > 70% as stated in paper
assert occupancy > 0.70, f"Occupancy {occupancy:.2%} should exceed 70%"
print(f"Calculated occupancy: {occupancy:.2%}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The trial verified safety through systematic dose escalation with weekly toxicity monitoring for 8 weeks, confirming no dose-limiting toxicities and only one serious adverse event (inflammatory colitis) among 39 patients [s:010][s:017]. Clinical activity was verified by RECIST 1.0 criteria at 8 and 12 weeks, with durable responses persisting 16+ to 21+ months in three patients [s:011][s:019]. Pharmacodynamic verification used flow cytometric PD-1 occupancy assays demonstrating sustained >70% receptor occupancy for ≥2 months [s:024]. However, the correlation between membranous B7-H1 expression and response was observed in only nine patients, limiting its predictive power [s:020]. The trial was not powered for efficacy as a primary endpoint, and the small sample size (39 patients) means response rates cannot be precisely estimated [s:026]. Immune-related adverse events appeared less frequent and milder than with anti–CTLA-4 therapy, but expanded experience with multidose anti–PD-1 treatment will be necessary to make direct comparisons [s:025]. The mechanism likely involves redistribution of lymphocyte subsets from blood into tumor sites, as evidenced by the acute decline in circulating CD3+ T cell numbers post-treatment coinciding with CD8+ T cell infiltration in regressing tumors [s:027][s:022].
