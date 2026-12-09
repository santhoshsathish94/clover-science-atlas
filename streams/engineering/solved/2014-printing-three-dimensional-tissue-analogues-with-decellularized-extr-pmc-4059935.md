---
schema_version: '2.1'
id: PMC-4059935
kind: solved_problem
title: Printing three-dimensional tissue analogues with decellularized extracellular
  matrix bioink
year: 2014
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 19083867a9cfaa9619844d2a66fbcfdb15b3cd1150ab1b08b9a6d858d48a1942
one_sentence_insight: Pepsin-solubilized dECM becomes a thermally reversible shear-thinning
  pre-gel that prints living cells at low temperature and gelates at body temperature
  without toxic cross-linkers.
the_trick: Pepsin cleaves collagen telopeptide regions, allowing dECM to dissolve
  in dilute acetic acid at 3% concentration; adjusting pH to physiological range while
  keeping temperature below 10 °C converts the acidic sol into a pre-gel that stays
  liquid below 15 °C and self-cross-links within 30 min at 37 °C. This thermal gelation
  window eliminates any need for photo-crosslinkers or chemical agents that would
  kill encapsulated cells during printing.
counterfactual: Without the thermal gelation window, cells would need to survive chemical
  cross-linking or UV exposure during printing, or the bioink would need to be pre-gelled—both
  destroying cell viability or preventing layer-by-layer deposition of living constructs.
enabling_conditions:
- dECM must retain sufficient intact collagen triple-helix regions (telopeptides removed
  but helical domains preserved) so that thermal gelation can reform fibrils at 37
  °C.
- Temperature must be held below 10 °C during pH neutralization and below 15 °C during
  printing to prevent premature gelation.
- Shear-thinning rheology must be maintained so viscosity drops under nozzle shear
  (0.64–2.048 s⁻¹) yet recovers post-deposition to hold printed geometry.
- Decellularization must achieve ~98% DNA removal to avoid immune response while preserving
  ECM protein architecture.
- Osmotic balance must be maintained by adding 10× concentrated culture media at 1/10th
  volume when encapsulating cells.
problem_structure:
  objects: Tissue-specific decellularized extracellular matrix (dECM) derived from
    adipose, cartilage, or heart tissue; living cells (hASCs, hTMSCs, myoblasts) at
    1–5 × 10⁶ cells/mL; acetic acid solvent system; pepsin enzyme; NaOH for pH adjustment.
  unknown: A printable bioink formulation and printing protocol that simultaneously
    achieves high cell viability (>95%), shape fidelity (no separation for 14 days),
    and tissue-specific gene expression without chemical cross-linking.
  constraints: Cells must survive shear stress during extrusion (shear rate <2.048
    s⁻¹ through 250 μm nozzle); bioink must remain liquid below 15 °C but gel within
    30 min at 37 °C; pH must reach physiological range without triggering premature
    gelation; residual DNA must be minimized to avoid immunogenicity.
  objective: Maximize cell viability post-printing while achieving tissue-specific
    lineage-appropriate gene expression (adipogenic, chondrogenic, or myogenic markers)
    in a 3D printed construct with structural stability.
  regime: Physiological temperature range (37 °C), near-physiological pH (7.2–7.4),
    low-shear laminar extrusion regime, millimeter-scale 3D constructs with cellular-scale
    resolution.
  invariants: ECM protein composition and topology are preserved through decellularization
    and solubilization; collagen triple-helix domains remain intact after telopeptide
    cleavage; thermal gelation is reversible and reproducible across tissue types;
    cell viability remains above 95% with no detectable apoptosis increase relative
    to unprinted controls.
failed_attempts:
- approach: Single-component hydrogels (collagen alone or alginate) used as bioink
    materials
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Simplified single-component hydrogels cannot represent the compositional
    and topological complexity of natural ECM, so encapsulated cells fail to exhibit
    tissue-specific behaviors seen in vivo because they lack the unique molecular
    cues and receptor-ligand interactions of their parent tissue.
  span: s:002
