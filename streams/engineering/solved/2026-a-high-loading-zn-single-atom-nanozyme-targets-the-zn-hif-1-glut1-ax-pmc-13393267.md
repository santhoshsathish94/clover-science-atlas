---
schema_version: '2.1'
id: PMC-13393267
kind: solved_problem
title: A High‐Loading Zn Single‐Atom Nanozyme Targets the Zn/HIF‐1α/GLUT1 Axis to Disrupt Glucose Metabolic
  Reprogramming and Remodel the Tumor Immune Microenvironment
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 0dfcef10af04ce0313357a26d7818c2d77a0e6e8becc4c9c1db3459e6471a113
one_sentence_insight: A high-loading zinc single-atom nanozyme co-loaded with a TRPML1 agonist and glucose
  oxidase collapses lysosomal ionic and redox homeostasis simultaneously, cutting the zinc–HIF-1α–GLUT1
  metabolic axis to trigger disulfidptosis and remodel tumor immunity.
the_trick: 'The key unlock is a self-catalytic, acid-responsive nanoparticle (ZMG@CS) that couples three
  functions in one platform: dense Zn–N₄ single-atom catalytic sites (5.93 wt% loading) provide peroxidase-like
  ROS generation, glucose oxidase consumes intracellular glucose to produce H₂O₂ substrate and acidify
  the local environment, and a TRPML1 agonist (ML-SA5) opens lysosomal zinc channels to release endogenous
  Zn²⁺. The acid produced by GOx feeds back to accelerate Zn²⁺ release from the nanozyme itself, creating
  a positive-feedback loop that amplifies oxidative stress specifically inside lysosomes while simultaneously
  suppressing HIF-1α stabilization and GLUT1 expression.'
counterfactual: Without the high-density Zn–N₄ catalytic sites and GOx co-loading, TRPML1 activation alone
  cannot sustain metabolic suppression because limited endogenous zinc availability and insufficient ROS
  signaling constrain prolonged pathway blockade. Without the chondroitin sulfate CD44-targeting coat,
  nanoparticle uptake by tumor cells drops sharply, reducing effective zinc and drug delivery to the tumor
  site.
enabling_conditions:
- High zinc single-atom loading (5.93 wt%) with dense Zn–N₄ coordination achieved via high-temperature
  ZIF-8 pyrolysis, providing sufficient catalytic density for POD-like activity.
- Acid-responsive Zn²⁺ release from the nanozyme that is substantially enhanced at lysosomal pH but minimal
  at neutral pH, ensuring compartment-specific payload delivery.
- Co-loading of glucose oxidase (GOx) to generate H₂O₂ substrate for POD-like catalysis and to acidify
  the intracellular environment, creating a self-amplifying feedback loop.
- CD44-targeting via chondroitin sulfate coating to achieve preferential uptake in CD44-high osteosarcoma
  cells over normal tissue.
- Functional TRPML1 expression in tumor cells, as TRPML1 knockdown abolishes HIF-1α/GLUT1 suppression
  and restores metabolic homeostasis.
problem_structure:
  objects: Tumor cells with metabolic reprogramming (aerobic glycolysis dependence via GLUT1 overexpression),
    lysosomal ion homeostasis (endogenous Zn²⁺ pools, TRPML1 channels), and a redox environment governed
    by HIF-1α stabilization, glucose availability, and ROS levels. The nanozyme platform introduces exogenous
    catalytic Zn–N₄ single-atom sites, an enzymatic substrate converter (GOx), and a pharmacological channel
    activator (ML-SA5) as additional objects.
  unknown: The conditions and dosing under which simultaneous disruption of ionic (Zn²⁺) and redox (ROS/GSH)
    homeostasis within lysosomes produces sustained suppression of the HIF-1α/GLUT1 axis, triggers disulfidptosis,
    and shifts the tumor immune microenvironment from immunosuppressive (M2/Treg-dominant) to immunostimulatory
    (M1/CTL-dominant).
  constraints: Tumor selectivity requires CD44-mediated targeting and acid-triggered release to avoid
    systemic toxicity. GOx activity is oxygen-dependent, limiting efficacy in severely hypoxic cores.
    TRPML1 must be expressed and functional; its downregulation or upregulation of zinc efflux transporters
    constitutes a resistance route. Zinc loading must be high enough to achieve catalytic density but
    biocompatible systemically.
  objective: Maximize tumor-cell-selective lysosomal ROS amplification and Zn²⁺ overload to suppress HIF-1α/GLUT1-driven
    glycolysis, induce disulfidptosis and pyroptosis, and remodel the immune microenvironment toward anti-tumor
    immunity.
  regime: Solid tumor microenvironment with moderate hypoxia, acidic extracellular pH, and CD44-overexpressing
    highly metastatic osteosarcoma cells. The catalytic regime operates under Michaelis–Menten kinetics
    for POD-like H₂O₂ decomposition, with substrate concentrations and acidification levels within the
    lysosomal pH range.
  invariants: 'The Zn–N₄ coordination geometry and single-atom dispersion are preserved through synthesis
    and after endocytosis. The stoichiometric coupling between GOx-produced H₂O₂ and POD-like •OH generation
    is fixed by enzyme kinetics. TRPML1-mediated Zn²⁺ flux and HIF-1α suppression are mechanistically
    coupled: knocking down TRPML1 reverses all downstream metabolic effects, confirming it as the invariant
    upstream mediator.'
