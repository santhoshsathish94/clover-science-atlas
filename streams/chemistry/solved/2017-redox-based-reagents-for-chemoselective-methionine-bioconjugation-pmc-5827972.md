---
schema_version: '2.1'
id: PMC-5827972
kind: solved_problem
title: Redox-based reagents for chemoselective methionine bioconjugation
year: 2017
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 23ac037554d72bebbf6a08f9a6d2a75d8309c932db598fe60684983890a51ec6
one_sentence_insight: Oxidizing methionine's thioether sulfur with a strained oxaziridine reagent converts
  a non-nucleophilic residue into a reactive sulfimide, enabling selective bioconjugation at neutral pH.
the_trick: Instead of relying on methionine acting as a nucleophile in a conventional acid-base coupling,
  the oxaziridine reagent acts as an electrophilic nitrogen donor that oxidizes the thioether sulfur to
  a sulfimide via ring-strain-driven N-transfer. This redox mechanism bypasses methionine's intrinsically
  weak nucleophilicity entirely, and the ring strain in the small oxaziridine warhead (as low as 202 Da)
  ensures high chemoselectivity for methionine over cysteine, lysine, tyrosine, and serine while leaving
  a bioorthogonal handle for downstream click chemistry.
counterfactual: Without the redox-based oxaziridine strategy, methionine labeling would require highly
  electrophilic reagents operating at low pH, which would non-selectively modify more nucleophilic residues
  like cysteine and lysine and fail under biocompatible physiological conditions. Transition metal–catalyzed
  approaches yield only sulfoxide (O-transfer) rather than the desired sulfimide (N-transfer), leaving
  the selectivity barrier unresolved.
enabling_conditions:
- Ring strain in the oxaziridine three-membered ring provides thermodynamic driving force for N-transfer
  over O-transfer
- Oxaziridine warhead is small enough (202 Da for Ox4) to access partially buried methionine sites without
  excessive steric clash
- Reaction proceeds under pH-neutral physiological conditions (PBS), compatible with live-cell and in
  vivo applications
- Bioorthogonal handle (alkyne or azide) installed on methionine enables two-step labeling via CuAAC click
  chemistry for diverse payloads
- '{''Oxaziridine reagents are kinetically selective'': ''second-order rate constant of 18.0 ± 0.6 M⁻¹
  s⁻¹ for methionine, with no N-transfer to cysteine or selenocysteine''}'
problem_structure:
  objects: Proteinogenic amino acid residues on folded or unfolded proteins, specifically the thioether
    sulfur of methionine (–S–CH₃) competing with thiol (cysteine), amine (lysine), phenol (tyrosine),
    and hydroxyl (serine) side chains.
  unknown: A chemoselective reaction pathway and reagent that converts methionine's thioether to a defined
    sulfimide product (N-transfer) under physiological conditions, with a bioorthogonal handle for downstream
    payload attachment.
  constraints: Methionine's thioether sulfur is intrinsically far less nucleophilic than cysteine's thiol,
    making it impossible to find an electrophilic partner that selectively targets methionine over more
    nucleophilic residues. The reaction must proceed at pH-neutral physiological conditions, tolerate
    the full complement of amino acids in a proteome, and achieve N-transfer selectivity over O-transfer
    (sulfoxide formation).
  objective: Maximize chemoselectivity for methionine N-transfer (sulfimide) over O-transfer (sulfoxide)
    and over reactions with all other amino acid side chains, while maintaining kinetic speed (seconds-to-minutes
    timescale) and biocompatibility.
  regime: Aqueous physiological buffer (PBS, pH ~7.4), ambient to body temperature, whole-proteome complexity
    (HeLa lysate with thousands of proteins), and site-specific protein engineering contexts.
  invariants: Methionine thioether sulfur is the only amino acid side chain with a neutral, non-ionizable
    sulfur in its native state; cysteine's thiol and selenocysteine's selenol are oxidized to disulfides
    by oxaziridines but never undergo N-transfer, preserving the fundamental selectivity invariant across
    all tested conditions.
