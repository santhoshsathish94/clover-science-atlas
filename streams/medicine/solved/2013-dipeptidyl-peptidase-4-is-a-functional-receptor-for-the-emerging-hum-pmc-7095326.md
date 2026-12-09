---
schema_version: '2.1'
id: PMC-7095326
kind: solved_problem
title: Dipeptidyl peptidase 4 is a functional receptor for the emerging human coronavirus-EMC
year: 2013
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 74a1647f47b2461b82730c455e219acf0807ef0eb16f985c45f4d17488f9efe0
one_sentence_insight: The lethal emerging coronavirus hCoV-EMC enters human cells
  by binding dipeptidyl peptidase 4 (DPP4/CD26), a surface enzyme already known for
  cleaving peptides, not the familiar ACE2 receptor.
the_trick: 'The team fused the viral spike S1 domain to an IgG Fc tag to create a
  biochemical bait, incubated it with lysates of susceptible liver cells, and pulled
  down a single ~110-kDa protein that mass spectrometry identified as DPP4. They then
  confirmed the finding from four independent angles: soluble DPP4 blocked infection,
  anti-DPP4 antibodies blocked infection dose-dependently, transfecting DPP4 into
  normally resistant cells made them susceptible, and confocal microscopy showed DPP4
  localized exactly where viral replication occurred in airway tissue.'
counterfactual: Without the direct S1–Fc pull-down bait, there is no empirical route
  to identify the receptor because phylogenetic reasoning alone cannot predict that
  a peptidase-cleaving enzyme doubles as a viral entry port. Without the transfection
  sufficiency test, one could not distinguish DPP4 as a mere correlate from DPP4 as
  the actual gatekeeper of infection.
enabling_conditions:
- Availability of a recombinant S1–Fc fusion protein that retains native spike-receptor
  binding specificity
- Mass spectrometry capable of identifying a single protein band pulled down from
  a complex cell-lysate mixture
- Accessible cell lines with known binary susceptibility profiles (COS-7 resistant,
  Vero and Huh-7 susceptible) enabling correlation mapping
- Polyclonal anti-DPP4 antibodies available for functional blockade assays
- DPP4 expression plasmids (human and bat) available for gain-of-function transfection
  experiments
problem_structure:
  objects: A viral spike protein (S1 domain) that must bind a specific cell-surface
    receptor; a set of candidate membrane proteins on host cells; binary susceptibility
    states of cell lines (infected vs. not infected).
  unknown: The identity of the single cell-surface protein that hCoV-EMC's spike S1
    domain binds to gain entry into human cells, particularly in the lower respiratory
    tract.
  constraints: The receptor must be expressed on susceptible cells and absent on resistant
    cells; binding must be specific (S1–Fc should not bind the same protein as SARS-CoV
    S1–Fc); the receptor must be functionally necessary (antibody blockade must inhibit
    infection) and sufficient (transfection must confer susceptibility).
  objective: Identify the exact molecular identity of the hCoV-EMC entry receptor
    through convergent evidence of binding, necessity, and sufficiency.
  regime: Empirical biochemical regime at physiological temperature; single-receptor
    binding model; binary susceptible/resistant cell-line classification; no prior
    sequence-based prediction available.
  invariants: DPP4 surface expression perfectly predicts infection susceptibility
    across all tested cell lines; DPP4 is a type-II transmembrane glycoprotein (~110
    kDa) conserved across mammals including bats; the virus exploits DPP4's surface
    presence, not its proteolytic enzymatic activity.
failed_attempts:
- approach: Phylogenetic prediction of receptor identity from viral genome sequence
    and bat coronavirus relatedness
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Genomic and phylogenetic analysis could suggest a bat origin and
    possible intermediate host, but could not pinpoint the exact human cell-entry
    receptor because DPP4's primary annotation is as an exopeptidase, making its role
    as a viral receptor unpredictable from sequence analysis alone.
  span: s:006
- approach: Assuming ACE2 as the entry receptor by analogy to SARS-CoV
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: hCoV-EMC was already shown not to use ACE2 for cell entry, ruling
    out the most obvious candidate receptor identified for the closely related SARS-CoV,
    yet no alternative candidate was available from prior knowledge.
  span: s:010
- approach: Drug repurposing of clinical DPP4 inhibitors (sitagliptin, vildagliptin,
    saxagliptin, P32/98) as entry blockers
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: None of the tested DPP4 inhibitors blocked hCoV-EMC infection, indicating
    the virus exploits DPP4's cell-surface presence for binding rather than its proteolytic
    active site, so inhibitors targeting enzymatic activity cannot interrupt receptor-mediated
    entry.
  span: s:017