failed_attempts:
- approach: TRPML1 agonist monotherapy (ML-SA5 alone)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: TRPML1 activation alone fails to achieve sustained metabolic suppression because limited
    endogenous zinc availability and insufficient ROS signaling constrain prolonged activation of the
    Zn–HIF-1α axis, and the agonist suffers from poor solubility and limited stability in systemic circulation,
    reducing effective tumor exposure.
  span: s:006
- approach: Nonspecific oxidative stress strategies (general ROS inducers)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Strategies relying solely on nonspecific oxidative stress increase off-target damage
    to healthy tissue and produce variable therapeutic outcomes because they cannot selectively amplify
    ROS within tumor lysosomes or simultaneously address the ionic (zinc) and metabolic (glucose) dimensions
    of tumor reprogramming.
  span: s:006
- approach: Low-loading zinc-doped nanomaterials (conventional Zn nanozymes)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Previously reported nanozymes typically suffer from low metal-atom loading, which limits
    their catalytic density and zinc delivery capacity below the threshold needed to overcome the adaptive
    survival capacity of highly metastatic osteosarcoma cells.
  span: s:007
operator_interface:
  requires:
  - A target compartment accessible via a receptor-mediated active-targeting gate (surface marker overexpressed
    on target cells)
  - An acidic sub-compartment (pH gradient) to trigger selective payload release
  - A co-loaded enzymatic substrate-consumer that generates a secondary reactant for the catalytic center
  - A receptor channel whose activation releases a stored ion pool to synergize with exogenous ion delivery
  produces:
  - Sustained suppression of a transcription-factor-driven metabolic reprogramming axis via combined ion
    overload and ROS amplification
  - Selective cytotoxicity gated by compartment acidity and receptor expression level
  - Immunogenic cell death with measurable immune-microenvironment remodeling
  conflicts_with:
  - Target cells with low receptor expression (no active uptake)
  - Compartments lacking the required pH gradient for triggered release
  - Cells that downregulate the ion-release channel or upregulate efflux transporters
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'A high-density catalytic relay co-loaded with an enzymatic substrate-consumer and a
    channel activator converts a locally abundant substrate into a reactive intermediate cascade that
    simultaneously floods a sub-compartment with ions and amplifies oxidative stress, collapsing a self-reinforcing
    regulatory loop through dual-input signal amplification.

    '
  before_state: 'A self-reinforcing regulatory loop in which a transcription factor stabilizes and upregulates
    a nutrient transporter, which in turn sustains elevated nutrient uptake and further stabilizes the
    transcription factor, while endogenous ion pools are depleted and oxidative signaling is sub-threshold.

    '
  obstacle: 'Single-input interventions (either ion supplementation alone or channel activation alone)
    fail to sustain suppression because limited endogenous ion availability and insufficient reactive-oxygen
    signaling constrain prolonged pathway inhibition; additionally, the pharmacological activator suffers
    poor solubility and systemic instability.

    '
  transformation: 'A high-loading single-atom catalytic center (dense coordination sites) is co-loaded
    with (a) an enzymatic substrate-consumer that depletes a key nutrient and generates a secondary reactant,
    and (b) a channel activator that triggers release of stored ions from a sub-compartment. The catalytic
    center converts the secondary reactant into reactive intermediates under acidic conditions, while
    the combined exogenous and endogenous ion flux suppresses the transcription factor, collapsing the
    regulatory loop.

    '
  invariant_exploited: 'Michaelis–Menten saturation kinetics of the catalytic center ensure that reaction
    velocity scales sub-linearly with substrate concentration, providing a stable and tunable output;
    the pH-dependent release gate exploits the steep proton concentration gradient between bulk and sub-compartment
    to achieve spatial selectivity without requiring external triggers.

    '
  cost_paid: 'High-temperature pyrolysis synthesis to achieve high catalytic-site density; multi-component
    co-loading and surface coating add formulation complexity; enzymatic substrate-consumer activity is
    oxygen-limited, constraining operation in hypoxic compartments; catalytic turnover is finite and eventually
    saturable.

    '
  preconditions:
  - Target cells overexpress the surface receptor used for active targeting
  - Target sub-compartment maintains a sufficiently acidic pH to trigger selective payload release
  - Endogenous ion pool exists within the target sub-compartment for channel-activation-triggered release
  - Catalytic center retains peroxidase-like activity under the local pH and substrate concentration range
  failure_modes:
  - Target cells downregulate the surface receptor, eliminating active uptake and reducing intracellular
    payload
  - Target cells downregulate the ion-release channel or upregulate efflux transporters, preventing ion
    overload
  - Hypoxic conditions limit the enzymatic substrate-consumer activity, starving the catalytic center
    of its secondary reactant
  - Excessive catalytic-site loading or uncontrolled ion release causes off-target toxicity in non-acidic
    compartments