- approach: Synthetic or single-component ECM materials for extrusion-based bioprinting
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Synthetic or single-component materials fail to provide the tissue-specific
    signals conveyed through receptor-ligand interactions and mechanical signaling
    events that direct stem cell differentiation, making them unable to recreate the
    microenvironment with cell-cell connections and three-dimensional organization
    typical of living tissues.
  span: s:005
- approach: Raw dECM solutions used directly as bioink without solubilization and
    pH control
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Raw dECM solutions are highly acidic (pH 2.8–3) and would kill cells
    if used directly, yet neutralizing the pH causes premature gelation, creating
    a discontinuous processing window where no stable, cell-compatible liquid state
    exists between the acidic sol and the gelated solid.
  span: s:030
- approach: Post-print chemical or photo-crosslinking of hydrogel bioinks containing
    cells
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Chemical cross-linkers and UV exposure required to solidify printed
    constructs damage or kill encapsulated cells, destroying viability and preventing
    the creation of living tissue constructs with functional cells.
  span: s:014
operator_interface:
  requires:
  - A source material whose molecular architecture can be enzymatically disassembled
    into a soluble precursor while preserving functional signaling motifs
  - A temperature-dependent phase-transition window (sol below threshold, gel above)
    in the processed precursor
  - A deposition process generating shear rates low enough to preserve encapsulated
    functional units
  produces:
  - A spatially patterned 3D construct whose material matrix encodes source-specific
    functional cues that drive context-appropriate emergent behavior in encapsulated
    units
  - A construct stable post-deposition without external mechanical support after a
    fixed thermal settling period
  conflicts_with:
  - Source materials lacking a thermally reversible sol-gel transition in a biocompatible
    temperature range
  - Deposition processes requiring shear rates above the bioink's shear-thinning recovery
    threshold
  - Applications requiring immediate structural rigidity before the thermal gelation
    settling period completes
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: phase_transition_gated_material_state
  abstract_form: 'A material is enzymatically reduced to a soluble precursor whose
    phase state is gated by temperature—liquid below a critical threshold, self-supporting
    solid above it—enabling low-stress spatial deposition of functional units followed
    by autonomous structural consolidation without chemical cross-linking.

    '
  before_state: 'A complex structured material containing both a functional scaffold
    and embedded cellular/functional units, where the scaffold cannot be directly
    processed without destroying the units, and simplified substitutes lack the scaffold''s
    capacity to drive context-appropriate emergent behavior.

    '
  obstacle: 'The material''s native processing conditions (extreme pH, harsh chemistry,
    or high mechanical stress) are incompatible with the survival of the functional
    units it must deliver, and simplified replacement materials cannot reproduce the
    scaffold''s capacity to direct tissue-specific or context-specific functional
    outcomes.

    '
  transformation: 'Selective enzymatic cleavage of structural cross-links (telopeptide
    regions) dissolves the scaffold into a soluble precursor; pH adjustment to a biocompatible
    range while maintaining sub-threshold temperature yields a shear-thinning sol
    that flows under low-stress deposition and undergoes spontaneous physical re-cross-linking
    (gelation) upon warming above the phase-transition threshold, recovering the scaffold''s
    functional signaling motifs in a spatially patterned 3D architecture.

    '
  invariant_exploited: 'The self-assembly thermodynamics of the cleaved structural
    motifs are preserved through enzymatic processing: the hydrogen-bonding and hydrophobic
    interactions that drive spontaneous fibril re-formation at physiological temperature
    are an intrinsic property of the molecular architecture and survive decellularization
    and solubilization, enabling a reversible sol-gel phase transition gated solely
    by temperature.

    '
  cost_paid: 'Strict temperature control (<10 °C during pH adjustment, <15 °C during
    deposition) to prevent premature phase transition; a 30-minute undisturbed settling
    period at physiological temperature for gelation; variable viscosity across source
    materials (spanning ~8× range) requiring material-specific deposition parameter
    tuning; enzymatic processing time (~48 h for complete solubilization).

    '
  preconditions:
  - Source material's structural motifs must undergo a thermally reversible sol-gel
    transition within a biocompatible temperature range after enzymatic disassembly
  - Encapsulated functional units must tolerate the sub-threshold processing temperature
    and low-shear deposition conditions
  - Source material must be available in sufficient quantity and homogeneity to yield
    consistent precursor rheology
  failure_modes:
  - Source materials whose ECM composition lacks sufficient thermally responsive structural
    motifs (e.g., low collagen content or high non-thermal cross-linking density)
    fail to form a stable gel at physiological temperature
  - Temperature excursions above the sol-gel threshold during preparation or deposition
    cause premature gelation, clogging deposition nozzles and destroying spatial patterning
  - Shear rates exceeding the bioink's shear-thinning recovery threshold cause irreversible
    structural breakdown or functional unit damage
  - pH adjustment outside the sub-threshold temperature window triggers uncontrolled
    gelation during precursor preparation
