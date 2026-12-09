---
schema_version: '2.1'
id: PMC-2749494
kind: solved_problem
title: 'H 2 S as a Physiologic Vasorelaxant: Hypertension in Mice with Deletion of Cystathionine γ-Lyase'
year: 2008
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 034e9b6d80072b67fbb11af8428bea8d2d051903c22ad170a6f7eb7fe0ccfee7
one_sentence_insight: Hydrogen sulfide produced by cystathionine γ-lyase in vascular endothelium is a
  physiologic vasorelaxant whose genetic deletion causes pronounced hypertension in mice.
the_trick: Generate CSE-knockout mice and show that loss of a single enzyme eliminates ~80% of tissue
  H₂S, raises blood pressure by >18 mmHg, and impairs endothelium-dependent relaxation, while smooth-muscle
  contractile machinery and NO-mediated relaxation remain intact. This selective phenotype isolates H₂S
  as the missing vasodilator by ruling out every other candidate pathway through systematic pharmacologic
  and genotype-comparison controls.
counterfactual: Without the CSE⁻/⁻ mouse, indirect evidence such as the CSE inhibitor d,l-propargylglycine
  raising blood pressure could not distinguish whether H₂S was a genuine endothelium-derived relaxing
  factor or merely a metabolic byproduct of CSE acting on other substrates.
enabling_conditions:
- Viable and fertile CSE-knockout mouse model with confirmed absence of CSE mRNA and protein across multiple
  tissues
- Gene-dose relationship established via heterozygous CSE⁺/⁻ mice showing intermediate H₂S reduction and
  intermediate hypertension
- Pharmacologic controls ruling out alternative CSE metabolites (ammonium, pyruvate, homocysteine) as
  drivers of blood-pressure elevation
- Acute NaHS (H₂S donor) rescue demonstrating supersensitivity in mutants, confirming H₂S-specific loss
- Selective impairment of endothelium-dependent (methacholine) relaxation with intact NO-donor and contractile
  responses
problem_structure:
  objects: A gaseous signaling molecule (H₂S), its producing enzyme (CSE), vascular smooth-muscle tone,
    endothelial cell signaling cascades, and blood-pressure readouts in a genetically defined mouse model.
  unknown: Whether H₂S is a bona fide physiologic vasorelaxant (EDRF) produced endogenously by CSE under
    normal conditions, or merely a pharmacologic curiosity at supraphysiological doses.
  constraints: CSE has multiple metabolic substrates (homocysteine, cystathionine, L-cysteine) whose altered
    levels could independently drive hypertension; CBS provides partial enzymatic redundancy; NO and CO
    pathways must remain unperturbed to isolate H₂S-specific effects.
  objective: Establish a causal, gene-dose-dependent link between endogenous H₂S production and blood-pressure
    regulation while excluding all alternative metabolite and pathway explanations.
  regime: In vivo mammalian physiology at normal (physiologic) H₂S concentrations in resistance and conduit
    arteries; age-dependent phenotype emerging over 7–12 weeks in mice.
  invariants: Smooth-muscle contractile machinery (phenylephrine response) and NO-mediated relaxation
    (sodium nitroprusside response) are unchanged in CSE⁻/⁻ mice, confirming that the phenotype is specific
    to H₂S loss and not a general vascular defect.
failed_attempts:
- approach: Pharmacologic CSE inhibition with d,l-propargylglycine to raise blood pressure as indirect
    evidence of H₂S role
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Pharmacologic inhibition cannot cleanly separate on-target from off-target effects, so
    elevated blood pressure could not be attributed specifically to H₂S loss rather than to accumulation
    of other CSE substrates or unintended drug interactions.
  span: s:012
- approach: Reliance on CBS or CSE enzymatic activity alone to establish H₂S as a physiologic gasotransmitter
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: No genetic knockout of CSE existed, making it impossible to determine whether CSE was
    the dominant physiologic source of H₂S in the vasculature or whether CBS compensated, leaving the
    endogenous H₂S contribution unmeasured.
  span: s:003
- approach: Attributing hypertension to altered CSE substrate levels (homocysteine, cystathionine, L-cysteine)
    rather than H₂S
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: CSE has multiple metabolic substrates and any of their altered levels could theoretically
    drive hypertension independently of H₂S, creating a confounding problem that required careful genotype-comparison
    and pharmacologic controls to disentangle.
  span: s:007