sources:
- id: PMC-13393267
  title: A High‐Loading Zn Single‐Atom Nanozyme Targets the Zn/HIF‐1α/GLUT1 Axis to Disrupt Glucose Metabolic
    Reprogramming and Remodel the Tumor Immune Microenvironment
  url: https://doi.org/10.1002/advs.76780
solves:
- P-a-high-loading-zn-single-atom-nanozyme-targets-the-zn-hi
uses:
- catalytic_or_intermediate_relay
breaks_obstacle:
- glucose-transporter-decline-causality-ambiguity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b71bdd8d6d5d
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 57.63
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The TRPML1/HIF-1α/GLUT1 axis is the mechanistic link between lysosomal zinc homeostasis and glucose-metabolic regulation in highly metastatic osteosarcoma, and simultaneously collapsing ionic and redox homeostasis within lysosomes via a TRPML1-activation-based single-atom nanozyme platform (ZMG@CS) disrupts this axis to trigger disulfidptosis and remodel the tumor immune microenvironment [s:002].
- **The Trick:** A high-loading Zn single-atom nanozyme (5.93 wt% Zn, Zn–N₄ coordination) co-loaded with a TRPML1 agonist (ML-SA5) and glucose oxidase (GOx) and coated with chondroitin sulfate for CD44 targeting acts as a self-catalytic, acid-responsive drug carrier that converts combined endogenous and exogenous zinc signals into sustained suppression of the HIF-1α/GLUT1 pathway while amplifying ROS generation inside lysosomes [s:007].
- **Counterfactual:** TRPML1 activation alone fails to achieve sustained metabolic suppression because limited endogenous zinc availability and insufficient ROS signaling constrain prolonged activation, and TRPML1 agonists commonly suffer from poor solubility and limited stability in systemic circulation [s:006].

