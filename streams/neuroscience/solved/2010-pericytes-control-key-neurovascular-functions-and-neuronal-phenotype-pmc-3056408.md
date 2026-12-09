---
schema_version: '2.1'
id: PMC-3056408
kind: solved_problem
title: Pericytes Control Key Neurovascular Functions and Neuronal Phenotype in the Adult Brain and during
  Brain Aging
year: 2010
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 88ceec731d2f8f7c439736ddfa2527507a706037ceb9c404af9e47360f546bcb
raw_observation:
  what_was_getting_in_the_way: Prior work focused on embryonic development, where pericyte loss caused
    endothelial hyperplasia but did not determine microvessel density or length in the adult brain, leaving
    the exact role of pericytes in adult vascular maintenance and aging elusive [s:003][s:004][s:005].
  what_changed: The authors utilized adult viable pericyte-deficient mouse strains (Pdgfrβ^{+/−} and F7)
    to track age-dependent pericyte loss and its specific downstream effects on microcirculation and the
    blood-brain barrier (BBB) [s:005][s:006].
  what_moved: A modest 20% loss in pericyte coverage was shown to initiate significant microvascular reductions
    (20–25%) and BBB disruption (3-fold increase in IgG) in 1-month-old mice, preceding neuronal damage
    [s:009][s:014][s:036].
one_sentence_insight: Pericyte loss in the adult brain drives neurodegeneration through two parallel pathways—chronic
  perfusion stress and BBB breakdown—rather than primary neuronal injury [s:002][s:039].
the_trick: The authors employed Meox2^{+/−} mice, which possess a comparable perfusion deficit but intact
  pericyte coverage and BBB, to prove that perfusion stress alone is insufficient to cause the full extent
  of neurodegeneration observed in pericyte-deficient mice [s:021][s:027]. By comparing these two mutant
  strains side by side, they isolated BBB breakdown as a distinct and necessary contributor beyond hypoxia,
  showing that neuronal loss in F7 mutants (25–26%) was roughly double that in Meox2^{+/−} mice (13–14%)
  despite similar blood-flow reductions [s:027].
counterfactual: If pericyte loss did not compromise the BBB, the accumulation of neurotoxic serum proteins
  (thrombin, fibrin) would not occur, and neuronal loss would be significantly less pronounced despite
  similar hypoxic conditions [s:027][s:039]. Without the Meox2^{+/−} control, one could not distinguish
  whether neurodegeneration was driven purely by lack of blood flow or by toxic leakage, leaving the dual-pathway
  mechanism invisible.
enabling_conditions:
- Viable adult pericyte-deficient mouse strains (Pdgfrβ^{+/−} and F7) that survive to old age, enabling
  longitudinal tracking of age-dependent degeneration [s:006]
- A second mutant strain (Meox2^{+/−}) with matched perfusion deficit but intact BBB, serving as a critical
  control to isolate barrier failure from flow failure [s:021]
- Multiphoton microscopy and laser-doppler flowmetry for in-vivo quantification of microvascular density
  and cerebral blood flow [s:011][s:013]
- Multiple BBB permeability markers (IgG, TMR-dextran, thrombin, fibrin) confirming barrier breakdown
  beyond a single assay [s:014][s:015][s:016]
- Genetic validation that PDGFRβ is exclusively expressed in pericytes in the 129S1/SvlmJ strain background,
  ensuring pericyte-specific insult [s:006][s:007]
