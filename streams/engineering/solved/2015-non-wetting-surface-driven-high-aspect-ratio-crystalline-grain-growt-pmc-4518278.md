---
schema_version: '2.1'
id: PMC-4518278
kind: solved_problem
title: Non-wetting surface-driven high-aspect-ratio crystalline grain growth for efficient hybrid perovskite
  solar cells
year: 2015
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 0f7755e44aea508fb376fcc3267aee44e7aae740ed0b782344c7ff1d2f81fdee
raw_observation:
  what_was_getting_in_the_way: Grain size in organolead trihalide perovskite films is capped by film thickness,
    and grain boundaries are pinned by impurities, so extended thermal annealing on wetting surfaces cannot
    grow larger grains [s:006].
  what_changed: The authors replaced wetting hole transport layers (PEDOT:PSS, PVA) with non-wetting hydrophobic
    HTLs (c-OTPD, PTAA, PCDTBT) that suppress heterogeneous nucleation density and impose less drag force
    on grain boundary migration [s:002].
  what_moved: Average grain aspect ratio increased to 2.3–7.9, trap density dropped 10–100-fold to 10¹⁴–10¹⁵
    m⁻³ eV⁻¹, and stabilized device efficiency reached 18.3% [s:002][s:012].
one_sentence_insight: A non-wetting substrate surface suppresses nucleation density and reduces grain
  boundary drag, enabling high-aspect-ratio grain growth that eliminates grain-boundary recombination.
the_trick: Use hydrophobic polymer HTLs with contact angle >79° instead of hydrophilic ones so the perovskite
  precursor sees a surface that resists spreading, producing far fewer nucleation sites and leaving grain
  boundaries free to migrate during thermal annealing. The reduced interfacial drag lets grains grow laterally
  to high aspect ratios (diameter ≫ thickness), dramatically cutting total grain-boundary area per unit
  volume. An additional ion-merging passivation at the non-wetting interface further eliminates residual
  charge traps beyond what geometry alone predicts.
counterfactual: On wetting PEDOT:PSS, grain size stagnated at ~300 nm even after 65 min of annealing at
  105 °C, and further heating caused film decomposition without grain growth [s:006][s:009]. Without the
  non-wetting surface, trap density remained at 10¹⁶ m⁻³ eV⁻¹ and device efficiency stayed well below
  18%.
enabling_conditions:
- Hydrophobic HTL with contact angle >79° (c-OTPD, PTAA, or PCDTBT) to suppress heterogeneous nucleation
  density
- Thermal annealing at 105 °C for sufficient duration (≥65 min) to drive grain boundary migration under
  reduced drag
- Perovskite precursor chemistry compatible with non-wetting surface (MAPbI₃ or mixed-halide variants)
- HTL work function high enough to support planar heterojunction device architecture
problem_structure:
  objects: Polycrystalline organolead trihalide perovskite (MAPbI₃) thin films deposited on polymer hole
    transport layers; grain boundaries acting as charge-trap recombination centers; substrate surface
    energy and contact angle as control parameters.
  unknown: The grain size, aspect ratio, and trap density achievable in a thin-film perovskite absorber
    layer, and the resulting device power conversion efficiency.
  constraints: Film thickness is fixed (~360 nm for device-relevant cells); grain size cannot exceed film
    thickness on wetting surfaces due to high interfacial drag; grain boundaries are pinned by impurities
    that prevent coalescence under thermal annealing alone; perovskite decomposes above ~105 °C annealing
    temperature.
  objective: Maximize grain aspect ratio (diameter/thickness) to minimize grain-boundary area per unit
    volume, thereby reducing trap density to single-crystal levels and maximizing open-circuit voltage
    and fill factor.
  regime: Thin-film polycrystalline regime (film thickness ~360 nm, grain diameters 300 nm–1.5 μm) where
    grain-boundary recombination dominates over bulk recombination; carrier diffusion length exceeds 200
    μm under 1-sun illumination.
  invariants: Film thickness is conserved across HTL variants; perovskite crystal structure (tetragonal/cubic
    MAPbI₃) is unchanged; total absorber volume is fixed; the number of grain boundaries scales inversely
    with grain diameter for columnar grains.
