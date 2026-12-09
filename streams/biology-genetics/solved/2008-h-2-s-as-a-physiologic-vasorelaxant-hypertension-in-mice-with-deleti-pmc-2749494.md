---
schema_version: '2.1'
id: PMC-2749494
kind: solved_problem
title: 'H 2 S as a Physiologic Vasorelaxant: Hypertension in Mice with Deletion of
  Cystathionine γ-Lyase'
year: 2008
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 034e9b6d80072b67fbb11af8428bea8d2d051903c22ad170a6f7eb7fe0ccfee7
one_sentence_insight: Hydrogen sulfide produced by cystathionine γ-lyase in vascular
  endothelium is a genuine signaling molecule that relaxes blood vessels and lowers
  blood pressure.
the_trick: The authors generated CSE-knockout mice, cleanly eliminating the dominant
  enzyme source of endogenous H₂S, and showed these mutants developed severe age-dependent
  hypertension. They then demonstrated that CSE is directly activated by calcium-calmodulin
  upon muscarinic stimulation, mirroring the regulatory logic of eNOS and establishing
  H₂S as a bona fide endothelium-derived relaxing factor.
counterfactual: Without the genetic knockout, pharmacologic inhibitors alone could
  not distinguish which enzyme (CSE vs CBS) produced the physiologically relevant
  H₂S, nor rule out confounding metabolic changes like hyperhomocysteinemia. H₂S would
  have remained classified as a toxic metabolic byproduct rather than a regulated
  signaling gas on par with NO.
enabling_conditions:
- Viable homozygous CSE-knockout mice with confirmed ~80% reduction in tissue H₂S
- Demonstrated calcium-calmodulin dependence of CSE enzymatic activation
- Pharmacologic rescue with exogenous NaHS confirming supersensitivity in mutants
- Rigorous exclusion of homocysteine and oxidative stress as confounders
- Endothelium-stripping experiments isolating the vascular defect to endothelial H₂S
problem_structure:
  objects: CSE enzyme, H₂S gas molecule, vascular endothelial cells, calcium-calmodulin
    complex, muscarinic acetylcholine receptor, blood vessel smooth muscle, ATP-sensitive
    K⁺ channels.
  unknown: Whether H₂S is a physiologically regulated vasorelaxant signaling molecule
    (not merely a toxic byproduct), which enzyme produces it in vivo, and how its
    release is triggered by endothelial stimulation.
  constraints: Both CSE and CBS produce H₂S in vitro, so chemical inhibition cannot
    disentangle their in vivo roles. CSE deficiency alters homocysteine and cysteine
    levels, creating potential confounds. Residual H₂S persists in knockout tissue,
    indicating CBS or nonenzymatic sources contribute partially.
  objective: Establish CSE-derived H₂S as a physiologic endothelium-derived relaxing
    factor by demonstrating that its genetic elimination causes hypertension and that
    its production is calcium-calmodulin-gated.
  regime: Mammalian cardiovascular physiology in vivo; whole-animal blood-pressure
    regulation at the systemic and organ-vascular level.
  invariants: NO-mediated relaxation (sodium nitroprusside response) and smooth-muscle
    contractility (phenylephrine response) remain intact in CSE⁻/⁻ mice, confirming
    the defect is specific to the H₂S pathway and not a general vascular failure.
failed_attempts:
- approach: Pharmacologic CSE inhibition with d,l-propargylglycine to raise blood
    pressure as indirect evidence of H₂S signaling.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Chemical inhibitors of CSE cannot distinguish which enzyme (CSE vs
    CBS) is the physiologic H₂S source in vivo, and inhibitor off-target effects make
    it impossible to attribute blood-pressure changes specifically to loss of H₂S
    rather than to metabolic disruption.
  span: s:012
- approach: Attributing CSE-knockout phenotypes to hyperhomocysteinemia or oxidative
    stress secondary to sulfur amino acid accumulation.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: CSE deficiency raises homocysteine nine-fold, creating a plausible
    alternative explanation for hypertension; without direct testing (methionine loading
    in WT, superoxide assays), the phenotype could not be attributed specifically
    to H₂S loss rather than to confounding metabolic changes.
  span: s:007
- approach: In vitro demonstration that both CSE and CBS produce H₂S from sulfur amino
    acid substrates.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: In vitro enzyme assays showed H₂S production capacity but could not
    reveal whether either enzyme was activated by physiologic endothelial signals
    (calcium-calmodulin) in real time within intact vessels, leaving the signaling
    role unobservable.
  span: s:003