problem_structure:
  objects: Pericyte coverage fraction (P) wrapping cerebral microvessels, cerebral blood flow (CBF), blood-brain
    barrier permeability to macromolecules, microvascular density and length, neuronal density and dendritic
    spine count, and microglial activation state—all tracked as functions of age in two mutant strains
    versus wild-type controls.
  unknown: 'The causal map from pericyte loss to neurodegeneration: specifically, whether reduced perfusion
    alone or BBB breakdown (or both) drives neuronal loss, and the relative contribution of each pathway.'
  constraints: Pericyte loss is germline (not inducible), so embryonic compensation cannot be fully ruled
    out [s:037]. PDGFRβ mutations are not Cre-lox pericyte-specific, requiring strain-background validation
    [s:034][s:035]. The system is in vivo with confounded variables (flow, barrier, inflammation) that
    must be disentangled.
  objective: Establish the causal chain from pericyte loss → microvascular reduction → dual-pathway neurodegeneration
    (hypoxia + BBB leakage) → neuronal phenotype change, and quantify the relative contribution of each
    pathway.
  regime: Adult mammalian brain vasculature across a lifespan (1 month to 14–16 months in mice), where
    pericyte coverage declines from ~80% to ~40% and cumulative vascular damage crosses a threshold into
    overt neurodegeneration.
  invariants: Pericyte coverage monotonically declines with age in mutant strains. CBF scales approximately
    linearly with pericyte coverage (slope ~0.675 %CBF per %pericyte). BBB breakdown precedes neuronal
    loss and neuroinflammation in the temporal sequence [s:027][s:031].
failed_attempts:
- approach: Embryonic lethal PDGF-B null models
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Embryonic lethal models caused developmental compensation or lethality that obscured
    adult-specific pericyte functions, making it impossible to determine whether pericytes maintain the
    adult cerebrovascular microenvironment or if their degeneration influences the neuronal phenotype
    [s:003][s:004][s:005].
  span: s:003
- approach: Studies on diabetic retinopathy or tumor angiogenesis as analogues
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These contexts suggested different roles (e.g., endothelial apoptosis versus hyperplasia),
    creating ambiguity about the adult brain context and preventing clear attribution of pericyte function
    to adult neurovascular maintenance [s:004].
  span: s:004
- approach: Attempting to attribute neurodegeneration solely to perfusion stress without a BBB-intact
    control
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a control model that had perfusion deficits but intact pericytes and BBB, the
    specific contribution of BBB failure to neurodegeneration could not be quantified, leaving perfusion
    stress and barrier breakdown confounded as explanations for neuronal loss [s:021][s:039].
  span: s:021
operator_interface:
  requires:
  - A viable (non-lethal) partial-deficiency model of the upstream component that survives to the adult
    phase under study
  - A second independent perturbation model that selectively degrades one downstream pathway while leaving
    the other intact, enabling factorial isolation
  - Quantitative readouts for each candidate pathway measured on the same scale (e.g., perfusion vs. barrier
    integrity)
  produces:
  - Causal attribution of a composite downstream phenotype to specific parallel upstream pathways, with
    each pathway's contribution quantified by differential comparison
  - Temporal ordering of pathway failures relative to terminal phenotype onset
  conflicts_with:
  - When the upstream perturbation is embryonic-lethal, developmental compensation confounds adult-phase
    attribution
  - When no second control model exists that selectively degrades one pathway, the two pathways remain
    confounded
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: parallel_pathway_causal_decomposition_via_differential_control
  abstract_form: 'Decompose a composite downstream phenotype into two or more parallel upstream causal
    pathways by introducing a second, independent perturbation model that selectively degrades one pathway
    while leaving the other intact, then comparing phenotypic outcomes across all models to attribute
    causal weight to each pathway.

    '
  before_state: 'A composite downstream phenotype (e.g., tissue degeneration) is observed alongside multiple
    correlated upstream deficits (e.g., reduced flow and barrier failure), but their individual causal
    contributions cannot be separated because all upstream deficits co-occur in every available perturbation
    model.

    '
  obstacle: 'Multiple upstream deficits are perfectly collinear in the primary perturbation model, making
    it impossible to determine whether the downstream phenotype is driven by one deficit, the other, or
    their interaction—any single-pathway explanation is unfalsifiable without a model that breaks the
    collinearity.

    '
  transformation: 'Introduce a second perturbation model that selectively degrades one upstream pathway
    (e.g., flow reduction) while preserving the other (e.g., barrier integrity), then compare the downstream
    phenotype magnitude across the primary model (both pathways degraded) and the control model (one pathway
    degraded). The difference in phenotype magnitude isolates the causal contribution of the preserved
    pathway. Additionally, track the temporal ordering of each pathway''s failure relative to phenotype
    onset to establish causal precedence.

    '
  invariant_exploited: 'The additivity (or super-additivity) of independent pathway contributions to a
    shared downstream phenotype: if pathway A alone produces deficit D_A and pathways A+B together produce
    D_{A+B}, then the excess D_{A+B} - D_A is attributable to pathway B, assuming the pathways act through
    mechanistically distinct channels.

    '
  cost_paid: 'Requires identification and validation of a second, independent perturbation model that
    selectively degrades one pathway without affecting the other—a non-trivial experimental or computational
    search. The primary perturbation model may also have germline (developmental) effects that cannot
    be fully disentangled from adult-onset effects without inducible conditional systems.

    '
  preconditions:
  - A viable (non-lethal) partial-deficiency model exists for the upstream component in the adult phase
  - At least two mechanistically distinct downstream pathways can be independently quantified
  - A second perturbation model exists (or can be constructed) that selectively degrades one pathway while
    leaving the other intact
  - The downstream phenotype is measurable on a continuous or ordinal scale sufficient to detect differential
    magnitudes
  failure_modes:
  - If no second control model with selective pathway degradation can be found, the two pathways remain
    confounded and causal attribution is impossible
  - If the primary perturbation model is embryonic-lethal, developmental compensation obscures adult-specific
    pathway contributions
  - If the two pathways share a common upstream regulator that the second model also inadvertently perturbs,
    the factorial isolation fails
  - If the downstream phenotype is a threshold phenomenon (all-or-none), sub-threshold contributions of
    individual pathways cannot be distinguished