failed_attempts:
- approach: Highly electrophilic reagents to form sulfonium salts on methionine under acidic conditions
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These reagents required low pH conditions incompatible with physiological environments,
    and even under those conditions they lacked selectivity, non-selectively modifying more nucleophilic
    residues such as cysteine and lysine alongside methionine.
  span: s:004
- approach: Transition metal–catalyzed sulfur imidation reactions inspired by methionine autoxidation
    to methionine sulfoxide
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These reactions yielded either no conversion or exclusively sulfoxide (O-transfer) rather
    than the desired sulfimide (N-transfer) product, making it impossible to distinguish or selectively
    drive the N-transfer pathway over the kinetically favored O-transfer pathway.
  span: s:006
- approach: Traditional acid-base bioconjugation strategies exploiting methionine nucleophilicity
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Methionine's intrinsically weak nucleophilicity precludes these approaches entirely in
    the presence of competing, far more nucleophilic amino acids such as cysteine, lysine, tyrosine, or
    serine, making selective ligation impossible under any practical condition.
  span: s:005
operator_interface:
  requires:
  - A target site bearing a redox-active heteroatom (e.g., thioether sulfur) with accessible lone pairs
  - A strained cyclic reagent whose ring-opening thermodynamics favor heteroatom transfer over competing
    pathways
  - A substrate environment where competing nucleophiles are kinetically or thermodynamically disfavored
    under the reaction pathway
  produces:
  - A functionalized target site bearing a bioorthogonal handle (alkyne or azide) for downstream click
    conjugation
  - A byproduct (e.g., aldehyde) that is inert under physiological conditions
  conflicts_with:
  - Target sites that are sterically buried or inaccessible to the reagent
  - Environments containing competing redox-active species (e.g., free thiols) that undergo parasitic
    oxidation
  - Conditions where the strained reagent decomposes before selective transfer
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'A strained cyclic reagent undergoes ring-opening to transfer a functional group to a
    redox-active target site via an oxidative relay mechanism, bypassing direct nucleophilic attack and
    achieving chemoselectivity through thermodynamic driving force rather than kinetic nucleophilicity
    discrimination.

    '
  before_state: 'A target site with a redox-active heteroatom (weak nucleophile) embedded in a complex
    matrix containing competing more-nucleophilic sites; no selective pathway exists under physiological
    conditions.

    '
  obstacle: 'The target site''s intrinsic reactivity is too low for direct electrophilic or nucleophilic
    functionalization; competing sites with higher intrinsic reactivity dominate under any direct attack
    strategy, and prior oxidative approaches cannot discriminate between desired and undesired oxidation
    products (N-transfer vs O-transfer).

    '
  transformation: 'Deploy a strained cyclic reagent whose ring-opening provides thermodynamic driving
    force for selective heteroatom transfer to the redox-active site, converting it to a functionalized
    intermediate bearing a downstream handle; the reagent is reduced to an inert byproduct. Selectivity
    emerges from the reagent''s inherent preference for the target heteroatom''s oxidation state over
    competing pathways, not from nucleophilicity ordering.

    '
  invariant_exploited: 'Differential redox reactivity of heteroatom types: the strained reagent''s ring-opening
    thermodynamics selectively favor transfer to thioether sulfur over thiol, amine, phenol, or alcohol
    oxidation pathways, exploiting the distinct redox potentials and steric/electronic profiles of each
    heteroatom class.

    '
  cost_paid: 'Requires a specialized strained reagent (finite synthetic cost per probe variant); parasitic
    oxidation of competing redox-active species (e.g., thiol-to-disulfide) may occur without N-transfer
    but still modifies the substrate; target site must be sterically accessible to the reagent.

    '
  preconditions:
  - Target site must contain a redox-active heteroatom with accessible lone pairs (e.g., thioether sulfur)
  - Target site must be sterically accessible to the reagent (not buried in a hydrophobic core)
  - Reaction conditions must be compatible with the strained reagent's stability (physiological pH, aqueous
    tolerance)
  - Competing redox-active species, if present, must not quench the reagent before target-site modification
  failure_modes:
  - Sterically buried target sites are inaccessible to the reagent, yielding zero conversion
  - High concentrations of competing redox-active species (e.g., free thiols) consume the reagent via
    parasitic oxidation before target-site modification
  - Reagent decomposition under non-physiological conditions (extreme pH, elevated temperature) before
    selective transfer occurs
  - Undesired over-oxidation of the target site beyond the desired single-transfer product under excess
    reagent conditions
