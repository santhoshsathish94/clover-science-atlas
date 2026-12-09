---
schema_version: '2.1'
id: PMC-5881631
kind: solved_problem
title: Tau protein liquid–liquid phase separation can initiate tau aggregation
year: 2018
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 6c1a9666b32c832b8be52c0536d0fba570bf129acc1f29a5994ad04e2cab1c72
raw_observation:
  what_was_getting_in_the_way: Tau has no low-complexity domain, so the standard recipe for explaining
    how disordered proteins phase-separate—seen in FUS, hnRNPA1, and TDP-43—did not obviously apply, and
    the molecular bridge between soluble tau and aggregated tau in neurofibrillary tangles remained unknown
    [s:003][s:006].
  what_changed: The authors postulated that tau's intrinsic disorder combined with its inhomogeneous charge
    distribution along the backbone could drive phase separation on its own, and tested this by expressing
    GFP-tagged full-length tau441 in primary cortical neurons and in Sf9 insect cells producing phosphorylated
    recombinant tau [s:006][s:007][s:024].
  what_moved: Phosphorylated tau441 underwent liquid–liquid phase separation in vitro at a critical concentration
    of ≈1.0 μM with ≥5% PEG crowding, forming liquid droplets with an internal concentration of ≈34.3
    ± 6.4 μM that became gel-like within minutes and over days spontaneously formed thioflavin-S-positive
    aggregates competent of seeding cellular tau aggregation [s:029][s:038][s:002].
one_sentence_insight: Tau's inhomogeneous charge distribution and intrinsic disorder alone drive liquid–liquid
  phase separation at physiological concentrations, creating local supersaturation that kinetically enables
  aggregation.
the_trick: Use phosphorylated tau produced in insect cells (which introduces post-translational modifications)
  rather than bacterially expressed unmodified tau, and add macromolecular crowding agents (PEG, Ficoll)
  to mimic the intracellular environment. Together these two conditions enable LLPS observation at near-physiological
  tau concentrations, which neither condition achieves alone.
counterfactual: Without phosphorylation or with bacterially expressed unmodified tau, LLPS was not observed
  in prior in vitro studies, and the connection between soluble tau and aggregated tau would have remained
  unexplained [s:022][s:006].
enabling_conditions:
- Phosphorylated tau produced in Sf9 insect cells (introduces post-translational modifications absent
  in bacterial expression)
- Macromolecular crowding agents (PEG ≥5% w/v or Ficoll 12.5% w/v) to mimic intracellular crowding density
  of ≈150 mg/ml
- Full-length tau441 with intact inhomogeneous charge distribution (truncated C-terminal half alone fails
  to form robust droplets)
- Physiological tau concentrations (≥1.0 μM critical concentration, within the 1.68–6.84 μM range estimated
  in human brain)
problem_structure:
  objects: 'Intrinsically disordered full-length human tau protein (tau441) with inhomogeneous charge
    distribution along its backbone: negative N-terminus (aa 1–120), strongly positive middle domain (aa
    121–250), positive repeat domain (aa 251–400), negative C-terminus (aa 401–441), plus post-translational
    modifications (phosphorylation at ≥20 sites) and macromolecular crowding agents.'
  unknown: The biophysical process bridging soluble intrinsically disordered tau and aggregated tau in
    neurofibrillary tangles—specifically, whether and under what conditions tau undergoes liquid–liquid
    phase separation, and whether phase-separated droplets can mature into aggregation-competent species.
  constraints: Tau lacks a canonical low-complexity domain, so LCD-driven LLPS paradigm does not directly
    apply. Bacterially expressed non-phosphorylated tau does not undergo LLPS. Monomeric crowding analogs
    (ethylene glycol, glucose) fail to induce LLPS, requiring polymeric excluded-volume effects. Salt
    shielding (≤1 M NaCl) has minimal effect, indicating electrostatics alone are insufficient.
  objective: Identify a biophysical phase transition that operates at physiologically relevant tau concentrations
    (≈1–7 μM), produces liquid-like droplets that concentrate tau to supersaturated levels, and kinetically
    enables the transition from soluble to aggregated (thioflavin-S-positive, seeding-competent) states.
  regime: Dilute-to-semidilute protein regime (≈1–10 μM tau) in a crowded intracellular-mimicking solution
    (≥5% PEG or 12.5% Ficoll), at physiological pH 7.4 and ionic strength, over timescales from minutes
    (droplet formation) to days (aggregation maturation).
  invariants: Tau's inhomogeneous charge distribution along the backbone is conserved across all isoforms
    and is the fundamental multivalency driver. The partition coefficient K ≈ 9.5 (droplet-to-solution
    concentration ratio) is a stable thermodynamic property. The critical concentration for LLPS (≈1.0
    μM) falls within the physiologically measured intraneuronal tau range (1.68–6.84 μM).