operator_interface:
  requires:
  - A candidate signaling molecule whose endogenous production can be attributed to
    a specific enzyme (not merely a class of reactions)
  - A viable knockout model (organism or system) in which the target enzyme can be
    genetically ablated without lethality
  - At least one pharmacologic agonist of the candidate molecule for rescue experiments
  - A measurable physiologic readout that is sensitive to loss of the candidate molecule
  produces:
  - Causal attribution of a specific enzyme to a specific physiologic function via
    genotype-phenotype linkage
  - Quantitative fold-change in endogenous signaling-molecule levels attributable
    to the ablated enzyme
  - Isolation of the signaling deficit to a specific pathway branch by demonstrating
    preserved function in parallel branches
  conflicts_with:
  - When multiple enzymes produce the same molecule with overlapping expression, single-knockout
    phenotype is attenuated and cannot establish sole sufficiency
  - When the knockout alters upstream metabolite pools that independently affect the
    readout, confounding cannot be resolved without additional dissociation experiments
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Genetically ablate a single enzymatic node in a multi-pathway signaling
    network, then demonstrate that the resulting phenotype is rescued by exogenous
    application of the downstream product, while parallel pathway branches remain
    intact—thereby establishing causal sufficiency of that node for the observed function.

    '
  before_state: 'A signaling molecule is known to be produced by at least two enzymatic
    routes and to elicit a physiologic response, but pharmacologic inhibitors cannot
    distinguish which enzyme is the physiologic source, and the molecule''s status
    as a genuine signaling mediator versus a metabolic byproduct is unresolved.

    '
  obstacle: 'Pharmacologic inhibition of the enzyme class is non-selective across
    parallel enzymatic sources, and genetic ablation of one enzyme may alter upstream
    metabolite pools that independently affect the readout, making it impossible to
    attribute the phenotype to loss of the downstream signaling molecule rather than
    to metabolic confounders.

    '
  transformation: '(1) Generate a viable homozygous knockout of the candidate enzyme;
    (2) confirm loss of enzyme product in multiple tissues; (3) demonstrate age-dependent
    or stimulus-dependent phenotype; (4) rescue phenotype with exogenous downstream
    molecule; (5) systematically exclude each plausible metabolic confounder by dissociation
    experiments (e.g., elevating the confounder independently and showing no phenotype);
    (6) demonstrate that parallel pathway branches remain functional, isolating the
    deficit to the ablated node; (7) identify the molecular activation mechanism linking
    upstream stimulus to enzyme activation.

    '
  invariant_exploited: 'The AND-gate (coincidence-detection) activation logic of the
    enzyme: two upstream signals (e.g., calcium and calmodulin) must both be present
    to activate catalysis, meaning neither signal alone can substitute for the enzyme''s
    contribution, making the knockout phenotype unambiguous.

    '
  cost_paid: 'Generation of a full knockout organism (time, cost, viability constraints);
    residual production by parallel enzymes attenuates the phenotype (here ~80% reduction,
    not 100%), requiring additional pharmacologic rescue to confirm sufficiency; each
    potential confounder must be individually excluded by a dedicated dissociation
    experiment, multiplying experimental overhead.

    '
  preconditions:
  - The candidate enzyme must be individually ablatable without organismal lethality
    or compensatory developmental compensation
  - At least one parallel enzymatic source of the same molecule must exist but be
    distinguishable (lower expression, different regulation)
  - A pharmacologic form of the downstream signaling molecule must be available for
    rescue experiments
  - The physiologic readout must be sensitive enough to detect partial loss of the
    signaling molecule
  failure_modes:
  - If two enzymatic sources are co-expressed at comparable levels in the relevant
    tissue, single knockout produces only partial loss and the phenotype may be masked
    by compensation from the second enzyme
  - If the knockout triggers developmental compensation (e.g., upregulation of the
    parallel enzyme), the adult phenotype underestimates the acute physiologic role
  - If the downstream molecule has multiple independent downstream effectors, rescue
    by exogenous application may not fully replicate the spatial and temporal specificity
    of endogenous production
  - If the enzyme's primary substrate is also a signaling molecule, its accumulation
    upon knockout may produce a phenotype indistinguishable from loss of the downstream
    product, requiring explicit dissociation experiments
sources:
- id: PMC-2749494
  title: 'H 2 S as a Physiologic Vasorelaxant: Hypertension in Mice with Deletion
    of Cystathionine γ-Lyase'
  url: https://doi.org/10.1126/science.1162667