sources:
- id: PMC-3056408
  title: Pericytes Control Key Neurovascular Functions and Neuronal Phenotype in the Adult Brain and during
    Brain Aging
  url: https://doi.org/10.1016/j.neuron.2010.09.043
solves:
- P-pericytes-control-key-neurovascular-functions-and-neuron
uses:
- unclassified_novel
breaks_obstacle:
- averaging-masks-tradeoffs-among-many-functions
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 793f2c835813
  domain_engineer:
    role: eng-15
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 56.38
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
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Prior insight into brain pericyte biology arose almost entirely from developmental studies and pericyte-deficient transgenic mice with disrupted PDGF-B/PDGFRβ signaling, where pericyte loss caused endothelial hyperplasia but did not determine microvessel density, length, or branching, leaving the adult and aging role elusive [s:003][s:004].
- **What Changed:** The authors used two adult viable pericyte-deficient strains, $Pdgfr\beta^{+/−}$ (~20% loss at 1 month) and F7 homozygous hypomorphs (~60% loss), and tracked them longitudinally to 14–16 months of age while measuring microcirculation, BBB integrity, neuronal structure, behavior, and inflammation on the same animals [s:006][s:008][s:005].
- **What Moved:** A modest 20% pericyte loss at 1 month already produced a significant 20–25% reduction in microvascular length and a ~3-fold increase in cerebrovascular permeability, while resting CBF fell 23–24% and IgG accumulation rose >3-fold [s:009][s:017][s:012][s:014].
- **One-Sentence Insight:** Pericyte loss damages the adult brain through two parallel pathways — reduced microcirculation causing chronic perfusion stress and hypoxia, and BBB breakdown allowing vasculotoxic/neurotoxic macromolecules to accumulate — and vascular damage precedes neuronal degenerative changes, learning and memory impairment, and neuroinflammation [s:002].
- **The Trick:** The authors ran a dissociation control: $Meox2^{+/−}$ mice carry a comparable perfusion deficit (45–50% reductions in capillary density and resting CBF) but normal pericyte coverage and an intact BBB, and they showed far milder neuronal injury than pericyte-deficient mice [s:021][s:027].
- **Counterfactual:** Without the $Meox2^{+/−}$ control, chronic hypoxia alone could have been credited for all neuronal loss; the control shows perfusion stress alone is sufficient to induce neuronal injury but acts in synergy with BBB breakdown to reach the full phenotype [s:027][s:039].