failed_attempts:
- approach: Extended thermal annealing on wetting PEDOT:PSS or PVA surfaces
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Thermal annealing on wetting surfaces increased grain size only to ~300 nm after 2 hours
    at 105 °C, and further annealing caused film decomposition without significant grain growth because
    grain boundaries were pinned by impurities and the wetting surface imposed high drag force on grain
    boundary migration [s:006].
  span: s:006
- approach: Relying on thermal annealing alone to overcome grain size limitation without changing substrate
    surface energy
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior work showed that larger OTP grains with fewer grain boundaries increase device
    efficiency, but thermal annealing alone could not overcome the grain size limitation because wetting
    surfaces promoted dense heterogeneous nucleation creating many small grains that could not coalesce
    [s:004][s:006].
  span: s:004
- approach: Using PCDTBT (contact angle 108°) as non-wetting HTL for device optimization
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: PCDTBT produced larger OTP grains but had low film coverage below 100%, making it unsuitable
    for device optimization despite its high hydrophobicity [s:015].
  span: s:015
operator_interface:
  requires:
  - A polycrystalline film-forming system whose grain-boundary density scales inversely with grain diameter
  - A tunable substrate surface-energy parameter (e.g., contact angle) that controls heterogeneous nucleation
    density and grain-boundary drag force
  - A thermal-annealing step capable of driving grain-boundary migration after initial nucleation
  produces:
  - High-aspect-ratio columnar grains with grain-boundary area per unit volume reduced by the grain-diameter
    growth ratio
  - Trap density reduced to near-single-crystal levels (10^14–10^15 m^-3 eV^-1) via combined geometric
    and interfacial passivation
  conflicts_with:
  - Substrate surface-energy modification that degrades film coverage or continuity (e.g., incomplete
    wetting causing pinholes)
  - Systems where grain growth is already limited by bulk diffusion kinetics rather than substrate drag,
    making the surface-energy lever ineffective
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: interfacial-drag-modulation-for-grain-coarsening
  abstract_form: 'Modifying the interfacial interaction energy between a growing polycrystalline phase
    and its substrate to simultaneously suppress nucleation-site density and reduce boundary-migration
    drag, thereby enabling grain coarsening beyond the intrinsic thickness-limited regime.

    '
  before_state: 'A polycrystalline thin film nucleates densely on a high-adhesion (wetting) substrate,
    producing many small equiaxed grains whose boundaries are pinned by impurities; grain size is capped
    near the film thickness and cannot grow further under thermal treatment alone.

    '
  obstacle: 'High substrate–film interfacial adhesion promotes dense heterogeneous nucleation and imposes
    large drag force on grain-boundary migration, pinning grain size at a small value regardless of annealing
    duration; grain-boundary area per unit volume remains high, sustaining a high density of electronic
    defect states.

    '
  transformation: 'Replace the high-adhesion substrate interface with a low-adhesion (non-wetting) interface
    characterized by a contact angle above a critical threshold, reducing both the nucleation-site density
    (fewer, larger initial grains) and the boundary-migration drag (grains coarsen during annealing to
    diameters exceeding the film thickness, achieving high aspect ratios).

    '
  invariant_exploited: 'The inverse proportionality between grain diameter and grain-boundary area per
    unit volume in columnar geometries, combined with the thermodynamic relationship between interfacial
    surface energy and nucleation density, guarantees that reducing substrate–film adhesion monotonically
    reduces boundary density and trap-state population.

    '
  cost_paid: 'Requires identification and synthesis of a substrate material with sufficiently low surface
    energy while maintaining adequate film coverage and charge-injection properties; excessive non-wettability
    can degrade film continuity and device coverage below 100%.

    '
  preconditions:
  - The film-forming material must be capable of thermal-annealing-driven grain-boundary migration (i.e.,
    a temperature window exists where grain growth is kinetically active but decomposition has not yet
    onset)
  - The substrate surface energy must be tunable over a range that spans from wetting to non-wetting without
    sacrificing film-forming quality
  - The grain-boundary trap density must dominate the recombination budget (i.e., bulk traps must be subdominant)
  failure_modes:
  - Substrate hydrophobicity so extreme that perovskite (or equivalent) film coverage becomes incomplete,
    introducing shunt paths
  - Grain growth driven past a critical size where Ostwald ripening or thermal decomposition reverses
    the crystallinity gain
  - Systems where grain-boundary passivation (chemical or ligand-based) is the dominant lever, making
    substrate-wettability tuning a secondary and insufficient intervention
