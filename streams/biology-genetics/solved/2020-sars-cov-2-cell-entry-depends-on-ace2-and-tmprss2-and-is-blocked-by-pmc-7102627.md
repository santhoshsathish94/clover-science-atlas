---
schema_version: '2.1'
id: PMC-7102627
kind: solved_problem
title: SARS-CoV-2 Cell Entry Depends on ACE2 and TMPRSS2 and Is Blocked by a Clinically
  Proven Protease Inhibitor
year: 2020
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: CC-OA-PMC
source_sha256: 5c81b999142ad130aef5d200f3f0173efb2f57d48b055993efd21f5718857032
one_sentence_insight: SARS-CoV-2 enters human cells through the same ACE2 receptor
  and TMPRSS2 protease used by SARS-CoV, and an already-approved drug (camostat mesylate)
  blocks infection.
the_trick: The authors repurposed camostat mesylate, a clinically proven TMPRSS2 inhibitor,
  rather than developing a novel antiviral from scratch, and demonstrated dose-dependent
  blockade of SARS-CoV-2 entry into lung cell lines and primary airway epithelial
  cells. By systematically testing receptor panels and protease inhibitors across
  multiple cell systems, they confirmed that ACE2 is the sole entry receptor and TMPRSS2
  is the critical priming protease in airway tissue.
counterfactual: If SARS-CoV-2 had used a different receptor such as DPP4 or APN, or
  relied on a protease not inhibitable by existing drugs, no repurposing shortcut
  would have been available and the therapeutic window would have been far narrower.
  Without confirming shared entry machinery, every antiviral hypothesis would have
  remained speculative.
enabling_conditions:
- SARS-CoV-2 spike protein shares ~76% amino acid identity with SARS-CoV spike, including
  conserved receptor-binding motif residues critical for ACE2 engagement
- ACE2 is the sole functional entry receptor; alternative receptors DPP4 and APN do
  not support SARS-2-S-driven entry
- TMPRSS2 is expressed in airway epithelial cells (Calu-3, primary airway) and is
  the dominant protease for spike priming in lung tissue
- Camostat mesylate is already clinically approved as a serine protease inhibitor
  with known safety profile and no cytotoxicity at tested concentrations
- Pseudotyped VSV system enables safe, rapid entry assays before live-virus work is
  feasible
problem_structure:
  objects: Viral spike (S) glycoprotein, host cell-surface receptor ACE2, host serine
    protease TMPRSS2, endosomal cysteine proteases CatB/L, pseudotyped VSV particles
    bearing S protein, live SARS-CoV-2 virions, small-molecule protease inhibitors
    (camostat mesylate, ammonium chloride).
  unknown: 'The complete entry pathway map: which receptor mediates attachment, which
    protease(s) prime the spike for membrane fusion, and whether existing inhibitors
    can block entry.'
  constraints: Entry requires both receptor engagement (ACE2) and proteolytic spike
    priming (TMPRSS2 or CatB/L). The multibasic cleavage site at S1/S2 is absent in
    the closest known relative RaTG13, so protease requirements cannot be inferred
    by phylogenetic proximity alone. SARS-CoV entry required dual protease inhibition
    (CatB/L AND TMPRSS2) for robust blockade in cell lines, raising the bar for single-target
    strategies.
  objective: Identify the receptor-protease dependency matrix for SARS-CoV-2 cell
    entry and determine whether any clinically approved compound can block infection.
  regime: In vitro cell-culture regime using human and animal cell lines (293T, BHK-21,
    Calu-3, Caco-2, Vero) plus primary human airway epithelial cells; pseudotyped
    VSV entry assays and live-virus neutralization at early pandemic stage (February
    2020) with no approved antivirals or vaccines.
  invariants: ACE2 is necessary and sufficient for SARS-2-S-driven entry across all
    tested cell types. The receptor-binding motif residues essential for ACE2 engagement
    are conserved between SARS-S and SARS-2-S. TMPRSS2 is the dominant priming protease
    in airway epithelium; CatB/L provides a secondary endosomal route that is dispensable
    in lung tissue.
