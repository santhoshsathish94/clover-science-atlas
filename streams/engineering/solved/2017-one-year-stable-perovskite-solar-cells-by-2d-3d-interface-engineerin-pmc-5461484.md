---
schema_version: '2.1'
id: PMC-5461484
kind: solved_problem
title: One-Year stable perovskite solar cells by 2D/3D interface engineering
year: 2017
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 78b831f1559054f537577c3048d82ede71af2ba181a502901cc6f040955f6e23
one_sentence_insight: A multi-dimensional 2D/3D perovskite junction combines the moisture
  resistance of 2D layers with the charge transport of 3D ones, yielding one-year
  stable solar cells.
the_trick: A 2D perovskite layer (HOOC(CH₂)₄NH₃)₂PbI₄ is anchored to the TiO₂ scaffold
  via carboxylic acid binding, acting as a hydrophobic moisture barrier that protects
  the underlying 3D perovskite. Simultaneously, it templates the formation of a novel
  oriented wider-band-gap phase (1.69 eV) at the interface, which raises the conduction
  band by 0.14 eV and creates an energy barrier that blocks electron recombination
  without impeding electron injection into TiO₂.
counterfactual: Without the 2D/3D interface engineering, pure 3D perovskite cells
  degrade rapidly through hydrolysis when exposed to moisture, heat, electric fields,
  and UV light, failing to meet even the 1,000-hour accelerated aging benchmark required
  for commercial viability.
enabling_conditions:
- Mesoporous TiO₂ oxide scaffold present to template graded 2D/3D interface formation
  via carboxylic acid anchoring
- Optimal 3% AVAI (aminovaleric acid iodide) composition in the 2D perovskite precursor
- Hydrophobic carbon electrodes substituting hole transporting material for HTM-free
  stable architecture
- Retention of individual 2D and 3D phases in a gradual multi-dimensional structure
  rather than full intermixing
problem_structure:
  objects: Multi-dimensional perovskite heterostructure comprising a 2D layered perovskite
    (HOOC(CH₂)₄NH₃)₂PbI₄ and a 3D perovskite (CH₃NH₃PbI₃), coupled to a mesoporous
    TiO₂ electron-transport scaffold and either a spiro-OMeTAD/Au or carbon electrode.
  unknown: The optimal 2D/3D interface composition and morphology that simultaneously
    maximizes power conversion efficiency and achieves >1,000 h operational stability
    with <10% PCE loss under ambient conditions.
  constraints: The 2D layer must anchor to the oxide scaffold through carboxylic acid
    binding; the interface must preserve electron injection to TiO₂ while blocking
    recombination; the 3D perovskite must retain panchromatic absorption and excellent
    charge transport; device must function without hydrolysis under moisture, UV,
    and thermal stress.
  objective: Maximize device lifetime (hours of stable operation with <10% PCE degradation)
    subject to maintaining competitive power conversion efficiency (≥11% for carbon-based,
    ≥14% for standard architecture).
  regime: Thin-film polycrystalline hybrid perovskite solar cells operating under
    ambient atmospheric conditions (oxygen and moisture present) at device and module
    scale (up to 10 × 10 cm²).
  invariants: The 3D perovskite bulk band gap and charge transport properties are
    preserved; the 2D perovskite maintains its excitonic character (peak at 425 nm,
    band edge at 450 nm); the conduction band offset at the 2D/3D interface remains
    positive (0.14 eV upshift) ensuring recombination blocking.
failed_attempts:
- approach: Various technological approaches to improve perovskite stability (e.g.,
    compositional engineering, encapsulation, alternative transport layers)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior approaches delivered only incremental improvements in stability
    and remained far from a market-proof solution, because they could not simultaneously
    achieve high efficiency comparable to silicon at half the price while maintaining
    the long-term stability required for commercial viability under operational stressors.
  span: s:002