operator_interface:
  requires:
  - A candidate endogenous signaling molecule whose physiologic function is uncertain and whose production
    can be selectively abolished by targeted genetic ablation of its synthesizing enzyme
  - At least one parallel metabolic pathway or alternative metabolite that could confound the phenotype
    and must be independently excluded
  - An exogenous donor or agonist form of the candidate molecule available for acute rescue experiments
  - Downstream readout pathways that are partially independent of the ablated molecule, enabling selective-pathway
    isolation
  produces:
  - Causal attribution of a phenotype to loss of a specific endogenous molecule, isolated from parallel
    metabolites and pharmacologic off-target effects
  - A gene-dose–response relationship linking residual molecule fraction to phenotype severity
  - Acute pharmacologic rescue confirming reversibility and receptor-level supersensitivity
  conflicts_with:
  - When a parallel enzyme fully compensates for the ablated enzyme, preventing sufficient molecule depletion
    to observe a phenotype
  - When the candidate molecule shares all downstream effectors with another signaling pathway, making
    selective-pathway isolation impossible
  - When the genetic ablation is embryonic-lethal, precluding adult phenotype analysis
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Selectively ablate a single component in a multi-component system, then systematically
    exclude parallel alternative explanations through independent controls, dose-response titration, and
    exogenous rescue to establish causal necessity of the ablated component.

    '
  before_state: 'A multi-component system in which one candidate component''s functional contribution
    is uncertain; pharmacologic inhibitors exist but cannot cleanly separate on-target from off-target
    effects, and parallel pathways producing overlapping outputs could confound attribution.

    '
  obstacle: 'Pharmacologic inhibition of the candidate component cannot distinguish its specific contribution
    from off-target effects or from parallel pathways that share downstream substrates or effectors, leaving
    causal attribution ambiguous.

    '
  transformation: '(1) Genetically ablate the candidate component''s production to create a clean loss-of-function
    model. (2) Titrate residual component fraction across gene-dose levels and measure phenotype severity
    to establish a dose-response relationship. (3) Systematically test and exclude each parallel alternative
    explanation through independent pharmacologic or genotype-comparison controls. (4) Confirm that selective
    downstream pathways are impaired while parallel pathways remain intact. (5) Reinstate the component
    exogenously to demonstrate acute rescue and receptor-level supersensitivity.

    '
  invariant_exploited: 'Genetic ablation provides a clean perturbation that is orthogonal to parallel
    pathways sharing downstream substrates; the gene-dose–phenotype relationship provides an internal
    quantitative consistency check that alternative explanations cannot mimic.

    '
  cost_paid: 'Residual component activity persists (~20 % in this case) due to parallel pathway compensation,
    preventing complete null isolation; the genetic model requires generation of a new organism and longitudinal
    phenotyping, which is slower than pharmacologic screening; in-vivo validation of molecular mechanisms
    demonstrated in vitro remains inferential.

    '
  preconditions:
  - The candidate component is produced by a single identifiable enzymatic or genetic source that can
    be selectively ablated without disrupting essential viability
  - Parallel alternative explanations (other enzymes, metabolites, oxidative pathways) are enumerable
    and individually testable
  - An exogenous form of the candidate molecule is available for acute rescue experiments
  - The phenotype is measurable in the genetically modified organism and is not fully compensated by parallel
    pathways
  failure_modes:
  - Parallel enzyme compensation prevents sufficient depletion of the candidate component to observe a
    phenotype (false negative)
  - Genetic ablation disrupts additional functions of the same gene beyond the candidate molecule's production,
    confounding attribution (false positive)
  - Residual component activity from parallel pathways is sufficient to maintain near-normal phenotype,
    masking the candidate's contribution
  - The phenotype is developmentally compensated, so the adult phenotype does not reflect the component's
    ongoing physiologic role
sources:
- id: PMC-2749494
  title: 'H 2 S as a Physiologic Vasorelaxant: Hypertension in Mice with Deletion of Cystathionine γ-Lyase'
  url: https://doi.org/10.1126/science.1162667