failed_attempts:
- approach: In vitro LLPS assays using bacterially expressed (E. coli) non-phosphorylated recombinant
    tau
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Most previous in vitro studies on tau aggregation utilized recombinant non-phosphorylated
    tau from E. coli, and in these studies tau LLPS has not been observed, because the post-translational
    modifications (especially phosphorylation) that modulate tau's charge landscape and enable phase separation
    were absent [s:022].
  span: s:022
- approach: Applying the LCD-driven LLPS paradigm (from FUS, TDP-43, hnRNPA1) directly to tau
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The standard framework for phase separation in disordered proteins relied on low-complexity
    domains with inhomogeneous charge or polarity distribution, but tau contains no typical low-complexity
    domain in its sequence, so the established LCD-driven LLPS paradigm did not obviously apply and researchers
    lacked a framework to explain how tau might undergo phase separation [s:006].
  span: s:006
operator_interface:
  requires:
  - Disordered polymer with inhomogeneous charge or polarity distribution along backbone enabling multivalent
    inter-chain interactions
  - External condition (post-translational modification, crowding agent, or environmental trigger) that
    tunes interaction landscape past LLPS threshold
  - Dilute-phase concentration near but below critical concentration C_crit for phase separation
  produces:
  - Dense liquid phase concentrating polymer ~10× above C_crit, creating local supersaturation that kinetically
    enables downstream aggregation or reaction
  - Liquid-to-gel-to-solid maturation trajectory with intermediate liquid state distinguishable by FRAP
    mobility and coalescence
  conflicts_with:
  - Chaotropic agents (urea ≥1 M, GdmHCl ≥0.5 M) that disrupt hydrophobic and electrostatic interactions
    driving phase separation
  - Monomeric crowding analogs (ethylene glycol, glucose) that fail to provide polymeric excluded-volume
    effects
  - Truncated constructs lacking full inhomogeneous charge distribution across all domains
operator_card:
  operator_class: density_increment
  abstract_form: 'A dilute disordered polymer with inhomogeneous charge distribution undergoes a phase
    transition into a dense liquid phase under crowding conditions, concentrating the polymer ~10× above
    its critical concentration and creating a local supersaturation that kinetically enables a downstream
    aggregation transition.

    '
  before_state: 'A dilute solution of intrinsically disordered polymer (concentration near C_crit ≈ 1
    μM) with inhomogeneous charge distribution along the backbone but no canonical low-complexity domain,
    in a crowded macromolecular environment.

    '
  obstacle: 'The polymer is too dilute in the homogeneous phase to spontaneously aggregate; the established
    framework for LLPS of disordered proteins requires a canonical low-complexity domain, which this polymer
    lacks, leaving the connection between soluble and aggregated states unexplained.

    '
  transformation: 'Apply a condition (post-translational modification altering charge landscape) plus
    macromolecular crowding to drive a liquid–liquid phase separation, partitioning the polymer into a
    dense phase at ~10× the critical concentration (K ≈ 9.5) and a dilute coexisting phase, creating a
    local supersaturation that kinetically enables gelation and subsequent aggregation over time.

    '
  invariant_exploited: 'Excluded-volume-driven phase separation of a multivalent polymer with inhomogeneous
    charge distribution: the alternating positive/negative charge patches along the backbone provide multivalent
    inter-chain interaction sites sufficient for LLPS even without a canonical low-complexity domain,
    and the dense-phase concentration is governed by the balance of excluded volume and electrostatic/hydrophobic
    interaction free energies.

    '
  cost_paid: 'Requires macromolecular crowding agent (≥5% PEG or 12.5% Ficoll) to mimic intracellular
    environment; requires post-translational modification (phosphorylation) to modulate charge landscape
    to physiological state; temporal cost of liquid-to-gel maturation (minutes to days); ~30% of polymer
    molecules become immobilized in the dense phase (FRAP immobile fraction).

    '
  preconditions:
  - Polymer must possess inhomogeneous charge or polarity distribution along backbone enabling multivalent
    inter-chain interactions
  - A condition (e.g., post-translational modification) must tune the interaction landscape to enable
    LLPS at near-physiological concentrations
  - Macromolecular crowding agent must be present at sufficient concentration to provide polymeric excluded-volume
    effects
  failure_modes:
  - Chaotropic agents (urea ≥1 M, GdmHCl ≥0.5 M) disrupt hydrophobic and electrostatic interactions, preventing
    LLPS
  - Monomeric crowding analogs (ethylene glycol, glucose) fail to provide excluded-volume effects, so
    no phase separation occurs
  - Truncated polymer lacking full inhomogeneous charge distribution across all domains forms only minimal
    or non-growing droplets
  - Without post-translational modification (e.g., bacterially expressed unmodified polymer), LLPS is
    not observed at physiological concentrations