failed_attempts:
- approach: Inferring SARS-CoV-2 entry mechanism from phylogenetic proximity to RaTG13
    (closest known relative)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The S1/S2 cleavage site of SARS-2-S contains a multibasic cleavage
    site with several arginine residues that is entirely absent in RaTG13, meaning
    the closest known relative cannot predict the protease requirements or cleavage
    strategy of SARS-CoV-2.
  span: s:033
- approach: Assuming single-target protease inhibition (TMPRSS2 alone) would suffice
    for robust entry blockade, as was sufficient for some SARS-CoV contexts
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: SARS-CoV entry required inhibition of both CatB/L and TMPRSS2 for
    robust blockade in cell lines, making single-target inhibition insufficient; without
    confirming whether SARS-CoV-2 could bypass TMPRSS2 via CatB/L alone, any single-inhibitor
    therapeutic hypothesis remained speculative.
  span: s:018
- approach: Assuming SARS-CoV-2 uses the same entry receptor as SARS-CoV based solely
    on spike protein sequence similarity without functional validation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Despite ~76% amino acid identity in the spike protein, the actual
    receptor usage of SARS-CoV-2 had not been experimentally confirmed; without direct
    functional assays across receptor panels, the hypothesis that ACE2 mediates entry
    could not be distinguished from alternative receptors like DPP4 or APN.
  span: s:005
operator_interface:
  requires:
  - A known molecular interface (receptor) on the target system that is shared with
    a previously characterized system
  - At least one host-side cofactor (protease/enzyme) whose inhibition can be assayed
    pharmacologically
  - A clinically approved inhibitor of the candidate cofactor with known safety and
    dosing
  - A permissive assay system (cell line or pseudotyped particle) that isolates the
    entry/interaction step from downstream replication
  produces:
  - Identification of the sole obligatory molecular interface for system entry
  - Dose-dependent blockade of system entry by a single repurposed small molecule
  - A binary dependency matrix (receptor × cofactor) predicting conditions under which
    entry succeeds or fails
  conflicts_with:
  - Target system uses a receptor not shared with any previously characterized system
  - Target system requires a cofactor for which no clinically approved inhibitor exists
  - Multiple redundant cofactor pathways are active simultaneously, making single-target
    inhibition insufficient for complete blockade
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce an unknown multi-component interaction pathway to a minimal
    dependency matrix by systematically ablating each candidate component (receptor,
    cofactor) and observing whether the interaction persists, then exploit a pre-existing
    pharmacological agent targeting the identified bottleneck component.

    '
  before_state: 'A novel agent capable of interacting with a complex system, but the
    specific molecular interface (receptor) and the catalytic cofactor (protease)
    mediating the interaction are unknown; no targeted intervention exists.

    '
  obstacle: 'The interaction pathway is underdetermined: multiple candidate receptors
    and multiple parallel cofactor routes could mediate entry, and the novel agent''s
    surface residues may or may not match known interfaces, making any single-target
    hypothesis unverifiable without systematic ablation.

    '
  transformation: '(1) Express each candidate interface component individually in
    a non-permissive host and test which one rescues interaction. (2) Selectively
    inhibit each candidate cofactor pathway (pharmacological or chemical) and measure
    residual interaction to map the dependency matrix. (3) Identify the single obligatory
    cofactor in the physiologically relevant context and apply a clinically approved
    inhibitor of that cofactor as an immediate intervention.

    '
  invariant_exploited: 'Conservation of the molecular recognition interface across
    related agents: if two agents share high sequence identity in their binding motif,
    they likely bind the same receptor, allowing prior characterization to transfer
    without de novo structural determination.

    '
  cost_paid: 'Incomplete blockade when redundant cofactor pathways exist in parallel
    (single-target inhibition yields partial, not complete, suppression); reliance
    on pseudotyped particles introduces a gap between measured entry inhibition and
    full-virus efficacy; affinity constants of the novel agent for the identified
    receptor remain undetermined.

    '
  preconditions:
  - At least one candidate interface component is known from a closely related system
    and can be individually expressed and assayed
  - At least one cofactor pathway is druggable with a compound that has established
    safety in the relevant tissue
  - A permissive assay system exists that isolates the interaction step from downstream
    amplification
  failure_modes:
  - The novel agent uses a receptor not among the tested candidates, so no candidate
    rescues interaction in the non-permissive host
  - Multiple cofactor pathways are equally active in the physiologically relevant
    tissue, so inhibiting one yields negligible reduction in interaction
  - The novel agent's binding motif has diverged sufficiently from the known relative
    that the shared-receptor hypothesis is false despite sequence similarity