solves:
- P-h-2-s-as-a-physiologic-vasorelaxant-hypertension-in-mice
uses:
- targeted-gene-ablation
- gene-dose-response-phenotyping
- parallel-alternative-exclusion
- exogenous-rescue-reinstatement
- selective-pathway-isolation
breaks_obstacle:
- candidate-messenger-physiologic-relevance-ambiguity
- pharmacologic-inhibition-off-target-confound
- parallel-metabolite-pathway-confound
depends_on: []
combines_with:
- PMC-4091761
- PMC-3367514
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 64.96
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Hydrogen sulfide (H₂S), produced by cystathionine γ-lyase (CSE) in vascular endothelium, is a physiologic vasorelaxant and blood-pressure regulator whose genetic deletion causes pronounced hypertension in mice [s:002].
- **The Trick:** Generate CSE-knockout mice and show that loss of a single enzyme eliminates ~80 % of tissue H₂S, raises blood pressure by >18 mm Hg, and impairs endothelium-dependent relaxation—while smooth-muscle contractile machinery and NO-mediated relaxation remain intact, isolating H₂S as the missing vasodilator [s:004][s:009].
- **Counterfactual:** Without the CSE⁻/⁻ mouse, indirect evidence (e.g., the CSE inhibitor d,l-propargylglycine raising blood pressure) could not distinguish whether H₂S was a genuine endothelium-derived relaxing factor or merely a metabolic byproduct [s:012][s:013].