sources:
- id: PMC-5881631
  title: Tau protein liquid–liquid phase separation can initiate tau aggregation
  url: https://doi.org/10.15252/embj.201798049
solves:
- P-tau-protein-liquid-liquid-phase-separation-can-initiate-
uses:
- phase-separation-concentration-threshold
breaks_obstacle:
- intrinsically-disordered-protein-aggregation-paradox
- inability-to-distinguish-phase-separation-from-aggregation
depends_on:
- id: PMC-5561136
  span: s:006
  reason: Explicitly invokes LCD-driven LLPS paradigm established for disordered proteins; extends it
    to a protein lacking canonical LCD by showing inhomogeneous charge distribution suffices.
- id: PMC-6092193
  span: s:006
  reason: Cites IDR-driven coactivator condensation at super-enhancers as the established framework for
    LLPS of intrinsically disordered proteins that this work extends to tau.
combines_with:
- PMC-4694577
provenance:
  memory_snapshot_sha: c23059944d7c
  domain_engineer:
    role: eng-15
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 60.13
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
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

- **What Was Getting In The Way:** Tau is an intrinsically disordered protein with no fixed tertiary structure and no canonical low-complexity domain (LCD), so the standard framework for understanding how disordered proteins aggregate—via LCD-driven phase separation seen in FUS, hnRNPA1, and TDP43—did not obviously apply, and the molecular link between soluble tau and aggregated tau in neurofibrillary tangles remained unknown [s:003][s:006].
- **What Changed:** The authors postulated that tau's intrinsic disorder combined with its inhomogeneous charge distribution along the backbone (negative N-terminus, strongly positive middle domain, positive repeat domain, negative C-terminus) could drive a similar phase separation, and they tested this by expressing GFP-tagged full-length tau441 in primary cortical neurons and in Sf9 insect cells producing phosphorylated recombinant tau [s:006][s:007][s:024].
- **What Moved:** Phosphorylated tau (p-tau441) underwent LLPS in vitro at a critical concentration of ≈1.0 μM with ≥5% PEG crowding, forming liquid droplets with an internal concentration of ≈34.3 ± 6.4 μM; these droplets became gel-like within minutes and over days spontaneously formed thioflavin-S-positive aggregates competent of seeding cellular tau aggregation [s:029][s:038][s:002].
- **One-Sentence Insight:** Tau's inhomogeneous charge distribution and intrinsic disorder are sufficient to drive liquid–liquid phase separation at physiologically relevant concentrations, and this phase separation creates local tau supersaturation that kinetically enables the transition from soluble to aggregated states [s:007][s:008].
- **The Trick:** Use phosphorylated tau produced in insect cells (which introduces PTMs) rather than bacterially expressed non-phosphorylated tau, and add macromolecular crowding agents (PEG, Ficoll) to mimic the intracellular environment, which together enable LLPS observation at near-physiological tau concentrations [s:024][s:029][s:038].
- **Counterfactual:** Without phosphorylation or with bacterially expressed unmodified tau, LLPS was not observed in prior in vitro studies, and the connection between soluble tau and aggregated tau would have remained unexplained [s:022][s:006].