## 1. What Was the Problem?
Highly metastatic osteosarcoma remains a major clinical challenge because metastasis is associated with a sharp decline in 5-year survival, driven by two mutually reinforcing metabolic rewiring programs [s:004]. The first is glucose-metabolic reprogramming, which drives tumor cells to rely on aerobic glycolysis even under oxygen-sufficient conditions; aberrant overexpression of GLUT1 is a key hallmark, with elevated levels correlating with increased metastatic risk and reduced overall survival [s:004]. The second is dysregulated ionic metabolism, particularly reduced bioavailable zinc in OS, which relieves zinc-mediated suppression of HIF-1α expression and stability within the hypoxic tumor microenvironment [s:004]. Accumulation of HIF-1α can potentiate GLUT1-mediated glucose uptake and glycolytic flux while upregulating immune-evasion molecules such as PD-L1, ultimately establishing a therapeutic resistance and immunosuppressive environment [s:004]. HIF-1α promotes lactate accumulation by transcriptionally upregulating glycolysis-associated genes, thereby driving tumor proliferation, metastasis, and therapeutic resistance [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Within the complex tumor microenvironment, TRPML1 activation alone often fails to achieve sustained and robust metabolic suppression because limited endogenous zinc availability and insufficient ROS signaling further constrain prolonged activation and amplification of the Zn–HIF-1α axis [s:006]. TRPML1 agonists commonly suffer from poor solubility and limited stability in systemic circulation, reducing their effective exposure at tumor sites [s:006]. Strategies that rely solely on nonspecific oxidative stress may increase off-target damage and lead to variable therapeutic outcomes [s:006]. Previously reported nanozymes typically suffer from low metal-atom loading, which limits their catalytic density and zinc delivery capacity [s:007]. A localized approach capable of simultaneously providing Zn²⁺, suppressing tumor metabolism, and amplifying oxidative stress was needed to overcome the adaptive survival capacity of highly metastatic OS [s:006].

## 3. What Solution Worked
The team designed a high-loading Zn single-atom nanozyme as an exogenous Zn donor and developed a TRPML1-activation-based metabolic sensitizer [s:007]. The nanozyme was synthesized via high-temperature pyrolysis of ZIF-8 under argon, yielding a porous nanostructure (hZn-NC) with 5.93 wt% Zn loading—significantly higher than typical Zn doping levels in the literature [s:013]. Dense Zn–N₄ coordination coupled with high defect density enabled Zn single atoms to function as catalytic centers with pronounced peroxidase-like (POD-like) activity [s:007]. The system co-loaded the TRPML1 agonist ML-SA5 and glucose oxidase (GOx), then was coated with chondroitin sulfate (CS) to obtain CD44-targeted nanoparticles (ZMG@CS) that preferentially recognize OS cells with high CD44 expression [s:007]. Following lysosomal enrichment, high-density Zn single-atom sites enabled POD-like catalysis, while GOx acidified the local environment through glucose consumption, collectively amplifying oxidative stress [s:002]. TRPML1 activation promoted Zn²⁺ flux and ROS signaling to inhibit HIF-1α activity, thereby suppressing GLUT1 and restricting glucose uptake [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **CD44-targeted lysosomal delivery:** FITC-labeled ZMG@CS showed markedly greater uptake in CD44-high osteosarcoma cells (143B) versus CD44-low normal fibroblasts (L929), and ZMG@CS-FITC showed greater cellular uptake than uncoated ZMG-FITC, confirming CS-mediated active targeting [s:021].
2. **Acid-triggered Zn release:** ZMG@CS exhibited substantially enhanced Zn²⁺ release under acidic conditions (lysosomal pH) while release was markedly reduced in neutral environments, supporting preferential Zn overload within acidic intracellular compartments rather than systemic circulation [s:019].
3. **POD-like catalytic cascade:** Zn–N₄ single-atom sites catalyzed H₂O₂-to-ROS conversion with enzyme-like kinetics confirmed by Lineweaver–Burk analysis; MB oxidation increased with both acidity and nanozyme concentration, indicating higher activity in lysosome-like environments [s:019].
4. **GOx-driven glucose depletion and acidification:** GOx consumed intracellular glucose, reducing intracellular glucose levels and generating H₂O₂ as a substrate for POD-like catalysis; BCECF-AM probe confirmed substantial intracellular acidification following GOx-containing nanoparticle treatment [s:023][s:024].
5. **TRPML1 activation and HIF-1α/GLUT1 suppression:** ML-SA5 activated TRPML1 to release endogenous lysosomal Zn²⁺; combined with exogenous Zn²⁺ from the nanozyme, this suppressed HIF-1α expression and stability, attenuated GLUT1 immunofluorescence, and reduced intracellular lactate levels [s:011][s:023].
6. **Redox collapse and disulfidptosis:** Decreased ATP and NADPH levels indicated concurrent impairment of energy production and reductive capacity; cysteine levels significantly decreased, and the ZMG@CS group exhibited the highest oxidized glutathione (GSSG)/GSH ratio, triggering disulfidptosis with cytoskeletal contraction and collapse [s:023][s:024].
7. **Immunogenic pyroptosis and immune remodeling:** ZMG@CS induced NLRP3 upregulation, caspase-1 cleavage, and GSDMD-N fragment upregulation (classical pyroptosis); serum IL-18 and IL-1β increased by 7.8-fold and 13-fold respectively; splenic M1/M2 macrophage ratio shifted from 0.11 to 3.49; CD4⁺ and CD8⁺ T cell proportions among CD3⁺ T cells increased to 23.2% and 59.5% respectively, while Tregs decreased to 14.9% [s:026][s:038][s:040][s:041].
8. **Mechanistic validation via TRPML1 knockdown:** siTRPML1 knockdown attenuated the ZMG@CS-induced decrease in HIF-1α and GLUT1 protein levels, increased intracellular glucose and ATP, and reduced LDH release and pyroptosis-like morphological changes, confirming TRPML1 as the critical upstream mediator [s:033].

## 5. Concrete Walkthrough / Core Equation
The core catalytic logic of ZMG@CS can be modeled as a two-input amplification system: GOx consumes glucose to produce H₂O₂, and the Zn–N₄ POD-like site converts H₂O₂ into hydroxyl radicals (•OH) via Fenton-type chemistry. The Michaelis–Menten kinetics measured for the POD-like reaction follow the standard form v = V_max · [S] / (K_m + [S]), where [S] is the H₂O₂ concentration [s:019]. Below is a deterministic numpy check verifying the Michaelis–Menten identity at a specific substrate concentration using fixed parameters consistent with the paper's steady-state kinetic measurements [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed Michaelis-Menten parameters (representative of POD-like kinetics)
V_max = 2.5e-6   # mol/(L·s), max reaction velocity
K_m   = 3.2e-4   # mol/L, substrate half-saturation constant
S     = 1.0e-3   # mol/L, fixed H2O2 concentration

# Compute reaction velocity
v = V_max * S / (K_m + S)

# Verify: at S = K_m, v should equal V_max / 2
v_half = V_max * K_m / (K_m + K_m)
assert np.isclose(v_half, V_max / 2.0), "Half-saturation identity failed"

# Verify: v at S=1e-3 is positive and less than V_max
assert v > 0 and v < V_max, "Velocity out of physical bounds"

# Verify: doubling substrate from S to 2S increases v but sub-linearly
v_double = V_max * (2*S) / (K_m + 2*S)
assert v_double > v, "Velocity should increase with substrate"
assert v_double - v < v_double / 2, "Increase should be sub-linear (saturation)"

# Verify: the ratio v / V_max equals S / (K_m + S)
assert np.isclose(v / V_max, S / (K_m + S)), "Michaelis-Menten ratio identity failed"
```

## 6. Verification & Where It Breaks
The system's tumor selectivity was verified in vivo: Cy5.5-labeled ZMG@CS accumulated preferentially in tumors over major organs (heart, liver, spleen, lung, kidney) at 12 h post-injection, combining passive EPR delivery with active CD44 targeting [s:035]. Biosafety was confirmed by hemolysis rate below 5% even at higher concentrations, stable body weights, no significant tissue damage on H&E staining of major organs, and blood biochemical and hematological parameters within normal ranges [s:036]. ICP-MS quantification showed markedly increased Zn accumulation in tumor tissues with only minor changes in other organs [s:036]. The system's mechanism depends critically on TRPML1: siRNA knockdown of TRPML1 attenuated HIF-1α/GLUT1 suppression, restored intracellular glucose and ATP, and reduced pyroptotic markers, demonstrating that loss of TRPML1 function is the primary escape route [s:033]. The GOx/ML-SA5 ratio was optimized at 1:2 for sharpest concentration-dependent loss of viability [s:011]. The approach could break down in tumors with low CD44 expression (reducing nanoparticle uptake), in hypoxic conditions where GOx activity is oxygen-limited, or in tumors that downregulate TRPML1 or upregulate zinc efflux transporters to resist lysosomal Zn²⁺ overload [s:006][s:033].