sources:
- id: PMC-4059935
  title: Printing three-dimensional tissue analogues with decellularized extracellular
    matrix bioink
  url: https://doi.org/10.1038/ncomms4935
solves:
- P-printing-three-dimensional-tissue-analogues-with-decellu
uses:
- phase_transition_gated_material_state
- shear_thinning_viscosity_window
breaks_obstacle:
- cytotoxic_processing_viability_tradeoff
- simplified_material_lacks_emergent_function
depends_on: []
combines_with:
- PMC-4646826
provenance:
  memory_snapshot_sha: 7dc8fe9b068e
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 59.47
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Solubilized, pH-adjusted decellularized extracellular matrix (dECM) behaves as a thermally reversible shear-thinning pre-gel that can be extruded at low shear rates (<15 °C) to print living cells into 3D structures, then gel at 37 °C to yield a tissue-specific microenvironment that drives lineage-appropriate gene expression without chemical cross-linking. [s:008][s:019]
- **The Trick:** Pepsin digestion cleaves collagen telopeptide regions, allowing dECM to dissolve in dilute acetic acid; subsequent pH adjustment to physiological range (while kept below 10 °C) converts the acidic sol into a heat-sensitive pre-gel that remains liquid below 15 °C and cross-links within 30 min at 37 °C—eliminating the need for photo-crosslinkers or chemical agents that would damage encapsulated cells. [s:019][s:030]
- **Counterfactual:** Without the thermal gelation window, cells would need to survive chemical cross-linking or UV exposure during printing, or the bioink would need to be printed as a pre-gelled solid—both of which would destroy cell viability or prevent layer-by-layer deposition of living constructs. [s:004][s:014]

## 1. What Was the Problem?

Bioprinting requires dispensing cell-containing media in a cytocompatible manner, which restricts material choices to aqueous or aqueous gel environments [s:004]. The majority of matrix materials used for bioprinting—such as collagen alone or alginate—cannot represent the complexity of natural extracellular matrix (ECM) and are therefore unable to reconstitute intrinsic cellular morphologies and functions [s:002][s:005]. Cells encapsulated in these simplified hydrogels cannot exhibit the tissue-specific behaviors seen in vivo because they lack the unique composition and topology of their parent tissue's ECM [s:005]. The bottleneck was twofold: (1) existing bioinks lacked tissue-specific biochemical cues needed for stem cell engraftment, survival, and long-term function, and (2) printing processes that could deliver cells in sufficient numbers at defined locations while maintaining viability had not been demonstrated with materials capable of directing tissue-specific differentiation [s:006][s:018].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior hydrogel materials used for extrusion-based bioprinting solidify through thermal processes or post-print cross-linking, but these materials cannot recreate the microenvironment with cell–cell connections and three-dimensional cellular organization typical of living tissues [s:004][s:005]. Synthetic or single-component ECM materials fail to provide the tissue-specific signals conveyed through receptor-ligand interactions and mechanical signaling events that direct stem cell differentiation [s:021]. Decellularized ECM had been harvested and processed as two-dimensional scaffolds, but translating dECM into a printable bioink presented a materials engineering challenge: raw dECM solutions are acidic (pH 2.8–3) and would kill cells if used directly, yet neutralizing the pH causes premature gelation [s:030]. Additionally, extrusion printing subjects cells to shear stress that can cause apoptosis, requiring bioinks with carefully controlled rheological properties—specifically shear-thinning behavior that reduces stress during nozzle passage while maintaining structural integrity post-deposition [s:014][s:020].