## 1. What Was the Problem?

Tau protein is the major constituent of neurofibrillary tangles in Alzheimer's disease and various other intracellular inclusions in frontotemporal dementias [s:003]. Classically described as a soluble neuron-specific microtubule-binding protein, tau's connection to neurodegeneration remained uncertain [s:003]. The transition between soluble intrinsically disordered tau and aggregated tau in neurofibrillary tangles was unknown [s:002]. Post-translational modifications and tau mutations predisposing to aggregation are both associated with neurodegeneration, but the molecular mechanisms linking soluble tau to aggregated tau were unknown [s:003]. Tau is an exceptionally soluble protein, and recent identification of soluble hyperphosphorylated high molecular weight tau as a bioactive form that can be released and taken up by neurons to initiate templated misfolding highlighted the gap: this soluble form is clearly distinct from aggregated fibrillary tau in neurofibrillary tangles, despite both being implicated in tau toxicity [s:003]. The problem was to identify the biophysical process that bridges these two states.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Most previous in vitro studies on tau aggregation utilized recombinant non-phosphorylated tau from *Escherichia coli*, and in these studies, tau LLPS has not been observed [s:022]. The standard framework for understanding phase separation in disordered proteins relied on low-complexity domains (LCDs)—domains of low amino acid variance leading to inhomogeneous charge distribution or polarity distribution along the peptide backbone [s:006]. Proteins like FUS, TDP-43, and hnRNPA1 contain "prion-like" LCDs that drive their phase separation [s:006]. However, in the case of tau, no typical low-complexity domain exists in the protein sequence [s:006]. This absence meant that the established LCD-driven LLPS paradigm did not obviously apply to tau, and researchers lacked a framework to explain how tau might undergo phase separation. Additionally, tau's intrinsically disordered nature and inhomogeneous charge distribution were known, but these features had not been connected to phase separation behavior [s:006][s:009]. The bottleneck was both conceptual (no LCD to invoke) and experimental (bacterially expressed tau lacked the post-translational modifications present in neurons).

## 3. What Solution Worked

The authors postulated that tau's intrinsic disorder and inhomogeneous charge distribution—specifically, the negatively charged N-terminal end (≈aa 1–120), strongly positively charged middle domain (aa 121–250), positively charged TauRD (aa 251–400), and negatively charged C-terminal end (aa 401–441)—could drive LLPS similar to LCD-containing proteins [s:011][s:009]. They tested this hypothesis by expressing GFP-tagged full-length tau (GFP-tau441) in primary cortical mouse neurons, which led to the formation of mobile intracellular droplet-like tau accumulations in the cytosol [s:015]. Fluorescence recovery after photobleaching (FRAP) of intraneuronal GFP-tau441 droplets revealed a fast recovery rate with an immobile tau molecule fraction of ≈30%, confirming liquid-like properties [s:015]. To characterize LLPS in vitro under controlled conditions, they produced recombinant full-length human tau (p-tau441) in SF9 insect cells, which introduce post-translational modifications including phosphorylation [s:024]. Phosphorylated tau underwent LLPS in the presence of molecular crowding agents (Ficoll 12.5% w/v or PEG 10% w/v) at a critical protein concentration of ≈1.0 μM [s:029][s:038]. The droplets exhibited liquid properties: they coalesced initially, had diameters of ≈0.1–1.0 μm when directly adsorbed onto electron microscopy grids, and reached diameters up to ≈10 μm when left in solution [s:037]. Critically, over days, these droplets became gel-like and spontaneously formed thioflavin-S-positive tau aggregates competent of seeding cellular tau aggregation [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Charge distribution enables multivalency:** Tau's inhomogeneous charge distribution at physiological pH 7.4 creates a multivalent pattern with alternating patches of high positive or negative charge densities along the backbone, similar to LCD-containing LLPS proteins like Ddx4 and hnRNPA1 [s:009]. The N-terminus (≈aa 1–120) has a negative net charge, the middle domain (aa 121–250) is strongly positively charged, the repeat domain (aa 251–400) is positively charged, and the C-terminus (aa 401–441) is negatively charged [s:011].