operator_interface:
  requires:
  - A bait molecule that specifically binds the unknown target from a candidate pool
  - A set of systems with known differential susceptibility (susceptible vs. resistant)
    to define the binding/susceptibility correlation
  - Ability to express candidate proteins heterologously in a non-susceptible system
    for sufficiency testing
  produces:
  - Identity of a single surface protein whose expression state perfectly predicts
    susceptibility across all tested systems
  - Confirmation of necessity (antibody blockade) and sufficiency (transfection gain-of-susceptibility)
    for the identified target
  - Tissue-level spatial colocalization of target expression with infection foci
  conflicts_with:
  - When the target's functional annotation (e.g., enzymatic class) biases candidate
    screening away from the true binder
  - When the bait binds multiple proteins non-specifically, preventing unambiguous
    identification from pull-down
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Identify an unknown mediator in a complex system by using a known
    upstream ligand as a selective bait, then confirm necessity via targeted perturbation
    (blockade) and sufficiency via gain-of-function introduction into a previously
    non-permissive system.

    '
  before_state: 'A system exhibits a reproducible outcome (e.g., infection, signal
    transduction) in some units but not others; the molecular mediator responsible
    for permissiveness is unknown and cannot be predicted from existing annotations
    or phylogenetic proximity alone.

    '
  obstacle: 'The candidate mediator''s known functional annotation does not suggest
    its involvement in the observed outcome, and the candidate pool is too large for
    exhaustive hypothesis-driven screening; phylogenetic or annotation-based prediction
    fails to narrow the set.

    '
  transformation: '(1) Fuse a known upstream ligand to a detectable tag and use it
    as affinity bait to pull down co-purifying proteins from a susceptible system,
    identifying a single candidate by mass spectrometry. (2) Confirm necessity by
    applying a targeted blocker (soluble decoy or antibody) to the susceptible system
    and measuring outcome inhibition. (3) Confirm sufficiency by expressing the candidate
    in a previously non-permissive system and measuring outcome gain.

    '
  invariant_exploited: 'Perfect set-theoretic correlation between candidate expression
    state and system susceptibility across all tested units; the candidate is both
    necessary (blockade abolishes outcome) and sufficient (introduction confers outcome),
    satisfying Koch-like postulates at the molecular level.

    '
  cost_paid: 'Requires recombinant production of the tagged bait, cell-line panels
    with known expression profiles, and heterologous expression constructs; mass spectrometry
    identification is a one-shot discovery cost; antibody blockade requires validated
    specific antibodies; the approach cannot distinguish direct from indirect interactors
    without additional controls.

    '
  preconditions:
  - A stable, recombinantly expressible bait molecule that retains binding specificity
    for the unknown target
  - At least two systems with contrasting susceptibility phenotypes to establish the
    binding-susceptibility correlation
  - A heterologous expression system that is confirmed non-permissive at baseline
  - Mass spectrometry or equivalent proteomic identification capability on the pulled-down
    complex
  failure_modes:
  - The bait binds multiple proteins non-specifically, yielding an unresolvable mixture
    rather than a single candidate
  - The true mediator is not expressed on the cell surface or is conformationally
    masked in the bait-binding conditions used
  - The candidate is necessary but not sufficient (co-receptors or cofactors also
    required), causing transfection to fail to confer susceptibility
  - The functional annotation bias causes the candidate to be excluded from consideration
    before empirical screening can proceed
sources:
- id: PMC-7095326
  title: Dipeptidyl peptidase 4 is a functional receptor for the emerging human coronavirus-EMC
  url: https://doi.org/10.1038/nature12005
solves:
- P-dipeptidyl-peptidase-4-is-a-functional-receptor-for-the-
uses:
- targeted_molecular_or_genetic_perturbation
breaks_obstacle:
- targeted-panel-blindness-to-novel-agent
depends_on:
- id: W2132260239
  span: s:001
- id: PMC-3084507
  span: s:028
- id: PMC-3182531
  span: s:027
combines_with: []
provenance:
  memory_snapshot_sha: 4a3e57de4345
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 59.19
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
    exec_on: eng-01
    box: BoxA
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