sources:
- id: PMC-7102627
  title: SARS-CoV-2 Cell Entry Depends on ACE2 and TMPRSS2 and Is Blocked by a Clinically
    Proven Protease Inhibitor
  url: https://doi.org/10.1016/j.cell.2020.02.052
solves:
- P-sars-cov-2-cell-entry-depends-on-ace2-and-tmprss2-and-is
uses:
- receptor-protease-dependency-matrix
- pseudotyped-viral-entry-assay
- drug-repurposing-via-clinical-safety-profile
breaks_obstacle:
- unknown-entry-pathway-of-novel-pathogen
- no-approved-antiviral-available
depends_on:
- id: PMC-6964821
  span: s:003
- id: W2128551987
  span: s:003
- id: PMC-3463245
  span: s:003
- id: PMC-7092803
  span: s:003
- id: PMC-2687075
  span: s:003
- id: PMC-2669898
  span: s:003
combines_with: []
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 55.21
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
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

- **One-Sentence Insight:** SARS-CoV-2 uses the same cellular entry receptor (ACE2) and the same host protease (TMPRSS2) as SARS-CoV for viral cell entry, and a clinically approved serine protease inhibitor (camostat mesylate) can block infection of lung cells [s:001][s:031].
- **The Trick:** Rather than developing a novel drug from scratch, the authors repurposed camostat mesylate—an already clinically proven TMPRSS2 inhibitor—and demonstrated dose-dependent blockade of SARS-CoV-2 entry into human lung cell lines and primary airway epithelial cells [s:019][s:028].
- **Counterfactual:** If SARS-2-S had used a different receptor (e.g., DPP4 or APN) or a protease not inhibitable by existing drugs, the immediate therapeutic window would have been far narrower, and no repurposing shortcut would have been available [s:012][s:014].

---

## 1. What Was the Problem?

In December 2019, a novel coronavirus (SARS-CoV-2) emerged in Wuhan, China, causing a rapidly spreading respiratory disease later termed COVID-19 [s:004]. By February 12, 2020, 44,730 laboratory-confirmed infections and 1,114 deaths had been reported in China alone, with cases detected in 24 countries [s:004]. No specific antivirals or approved vaccines existed for this new pathogen [s:003]. The central mechanistic question was whether SARS-CoV-2, despite sharing ~76% amino acid identity in its spike (S) protein with SARS-CoV [s:005], used the same cellular receptor (ACE2) and the same host protease (TMPRSS2) for entry—or whether it had evolved a distinct entry mechanism requiring entirely new therapeutic strategies [s:005]. Without knowing the entry pathway, no rational antiviral target could be identified [s:001].

---

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

SARS-CoV was known to enter cells via ACE2 and to use both endosomal cathepsin proteases (CatB/L) and the serine protease TMPRSS2 for S protein priming [s:005][s:018]. However, it was unknown whether SARS-CoV-2 shared these entry requirements [s:005]. The S1/S2 cleavage site of SARS-2-S contained several arginine residues (a multibasic cleavage site) absent in RaTG13—the closest known relative of SARS-CoV-2—raising the possibility of a fundamentally different protease requirement [s:033]. Furthermore, SARS-CoV entry required inhibition of *both* CatB/L and TMPRSS2 for robust blockade in cell lines, making single-target inhibition insufficient [s:018]. Without confirming whether SARS-CoV-2 could bypass TMPRSS2 via CatB/L alone, or whether its multibasic cleavage site demanded a different protease entirely, any therapeutic hypothesis remained speculative [s:018][s:033].