2. **Phosphorylation modulates charge landscape:** Many of tau's physiological and pathological phosphorylation sites are located in the positively charged middle domain and in the repeat domain, where phosphorylation causes a local increase or a change in domain charge from positive to neutral or negative, changing intra- and intermolecular interactions of tau [s:022]. Phosphorylated tau produced in Sf9 insect cells showed phosphorylation at sites including pS68/69, pT153, pT175, pT181, pS184, pS199, pS202, pT205, pS210, pT212, pS214, pT217, pT231, pS235, pS262, pS324, pY310, pS316, pS396, pS404, and pS422 [s:025].

3. **Molecular crowding induces phase separation:** Adding crowding agents (Ficoll 12.5% w/v or PEG 10% w/v) to mimic the intracellular crowding of ≈150 mg/ml proteins present in the cytosol induced rapid formation of liquid p-tau441 droplets [s:029]. No droplets were observed for solutions of p-tau (2–10 μM) without crowding agent, for crowding agent without tau protein, or for crowding agent with control protein GFP at the same concentration [s:029].

4. **Droplets concentrate tau to supersaturated levels:** Analyzing the fluorescence intensity of p-tau441-Alexa568 droplets using confocal images, the authors measured an apparent p-tau441 concentration of ≈34.3 ± 6.4 μM in the droplets and ≈3.6 ± 0.3 μM remaining in the solution (mean ± s.d.; 5 μM p-tau441-a568 starting concentration and 10% PEG) [s:029][s:031]. This concentration is approximately 10-fold higher than the starting concentration, creating a supersaturated environment within droplets.

5. **Droplets mature into aggregates:** Tau droplets become gel-like in minutes, and over days start to spontaneously form thioflavin-S-positive tau aggregates that are competent of seeding cellular tau aggregation [s:002]. After 15 min, fusion of droplets was largely prevented, and after longer incubation times (>1 h), the droplets sunk down and coated the bottom glass surface [s:037].

6. **LLPS occurs at physiological concentrations:** The microscopic formation of p-tau441 droplets could be observed at PEG concentrations ≥5% (≈crowding of ≥50 mg/ml macromolecule density) and at a critical protein concentration of ≈1.0 μM [s:038]. Using stereological counting of neurons in human cortical volume and tau concentration measurements by ELISA, the authors estimated intraneuronal tau concentrations between 1.68 ± 0.68 μM and 6.84 ± 0.42 μM in the human brain [s:039].

7. **Electrostatic and hydrophobic interactions both contribute:** Tau LLPS appeared insensitive to increasing salt conditions (≤1 M NaCl), suggesting that shielding of electrostatic interactions had a small effect [s:040]. However, chaotropic salts such as guanidinium hydrochloride (GdmHCl) and sodium thiocyanate (NaSCN) at concentrations ≥0.5 M reduced and prevented droplet formation, and urea at concentrations between 1 and 3 M prevented LLPS [s:040][s:036]. The addition of 10% 1,6-hexanediol to p-tau441 droplets substantially reduced the amount of tau droplets formed [s:028].

## 5. Concrete Walkthrough / Core Equation

The key quantitative observation is the concentration enrichment within tau droplets. Starting with 5 μM p-tau441-Alexa568 in solution with 10% PEG, the measured concentration inside droplets was ≈34.3 μM and outside was ≈3.6 μM [s:029][s:031]. This represents a partition coefficient K = C_droplet / C_solution ≈ 34.3 / 3.6 ≈ 9.5, meaning tau concentrates approximately 10-fold inside droplets relative to the surrounding solution. This supersaturation within droplets creates a local environment where tau molecules are at concentrations far above the critical concentration for LLPS (≈1.0 μM), kinetically facilitating the transition from liquid droplets to gel-like states and eventually to aggregated forms [s:038][s:002].