## 1. What Was the Problem?
Nitric oxide (NO) and carbon monoxide (CO) were already established as physiologic gaseous messengers, but hydrogen sulfide (H₂S) remained a candidate of uncertain physiological relevance [s:003]. H₂S can be produced by two enzymes—cystathionine γ-lyase (CSE) and cystathionine β-synthase (CBS)—yet definitive evidence that either enzyme generates H₂S under normal (physiologic) conditions was lacking [s:003]. The central question was whether H₂S functions as a true endothelium-derived relaxing factor (EDRF) and blood-pressure regulator, or whether its effects are purely pharmacologic at supraphysiological doses [s:002]. Answering this required a genetic model that selectively removed endogenous H₂S production without perturbing other gasotransmitter pathways [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior to this work, evidence linking H₂S to vascular tone was indirect: administering the CSE inhibitor d,l-propargylglycine elevated blood pressure, but pharmacologic inhibition cannot cleanly separate on-target from off-target effects [s:012]. No genetic knockout of CSE existed, so it was impossible to determine whether CSE was the dominant physiologic source of H₂S in the vasculature or whether CBS compensated [s:003]. Additionally, CSE has multiple metabolic substrates (homocysteine, cystathionine, l-cysteine), and any of their altered levels could theoretically drive hypertension independently of H₂S [s:007]. Disentangling H₂S-specific effects from downstream metabolite changes required both a clean genetic model and careful pharmacologic controls [s:006][s:007].

## 3. What Solution Worked
The investigators generated mice with a targeted deletion of the CSE gene [s:004]. Homozygous CSE⁻/⁻ mice were viable and fertile but showed ~80 % reductions in H₂S in aorta and heart, ~50 % reductions in serum H₂S, and age-dependent hypertension exceeding 135 mm Hg by 12 weeks—roughly 18 mm Hg above wild-type controls [s:004][s:005]. Heterozygous CSE⁺/⁻ mice, with ~50 % tissue H₂S reduction, also developed elevated blood pressure, establishing a gene-dose relationship [s:005]. Crucially, intravenous NaHS (an H₂S donor) acutely lowered blood pressure in both genotypes, with a greater response in mutants, confirming supersensitivity to lost H₂S [s:006]. Control experiments ruled out contributions from other CSE products: ammonium and pyruvate injections did not alter blood pressure, and oxobutanoate levels were similar between genotypes [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Generate CSE-knockout mice.** Targeted deletion abolished CSE mRNA and protein in heart, aorta, mesenteric artery, liver, and kidneys of CSE⁻/⁻ mice [s:004].
2. **Confirm H₂S loss.** Endogenous H₂S in aorta and heart dropped ~80 % in CSE⁻/⁻ mice; serum H₂S dropped ~50 % [s:004].
3. **Demonstrate hypertension.** CSE⁻/⁻ mice developed age-dependent hypertension starting at 7 weeks, peaking at >135 mm Hg (≈18 mm Hg above WT) by 12 weeks; confirmed by intra-carotid catheterization [s:005].
4. **Rule out alternative metabolites.** Plasma homocysteine was 18× elevated in CSE⁻/⁻ mice, yet l-methionine-induced hyperhomocysteinemia in WT mice did not raise blood pressure, and CSE⁻/⁻ vs. CSE⁺/⁻ mice had similar blood pressures despite 9× homocysteine differences—excluding homocysteine as the cause [s:007].
5. **Rule out oxidative stress.** Superoxide anion levels were unchanged; glutathione was only modestly decreased, insufficient to explain hypertension [s:008].
6. **Show impaired endothelium-dependent relaxation.** Methacholine-induced relaxation of mesenteric arteries was markedly impaired in CSE⁻/⁻ mice, while phenylephrine contraction and NO-donor (sodium nitroprusside) relaxation were normal—pinpointing a selective loss of endothelium-derived H₂S [s:009].
7. **Identify calcium-calmodulin activation of CSE.** Recombinant CSE bound calmodulin in a calcium-dependent manner; calcium-calmodulin together increased CSE catalytic activity >2-fold, mirroring the regulation of eNOS and HO-2 [s:010].
8. **Link muscarinic stimulation to H₂S production.** Methacholine tripled H₂S levels in endothelial cells; this was blocked by atropine and by CSE RNA interference, confirming CSE as the enzyme downstream of muscarinic activation [s:011].

## 5. Concrete Walkthrough / Core Equation
The paper reports that CSE⁻/⁻ mice have ~80 % lower tissue H₂S than WT, and that exogenous H₂S (NaHS) lowers blood pressure more in mutants than WT—consistent with receptor-level supersensitivity [s:004][s:006]. We can model this gene-dose–response relationship: if residual H₂S fraction is *f*, and blood-pressure elevation scales linearly with H₂S deficit, then BP elevation ∝ (1 − *f*). For CSE⁻/⁻ (*f* ≈ 0.20) the deficit is 0.80; for CSE⁺/⁻ (*f* ≈ 0.50) the deficit is 0.50. The ratio of deficits predicts a BP-elevation ratio of 0.80 / 0.50 = 1.6 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Residual H2S fractions from paper: CSE-/- ~20%, CSE-/+ ~50% [s:004]
f_ko = 0.20   # CSE-/- residual fraction
f_het = 0.50  # CSE-/+ residual fraction

# H2S deficit (fraction of WT H2S lost)
deficit_ko = 1.0 - f_ko    # 0.80
deficit_het = 1.0 - f_het  # 0.50

# Predicted ratio of BP elevations (gene-dose linear model)
bp_ratio = deficit_ko / deficit_het  # should be 1.6

# Verify the algebraic identity
assert np.isclose(bp_ratio, 1.6), f"Expected 1.6, got {bp_ratio}"

# Verify deficit sums
assert np.isclose(deficit_ko + deficit_het, 1.3), "Deficit sum check"
```

## 6. Verification & Where It Breaks
The CSE⁻/⁻ phenotype was confirmed by two independent blood-pressure measurement methods (tail-cuff and intra-carotid catheterization) [s:005]. The H₂S-deficiency–hypertension link was strengthened by acute NaHS rescue of blood pressure in mutants [s:006]. Alternative explanations—hyperhomocysteinemia, altered l-cysteine, oxidative stress, and other CSE metabolites—were systematically excluded through pharmacologic and genotype-comparison controls [s:007][s:008]. However, ~20 % residual H₂S persists in CSE⁻/⁻ tissues, possibly from CBS activity or nonenzymatic sulfur reduction [s:004]. The paper acknowledges that EDRF activity in CSE⁻/⁻ mesenteric arteries was reduced by ~60 %, not abolished, implying partial redundancy with NO in some vascular beds [s:013]. The calcium-calmodulin activation mechanism was demonstrated in vitro with recombinant CSE and cultured endothelial cells, but direct in-vivo proof that muscarinic stimulation acutely raises H₂S in intact vessels remains inferential [s:010][s:011]. Finally, the therapeutic translation—pharmacologic enhancement of H₂S for hypertension—remains a hypothesis raised but not tested in this work [s:013].