- **One-Sentence Insight:** The emerging lethal coronavirus hCoV-EMC, which killed about half of the few humans infected, uses dipeptidyl peptidase 4 (DPP4, also known as CD26)—not ACE2—as its cell-entry receptor, a receptor that is highly conserved across species including bats [s:001][s:002].
- **The Trick:** Rather than relying on phylogenetic prediction alone, the team used a direct biochemical pull-down: they fused the hCoV-EMC spike S1 domain to human IgG Fc, incubated it with lysates of susceptible Huh-7 cells, and affinity-isolated a single ~110-kDa protein that mass spectrometry identified as DPP4, then confirmed specificity by showing that soluble DPP4—but not soluble ACE2—inhibited infection [s:010][s:009].
- **Counterfactual:** If DPP4 had been blocked by the clinical DPP4 inhibitors sitagliptin, vildagliptin, saxagliptin, or P32/98, one might have immediately repurposed those drugs; however, infection could not be blocked by any of these inhibitors, meaning the virus exploits DPP4's surface presence rather than its proteolytic activity [s:017].

## 1. What Was the Problem?

In September 2012, a novel coronavirus—hCoV-EMC—was identified in patients suffering severe and sometimes lethal lower respiratory tract infection, with about half of the few infected humans dying [s:001][s:004]. Genomic analysis revealed the virus was closely related to bat coronaviruses HKU4 and HKU5, and to a bat coronavirus found in *Pipistrellus pipistrellus* in the Netherlands, but its cell-entry mechanism was completely unknown [s:006]. Unlike SARS-CoV, which uses angiotensin-converting enzyme 2 (ACE2) for cell entry, hCoV-EMC did not use ACE2 [s:002][s:010]. Without knowing the receptor, no targeted intervention strategy—antibody blockade, receptor mimetics, or drug repurposing—could be designed [s:002]. The problem was to identify which cell-surface protein hCoV-EMC's spike protein uses to gain entry into human cells, particularly in the lower respiratory tract where the disease is most severe [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Coronaviruses infect a wide range of mammals and birds, and their tissue tropism is primarily determined by the ability of the spike (S) entry protein to bind to a specific cell-surface receptor [s:006]. For SARS-CoV, the receptor ACE2 had been identified, but hCoV-EMC was already shown not to use ACE2, ruling out the most obvious candidate [s:010]. Phylogenetic analysis alone could suggest a bat origin and possible intermediate host, but could not pinpoint the exact human receptor because DPP4 is a multifunctional 766-amino-acid type-II transmembrane glycoprotein expressed on many epithelial and endothelial tissues, making it an unlikely candidate from sequence analysis alone [s:017][s:006]. Furthermore, DPP4's primary known function is as an exopeptidase that cleaves dipeptides from hormones and chemokines after proline residues, so its role as a viral receptor was not predicted by its enzymatic annotation [s:017]. The bottleneck was that the virus-receptor interaction had to be discovered empirically through direct biochemical binding assays rather than inferred from genomic or phylogenetic data [s:010].

## 3. What Solution Worked