```python
# [d:toy_check]
import numpy as np

# Measured concentrations from [s:029] and [s:031]
C_droplet_measured = 34.3  # μM, mean concentration in droplets
C_solution_measured = 3.6  # μM, mean concentration in solution phase
C_starting = 5.0  # μM, initial p-tau441-a568 concentration

# Calculate partition coefficient
K_partition = C_droplet_measured / C_solution_measured

# Verify partition coefficient is approximately 9.5
assert abs(K_partition - 9.5) < 0.1, f"Partition coefficient {K_partition} not ≈9.5"

# Solve for volume fraction φ from mass balance:
# C_starting = φ * C_droplet + (1 - φ) * C_solution
# φ = (C_starting - C_solution) / (C_droplet - C_solution)
phi_solved = (C_starting - C_solution_measured) / (C_droplet_measured - C_solution_measured)

# Verify mass balance closes with solved φ
C_balance_check = phi_solved * C_droplet_measured + (1 - phi_solved) * C_solution_measured
assert abs(C_balance_check - C_starting) < 0.01, f"Mass balance check failed: {C_balance_check} vs {C_starting}"

# Verify φ is physically meaningful (between 0 and 1)
assert 0 < phi_solved < 1, f"Volume fraction {phi_solved} not in (0, 1)"

# Critical concentration for LLPS from [s:038]
C_critical = 1.0  # μM

# Verify supersaturation ratio in droplets
supersaturation_ratio = C_droplet_measured / C_critical
assert supersaturation_ratio > 30, f"Supersaturation ratio {supersaturation_ratio} should be >30"

print(f"Partition coefficient K = {K_partition:.2f}")
print(f"Solved volume fraction φ = {phi_solved:.4f}")
print(f"Supersaturation ratio in droplets = {supersaturation_ratio:.1f}x")
print("All checks passed.")
```

## 6. Verification & Where It Breaks

**Verification of liquid-like properties:** Fluorescence recovery after photobleaching (FRAP) of intraneuronal GFP-tau441 droplets revealed a fast recovery rate with an immobile tau molecule fraction of ≈30% [s:015]. This incomplete recovery distinguishes tau droplets from large tau aggregates: tau aggregates induced in HEK TauRDP301S-CFP/YFP cells, or GFP-polyQ aggregates in primary neurons, did not show recovery after photobleaching [s:020][s:016][s:017]. Soluble GFP-tau in the cytosol and bound on microtubules showed fast recovery [s:020][s:017]. Tau droplets did not co-localize with membrane-bound organelles like lysosomes, endosomes, or the endoplasmic reticulum [s:020][s:012].

**Verification of droplet composition:** Liquid droplets formed by p-tau441 in the presence of 10% PEG were negative stained with uranyl-acetate and visualized by transmission electron microscopy, and p-tau441 droplets were decorated with gold particles after immunogold labeling using anti-tau antibody K9JA [s:026]. The crowding agent dextran remains excluded from p-tau441 droplets, confirming that droplets are tau-rich and not crowding-agent-rich [s:032].

**Verification of aggregation competence:** Over days, tau droplets start to spontaneously form thioflavin-S-positive tau aggregates that are competent of seeding cellular tau aggregation [s:002]. Thioflavin-S positivity suggests the emergence of the beta-pleated sheet conformation present in tau aggregates in vivo [s:007].

**Where it breaks:** LLPS of p-tau441 was efficiently prevented in the presence of urea at concentrations between 1 and 3 M [s:036]. Guanidinium hydrochloride (GdmHCl) prevents p-tau441 LLPS at 3 M; at this concentration, tau aggregates become visible [s:027]. The addition of 10% 1,6-hexanediol to p-tau441 droplets substantially reduced the amount of tau droplets formed [s:028]. Solutions of 10% (w/v) ethylene glycol and glucose, which are the monomeric analogs of PEG and dextran, failed to induce tau LLPS at the same concentrations, indicating that excluded volume effects from polymeric crowding agents are essential [s:034][s:035]. The C-terminal half of tau (tauCt, aa 242–441) formed only very small droplets even at a protein concentration of 1 μM, and these droplets did not increase in size over 72 h, suggesting that the full-length protein with its inhomogeneous charge distribution is required for robust LLPS [s:041][s:042].