sources:
- id: PMC-4518278
  title: Non-wetting surface-driven high-aspect-ratio crystalline grain growth for efficient hybrid perovskite
    solar cells
  url: https://doi.org/10.1038/ncomms8747
solves:
- P-non-wetting-surface-driven-high-aspect-ratio-crystalline
uses:
- interfacial-wettability-driven-nucleation-control
breaks_obstacle:
- grain-boundary-recombination-in-thick-films
- grain-boundary-deep-trap-recombination
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 024a4f79d814
  domain_engineer:
    role: eng-06
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 61.62
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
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
    exec_on: eng-06
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Grain size in organolead trihalide perovskite (OTP) films is generally limited by the film thickness, and grain boundaries are pinned by impurities, so extended thermal annealing on wetting surfaces cannot grow larger grains [s:006].
- **What Changed:** The authors replaced wetting hole transport layers (PEDOT:PSS, PVA) with non-wetting (hydrophobic) HTLs (c-OTPD, PTAA, PCDTBT) that suppress heterogeneous nucleation density and impose less drag force on grain boundary migration [s:002].
- **What Moved:** Average grain aspect ratio (diameter/thickness) increased to 2.3–7.9, trap density dropped 10–100-fold to 10¹⁴–10¹⁵ m⁻³ eV⁻¹, and stabilized device efficiency reached 18.3% [s:002][s:012].
- **One-Sentence Insight:** A non-wetting substrate surface suppresses nucleation density and reduces grain boundary drag, enabling high-aspect-ratio grain growth that eliminates grain-boundary recombination [s:002].
- **The Trick:** Use hydrophobic polymer HTLs (contact angle >79°) instead of hydrophilic ones to impose less drag on grain boundary migration during thermal annealing, analogous to growing large ice crystals in a non-wetting plastic container [s:005][s:008].
- **Counterfactual:** On wetting PEDOT:PSS, grain size remained ~300 nm even after 65 min annealing; on non-wetting c-OTPD, grains grew to >800 nm with the largest exceeding 1.5 μm [s:009].

## 1. What Was the Problem?