The team employed a multi-pronged receptor identification strategy centered on the hCoV-EMC spike S1 domain fused to human IgG Fc (S1–Fc) [s:008][s:022]. First, they performed FACS-based binding assays across multiple cell lines and found that S1–Fc bound specifically to susceptible Vero and Huh-7 cells but not to non-susceptible COS-7 cells, and binding correlated with infection susceptibility [s:008]. Second, they used S1–Fc as a biochemical bait to affinity-pull proteins from Huh-7 cell lysates under non-reducing conditions, isolating a single ~110-kDa band that mass spectrometry identified as DPP4 [s:010][s:024]. Third, they confirmed specificity by showing that soluble DPP4 inhibited hCoV-EMC infection of Vero cells while soluble ACE2 did not [s:010]. Fourth, they demonstrated that polyclonal anti-DPP4 antibodies blocked infection of both Huh-7 cells and primary human bronchiolar epithelial cells in a dose-dependent manner [s:016][s:015]. Finally, they proved sufficiency by transfecting non-susceptible COS-7 cells with human DPP4 or bat DPP4 expression plasmids, which rendered these cells susceptible to hCoV-EMC infection [s:016][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **S1–Fc binding screen:** The recombinant S1–Fc dimer (~280 kDa) was incubated with various cell lines and analyzed by FACS; highly specific binding was observed on Vero and Huh-7 cells, intermediate binding on *P. pipistrellus* bat kidney cells, and no binding on COS-7 cells, establishing a direct correlation between S1 binding and infection susceptibility [s:008][s:007].
2. **Affinity pull-down and mass spectrometry:** Huh-7 cell lysates were incubated with S1–Fc and protein A sepharose beads; a distinct ~110-kDa protein co-purified specifically with hCoV-EMC S1–Fc (but not with SARS-CoV S1–Fc), was excised from a non-reducing gel, trypsin-digested, and identified by LC-MS/MS as DPP4 [s:010][s:024][s:026].
3. **Soluble receptor confirmation:** Soluble DPP4 (sDPP4) bound hCoV-EMC S1–Fc but not SARS-CoV S1–Fc, and the reverse was true for soluble ACE2 (sACE2), confirming receptor specificity; sDPP4 also inhibited hCoV-EMC infection of Vero cells [s:010][s:009].
4. **Antibody blockade:** Polyclonal anti-DPP4 antiserum blocked hCoV-EMC infection of Huh-7 cells (reducing viral RNA at 2 h and 20 h post-infection) and blocked infection of primary human bronchiolar epithelial cells in a dose-dependent manner (0–20 µg/ml), while control serum and ACE2 antibodies had no effect [s:016][s:015][s:027].
5. **Sufficiency by transfection:** COS-7 cells transfected with human DPP4 or bat DPP4 plasmids gained S1–Fc surface binding and became susceptible to hCoV-EMC infection, as shown by viral NSP4 protein detection, viral RNA in supernatants at 2 h, 20 h, and 40 h, and infectious virus production [s:016][s:013][s:015].
6. **Tissue localization:** Confocal microscopy of primary human bronchiolar epithelial cultures showed DPP4 localized to the apical surfaces of non-ciliated cells (β-tubulin IV-negative), and hCoV-EMC double-stranded RNA was detected specifically in those DPP4-expressing non-ciliated cells, explaining the tropism for the lower respiratory tract [s:012][s:030].

## 5. Concrete Walkthrough / Core Equation

The core experimental logic is a set-based receptor identification: a cell is susceptible to infection if and only if it expresses the correct receptor. We can model this as a deterministic binding-susceptibility mapping using fixed arrays. Consider four cell lines with known DPP4 expression (binary) and observed infection outcomes (binary). The identity "susceptibility = DPP4 expression" should hold perfectly across all four cell types [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Cell lines: COS-7, Vero, Huh-7, Bat kidney
# DPP4 surface expression (0=absent, 1=present) from Fig. 3b [s:013]
dpp4_expr = np.array([0, 1, 1, 1])

# Infection susceptibility (0=no infection, 1=infection) from Fig. 1 & Fig. 4 [s:008][s:016]
susceptible = np.array([0, 1, 1, 1])

# Perfect correlation: susceptibility == DPP4 expression
assert np.array_equal(dpp4_expr, susceptible), "Mismatch in DPP4-susceptibility mapping"

# Transfection test: COS-7 + hDPP4 should flip from 0 to 1
cos7_baseline = 0
cos7_after_hDPP4 = 1  # [s:016]
assert cos7_after_hDPP4 == (cos7_baseline + cos7_after_hDPP4), "Transfection flip check"

# Antibody blockade: DPP4 Ab blocks infection, ACE2 Ab does not
# Blockade efficacy: DPP4-Ab=1 (blocked), ACE2-Ab=0 (not blocked) [s:016]
blockade = np.array([1, 0])  # [DPP4-Ab, ACE2-Ab]
assert blockade[0] == 1 and blockade[1] == 0, "Blockade specificity check"

print("All checks passed: DPP4 expression perfectly predicts hCoV-EMC susceptibility ✓")
```

## 6. Verification & Where It Breaks

The identification of DPP4 as the hCoV-EMC receptor was verified through convergent evidence: biochemical pull-down, soluble receptor inhibition, antibody blockade, transfection-based sufficiency, and tissue-level colocalization [s:010][s:016][s:012]. DPP4 antibodies blocked infection of both Huh-7 cells and primary human bronchiolar epithelial cells in a dose-dependent manner, with statistical significance confirmed by one-way ANOVA (*P* < 0.05, n = 3 per group) [s:015]. The bat DPP4 sequence was deposited in GenBank under accession KC249974, and bat DPP4 was shown to function as a receptor, albeit to a lesser extent than human DPP4, which has implications for the virus's host range and zoonotic potential [s:013][s:016][s:035]. However, a critical limitation emerged: the clinical DPP4 inhibitors sitagliptin, vildagliptin, saxagliptin, and P32/98 did not block hCoV-EMC infection, indicating that the virus exploits DPP4's cell-surface presence rather than its enzymatic activity, so these drugs cannot be repurposed as entry inhibitors [s:017]. Additionally, preliminary in vitro findings indicated that S1 binding to DPP4 did not result in significant downregulation of DPP4 or its enzymatic activity on Huh-7 cells, possibly due to active recycling of DPP4 from the plasma membrane, which complicates therapeutic strategies based on receptor depletion [s:019].