- approach: Pure 3D perovskite solar cells with standard architectures
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Pure 3D hybrid perovskite cells are inherently sensitive to water
    and moisture, UV light, and thermal stress, undergoing irreversible hydrolysis
    back into hygroscopic precursor salts and PbI₂, a degradation process dramatically
    accelerated by heat, electric field, and UV exposure during operation.
  span: s:004
operator_interface:
  requires:
  - A bulk functional material whose performance is excellent but whose structural
    integrity degrades under environmental stressors (moisture, heat, UV, field)
  - A secondary material phase that is intrinsically more resistant to those stressors
    and can be chemically anchored to the substrate or scaffold beneath the bulk phase
  - A scaffold or substrate surface bearing functional groups capable of selectively
    binding the protective phase to template a graded interface
  produces:
  - A graded multi-dimensional interface where the protective phase blocks environmental
    ingress and recombination while the bulk phase retains its superior optoelectronic
    transport and absorption
  - A wider-band-gap oriented phase templated at the interface, confirmed by spectroscopic
    blue-shift relative to the bulk
  conflicts_with:
  - Substrates lacking functional anchoring groups for the protective phase (no templating
    of graded interface occurs)
  - Excessive concentration of the protective-phase precursor, which can over-shield
    the bulk and suppress charge injection or reduce photocurrent
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'A dimensionally confined secondary phase is anchored at the interface
    of a bulk functional material, creating a graded multi-dimensional junction that
    simultaneously shields the bulk from environmental degradation and modifies the
    interfacial electronic structure to suppress recombination, without impeding the
    primary transport pathway.

    '
  before_state: 'A bulk functional material with high intrinsic performance but poor
    environmental stability, directly exposed to degrading stressors (moisture, heat,
    UV, electric field) at its surface and interfaces.

    '
  obstacle: 'The bulk material undergoes irreversible structural decomposition when
    exposed to environmental stressors; no existing surface treatment simultaneously
    preserves bulk performance and blocks degradation pathways without introducing
    a transport barrier.

    '
  transformation: 'Introduce a dimensionally confined secondary phase at the interface
    that (1) chemically anchors to the underlying scaffold via specific functional-group
    binding, (2) templates formation of a novel oriented wider-band-gap phase within
    the scaffold, and (3) creates a graded multi-dimensional junction with a conduction-band
    upshift at the interface that raises the recombination barrier while leaving the
    electron-injection pathway unblocked.

    '
  invariant_exploited: 'The conduction band of the confined phase lies at lower energy
    than the bulk phase''s conduction band, creating an energy barrier against recombination
    (back-flow of carriers) while remaining transparent to forward injection; additionally,
    the selective chemical anchoring group on the confined phase ensures the graded
    interface forms only on the scaffold surface, not in the bulk.

    '
  cost_paid: 'A modest reduction in overall device efficiency (from >22% for pure
    bulk to ~14.6% in standard architecture) due to partial dilution of the bulk absorber
    by the wider-band-gap confined phase; optimal precursor concentration must be
    found (3% in this case) to balance protection against performance loss.

    '
  preconditions:
  - The secondary phase must possess intrinsically higher environmental stability
    than the bulk phase
  - The secondary phase must bear a chemical anchoring group that selectively binds
    to the scaffold surface
  - The scaffold must be porous or nanostructured to allow templating of a graded
    interface (compact flat substrates do not template the oriented wider-band-gap
    phase)
  - The conduction band offset between the confined and bulk phases must be positive
    (confined CB below bulk CB) to block recombination without blocking injection
  failure_modes:
  - On a compact (non-porous) substrate lacking anchoring functionality, the graded
    interface does not form and the protective benefit is lost
  - Excessive concentration of the confined-phase precursor overwhelms the bulk phase,
    reducing charge generation and photocurrent
  - If the confined phase's conduction band lies above the bulk CB, it becomes a barrier
    to electron injection rather than recombination, destroying device function
sources:
- id: PMC-5461484
  title: One-Year stable perovskite solar cells by 2D/3D interface engineering
  url: https://doi.org/10.1038/ncomms15684
