---
schema_version: '2.1'
id: PMC-3005957
kind: solved_problem
title: Dissociable Roles of Prelimbic and Infralimbic Cortices, Ventral Hippocampus,
  and Basolateral Amygdala in the Expression and Extinction of Conditioned Fear
year: 2010
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 0f2b607596e15cd640f5f309a633243cebc7703cb3d674fe844cae67440fef38
one_sentence_insight: Prelimbic cortex drives fear expression while infralimbic cortex
  drives extinction memory, and both require shared input from amygdala and ventral
  hippocampus.
the_trick: By using angled cannula placement and carefully titrated low doses of muscimol,
  the researchers selectively inactivated either prelimbic or infralimbic cortex without
  drug spreading to the other subregion. This anatomical precision allowed the two
  subregions' opposing roles—PL promoting fear expression and IL promoting extinction—to
  be measured independently rather than averaged together.
counterfactual: Without subregion-targeted infusions, simultaneous silencing of PL
  and IL would cancel their opposing contributions, producing contradictory results
  that depend on which subregion dominates drug spread. The field's conflicting reports
  of impaired versus facilitated extinction after vmPFC inactivation would persist
  unresolved.
enabling_conditions:
- Angled cannula placement for IL to avoid overlying PL cortex
- Low-dose muscimol (0.11 nmol/0.2 µl per side) restricting spread to target structure
- Separate measurement windows for fear expression (start of extinction) and extinction
  memory (next-day drug-free retrieval)
- Histological verification of cannula placements via Nissl-stained sections
- Auditory fear conditioning paradigm isolating tone-cued fear from context fear
problem_structure:
  objects: Four bilaterally symmetric neural structures (PL, IL, BLA, vHPC) each capable
    of being selectively inactivated via targeted muscimol infusion, plus two behavioral
    readouts (freezing during extinction training, freezing during drug-free retrieval).
  unknown: The necessity mapping from each brain region to each of two independent
    processes (fear expression and extinction memory consolidation), specifically
    which regions are necessary for which process.
  constraints: PL and IL are adjacent subregions of vmPFC with overlapping anatomical
    boundaries, making selective inactivation difficult. Drug spread must be restricted
    to target tissue. Post-training inactivation must be distinguished from during-training
    inactivation to isolate consolidation from acquisition.
  objective: Establish a clean dissociation showing which brain regions are necessary
    for fear expression versus extinction memory, resolving prior contradictions in
    the literature.
  regime: In vivo rodent auditory fear conditioning and extinction paradigm with bilateral
    microinfusions; standard laboratory conditions with male Sprague-Dawley rats.
  invariants: Freezing behavior is the conserved readout across all conditions. The
    BLA serves as a common final output node receiving convergent input from PL, IL,
    and vHPC. Extinction memory is measured on a drug-free retrieval test the following
    day, ensuring no acute pharmacological confound on retrieval.
failed_attempts:
- approach: Midline or large-volume muscimol/TTX infusions into vmPFC
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Simultaneously silenced both PL and IL, which have opposing influences
    on fear expression, producing contradictory results depending on which subregion
    dominated drug spread and making it impossible to attribute effects to either
    subregion.
  span: s:004
- approach: Pharmacological blockade of BLA to test extinction memory necessity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior lesion studies were complicated by possible recovery of function
    from other structures, making it impossible to determine whether BLA activity
    was truly necessary for extinction memory or whether compensatory circuits masked
    the deficit.
  span: s:031
- approach: Ventral hippocampus studies without distinguishing tone versus context
    fear
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior work had not separated vHPC's known role in context fear from
    its potential role in auditory conditioned fear, leaving its specific contribution
    to extinction of tone-cued fear ambiguous.
  span: s:030