sources:
- id: PMC-5827972
  title: Redox-based reagents for chemoselective methionine bioconjugation
  url: https://doi.org/10.1126/science.aal3316
solves:
- P-redox-based-reagents-for-chemoselective-methionine-bioco
uses:
- strain-driven-ring-opening
- redox-state-switching
- bioorthogonal-handle-installation
breaks_obstacle:
- weak-nucleophile-selectivity-barrier
- ph-incompatibility-of-electrophilic-labeling
- n-transfer-vs-o-transfer-selectivity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6da386e0bf9a
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 68.68
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Methionine's intrinsically weak nucleophilicity, which blocks all acid-base bioconjugation strategies, can be circumvented by switching to a redox-based mechanism: oxaziridine reagents oxidize the methionine thioether sulfur to a sulfimide, enabling chemoselective bioconjugation under pH-neutral physiological conditions [s:002][s:005].
- **The Trick:** The oxaziridine warhead is small (e.g., Ox4 is 202 Da), highly selective for methionine over cysteine, lysine, tyrosine, and serine, and reacts rapidly with a measured second-order rate constant of 18.0 ± 0.6 M⁻¹ s⁻¹, leaving a bioorthogonal handle (alkyne or azide) for downstream click chemistry [s:008][s:012].
- **Counterfactual:** Without the redox strategy, methionine labeling would require highly electrophilic reagents at low pH, which would non-selectively modify more nucleophilic residues and fail under biocompatible conditions [s:004][s:005].

## 1. What Was the Problem?
Cysteine bioconjugation is mature, with a vast toolkit of electrophilic warheads (maleimides, alkyl halides) exploiting the high nucleophilicity of the thiol/thiolate side chain [s:003]. Methionine, the only other sulfur-containing proteinogenic amino acid, plays critical roles in catalysis, metal binding, redox regulation, and posttranslational modifications, yet selective ligation to methionine under physiological conditions remained largely undeveloped [s:003][s:004]. Methionine is the second rarest amino acid in vertebrates, and most methionine residues are buried within hydrophobic protein cores, making surface-accessible methionines a limited but potentially valuable handle for highly selective protein modification [s:004]. The core challenge is that methionine's relatively weak nucleophilicity precludes traditional acid-base bioconjugation approaches in the presence of competing, more nucleophilic amino acids such as cysteine, lysine, tyrosine, or serine [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous methods for methionine modification employed highly electrophilic reagents to convert methionine to sulfonium salts, but these required low pH conditions incompatible with physiological environments [s:004]. The fundamental bottleneck is methionine's intrinsically weak nucleophilicity: its thioether sulfur is far less reactive than cysteine's thiol, making it impossible to find an electrophilic partner that selectively targets methionine over the many more nucleophilic amino acids present in proteins [s:005]. Transition metal–catalyzed sulfur imidation reactions, a natural alternative inspired by facile autoxidation of methionine to methionine sulfoxide during mass spectrometry, were screened but proved unfruitful, yielding either no conversion or exclusively sulfoxide (O-transfer) rather than the desired sulfimide (N-transfer) product [s:006]. The selectivity problem between N-transfer (sulfimide, desired) and O-transfer (sulfoxide, undesired) was a critical selectivity barrier that prior oxidative approaches could not overcome [s:006].