---

## 3. What Solution Worked

The authors demonstrated three key results. First, SARS-2-S drives viral entry exclusively through ACE2: pseudotyped VSV particles bearing SARS-2-S entered only cells expressing human or bat ACE2, not cells expressing DPP4 or APN [s:012][s:014]. Second, SARS-CoV-2 entry into lung cells depends on the serine protease TMPRSS2: the clinically approved TMPRSS2 inhibitor camostat mesylate significantly reduced SARS-2-S-driven entry into Calu-3 lung cells and primary human airway epithelial cells, and also reduced infection by authentic SARS-CoV-2 virus [s:028]. Third, convalescent sera from SARS patients cross-neutralized SARS-2-S-driven entry, suggesting partial pre-existing immunity [s:029]. Together, these results identified ACE2 as the entry receptor and TMPRSS2 as the critical priming protease, and validated camostat mesylate as a repurposing candidate [s:031].

---

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **SARS-2-S expression and cleavage confirmed.** 293T cells transfected with SARS-2-S showed both uncleaved S0 protein and a cleaved S2 subunit band by immunoblot, with the S2 band more prominent in VSV particles—indicating efficient proteolytic processing at the S1/S2 site [s:009].
2. **Cell tropism matched SARS-CoV.** A panel of human and animal cell lines was inoculated with VSV pseudotypes bearing SARS-2-S. The entry spectrum was identical to that of SARS-S, suggesting shared receptor usage [s:010].
3. **ACE2 identified as the sole entry receptor.** Sequence analysis showed that most amino acid residues in the receptor binding motif (RBM) essential for ACE2 binding by SARS-S were conserved in SARS-2-S [s:012]. Functional assays confirmed: BHK-21 cells expressing human or bat ACE2 supported SARS-2-S-driven entry, while cells expressing DPP4 or APN did not [s:014]. Anti-ACE2 antibody blocked SARS-2-S entry into Vero cells [s:015]. ACE2-expressing BHK-21 cells supported SARS-CoV-2 genome replication [s:016].
4. **TMPRSS2 identified as the critical priming protease in lung cells.** Ammonium chloride (blocking endosomal acidification and CatB/L) strongly inhibited entry into TMPRSS2-negative 293T cells but only partially inhibited entry into TMPRSS2-positive Caco-2 cells [s:019]. Camostat mesylate (TMPRSS2 inhibitor) partially blocked SARS-2-S entry into Caco-2 cells [s:019]. In Calu-3 lung cells, camostat mesylate significantly reduced SARS-2-S-driven entry and authentic SARS-CoV-2 infection [s:028]. In primary human airway epithelial cells, camostat mesylate inhibited SARS-2-S-driven entry [s:028].
5. **Cross-neutralization by SARS convalescent sera.** Sera from three convalescent SARS patients reduced SARS-2-S-driven entry, though less efficiently than SARS-S-driven entry [s:029].

---

## 5. Concrete Walkthrough / Core Equation

**Toy model: Receptor–protease dependency matrix.** We can model the entry pathway as a binary dependency matrix: entry succeeds only if *both* the correct receptor is present *and* at least one functional protease pathway is available. Let R = 1 if ACE2 is expressed, R = 0 otherwise; let P_TMP = 1 if TMPRSS2 is active, P_TMP = 0 otherwise; let P_Cat = 1 if CatB/L is active, P_Cat = 0 otherwise. Entry E = 1 requires R = 1 AND (P_TMP = 1 OR P_Cat = 1). Camostat mesylate sets P_TMP → 0. Ammonium chloride sets P_Cat → 0. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Receptor-protease dependency model for SARS-CoV-2 entry
# R: ACE2 receptor present (1) or absent (0)
# P_TMP: TMPRSS2 active (1) or inhibited (0)
# P_Cat: CatB/L active (1) or inhibited (0)
# Entry E = R AND (P_TMP OR P_Cat)