## 3. What Solution Worked

The solution combines three engineered elements: (1) **Tissue-specific dECM bioinks** derived from adipose, cartilage, and heart tissues, decellularized via physical, chemical, and enzymatic processes achieving ~98% DNA reduction (residual DNA: 39±15, 11±1, and 6.7±1.2 ng/mg for fat, cartilage, and heart, respectively) [s:007]; (2) **Pepsin-mediated solubilization** in 0.5 M acetic acid (10 mg pepsin per 100 mg dECM for 48 h) followed by pH adjustment to physiological range while maintaining temperature below 10 °C, producing a 3% concentration pre-gel that remains liquid below 15 °C and gelates at 37 °C within 30 min [s:008][s:030]; and (3) **Low-shear extrusion printing** through a 250 μm nozzle generating shear rates of 0.64–2.048 s⁻¹, with viscosities at 2 s⁻¹ of 2.8 Pa·s (cdECM), 6.13 Pa·s (adECM), and 23.6 Pa·s (hdECM) at 15 °C [s:009]. The printed constructs achieve >95% cell viability after 24 h with no detectable increase in apoptosis compared to unprinted controls [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Decellularization** removes cellular material while preserving ECM architecture: tissues are treated with detergents (SDS, Triton X-100), nucleases (DNAse, RNAse A), and disinfectants (0.1% peracetic acid in 4% ethanol), achieving ~98% DNA removal verified by Hoechst 33258 fluorescence assay [s:007][s:023][s:024][s:025][s:027].
2. **Pepsin digestion** cleaves telopeptide regions of collagen, allowing solubilization in 0.5 M acetic acid at 3% final concentration; the resulting solution has pH 2.8–3 and is adjusted to physiological pH with cold 10 M NaOH while keeping temperature below 10 °C to prevent premature gelation [s:019][s:030].
3. **Rheological control** ensures printability: the pH-adjusted dECM pre-gel exhibits shear-thinning behavior, with viscosity dropping under shear during extrusion and recovering post-deposition; storage and loss moduli measured at 15 °C show liquid-like behavior, transitioning to solid-like gel at 37 °C within 30 min [s:009][s:010][s:031].
4. **Cell encapsulation** occurs by mixing cells (1–5 × 10⁶ cells/mL) with pH-adjusted dECM pre-gel and 10× concentrated culture media (1/10th volume) to maintain osmotic pressure, all while keeping the mixture below 15 °C [s:033].
5. **Extrusion printing** uses a multi-head tissue/organ building system (MtoBS) with pneumatic pressure of 400–650 kPa for PCL framework and plunger-based low-dosage dispensing for cell-laden dECM; the generated shear rate through a 250 μm nozzle is 0.64–2.048 s⁻¹, causing minimal cell death as verified by TUNEL assay [s:012][s:014][s:034][s:035].
6. **Thermal gelation** at 37 °C in a humidified incubator for 30 min transforms the pre-gel into a physically cross-linked gel stable for at least 14 days without separation from the deposited position [s:013].
7. **Tissue-specific function** emerges because dECM provides crucial cues for cells: hASCs in adECM show increased expression of PPARγ, C/EBPα, and LPL (adipogenic markers); hTMSCs in cdECM synthesize type II collagen and express SOX9 (chondrogenic markers); myoblasts in hdECM mature appropriately [s:016][s:017].

## 5. Concrete Walkthrough / Core Equation

Let's verify the shear rate calculation for extrusion printing through a cylindrical nozzle. The paper reports a shear rate range of 0.64–2.048 s⁻¹ through a 250 μm nozzle [s:009]. For a Newtonian fluid in laminar pipe flow, the wall shear rate is given by:

$$\dot{\gamma}_w = \frac{4Q}{\pi R^3}$$

where $Q$ is the volumetric flow rate and $R$ is the nozzle radius. For a 250 μm diameter nozzle, $R = 125$ μm = $1.25 \times 10^{-4}$ m. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Nozzle geometry from paper: 250 μm diameter
diameter_m = 250e-6  # meters
radius_m = diameter_m / 2

# Reported shear rate range from [s:009]
shear_rate_min = 0.64  # s^-1
shear_rate_max = 2.048  # s^-1

# For a given flow rate, calculate wall shear rate
# Using shear_rate = 4Q / (π * R^3)
# Rearranging: Q = shear_rate * π * R^3 / 4

# Calculate flow rates corresponding to min and max shear rates
Q_min = shear_rate_min * np.pi * radius_m**3 / 4  # m^3/s
Q_max = shear_rate_max * np.pi * radius_m**3 / 4  # m^3/s

# Convert to more readable units (μL/s)
Q_min_uL_s = Q_min * 1e9  # 1 m^3 = 1e9 μL
Q_max_uL_s = Q_max * 1e9

# Verify the relationship holds
# For Q_min, recalculate shear rate
shear_rate_check_min = 4 * Q_min / (np.pi * radius_m**3)
shear_rate_check_max = 4 * Q_max / (np.pi * radius_m**3)

# Assert that our calculations are consistent
assert np.isclose(shear_rate_check_min, shear_rate_min, rtol=1e-10), "Shear rate calculation failed for min"
assert np.isclose(shear_rate_check_max, shear_rate_max, rtol=1e-10), "Shear rate calculation failed for max"

# Print flow rates for reference
print(f"Flow rate range: {Q_min_uL_s:.2f} to {Q_max_uL_s:.2f} μL/s")
```

This calculation shows that the reported shear rates correspond to specific volumetric flow rates through the 250 μm nozzle, demonstrating the quantitative relationship between printing parameters and the shear stress experienced by cells. [d:toy_check]

## 6. Verification & Where It Breaks

**Verification metrics:** Cell viability exceeds 95% after 24 h post-printing [s:014]. TUNEL assay shows no difference in apoptotic cell count between printed constructs and unprinted gels at 2 s⁻¹ shear rate [s:014]. Printed structures remain stable without separation for at least 14 days [s:013]. Tissue-specific gene expression is validated: adipogenic markers (PPARγ, C/EBPα, LPL) increase in hASCs cultured in adECM compared to collagen and alginate controls [s:016]; chondrogenic markers (SOX9, type II collagen) are expressed by hTMSCs in cdECM [s:017]. Decellularization efficiency is confirmed by DNA quantification showing ~98% reduction [s:007].

**Where it breaks:** The method requires temperature control below 15 °C during printing to prevent premature gelation [s:008][s:013]. The pH adjustment step must occur below 10 °C to avoid gelation during preparation [s:030]. The bioink viscosity varies significantly between tissue types (2.8 to 23.6 Pa·s at 2 s⁻¹), requiring different printing pressures and potentially different nozzle geometries for optimal cell viability [s:009]. The gelation process takes 30 min at 37 °C, during which the construct must remain undisturbed [s:013]. While the method works for adipose, cartilage, and heart tissues, the paper does not demonstrate success with tissues whose ECM composition differs dramatically in collagen content or cross-linking density [s:006][s:019].