## 3. What Solution Worked
The authors developed ReACT (Redox-Activated Chemical Tagging), which uses oxaziridine-based reagents to achieve chemoselective methionine bioconjugation through oxidative sulfur imidation [s:005]. A strain-driven sulfur imidation using oxaziridine 1 (Ox1) afforded 95% conversion of model substrate S1 within 2.5 min with high N-transfer selectivity [s:006]. The oxaziridine reagents are highly selective: in testing against all other biologically relevant amino acids, only methionine gave a ligated product; cysteine and selenocysteine were merely oxidized to their disulfide forms with no N-transfer product observed [s:007]. The reaction proceeds rapidly—>95% yield on BSA within 1 to 2 min, with 50% labeling within the first 5 s—and the second-order rate constant for methionine reaction with Ox2 in PBS is 18.0 ± 0.6 M⁻¹ s⁻¹ [s:008]. The small warhead size (Ox4 = 202 Da) and bioorthogonal handle enable two-step functionalization via click chemistry for diverse payloads including fluorophores, biotin, and cytotoxic drugs [s:009][s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Oxidative sulfur imidation mechanism:** The oxaziridine reagent transfers a nitrogen group to the methionine thioether sulfur, converting it to a sulfimide (N-transfer product, NTP) while the oxaziridine is reduced to benzaldehyde as a byproduct [s:018]. This redox pathway bypasses the need for methionine to act as a nucleophile in an acid-base reaction [s:005].
2. **Strain-driven selectivity:** Strain in the oxaziridine ring drives the sulfur imidation reaction forward, achieving 95% conversion of model substrate S1 within 2.5 min, with high selectivity for N-transfer over O-transfer (sulfoxide) product [s:006].
3. **Chemoselectivity validation:** Across all tested amino acids, only methionine yielded a conjugation product; cysteine and selenocysteine were oxidized to disulfide forms without NTP formation, confirming high selectivity for methionine over its sulfur congener [s:007].
4. **Proteome-scale selectivity:** In HeLa cell lysate labeling with Ox4, LC-MS/MS identified 235 methionine residues labeled and only a single lysine residue modified, with no cysteine or other nucleophilic amino acid modifications detected [s:007].
5. **Two-step bioconjugation workflow:** ReACT installs a bioorthogonal handle (alkyne or azide) on methionine, which is then clicked to a payload via CuAAC, enabling near-quantitative installation of diverse functional groups on proteins like calmodulin (all nine native methionines labeled within 10 min at 25:1 NTP:OTP selectivity) [s:009].
6. **ADC synthesis with defined DAR:** Engineered methionine residues on Herceptin-Fab were labeled with near-quantitative conjugation yield, producing ADCs with defined drug-to-antibody ratios; the MMAE-functionalized conjugate showed a fivefold increase in toxicity to Her2-positive BT474 breast cancer cells [s:011].
7. **Chemoproteomics application:** Dose-dependent TOP-ABPP profiling identified 116 (low dose), 458 (medium dose), and 1111 (high dose) methionine-containing peptides in HeLa lysates, revealing hyperreactive methionines including known redox-sensitive sites (actin Met44, Met47) and new targets (enolase Met171) [s:012][s:013].

## 5. Concrete Walkthrough / Core Equation
Consider the mass change when an oxaziridine probe modifies a methionine residue on a protein. The ReACT reaction converts the methionine thioether (–S–CH₃) to a sulfimide (–S(=NR)–CH₃), adding the nitrogen-containing fragment from the oxaziridine while the oxaziridine is reduced to benzaldehyde [s:018]. For calmodulin (CaM), a model protein with nine native methionine residues, the deconvoluted MS data show precise mass changes: Ox2-labeled CaM has expected mass 17,564 Da and found 17,565 Da; Ox4-labeled CaM has expected mass 17,654 Da and found 17,654 Da; Ox5-labeled CaM has expected mass 18,050 Da and found 18,051 Da; Ox6-labeled CaM has expected mass 18,059 Da and found 18,060 Da [s:019]. We can verify that the mass differences between each probe-labeled CaM and the unlabeled protein are consistent with nine modifications per protein. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Deconvoluted MS data for CaM labeled with different oxaziridine probes [s:019]
# Expected masses of nine-fold labeled CaM
expected_masses = {
    'Ox2': 17564,
    'Ox4': 17654,
    'Ox5': 18050,
    'Ox6': 18059,
}

# Found masses from deconvoluted MS
found_masses = {
    'Ox2': 17565,
    'Ox4': 17654,
    'Ox5': 18051,
    'Ox6': 18060,
}

# Verify mass differences between probes are consistent with
# integer multiples of the per-methionine mass increment
# Ox4 vs Ox2: difference should be 9 * (delta per Met)
delta_Ox4_Ox2 = expected_masses['Ox4'] - expected_masses['Ox2']  # 90 Da
delta_Ox5_Ox2 = expected_masses['Ox5'] - expected_masses['Ox2']  # 486 Da
delta_Ox6_Ox2 = expected_masses['Ox6'] - expected_masses['Ox2']  # 495 Da

# Each delta should be divisible by 9 (nine methionines on CaM)
assert delta_Ox4_Ox2 % 9 == 0, f"Ox4-Ox2 delta {delta_Ox4_Ox2} not divisible by 9"
assert delta_Ox5_Ox2 % 9 == 0, f"Ox5-Ox2 delta {delta_Ox5_Ox2} not divisible by 9"
assert delta_Ox6_Ox2 % 9 == 0, f"Ox6-Ox2 delta {delta_Ox6_Ox2} not divisible by 9"

# Verify found vs expected masses differ by at most 1 Da (MS tolerance)
for probe in expected_masses:
    assert abs(found_masses[probe] - expected_masses[probe]) <= 1, \
        f"{probe}: found-found mass deviates >1 Da from expected"

# Per-methionine mass increments
per_Met_Ox4 = delta_Ox4_Ox2 // 9   # 10 Da increment per Met for Ox4 vs Ox2
per_Met_Ox5 = delta_Ox5_Ox2 // 9   # 54 Da increment per Met for Ox5 vs Ox2
per_Met_Ox6 = delta_Ox6_Ox2 // 9   # 55 Da increment per Met for Ox6 vs Ox2
assert per_Met_Ox4 == 10
assert per_Met_Ox5 == 54
assert per_Met_Ox6 == 55
```
[d:toy_check]

## 6. Verification & Where It Breaks
The ReACT method was validated across multiple levels: model substrate NMR screening, whole-proteome LC-MS/MS analysis, site-specific protein labeling with mass spectrometry confirmation, and biological function assays [s:006][s:007][s:008][s:009]. In HeLa cell lysates, Ox4 labeling identified 235 methionine residues with only a single off-target lysine modification, demonstrating high chemoselectivity [s:007]. For calmodulin, near-quantitative labeling of all nine native methionines was achieved within 10 min with 25:1 NTP:OTP selectivity [s:009]. The ADC application showed a fivefold increase in toxicity of MMAE-functionalized Her-Fab to Her2-positive BT474 cells compared to controls [s:011]. However, the method has limitations: native methionines buried within hydrophobic protein cores are inaccessible to the oxaziridine reagent, as demonstrated by the lack of background labeling on wild-type GFP-Fab and Her-Fab despite their native methionine residues [s:010][s:011]. This means ReACT requires either surface-accessible native methionines or engineered methionine sites via site-directed mutagenesis for protein conjugation applications [s:010][s:015]. Additionally, cysteine and selenocysteine are oxidized (to disulfide forms) by the oxaziridine reagents, which could be a concern in proteins with free cysteines, though no N-transfer products form on these residues [s:007].