operator_interface:
  requires:
  - A composite system containing at least two spatially adjacent sub-components with
    opposing functional contributions to the same measurable output
  - A selective perturbation agent whose spatial spread can be titrated below the
    inter-component boundary distance
  - A behavioral or functional readout that can be independently measured at distinct
    temporal phases (e.g., expression vs. memory retrieval)
  - Histological or equivalent verification that perturbation spread remained within
    the intended sub-component boundary
  produces:
  - A dissociated necessity map assigning each sub-component to a distinct functional
    process, with shared vs. exclusive contributions identified
  - Resolution of contradictory prior findings caused by simultaneous perturbation
    of opposing sub-components
  conflicts_with:
  - Sub-components whose functional boundary is smaller than the minimum achievable
    perturbation spread
  - Systems where sub-components have redundant (not opposing) contributions, making
    selective perturbation unnecessary
  - Situations where the perturbation agent has off-target pharmacological actions
    that confound temporal-phase-specific effects
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Selectively inactivate spatially adjacent sub-components of a composite
    system using titrated low-dose perturbation confined to each sub-component, then
    measure functional output across distinct temporal phases to dissociate opposing
    contributions that were conflated under broad perturbation.

    '
  before_state: 'A composite system with at least two spatially adjacent sub-components
    (A, B) that exert opposing influences on the same output measure. Prior broad
    perturbation silenced both simultaneously, yielding contradictory or null results
    because the net effect depended on which sub-component dominated drug spread.

    '
  obstacle: 'Spatial overlap of functionally antagonistic sub-components within a
    single anatomical region causes any broad perturbation to produce sign-cancelled
    or sign-ambiguous output, making it impossible to assign necessity to either sub-component
    for any given process.

    '
  transformation: 'Apply a titrated low-dose selective perturbation agent confined
    to one sub-component at a time (via angled cannula geometry and volume-restricted
    infusion), measure the functional output at multiple temporal phases (initial
    expression, within-session acquisition, next-day retrieval), and compare across
    sub-components to identify which sub-component is necessary for which process.

    '
  invariant_exploited: 'The functional opposition (sign cancellation) between sub-components:
    when both are active they cancel, but when one is selectively removed the remaining
    sub-component''s contribution becomes visible as a directional shift in output,
    revealing its necessity for the specific process.

    '
  cost_paid: 'Requires precise anatomical targeting (angled cannula placement, histological
    verification), careful dose titration to restrict spread below inter-boundary
    distance, and a two-phase experimental design (perturbation during training +
    drug-free retrieval test next day) doubling the number of experimental conditions
    per sub-component.

    '
  preconditions:
  - At least two spatially adjacent sub-components with opposing functional signs
    on the same output
  - Perturbation agent spread can be restricted below the inter-sub-component boundary
    distance
  - Functional output is measurable at distinct temporal phases that dissociate different
    underlying processes
  - Histological verification of perturbation confinement is feasible
  failure_modes:
  - If perturbation spread exceeds the sub-component boundary, opposing contributions
    re-conflate and the dissociation is lost
  - If sub-components have redundant rather than opposing contributions, selective
    perturbation of one reveals nothing about the other
  - If the perturbation agent has off-target pharmacological actions (e.g., blocking
    consolidation processes that the agent's primary mechanism does not), temporal-phase-specific
    effects are confounded
  - If the functional output measure is insensitive to the specific process (e.g.,
    too coarse to detect within-session vs. between-session effects), the dissociation
    may be missed
sources:
- id: PMC-3005957
  title: Dissociable Roles of Prelimbic and Infralimbic Cortices, Ventral Hippocampus,
    and Basolateral Amygdala in the Expression and Extinction of Conditioned Fear
  url: https://doi.org/10.1038/npp.2010.184
solves:
- P-dissociable-roles-of-prelimbic-and-infralimbic-cortices-
uses:
- targeted_molecular_or_genetic_perturbation
breaks_obstacle:
- spatially_overlapping_antagonistic_subsystem_conflation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d6a5ea164a7c
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 61.36
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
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
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Prelimbic (PL) cortex is necessary for fear expression but not extinction memory, whereas infralimbic (IL) cortex is necessary for extinction memory but not fear expression, and both ventral hippocampus (vHPC) and basolateral amygdala (BLA) are necessary for both processes [s:025].
- **The Trick:** Using low-dose muscimol infusions targeted to individual subregions—rather than large-volume infusions into the broader ventromedial prefrontal cortex (vmPFC)—allowed the researchers to dissociate the opposing roles of PL and IL, which had been conflated in prior work [s:004].
- **Counterfactual:** Had the researchers used midline or large-volume vmPFC infusions as in earlier studies, the opposing contributions of PL (fear expression) and IL (extinction memory) would have been averaged together, producing the conflicting results that plagued the field [s:004].

## 1. What Was the Problem?

Current models of conditioned fear expression and extinction involve the basolateral amygdala (BLA), ventral medial prefrontal cortex (vmPFC), and the hippocampus (HPC), but there was significant disagreement about the specific roles of these structures [s:002]. The vmPFC is composed of the infralimbic cortex (IL) ventrally and the prelimbic cortex (PL) dorsally, and growing electrophysiological evidence suggested that IL and PL have opposite influences on fear expression and different targets within the amygdala [s:004]. Prior inactivation studies using muscimol or tetrodotoxin (TTX) into vmPFC used midline infusions or large volumes of drug, which did not allow a distinction between these subregions, and this approach may have been the cause of conflicting reports of either impairment or facilitation of extinction following vmPFC inactivation [s:004]. Similarly, pharmacological blockers administered into BLA impaired extinction memory in some studies but not others, and the ventral HPC—rather than the dorsal HPC—was known to project to vmPFC and BLA, adding another layer of regional specificity that had not been resolved [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was anatomical precision. Previous lesion and inactivation studies of vmPFC used either midline infusion or large volumes of muscimol or TTX, which simultaneously silenced both PL and IL [s:004]. Because PL and IL have opposite influences on fear expression—PL promotes it while IL inhibits it—silencing both together produced contradictory results depending on which subregion dominated the spread of the drug [s:004]. This was confirmed by the authors' own prior observation that inactivation of vmPFC (including both IL and PL) impaired both fear expression and extinction, while other labs reported that vmPFC inactivation accelerated extinction [s:026]. For the BLA, prior lesion studies were complicated by possible recovery of function from other structures, making it difficult to determine whether BLA activity was truly necessary for extinction memory [s:031]. For the vHPC, prior work had not distinguished its role in auditory conditioned fear from its known role in context fear, leaving its specific contribution ambiguous [s:030].

## 3. What Solution Worked

The researchers used small, precisely targeted doses of the GABA_A agonist muscimol to selectively inactivate IL, PL, BLA, or vHPC bilaterally in an auditory fear conditioning and extinction paradigm [s:002]. Infusions were performed 30 minutes prior to extinction training, allowing assessment of effects on both fear expression (measured at the start of the extinction session) and subsequent extinction memory (measured during a drug-free retrieval test the following day) [s:005]. For structures showing impairments in extinction memory, post-extinction infusions were also performed to dissociate acquisition versus consolidation processes [s:005]. The key methodological advance was the use of angled cannula placement for IL to avoid the overlying PL cortex, and carefully titrated low doses of muscimol (0.11 nmol/0.2 μl per side for IL, PL, and BLA; 2.2 nmol/0.25 μl per side for vHPC) to restrict drug spread to the target structure [s:007][s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **IL inactivation spared fear expression but impaired extinction.** Muscimol infusion into IL did not affect freezing at the start of extinction training (MUS: 58.5%, SAL: 50.76%, p=0.56), confirming IL is not necessary for fear expression [s:014]. However, IL-inactivated rats showed more freezing than controls in trial blocks 4–8 during extinction training (all p<0.05), indicating impaired within-session acquisition of extinction [s:014]. On the drug-free retrieval test the next day, IL-inactivated rats showed significantly higher freezing in trial blocks 1–2 (all p<0.05), confirming impaired extinction memory [s:015]. Critically, post-hoc matching of freezing levels at the end of extinction training showed that even when acquisition was equivalent, IL-inactivated rats still had impaired retrieval, suggesting IL is specifically necessary for extinction memory consolidation rather than just acquisition [s:016].

2. **PL inactivation reduced fear expression but spared extinction memory.** Muscimol infusion into PL significantly reduced freezing from the start of the extinction session (main effect of group: F₁,₂₃=23.8, p<0.0001), with less freezing in trial blocks 1–5 (all p<0.05) [s:018]. On the drug-free retrieval test, PL-inactivated rats showed freezing levels identical to controls (no effect of group: F₁,₂₃=0.48, p=0.49), indicating PL is not necessary for extinction memory [s:018]. This establishes PL as a critical node for fear expression but not for the plasticity underlying extinction [s:028].

3. **BLA inactivation reduced fear expression and impaired extinction memory.** BLA muscimol caused a significant reduction in freezing during early extinction trial blocks 1–3 (all p<0.05) [s:020]. On retrieval, BLA-inactivated rats froze significantly more than controls in trial blocks 1–3 (all p<0.05), confirming BLA is necessary for extinction memory [s:020]. The near-complete reduction in freezing with BLA inactivation supports a model where BLA is the "common final path" for fear expression, receiving convergent input from PL and vHPC [s:034].

4. **vHPC inactivation reduced fear expression and impaired extinction memory.** vHPC muscimol reduced freezing during trial blocks 1–7 and 10 of extinction training (all p<0.05) [s:022]. On retrieval, vHPC-inactivated rats showed significantly more freezing in trial blocks 2–4 (all p<0.05), indicating impaired extinction memory [s:022]. This suggests vHPC activity during extinction training is required for subsequent expression of extinction memory, perhaps via potentiation of vHPC inputs to mPFC [s:030].

5. **Post-training inactivation had no effect in any structure.** Infusing muscimol immediately after extinction training into IL, BLA, or vHPC did not impair extinction memory (all p>0.4 for group effects), indicating that the critical processing window is during, not after, extinction training [s:024]. This contrasts with NMDA antagonist studies in vmPFC that showed post-training impairment, possibly due to off-target pharmacological actions of those drugs [s:033].

## 5. Concrete Walkthrough / Core Equation

The paper's central finding is a dissociation: PL inactivation reduces fear expression but does not impair extinction memory, while IL inactivation does not affect fear expression but does impair extinction memory [s:025]. We can model this as a simple binary-state system where each brain region contributes a boolean flag to two independent processes: **fear expression** and **extinction memory**. The key identity to verify is that the set of regions necessary for fear expression {PL, BLA, vHPC} is distinct from the set necessary for extinction memory {IL, BLA, vHPC}, with BLA and vHPC shared and PL/IL exclusive to their respective processes [s:025][s:042].

```python
# [d:toy_check]
import numpy as np

# Define regions and their necessity for each process (1 = necessary, 0 = not necessary)
# Based on paper findings: PL necessary for fear expression only,
# IL necessary for extinction memory only, BLA and vHPC necessary for both
regions = ['PL', 'IL', 'BLA', 'vHPC']
fear_expression   = np.array([1, 0, 1, 1])  # PL, BLA, vHPC necessary [s:025]
extinction_memory = np.array([0, 1, 1, 1])  # IL, BLA, vHPC necessary [s:025]

# Verify the dissociation: PL and IL are mutually exclusive in their necessity
assert fear_expression[0] == 1 and extinction_memory[0] == 0, "PL must be necessary for fear but not extinction"
assert fear_expression[1] == 0 and extinction_memory[1] == 1, "IL must be necessary for extinction but not fear"

# Verify shared regions: BLA and vHPC are necessary for both
assert fear_expression[2] == 1 and extinction_memory[2] == 1, "BLA must be necessary for both"
assert fear_expression[3] == 1 and extinction_memory[3] == 1, "vHPC must be necessary for both"

# Verify the sets are distinct (not identical)
assert not np.array_equal(fear_expression, extinction_memory), "The two sets must differ"

# Verify overlap size is exactly 2 (BLA and vHPC)
overlap = np.sum(fear_expression & extinction_memory)
assert overlap == 2, f"Expected 2 shared regions, got {overlap}"
```
`[d:toy_check]`

## 6. Verification & Where It Breaks

The findings were verified through multiple converging measures: freezing behavior (percentage of tone presentation) and bar-press suppression ratios both showed consistent patterns across all four structures [s:012]. Locomotor activity and anxiety were controlled for in open field tests, confirming that reduced freezing with PL, BLA, or vHPC inactivation was not due to motor impairment or altered anxiety [s:011][s:014]. Cannula placements were verified histologically with Nissl-stained coronal sections at 40 μm [s:008]. However, the study has limitations. The post-training inactivation experiments used a shortened extinction session (30 min instead of 60 min) to try to interrupt early consolidation, yet no impairment was found in any structure—this may reflect insufficient sensitivity of muscimol to block consolidation processes that NMDA antagonists can disrupt, possibly due to off-target pharmacological actions of those drugs [s:024][s:033]. The role of vHPC in tone versus context fear could not be fully disentangled, as the study used an auditory conditioning paradigm within a fixed context [s:030]. Additionally, the study used only male Sprague-Dawley rats, limiting generalizability [s:006]. The findings map onto human anxiety disorders like PTSD, where patients show deactivation in vmPFC (homologous to rodent IL) and HPC coupled with hyperactivation of dorsal anterior cingulate cortex (homologous to rodent PL) [s:036].