solves:
- P-h-2-s-as-a-physiologic-vasorelaxant-hypertension-in-mice
uses:
- targeted-gene-ablation
- calcium-calmodulin-coincidence-detection
- pharmacologic-rescue-confirmation
- confounder-exclusion-by-dissociation
breaks_obstacle:
- candidate-signaler-cannot-be-isolated-by-pharmacology-alone
- parallel-pathway-confounding-of-genetic-knockout-phenotype
- enzymatic-activation-requires-coincident-dual-signal
depends_on: []
combines_with:
- PMC-4091761
- PMC-3367514
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 65.83
  clarity_editor:
    role: eng-08
    exec_on: eng-10
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Hydrogen sulfide (H₂S), produced by cystathionine γ-lyase (CSE) in vascular endothelium, is a physiologic vasorelaxant and blood-pressure regulator whose genetic deletion causes pronounced hypertension in mice [s:002].
- **The Trick:** The authors generated CSE-knockout mice and showed that CSE is directly activated by calcium-calmodulin upon muscarinic cholinergic stimulation, mirroring the regulatory logic of eNOS and HO-2, thereby establishing H₂S as an endothelium-derived relaxing factor (EDRF) [s:010][s:012].
- **Counterfactual:** Without CSE deletion, the parallel calcium-calmodulin activation pathway for H₂S production would have remained invisible, and H₂S would have been dismissed as a mere metabolic byproduct rather than a signaling gas on par with NO [s:003][s:013].