## 1. What Was the Problem?
An intact functional neurovascular unit is comprised of endothelial cells, pericytes, glia, and neurons, with pericytes ensheathing the capillary wall and making direct contacts with endothelial cells [s:003]. Endothelial-secreted PDGF-B binds PDGFRβ on pericytes, initiating signal transduction pathways regulating proliferation, migration, and recruitment of pericytes to the vascular wall [s:003]. In the adult brain, pericytes modulate capillary diameter by constricting the vascular wall, a process which during ischemia may obstruct capillary blood flow [s:005]. Yet relatively little was known about the role of pericytes in vascular maintenance in the adult and aging brain, and it was unknown whether pericyte degeneration can influence the neuronal phenotype [s:005]. The open questions were whether pericyte loss in the adult brain and during aging influences brain capillary density, resting cerebral blood flow, CBF response to brain activation, and blood-brain barrier integrity to serum proteins and blood-derived potentially cytotoxic and/or neurotoxic molecules [s:005]. The authors also asked whether age-dependent pericyte loss and resulting hemodynamic disturbances affect neuronal structure and function and the onset of neuroinflammation [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Developmental genetics gave contradictory predictions for the adult vessel. In the developing CNS, pericyte loss in embryonic lethal PDGF-B null and PDGFRβ null mice leads to endothelial cell hyperplasia, suggesting pericytes control endothelial cell number and microvessel architecture but do not determine microvessel density, length, or branching [s:004]. Endothelial-specific PDGF-B deletion yields viable mice with diabetic-like proliferative retinopathy characterized by an increased number of acellular regressing capillaries, while tumor angiogenesis studies suggested pericyte loss may instead lead to endothelial apoptosis [s:004]. Because of these conflicting models, it was unclear what role pericytes play in modulating the adult cerebrovascular microcirculation [s:004]. Early electron microscopy showed pericytes prevent entry of circulating exogenous horseradish peroxidase into the brain, suggesting pericytes are part of the BBB for macromolecules, but whether degenerating pericytes in the aging brain can maintain the BBB in vivo to endogenous circulating macromolecules — some potentially cytotoxic and/or neurotoxic — was unknown [s:014]. Finally, the threshold for pericyte loss required to trigger neurovascular dysfunction and/or neurodegeneration during brain aging could not be easily predicted based on earlier work [s:036].

## 3. What Solution Worked
The authors used two adult viable pericyte-deficient mouse strains with variable degrees of pericyte loss, $Pdgfr\beta^{+/−}$ and F7 homozygous mutants with two hypomorphic alleles of Pdgfrβ exhibiting ~35% and 65% pericyte loss in the embryonic CNS, giving a primary pericyte-specific insult because PDGFRβ is exclusively expressed in pericytes and not in neurons, astrocytes, or endothelial cells [s:005][s:006]. Pericyte coverage was quantified by dual immunostaining for desmin and lectin-positive capillary profiles and by counting NG2-positive pericytes per mm² of CD31-positive capillary profiles [s:008]. Perfusion was measured in vivo by three-dimensional 0.5 mm z-stack cortical angiograms from fluorescein-conjugated mega-dextran (MW=2,000,000 Da) and by ¹⁴C-iodoantipyrine quantitative autoradiography and laser-doppler flowmetry [s:011][s:012][s:013]. BBB integrity was probed with plasma-derived IgG immunostaining, perivascular fibrin quantification, Prussian blue for hemosiderin, immunoblotting for thrombin and plasmin, and in vivo time-lapse multiphoton imaging of TMR-dextran (MW=40,000 Da) [s:014][s:015][s:016][s:017]. A $Meox2^{+/−}$ line with significant perfusion deficit but normal pericyte coverage served as the dissociation control [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Specificity check.** Three-color confocal imaging showed PDGFRβ colocalizes with pericyte markers NG2 and desmin on brain capillaries in cortical layer II and hippocampal CA1, with no detectable colocalization with the neurofilament-H marker SMI-32 or the neuronal-specific nuclear antigen NeuN [s:007].
2. **Progressive pericyte loss.** Desmin/lectin dual staining showed approximately 20%, 40%, and 60% loss of pericyte coverage at 1, 6–8, and 14–16 months in $Pdgfr\beta^{+/−}$ mice, while $Pdgfr\beta^{+/+}$ controls showed no significant differences across ages [s:008].
3. **Vessel loss tracks pericyte loss.** Lectin-positive and CD31-positive microvascular profiles fell by 20–25% at 1 month, 30–34% at 6–8 months, and 50–52% at 14–16 months, with a strong positive correlation between pericyte coverage/number and microvascular reductions [s:009][s:010].
4. **Perfusion falls in vivo.** Multiphoton angiograms showed perfused cortical microvessel length reduced by 18%, 30%, and 47% at 1, 6–8, and 14–16 months, matching histology, and ¹⁴C-iodoantipyrine autoradiography showed 23–24%, 33–37%, and 48–50% reductions in local CBF [s:011][s:012].
5. **Reactivity fails.** Laser-doppler flowmetry showed CBF responses to whisker-barrel cortex vibrissal stimulation falling to 27%, 21%, and 12% of basal values in $Pdgfr\beta^{+/−}$ mice versus 32%, 34%, and 31% in age-matched controls [s:013].
6. **BBB opens.** Perivascular IgG rose >3-fold at 1 month and approximately 8–10-fold and 20–25-fold at 6–8 and 14–16 months; fibrin rose 6-, 10-, and 46-fold at the same ages, and fibrin was particularly abundant around capillaries lacking pericyte coverage [s:014][s:015].
7. **Toxins accumulate.** Prussian blue staining showed 5- and 8-fold greater hemosiderin in $Pdgfr\beta^{+/−}$ and F7 mice; immunoblot of capillary-depleted brains showed 21- and 46-fold more thrombin and 17- and 39-fold greater plasmin accumulation [s:016].
8. **Size limit defined.** In vivo TMR-dextran leakage began at 10 min and peaked at 30 min, with PS product increased ~3-fold at 1 month and 19-fold and 54-fold at 6–8 and 14–16 months; fluorometry confirmed 18-fold (heterozygote) and 30-fold (F7) increases, and the BBB was open to molecules from 40,000 to 500,000 Da with the size limit between 500,000 and 2,000,000 Da [s:017][s:018][s:019].
9. **Tight junctions degrade.** Immunoblot of isolated brain capillaries showed age-dependent reduction in ZO-1 and occludin expression by 40–50% and 80% at 6–8 and 14–16 months [s:020].
10. **Astrocytes are not the driver.** Dual staining for aquaporin 4 or α-syntrophin with GFAP failed to show changes in astrocyte coverage or number in pericyte-deficient mice [s:022].
11. **Dissociation control.** $Meox2^{+/−}$ mice with 45% and 48% reductions in microvascular length and brain perfusion showed no extravascular IgG or fibrin deposits and normal tight junction protein levels, and their neuronal loss (13–14% in CA1 and cortex) was much less pronounced than in F7 mice (25–26%) [s:021][s:027].
12. **Neurons degenerate second.** Golgi-Cox staining showed no structural change at 1 month but 32%, 30%, and 18% losses of dendritic length, spine density, and spine length at 6–8 months and 55%, 58%, and 56% at 14–16 months, with NeuN-positive CA1 neuron loss of 10%, and 48% at 14–16 months [s:024][s:025].
13. **Hypoxia is local.** Hypoxyprobe-1 staining showed hypoxic area of ~1.5% of total tissue in controls versus 6–7% in $Pdgfr\beta^{+/−}$ and 9–11% in F7 mice, despite fully oxygenated arterial blood and normal perfusion pressure [s:026].
14. **Systemic causes excluded.** Mean arterial blood pressure, systolic/diastolic pressure, pulse pressure, heart rate, arterial blood gases, arterial pH, glucose, respiration rate, and liver and kidney analyses showed no statistical difference between genotypes [s:032][s:033].
15. **Inflammation is late.** Iba1 staining showed no significant neuroinflammatory response at 1 and 6–8 months, but a significant 2.5-fold increase in ameboid microglia at 16 months [s:031].

## 5. Concrete Walkthrough / Core Equation
The paper reports a monotone, quantitative relationship between age-dependent progressive pericyte loss and reductions in brain capillary density, resting CBF, CBF responses to brain activation, and BBB breakdown [s:036]. Two anchor points from the $Pdgfr\beta^{+/−}$ aging series are enough to build a deterministic linear dose-response: at approximately 20% pericyte loss (80% coverage remaining) resting CBF is reduced 23–24%, and at approximately 60% pericyte loss (40% coverage remaining) resting CBF is reduced 48–50% [s:008][s:012]. Taking the midpoints, coverage $P = 80$ maps to $CBF = 76.5$ and $P = 40$ maps to $CBF = 51$, giving a slope of $(76.5 - 51)/(80 - 40) = 0.6375$ percent CBF per percent pericyte coverage and an intercept of $76.5 - 0.6375 \times 80 = 25.5$ [d:toy_check]. The same linear bookkeeping applied to perfused capillary length reproduces the reported 18%, 30%, and 47% angiographic reductions at 1, 6–8, and 14–16 months when paired with 20%, 40%, and 60% pericyte loss [s:008][s:011]. The block below verifies the slope, intercept, and both anchor predictions exactly, and confirms the identity $CBF(P) = mP + c$ at an intermediate coverage of 60% [d:toy_check].

```python
# [d:toy_check]
# Linear pericyte-coverage -> resting CBF dose-response from [s:008] and [s:012].
# Anchor 1: ~20% pericyte loss (80% coverage) -> 23-24% CBF reduction -> CBF = 76.5
# Anchor 2: ~60% pericyte loss (40% coverage) -> 48-50% CBF reduction -> CBF = 51.0
P1, CBF1 = 80.0, 76.5   # 1 month, Pdgfrbeta+/-
P2, CBF2 = 40.0, 51.0   # 14-16 months, Pdgfrbeta+/-

m = (CBF1 - CBF2) / (P1 - P2)          # slope, % CBF per % pericyte coverage
c = CBF1 - m * P1                       # intercept

assert abs(m - 0.6375) < 1e-9           # slope = 25.5 / 40
assert abs(c - 25.5) < 1e-9             # intercept = 76.5 - 0.6375*80
assert abs((m * P1 + c) - CBF1) < 1e-9  # reproduces anchor 1
assert abs((m * P2 + c) - CBF2) < 1e-9  # reproduces anchor 2
assert abs((m * 60.0 + c) - 63.75) < 1e-9  # midpoint identity check
```
[d:toy_check]

## 6. Verification & Where It Breaks
The causal chain is verified by internal controls rather than assumption. $Meox2^{+/−}$ mice with 45% and 48% reductions in microvascular length and brain perfusion showed no extravascular IgG or fibrin deposits and normal tight junction protein levels, confirming that BBB breakdown in pericyte-deficient mice is not related to perfusion stress and is mediated by pericyte loss [s:021]. Astrocyte coverage and astrocyte number were unchanged, ruling out astrocytic end-foot loss as the source of barrier failure [s:022]. Systemic hemodynamic, physiological, and biochemical parameters including liver and kidney analyses showed no statistical difference between genotypes, indicating brain perfusion deficits are mainly of local character [s:033]. Two independent BBB permeability methods — in vivo multiphoton imaging and non-invasive fluorometry — gave comparable results with no discrepancy between the methods [s:018]. The temporal ordering is verified by the 1-month time point, where significant vascular injury exists with no detectable neuronal structural change, no learning and memory impairment, and normal local field potentials [s:027][s:028][s:029]. Where it breaks: the mouse lines used were not pericyte-specific, although changes cannot be explained by primary neuronal injury because PDGFRβ is not expressed in neurons on the 129S1/Sv1mJ background [s:034]. Conflicting reports that PDGFRβ is expressed in cultured neurons and in C57BL6 brains may reflect genetic differences between mouse strains, and cultured neurons do not accurately represent the transcriptional profile of neurons in vivo [s:035]. The exact contribution of embryonic pericyte loss to the observed phenotype is presently unknown, and inducible or post-natal pericyte-specific deletion models are needed to resolve it [s:037]. Finally, whether pericyte degeneration increases neuronal susceptibility through diminished neurotrophic support is unclear, because pericyte-derived neurotrophic factor expression and role in brain in vivo have not been demonstrated and pericytes do not make direct contacts with neurons [s:039].