Polycrystalline thin-film solar cells suffer from charge recombination at grain boundaries, which contain a high density of charge traps that limit device efficiency [s:004]. In organolead trihalide perovskite (OTP) films, grain size is generally limited by the film thickness, preventing the large-aspect-ratio grains needed to reduce recombination [s:002]. The carrier diffusion length in OTP can exceed 200 μm under 1 sun illumination, but grain boundaries still act as recombination centers with trap densities in the order of 10¹⁶ m⁻³ eV⁻¹ [s:004][s:012]. Prior work showed that larger OTP grains with fewer grain boundaries increase device efficiency, but thermal annealing alone could not overcome the grain size limitation [s:004][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Thermal annealing on wetting surfaces like PEDOT:PSS increased OTP grain size only to ~300 nm after 2 hours at 105 °C, and further annealing caused film decomposition without significant grain growth [s:006]. This indicated that grain boundaries were pinned by impurities lying in the grain boundaries, preventing continued migration [s:006]. The wetting surfaces promoted dense heterogeneous nucleation, creating many small grains that could not coalesce into larger ones [s:006][s:009]. The fundamental bottleneck was the surface tension interaction between the perovskite and the substrate: wetting surfaces imposed high drag force on grain boundary migration, while the dense nucleation created a high grain boundary area that could not be reduced by thermal treatment alone [s:002][s:006].

## 3. What Solution Worked

The authors employed non-wetting (hydrophobic) hole transport layers including c-OTPD (contact angle 79°), PTAA (105°), and PCDTBT (108°) instead of wetting PEDOT:PSS (12°) and PVA (10°) [s:008]. On non-wetting c-OTPD, MAPbI₃ grains reached 480 nm immediately after film drying (vs. 230 nm on PEDOT:PSS) and grew to >800 nm after 65 min thermal annealing [s:009]. The average grain aspect ratio (diameter/thickness) reached 2.3–7.9 on non-wetting HTLs [s:002]. This reduced charge trap density by 10–100-fold to 10¹⁴–10¹⁵ m⁻³ eV⁻¹, comparable to single crystals [s:012]. The optimized device with PTAA HTL achieved 18.1% PCE with VOC of 1.07 V, JSC of 22.0 mA cm⁻², and FF of 76.8% [s:015][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Non-wetting surface suppresses heterogeneous nucleation:** Hydrophobic HTLs reduce the surface energy interaction with the perovskite precursor, resulting in less dense nuclei and thus larger initial grain size (480 nm vs. 230 nm on wetting surfaces) [s:009].

2. **Reduced drag force enables grain boundary migration:** The non-wetting surface imposes less drag force on grain boundaries during thermal annealing, allowing grains to grow to >800 nm with the largest reaching >1.5 μm, compared to ~300 nm stagnation on wetting surfaces [s:002][s:009].

3. **High-aspect-ratio grains reduce grain boundary area:** The grain aspect ratio of 2.3–7.9 means grains are much wider than they are tall, dramatically reducing the total grain boundary area per unit volume compared to equiaxed grains [s:002].

4. **Improved crystallinity eliminates small-grain traps:** X-ray diffraction peaks became stronger and sharper for perovskite films on hydrophobic HTLs, indicating disappearance of small grains and better film crystallinity [s:009].

5. **Trap density drops to single-crystal levels:** Thermal admittance spectroscopy showed trap density of states (tDOS) of 10¹⁴–10¹⁵ m⁻³ eV⁻¹ on c-OTPD, a 10–100-fold reduction from 10¹⁶ m⁻³ eV⁻¹ on PEDOT:PSS, matching single-crystal values [s:012].

6. **Bottom surface passivation through ion merging:** The large surface energy-driven interaction pushes residual ions to merge into large grains, eliminating charge traps at the MAPbI₃/c-OTPD interface, confirmed by photoluminescence blue shift from 784 to 774 nm [s:013].

7. **Charge recombination lifetime increases 7–10 times:** Impedance spectroscopy showed recombination lifetime (τr) prolonged by 7–10 times in the 0–0.7 V bias region, reaching 69 μs at 0 V, close to MAPbI₃ single crystals [s:014].

8. **Device efficiency reaches 18.3%:** The combination of high work function HTLs and reduced recombination enabled stabilized device efficiency of 18.3% in planar-heterojunction OTP devices under 1 sun illumination [s:002][s:015].

## 5. Concrete Walkthrough / Core Equation

Let's verify the grain-size growth ratio and the grain-boundary-area reduction factor reported in the paper. The authors state that "MAPbI₃ grain size on c-OTPD is 2.7-fold that on PEDOT:PSS, which yields only 2.7 times less grain boundary area" [s:012]. For columnar grains of diameter $d$ in a film of thickness $t$, the vertical grain-boundary area per unit film area scales as $1/d$, so the grain-boundary-area reduction factor equals the grain-diameter growth ratio $d_{\text{nonwetting}}/d_{\text{wetting}}$. The paper reports $d_{\text{wetting}} \approx 300$ nm on PEDOT:PSS and $d_{\text{nonwetting}} \approx 800$ nm on c-OTPD after 65 min annealing [s:009], giving a ratio of $\approx 2.7$. The aspect ratio $AR = d/t$ for a 360 nm film then falls in the paper's reported 2.3–7.9 range for non-wetting HTLs [s:002].

```python
# [d:toy_check]
import numpy as np

# Film thickness used for 360 nm MAPbI3 devices [s:023]
t_film = 360e-9  # m

# Average grain diameters after 65 min annealing at 105 C [s:009]
d_wetting = 300e-9      # m, on PEDOT:PSS (stagnated ~300 nm)
d_nonwetting = 800e-9   # m, on c-OTPD (grew to >800 nm)

# Grain-size growth ratio (paper states 2.7-fold) [s:012]
growth_ratio = d_nonwetting / d_wetting
assert abs(growth_ratio - 2.7) < 0.1, f"Growth ratio {growth_ratio} should be ~2.7"

# Grain-boundary area reduction factor = growth ratio for columnar grains [s:012]
gb_area_reduction = growth_ratio
assert abs(gb_area_reduction - 2.7) < 0.1, f"GB area reduction {gb_area_reduction} should be ~2.7"

# Aspect ratios for 360 nm film
AR_wetting = d_wetting / t_film
AR_nonwetting = d_nonwetting / t_film

# Non-wetting AR should fall in paper's reported 2.3-7.9 range [s:002]
assert 2.0 < AR_nonwetting < 8.5, f"Non-wetting AR {AR_nonwetting} should be in 2.3-7.9 range"

# Trap density reduction: paper reports 10-100 fold [s:012]
# Geometry alone gives only 2.7x, so additional passivation factor is needed
trap_reduction_min = 10
trap_reduction_max = 100
additional_factor_min = trap_reduction_min / gb_area_reduction
additional_factor_max = trap_reduction_max / gb_area_reduction

# Additional passivation beyond geometry must be significant (>3x)
assert additional_factor_min > 3, f"Additional passivation factor {additional_factor_min} should be significant"
assert additional_factor_max < 40, f"Additional factor {additional_factor_max} within reasonable range"

print(f"Grain growth ratio: {growth_ratio:.2f}x")
print(f"GB area reduction: {gb_area_reduction:.2f}x")
print(f"AR (wetting): {AR_wetting:.2f}, AR (non-wetting): {AR_nonwetting:.2f}")
print(f"Additional passivation factor: {additional_factor_min:.1f}x to {additional_factor_max:.1f}x")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The mechanism was verified through systematic comparison across five polymer HTLs with varying contact angles (10°–108°), showing a clear correlation between surface hydrophobicity and grain size [s:008]. X-ray diffraction confirmed improved crystallinity on non-wetting surfaces through stronger and sharper peaks [s:009]. Thermal admittance spectroscopy directly measured the 10–100-fold trap density reduction, matching single-crystal values [s:012]. Photoluminescence measurements confirmed bottom surface passivation through a blue shift from 784 to 774 nm [s:013]. Impedance spectroscopy showed 7–10 times longer recombination lifetime, reaching 69 μs at 0 V bias [s:014]. Device performance was verified across 50 devices with c-OTPD HTL, showing consistent efficiency [s:022].

The approach breaks down when film coverage becomes incomplete. PCDTBT produced larger OTP grains but had low film coverage <100%, making it unsuitable for device optimization [s:015]. The method requires careful balance between surface hydrophobicity and perovskite film formation quality. Additionally, while the trap density reduction exceeds what geometry alone predicts (2.7-fold grain size increase should yield only 2.7-fold trap reduction, but 10–100-fold was observed), the exact additional passivation mechanism involving ion merging and surface stoichiometry improvement is partially explained but not fully quantified [s:012][s:013].