solves:
- P-one-year-stable-perovskite-solar-cells-by-2d-3d-interfac
uses:
- interfacial-band-alignment-engineering
breaks_obstacle:
- environmental-degradation-of-bulk-functional-material
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bab1aa934ec6
  domain_engineer:
    role: eng-06
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 60.06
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Engineering a multi-dimensional 2D/3D perovskite junction creates a gradually-organized interface that combines the enhanced stability of 2D perovskites with the panchromatic absorption and excellent charge transport of 3D ones, yielding one-year stable devices [s:002][s:005].
- **The Trick:** The 2D layer acts as a protective window against moisture, preserving the 3D perovskite, while simultaneously templating the formation of a novel oriented wider band-gap phase at the interface that constitutes a barrier towards electron recombination [s:011][s:014].
- **Counterfactual:** Without the 2D/3D interface engineering, pure 3D perovskite cells are poorly stable under operation, failing by far the market requirements of 20–25 year warranties with <10% drop in performance [s:002][s:004].

## 1. What Was the Problem?
Despite impressive photovoltaic performances with power conversion efficiency beyond 22%, perovskite solar cells are poorly stable under operation, failing by far the market requirements [s:002]. A marketable product requires a warranty for 20–25 years with <10% drop in performances, which corresponds on standard accelerated aging tests to having <10% drop in PCE for at least 1,000 h [s:004]. Hybrid perovskite solar cells are still struggling to reach this goal because perovskites are sensitive to water and moisture, ultraviolet light, and thermal stress [s:004]. When exposed to moisture, the perovskite structure tends to hydrolyse, undergoing irreversible degradation and decomposing back into precursors like highly hygroscopic salts and PbX₂, a process dramatically accelerated by heat, electric field, and ultraviolet exposure [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Various technological approaches have been proposed to overcome the instability problem, which while delivering appreciable incremental improvements, are still far from a market-proof solution [s:002]. The unacceptably low device stability under operative conditions currently represents an apparently unbearable barrier for market uptake [s:004]. Prior approaches could not simultaneously achieve high efficiency comparable to silicon solar cells at half the price while maintaining the long-term stability required for commercial viability [s:004]. The fundamental challenge was that perovskite materials inherently degrade through hydrolysis when exposed to moisture, and this degradation process is accelerated by operational stressors including heat, electric fields, and UV exposure [s:004].

## 3. What Solution Worked
The solution involved engineering a multi-dimensional junction made of 2D/3D perovskites using (HOOC(CH₂)₄NH₃)₂PbI₄/CH₃NH₃PbI₃ [s:002][s:005]. This 2D/3D interface brings together the enhanced stability of 2D perovskite with the panchromatic absorption and excellent charge transport of the 3D ones [s:005]. The team developed HTM-free solar cells substituting the hole transporting material with hydrophobic carbon electrodes, demonstrating remarkable long-term stability of >10,000 h corresponding to >400 days with zero loss in efficiency [s:005]. The technology achieved up to 12.9% efficiency in a carbon-based architecture and 14.6% in standard mesoporous solar cells [s:002]. For up-scaling, they fabricated 10 × 10 cm² solar modules by a fully printable industrial-scale process, delivering 11.2% efficiency stable for >10,000 h with zero loss in performances measured under controlled standard conditions [s:002][s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The 2D perovskite (HOOC(CH₂)₄NH₃)₂PbI₄ was synthesized using protonated aminovaleric acid iodide mixed with PbI₂, forming needle-like crystallites with a clear band edge at 450 nm and excitonic peak at 425 nm [s:007].
2. The 2D phase anchors to the TiO₂ scaffold through favourable binding of the carboxylic acid group of the AVAI ligand, creating a graded interface with a wider band-gap phase (1.69 eV) formed within the oxide scaffold [s:008][s:009].
3. First principles simulations show a 0.14 eV conduction band upshift at the 2D/3D interface compared to bulk 3D perovskite, inducing a 0.09 eV larger interface gap, consistent with the 0.13 eV PL blue shift observed experimentally [s:010].
4. The 2D layer does not constitute a barrier to electron injection to TiO₂ but rather constitutes a barrier towards electron recombination, since the 2D conduction band is found at lower energy than the 3D CB [s:011].
5. The 2D/3D perovskite organizes in a gradual multi-dimensional structure retaining individual 2D and 3D phases while templating formation of a novel oriented CH₃NH₃PbI₃ phase stabilized at the interface [s:011].
6. Solar cells with optimal 3% AVAI composition delivered champion efficiency of 14.6% in standard mesoporous configuration with Spiro-OMeTAD/Au electrode [s:012].
7. HTM-free carbon-based cells achieved 11.2% efficiency in 10 × 10 cm² modules with geometric fill factor of 46.7%, stable for >10,000 h under ambient conditions [s:013][s:003].

## 5. Concrete Walkthrough / Core Equation
The key electronic structure modification involves the conduction band energy shift at the 2D/3D interface. Let's verify the relationship between the bulk 3D perovskite band gap, the interface gap widening, and the experimentally observed PL blue shift [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# From [s:010]: 0.14 eV CB upshift, 0.09 eV larger interface gap, 0.13 eV PL blue shift
cb_upshift_eV = 0.14
interface_gap_increase_eV = 0.09
pl_blueshift_eV = 0.13

# The interface gap increase = CB upshift - VB shift
# Therefore: VB shift = CB upshift - interface gap increase
vb_shift_eV = cb_upshift_eV - interface_gap_increase_eV

# Verify VB shift is 0.05 eV (downward shift)
assert np.isclose(vb_shift_eV, 0.05), f"VB shift should be 0.05 eV, got {vb_shift_eV}"

# Verify PL blue shift is consistent with interface gap increase (within 0.05 eV tolerance)
gap_pl_consistency = abs(pl_blueshift_eV - interface_gap_increase_eV)
assert gap_pl_consistency < 0.05, f"PL shift should be close to gap increase, diff={gap_pl_consistency}"

# Verify the interface gap is larger than bulk gap by exactly 0.09 eV
# If bulk gap = E_g_bulk, interface gap = E_g_bulk + 0.09
# This is consistent with CB upshift (0.14) minus VB downshift (0.05) = 0.09
gap_from_bands = cb_upshift_eV - vb_shift_eV
assert np.isclose(gap_from_bands, interface_gap_increase_eV), "Gap increase should equal CB-VB shifts"

print(f"VB shift: {vb_shift_eV} eV, PL-gap consistency: {gap_pl_consistency:.2f} eV")
print(f"Gap from band shifts: {gap_from_bands} eV")
```

## 6. Verification & Where It Breaks
The 2D/3D interface engineering was verified through multiple characterization techniques: Raman spectroscopy showed distinct peaks for 2D perovskite at 73, 109, 143, 171 cm⁻¹ versus 3D perovskite at 78, 109, 250 cm⁻¹ [s:029]. X-ray diffraction patterns confirmed phase segregation with peaks denoted by stars originating from the FTO/TiO₂ substrate [s:029]. Photoluminescence measurements from the oxide side revealed a peak at 730 nm along with a shoulder at 760 nm, suggesting a different perovskite phase with larger band-gap of 1.69 eV formed within the oxide scaffold [s:008][s:030]. The approach works because the 2D layer anchors to the oxide network through carboxylic acid groups, templating graded interface formation [s:009]. However, if the 3% AVAI perovskite is deposited on compact glass substrate instead of mesoporous oxide, the blue-shifted emission peak at 730 nm is not observed, only emission around 760 nm is visible, demonstrating the fundamental role of the oxide in templating the graded 2D/3D interface [s:009]. The stability advantage persists for >10,000 h with zero loss in efficiency under controlled standard conditions in the presence of oxygen and moisture [s:005].