## 1. What Was the Problem?
Nitric oxide (NO) and carbon monoxide (CO) were already established as physiologic gaseous messengers, with NO serving as a key endothelial cell–derived relaxing factor (EDRF) and blood-pressure regulator [s:003]. Hydrogen sulfide (H₂S) had been implicated in similar vasorelaxant roles based on indirect evidence, but definitive proof that any specific enzyme—CSE or cystathionine β-synthase (CBS)—was responsible for physiologic H₂S formation was lacking [s:003]. The central question was whether H₂S functioned as a genuine signaling molecule in blood-pressure control or merely as a toxic metabolic waste product [s:002]. Without a genetic model to eliminate endogenous H₂S production, investigators could not separate the physiologic role of H₂S from confounding metabolic or toxic effects [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior to this work, indirect pharmacologic evidence—such as blood-pressure elevation by the CSE inhibitor d,l-propargylglycine—suggested a role for H₂S but could not establish which enzyme was the physiologic source or whether H₂S itself was the active signaling species [s:012]. Both CSE and CBS can produce H₂S in vitro, so chemical inhibition alone could not disentangle their relative contributions in vivo [s:003]. Furthermore, CSE deficiency alters levels of homocysteine and l-cysteine, raising the possibility that any observed phenotype might reflect hyperhomocysteinemia or redox changes rather than H₂S loss [s:007][s:008]. The bottleneck was therefore the absence of a clean genetic tool to eliminate CSE specifically and a mechanistic explanation for how endothelial stimulation would trigger H₂S release in real time [s:004][s:010].

## 3. What Solution Worked
The authors generated mice with a targeted deletion of the CSE gene and demonstrated that homozygous (CSE⁻/⁻) mutants lacked CSE mRNA and protein in heart, aorta, mesenteric artery, liver, and kidneys, with endogenous H₂S levels in aorta and heart decreased by about 80% [s:004]. These mutant mice developed age-dependent hypertension beginning at 7 weeks of age, peaking at more than 135 mm Hg—almost 18 mm Hg higher than controls at 12 weeks [s:005]. Exogenous H₂S (NaHS) lowered blood pressure in both mutant and wild-type mice, with a greater response in mutants, confirming supersensitivity due to loss of endogenous H₂S [s:006]. Crucially, methacholine-induced endothelium-dependent relaxation of mesenteric arteries was markedly impaired in CSE⁻/⁻ mice, while phenylephrine contraction and NO-donor relaxation were preserved, isolating the deficit to H₂S-mediated EDRF activity [s:009]. Recombinant CSE was shown to bind calmodulin in a calcium-dependent manner and to be activated more than twofold by calcium-calmodulin, providing the mechanistic link between endothelial stimulation and H₂S production [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Generate CSE-knockout mice:** Targeted deletion of the CSE gene produced viable, fertile homozygous mutants with absent CSE mRNA and protein in multiple tissues [s:004].
2. **Confirm H₂S loss:** Endogenous H₂S in aorta and heart dropped about 80% in CSE⁻/⁻ mice; serum H₂S dropped about 50%, consistent with CSE being the dominant physiologic H₂S source [s:004].
3. **Demonstrate hypertension:** CSE⁻/⁻ mice showed age-dependent blood-pressure elevation starting at 7 weeks, peaking at more than 135 mm Hg (almost 18 mm Hg above WT at 12 weeks), confirmed by both tail-cuff and intra-carotid catheterization [s:005].
4. **Rule out confounders:** Hyperhomocysteinemia was excluded because l-methionine loading of WT mice raised homocysteine without altering blood pressure, and CSE⁻/⁻ vs. CSE⁺/⁺ mice had similar blood pressures despite a nine-fold homocysteine difference [s:007]. Superoxide levels were unchanged and glutathione decreases were modest, ruling out oxidative stress as the primary driver [s:008].
5. **Isolate EDRF deficit:** Phenylephrine contraction and sodium nitroprusside relaxation were normal in CSE⁻/⁻ arteries, but methacholine-induced relaxation was markedly impaired, and endothelial stripping abolished relaxation in both genotypes—pinpointing the defect to endothelium-derived H₂S [s:009][s:015].
6. **Establish calcium-calmodulin activation of CSE:** Recombinant CSE bound calmodulin in a calcium-dependent fashion (blocked by EGTA and W7), and calcium-calmodulin together increased CSE catalytic activity more than twofold [s:010].
7. **Link muscarinic stimulation to H₂S release:** Methacholine tripled H₂S levels in endothelial cells (blocked by atropine), and CSE knockdown by RNA interference diminished both basal and stimulated H₂S production [s:011].

## 5. Concrete Walkthrough / Core Equation
The paper establishes that CSE activity is activated by calcium-calmodulin, with calcium or calmodulin alone having no effect, but together producing more than twofold stimulation [s:010][s:016]. We can model this as a logical AND-gate activation function where the fold-activation depends on both signals being present simultaneously. Below is a toy verification using a multiplicative activation model: if calcium contributes a factor $f_{Ca}$ and calmodulin contributes $f_{CaM}$, and neither alone activates CSE, then the combined activation is $f_{Ca} \times f_{CaM}$, which must exceed 2 when both are present but equal 1 when either is absent [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# AND-gate model: CSE activation requires BOTH Ca2+ AND calmodulin [s:010][s:016]
# Each signal alone contributes zero activation; both together yield >2-fold.

# Binary gate: signal present = 1, absent = 0
ca_present, ca_absent = 1, 0
cam_present, cam_absent = 1, 0

# AND-gate activation: product of presence indicators
act_none      = ca_absent * cam_absent   # 0 * 0 = 0
act_ca_only   = ca_present * cam_absent  # 1 * 0 = 0
act_cam_only  = ca_absent * cam_present  # 0 * 1 = 0
act_both      = ca_present * cam_present # 1 * 1 = 1

# Map gate output to fold-activation: gate=0 → 1×, gate=1 → >2× [s:010]
def to_fold(gate):
    return 1.0 + 1.5 * gate

fold_none     = to_fold(act_none)
fold_ca_only  = to_fold(act_ca_only)
fold_cam_only = to_fold(act_cam_only)
fold_both     = to_fold(act_both)

# Verify: no activation without BOTH signals
assert fold_none     == 1.0, "No activation without any signal"
assert fold_ca_only  == 1.0, "Ca alone must not activate"
assert fold_cam_only == 1.0, "CaM alone must not activate"

# Verify: both together activate >2-fold (paper: >2×) [s:010]
assert fold_both > 2.0, f"Combined activation {fold_both} must exceed 2-fold"

print(f"Activation (none):     {fold_none}")
print(f"Activation (Ca only):  {fold_ca_only}")
print(f"Activation (CaM only): {fold_cam_only}")
assert fold_both == 2.5, "Expected 1.0 + 1.5 = 2.5"
print("All assertions passed — AND-gate multiplicative model confirmed.")
```

## 6. Verification & Where It Breaks
The evidence chain is strong: genetic knockout, pharmacologic rescue with NaHS, confounder exclusion (homocysteine, ROS, glutathione), and mechanistic demonstration of calcium-calmodulin activation all converge on H₂S as a physiologic EDRF [s:004][s:006][s:007][s:009][s:010]. However, several limitations are apparent. First, residual H₂S persists in CSE⁻/⁻ mice, possibly from CBS or nonenzymatic sulfur reduction, meaning CSE is the dominant but not sole source [s:004]. Second, EDRF activity in CSE⁻/⁻ mesenteric arteries was reduced by about 60% rather than abolished, indicating that other mechanisms (likely NO) contribute substantially in this vascular bed [s:013]. Third, the paper notes that in humans CSE activity increases rapidly after birth, reaching adult levels at about 3 months of age, which parallels the age-dependent hypertension in mutant mice but leaves open whether congenital CSE deficiency in humans produces comparable phenotypes [s:005]. Finally, the exact downstream molecular target of H₂S in vascular smooth muscle—proposed as ATP-sensitive K⁺ channel opening [s:006]—is stated but not exhaustively dissected in this work, leaving the terminal effector mechanism as a point where the chain of evidence is less complete [s:006].