def entry(receptor, p_tmp, p_cat):
    """Return 1 if viral entry succeeds, 0 otherwise."""
    return int(receptor == 1 and (p_tmp == 1 or p_cat == 1))

# Scenario 1: Lung cell (ACE2+, TMPRSS2+, CatB/L+) — no inhibitors
assert entry(1, 1, 1) == 1, "Entry should succeed in untreated lung cell"

# Scenario 2: Lung cell + camostat mesylate (TMPRSS2 inhibited)
# CatB/L still active → residual entry (partial inhibition observed)
assert entry(1, 0, 1) == 1, "Partial entry via CatB/L when TMPRSS2 blocked"

# Scenario 3: 293T cell (ACE2+, TMPRSS2−, CatB/L+) — no inhibitors
# Entry via CatB/L only
assert entry(1, 0, 1) == 1, "Entry via CatB/L in TMPRSS2-negative cells"

# Scenario 4: 293T cell + ammonium chloride (CatB/L blocked, TMPRSS2 absent)
# Entry should fail — both protease routes blocked
assert entry(1, 0, 0) == 0, "Entry blocked when both protease routes inhibited"

# Scenario 5: Cell with no ACE2 — entry impossible regardless of proteases
assert entry(0, 1, 1) == 0, "No entry without ACE2 receptor"

# Scenario 6: Lung cell + camostat mesylate + CatB/L also inhibited
# Both protease routes blocked → entry fails
assert entry(1, 0, 0) == 0, "Entry blocked when both protease routes inhibited"

# Verify: camostat alone does NOT fully block entry in TMPRSS2+ CatB/L+ cells
# (matches paper: camostat partially, not completely, inhibits entry in Caco-2)
partial_blockade = entry(1, 0, 1)  # still 1
assert partial_blockade == 1, "Camostat alone gives partial, not complete, blockade"

# Verify: camostat DOES fully block entry in TMPRSS2+ cells where CatB/L is dispensable
# (matches paper: TMPRSS2 is essential for viral spread in host)
# In vivo model: CatB/L dispensable for spread → set P_Cat=0 as baseline
assert entry(1, 0, 0) == 0, "In vivo: TMPRSS2 is sole essential protease"

print("All assertions passed — dependency matrix consistent with paper findings.")
```

---

## 6. Verification & Where It Breaks

**Verification.** The ACE2-dependence was confirmed by three independent assays: (1) transfection of ACE2 cDNA into non-permissive BHK-21 cells rescued SARS-2-S-driven entry [s:014]; (2) anti-ACE2 antibody blocked entry into Vero cells [s:015]; (3) ACE2-expressing BHK-21 cells supported SARS-CoV-2 genome replication by qRT-PCR [s:016]. TMPRSS2-dependence was verified across three cell systems: Calu-3 lung carcinoma cells, Caco-2 colon carcinoma cells, and primary human airway epithelial cells, all showing significant camostat mesylate inhibition [s:028]. Camostat mesylate exerted no cytotoxic effects on Calu-3 cells at the concentrations used [s:022]. Authentic SARS-CoV-2 (isolate Munich 929) infection of Calu-3 cells was also reduced by camostat mesylate, confirming pseudotype results translate to live virus [s:028][s:041].

**Where it breaks.** Camostat mesylate inhibited but did not fully abrogate SARS-CoV-2 infection of Calu-3 cells, likely reflecting residual S protein priming by CatB/L [s:034]. The affinity of SARS-2-S for ACE2 compared to SARS-S remains undetermined [s:032]. The role of furin-mediated precleavage at the S1/S2 multibasic site and its contribution to enhanced transmissibility was speculated but not experimentally resolved [s:033][s:034]. Cross-neutralization by convalescent SARS sera was demonstrated at the pseudotype level but confirmation with infectious SARS-CoV-2 virus was pending [s:035]. Finally, the study could not determine whether the multibasic cleavage site is *required* for SARS-CoV-2 entry into human cells or how it was acquired [s:033].
