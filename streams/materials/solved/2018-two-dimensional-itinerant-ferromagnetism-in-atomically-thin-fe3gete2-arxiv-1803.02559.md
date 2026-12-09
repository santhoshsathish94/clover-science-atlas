---
schema_version: '2.1'
id: ARXIV-1803.02559
kind: solved_problem
title: Two-dimensional itinerant ferromagnetism in atomically thin Fe3GeTe2
year: 2018
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 176bc0407cb1ed0356915434cfe0aec93f955206f18b3e4620af286f9d3ad310
raw_observation:
  what_was_getting_in_the_way: All previously confirmed 2D ferromagnets—CrI₃ and Cr₂Ge₂Te₆—were insulating
    or semiconducting, meaning their magnetism came from localized spins, not itinerant (delocalized)
    electrons; a van der Waals material exhibiting 2D itinerant magnetism remained elusive, and synthesizing
    single-crystal ferromagnetic metals with strong perpendicular anisotropy at the atomically thin limit
    was a long-standing challenge [s:003].
  what_changed: The authors mechanically exfoliated bulk Fe₃GeTe₂ single crystals down to monolayer thickness
    on SiO₂/Si substrates and performed sensitive remanent magneto-optic Kerr effect (RMCD) and anomalous
    Hall effect measurements layer by layer [s:007][s:012].
  what_moved: Monolayer Fe₃GeTe₂ was shown to sustain robust itinerant ferromagnetism with a Curie temperature
    of ~130 K, far above the 45 K of monolayer CrI₃ and 30 K of bilayer Cr₂Ge₂Te₆, with a clear crossover
    from 3D to 2D Ising ferromagnetic criticality for thicknesses below ~4 nm (five layers) [s:005][s:013].
one_sentence_insight: Itinerant-electron ferromagnetism survives in the 2D limit when strong out-of-plane
  magnetocrystalline anisotropy stabilizes long-range magnetic order against thermal fluctuations.
the_trick: Bulk Fe₃GeTe₂ already possesses large perpendicular magnetic anisotropy from first-principles
  calculations, and this anisotropy persists down to a monolayer, so mechanical exfoliation alone—no gating,
  no proximity effect, no substrate engineering—is sufficient to isolate a 2D itinerant ferromagnet [s:004].
  The anisotropy breaks continuous rotational symmetry down to discrete (Ising-like) symmetry, opening
  an energy gap that protects the ordered state from Mermin-Wagner thermal fluctuations.
counterfactual: Had the material lacked strong perpendicular magnetic anisotropy, Mermin-Wagner-type thermal
  fluctuations would have destroyed long-range ferromagnetic order in the monolayer, leaving only short-range
  correlations and no measurable hysteresis [s:004].
enabling_conditions:
- Bulk Fe₃GeTe₂ possesses large perpendicular magnetocrystalline anisotropy that persists down to monolayer
  thickness, as confirmed by first-principles calculations [s:004].
- Chemical vapor transport crystal growth yields high-quality single crystals with stoichiometric Fe:Ge:Te
  ≈ 3:1:2 ratio, enabling clean mechanical exfoliation [s:007].
- Inert-glovebox cleaving (O₂ and H₂O below 0.5 ppm) and transfer onto 285 nm SiO₂/Si substrates preserves
  monolayer integrity confirmed by AFM step heights of ~0.8 nm [s:007][s:011].
- Remanent magneto-optic Kerr effect (RMCD) provides sufficient sensitivity to detect out-of-plane ferromagnetic
  hysteresis in a single atomic layer [s:012].
problem_structure:
  objects: Atomically thin van der Waals flakes of an itinerant ferromagnetic crystal (Fe₃GeTe₂), characterized
    by layer thickness, temperature, and applied magnetic field; magnetic order parameter (out-of-plane
    magnetization) measured via RMCD and anomalous Hall effect.
  unknown: Whether long-range itinerant ferromagnetic order survives at the monolayer limit, the Curie
    temperature as a function of thickness, and the universality class (critical exponent β) governing
    the dimensional crossover from 3D to 2D.
  constraints: Mermin-Wagner theorem forbids long-range order in truly 2D systems with continuous symmetry
    at finite temperature; magnetic anisotropy must break symmetry to discrete (Ising-like) form to open
    a protective energy gap [s:004]. The material must be electrically conducting (itinerant), ruling
    out localized-spin mechanisms.
  objective: Demonstrate robust 2D itinerant ferromagnetism in an exfoliated conducting vdW crystal, extract
    T_C per layer thickness, and identify the critical exponent β confirming the universality class of
    the dimensional crossover.
  regime: Atomically thin limit (1–~40 nm flake thickness), temperatures from cryogenic up to ~230 K,
    out-of-plane magnetic fields up to ~2 T; crossover regime where 3D Heisenberg criticality (β ≈ 0.365)
    transitions to 2D Ising criticality (β = 0.125) below ~4 nm [s:013].
  invariants: Perpendicular magnetocrystalline anisotropy energy persists from bulk to monolayer; stoichiometric
    Fe:Ge:Te ratio maintained through crystal growth and exfoliation; monolayer thickness fixed at ~0.8
    nm by crystal lattice [s:007][s:011].
failed_attempts:
- approach: Reliance on insulating or semiconducting 2D ferromagnets (CrI₃, Cr₂Ge₂Te₆) with localized-spin
    magnetism
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These materials are electrical insulators or semiconductors, so spin currents cannot
    flow through them, severely limiting device utility; they rely on localized-spin magnetism rather
    than itinerant electrons, leaving the question of whether itinerant ferromagnetism survives in 2D
    completely unanswered [s:003].
  span: s:003
- approach: Epitaxially grown Fe₃GeTe₂ thin films
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Epitaxially grown thin films showed anomalous Hall effect with only a slight reduction
    of T_C from bulk, but these were thin films, not truly atomically thin exfoliated flakes, and did
    not address the fundamental 2D limit where Mermin-Wagner fluctuations become dominant [s:004].
  span: s:004
- approach: Attempting to detect magnetic hysteresis in conducting atomically thin flakes without sufficiently
    sensitive measurement technique
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The magneto-optic signal from a monolayer-thick conducting flake is extremely weak, making
    detection of magnetic hysteresis a significant measurement challenge that required the development
    and application of sensitive remanent magneto-optic Kerr effect (RMCD) techniques [s:007][s:012].
  span: s:012
operator_interface:
  requires:
  - A bulk layered material whose constituent layers are held by van der Waals forces and can be mechanically
    isolated to monolayer thickness
  - A bulk magnetic ground state with sufficiently strong uniaxial magnetocrystalline anisotropy (discrete-symmetry-breaking)
    that persists under dimensional reduction to the monolayer limit
  - A sensitive probe capable of detecting magnetic hysteresis in atomically thin conducting films (e.g.,
    magneto-optic or anomalous Hall)
  produces:
  - A confirmed 2D itinerant ferromagnetic phase with a measurable Curie temperature and out-of-plane
    magnetization hysteresis at the monolayer limit
  - A thickness-dependent critical exponent β revealing a dimensional crossover from higher-dimensional
    to 2D Ising universality class below a critical thickness
  conflicts_with:
  - Materials whose magnetic anisotropy is in-plane or negligible, where Mermin-Wagner fluctuations destroy
    long-range order in the 2D limit
  - Systems where the magnetic order is driven by superexchange in insulators rather than itinerant carriers,
    since the electronic structure and measurement probes differ fundamentally
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'A bulk ordered-phase material with strong uniaxial anisotropy is reduced to its atomically
    thin limit by mechanical layer isolation; the pre-existing anisotropy gap protects long-range order
    against thermal fluctuations that would otherwise destroy it in reduced dimensions, yielding a stable
    low-dimensional ordered phase with a thickness-dependent critical exponent.

    '
  before_state: 'A bulk layered material with long-range magnetic order carried by delocalized charge
    carriers, possessing strong out-of-plane magnetocrystalline anisotropy, but no confirmed demonstration
    that this order survives at the monolayer limit.

    '
  obstacle: 'The Mermin-Wagner theorem prohibits long-range order in truly 2D systems with continuous
    symmetry at finite temperature; prior to this work, all confirmed 2D ferromagnets relied on localized-spin
    mechanisms in insulators, and no itinerant-electron ferromagnet had been shown to sustain order in
    the 2D limit.

    '
  transformation: 'Mechanically exfoliate a bulk van der Waals crystal with pre-existing strong perpendicular
    anisotropy down to monolayer thickness, then verify via sensitive magneto-optic and transport measurements
    that the anisotropy gap persists and sustains hysteresis, confirming a dimensional crossover in critical
    exponents from 3D to 2D Ising universality below a critical thickness.

    '
  invariant_exploited: 'The magnetocrystalline anisotropy energy (a discrete-symmetry-breaking term) remains
    large enough in the monolayer to open a gap in the spin-wave spectrum, evading the Mermin-Wagner prohibition
    that applies only to systems with continuous symmetry; the itinerant electronic structure that carries
    the magnetism in bulk is preserved upon exfoliation because the van der Waals gap decouples layers
    without altering in-plane bonding.

    '
  cost_paid: 'The Curie temperature drops substantially from bulk (~220 K) to monolayer (~130 K), reflecting
    reduced exchange stiffness in fewer dimensions; mechanical exfoliation yields stochastic flake sizes
    and positions requiring sample-by-sample characterization; the magneto-optic signal scales with flake
    thickness and becomes extremely weak at the monolayer limit, demanding high-sensitivity differential
    measurement; finite-size and disorder effects complicate critical exponent extraction near the transition.

    '
  preconditions:
  - The bulk material must be a van der Waals layered crystal with interlayer binding weak enough to permit
    mechanical exfoliation to monolayer
  - The bulk magnetic ground state must possess strong uniaxial magnetocrystalline anisotropy (not shape
    or dipolar anisotropy alone) that is predicted or known to persist under layer-by-layer reduction
  - A measurement technique sensitive to out-of-plane magnetization in atomically thin conducting films
    must be available (e.g., polar magneto-optic Kerr effect, anomalous Hall effect)
  failure_modes:
  - If the material lacks strong perpendicular anisotropy (e.g., in-plane or isotropic), Mermin-Wagner
    fluctuations destroy long-range order in the monolayer, leaving only short-range correlations with
    no measurable hysteresis
  - If the electronic or magnetic structure reconstructs significantly upon exfoliation (e.g., charge
    transfer from substrate, surface oxidation), the bulk-derived anisotropy prediction may not hold in
    the isolated layer
  - In thick flakes, competing magnetostatic interactions can produce labyrinthine domain patterns that
    complicate the extraction of intrinsic critical behavior and shift the apparent transition temperature
sources:
- id: ARXIV-1803.02559
  title: Two-dimensional itinerant ferromagnetism in atomically thin Fe3GeTe2
  url: https://doi.org/10.1038/s41563-018-0149-7
solves:
- P-two-dimensional-itinerant-ferromagnetism-in-atomically-t
uses:
- mechanical-exfoliation-to-atomically-thin-limit
breaks_obstacle:
- mermin-wagner-no-long-range-order-in-2d-continuous-symmetry
- no-itinerant-vdW-ferromagnet-demonstrated-in-2D-limit
depends_on:
- id: ARXIV-1703.05892
  span: s:005
  reason: Explicitly compares monolayer Fe₃GeTe₂ T_C (~130 K) against monolayer CrI₃ T_C (45 K) as the
    benchmark for 2D ferromagnetism.
- id: ARXIV-1703.05753
  span: s:005
  reason: Explicitly compares against bilayer Cr₂Ge₂Te₆ T_C (30 K) as prior 2D ferromagnet record.
combines_with: []
provenance:
  memory_snapshot_sha: 57cef9a275a6
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 71.03
  clarity_editor:
    role: eng-08
    exec_on: eng-18
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** All previously confirmed 2D ferromagnets—CrI₃ and Cr₂Ge₂Te₆—were insulating or semiconducting, meaning their magnetism came from localized spins, not itinerant (delocalized) electrons; a van der Waals material exhibiting 2D *itinerant* magnetism remained elusive, and synthesizing single-crystal ferromagnetic metals with strong perpendicular anisotropy at the atomically thin limit was a long-standing challenge [s:003].
- **What Changed:** The authors mechanically exfoliated bulk Fe₃GeTe₂ single crystals down to monolayer thickness on SiO₂/Si substrates and performed sensitive remanent magneto-optic Kerr effect (RMCD) and anomalous Hall effect measurements layer by layer [s:007][s:012].
- **What Moved:** Monolayer Fe₃GeTe₂ was shown to sustain robust itinerant ferromagnetism with a Curie temperature of ~130 K, far above the 45 K of monolayer CrI₃ and 30 K of bilayer Cr₂Ge₂Te₆, with a clear crossover from 3D to 2D Ising ferromagnetic criticality for thicknesses below ~4 nm (five layers) [s:005][s:013].
- **One-Sentence Insight:** Itinerant-electron ferromagnetism survives in the 2D limit when strong out-of-plane magnetocrystalline anisotropy stabilizes long-range magnetic order against thermal fluctuations [s:004].
- **The Trick:** Bulk Fe₃GeTe₂ already possesses large perpendicular magnetic anisotropy from first-principles calculations, and this anisotropy persists down to a monolayer, so mechanical exfoliation alone—no gating, no proximity effect, no substrate engineering—is sufficient to isolate a 2D itinerant ferromagnet [s:004].
- **Counterfactual:** Had the material lacked strong perpendicular anisotropy, Mermin-Wagner-type thermal fluctuations would have destroyed long-range ferromagnetic order in the monolayer, leaving only short-range correlations and no measurable hysteresis [s:004].

## 1. What Was the Problem?

The discovery of intrinsic 2D ferromagnetism in insulating/semiconducting van der Waals crystals like CrI₃ and Cr₂Ge₂Te₆ opened new possibilities for studying fundamental 2D magnetism and spintronic devices employing localized spins [s:003]. However, these materials are electrical insulators or semiconductors, which severely limits their device utility—spin currents cannot flow through an insulator. A vdW material that exhibits 2D *itinerant* magnetism, meaning ferromagnetism carried by delocalized, conducting electrons, remained completely elusive [s:003]. The synthesis of single-crystal ferromagnetic metals with strong perpendicular magnetic anisotropy at the atomically thin limit had been a long-standing challenge in condensed matter physics [s:003]. Bulk Fe₃GeTe₂ was known to be an itinerant vdW ferromagnet with a Curie temperature of about 220–230 K, large out-of-plane anisotropy, and evidence for strong electron correlation effects and Kondo lattice physics [s:004]. First-principles calculations indicated that the large perpendicular magnetic anisotropy would persist down to a monolayer, supporting the possibility of sustaining long-range magnetic order in the 2D limit [s:004]. The question was whether this theoretical prediction held in real, exfoliated atomically thin flakes [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental obstacle was the Mermin-Wagner theorem, which prohibits long-range magnetic order in truly 2D systems with continuous symmetry at finite temperature [s:004]. For magnetism to survive in 2D, the system must possess a magnetic anisotropy that breaks the continuous symmetry down to a discrete (Ising-like) symmetry, creating an energy gap that protects the ordered state from thermal fluctuations [s:004]. Prior to this work, all confirmed 2D ferromagnets were insulators or semiconductors—CrI₃ (monolayer T_C ~ 45 K) and Cr₂Ge₂Te₆ (bilayer T_C ~ 30 K at 0.075 T)—which rely on localized-spin magnetism rather than itinerant electrons [s:005]. No itinerant vdW ferromagnet had been demonstrated in the 2D limit [s:003]. Epitaxially grown Fe₃GeTe₂ thin films showed anomalous Hall effect with only a slight reduction of T_C from bulk, but these were thin films, not truly atomically thin exfoliated flakes, and did not address the fundamental 2D limit [s:004]. The challenge was both materials synthesis—producing clean, atomically thin single-crystal itinerant ferromagnetic flakes—and measurement—detecting magnetic hysteresis in a conducting, atomically thin flake where the magneto-optic signal is extremely weak [s:007][s:012].

## 3. What Solution Worked

The authors grew bulk Fe₃GeTe₂ single crystals by chemical vapor transport using iodine as a transport agent, with stoichiometric ratios of Fe:Ge:Te = 3:1:2, sealed in an evacuated quartz tube with a 750/650 °C temperature gradient for one week [s:007]. EDS confirmed the molar ratio averaged over multiple samples to be 3:1.1:1.9 [s:007]. Crystals were then cleaved inside an inert gas glovebox (oxygen and water vapor levels below 0.5 ppm) and mechanically exfoliated onto 285 nm SiO₂/Si substrates [s:007]. The key measurement technique was remanent magneto-optic Kerr effect (RMCD), which is sensitive to the out-of-plane magnetization component and can detect even monolayer-thick ferromagnetic signals [s:012]. For monolayer flakes, RMCD hysteresis loops were clearly observed at 78 K, with the coercive field and remanent magnetization decreasing as temperature increased until both vanished at ~130 K [s:012]. Spatial RMCD mapping at 0.2 T confirmed uniform magnetization across the entire monolayer flake [s:012]. The critical exponent β was extracted from temperature-dependent remanent RMCD fits of the form M ∝ (1 − T/T_C)^β, revealing a crossover from 3D to 2D Ising ferromagnetic behavior (β = 0.125) for flakes thinner than ~4 nm (five layers) [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Crystal growth by chemical vapor transport:** High-purity Fe (99.998%), Ge (99.999%), and Te (99.999%) powders were weighed in 3:1:2 stoichiometric ratios, cold-pressed into a pellet, sealed with I₂ transport agent in a quartz tube under 15 millitorr argon, and heated across a 750/650 °C gradient for one week, yielding single crystals on the cold end [s:007].
2. **Exfoliation to monolayer:** Crystals were cleaved in an inert glovebox and mechanically exfoliated onto 285 nm SiO₂/Si substrates; AFM confirmed monolayer steps of ~0.8 nm [s:007][s:011].
3. **RMCD detection of monolayer ferromagnetism:** Polar RMCD measurements at 78 K showed clear magnetic hysteresis loops in monolayer flakes, with uniform magnetization confirmed by spatial mapping at 0.2 T [s:012].
4. **Curie temperature extraction:** Hysteresis loops shrank with increasing temperature and vanished at ~130 K for all four monolayers measured, establishing T_C ≈ 130 K for monolayer Fe₃GeTe₂—a substantial decrease from bulk (~220 K) but far above CrI₃ (45 K) and Cr₂Ge₂Te₆ (30 K) [s:005].
5. **Criticality analysis and dimensional crossover:** Fitting remanent RMCD vs. temperature to power-law forms yielded critical exponent β values that transitioned from 3D to 2D Ising values (β = 0.125) for thicknesses below ~4 nm (five layers), confirming a dimensional crossover from 3D to 2D Ising ferromagnetism [s:013].
6. **Labyrinthine domain discovery in thick flakes:** For flakes thicker than ~15 nm, an intermediate temperature range (e.g., 185–210 K for a 48-nm flake) exhibited peculiar hysteresis with sudden jumps in RMCD at a characteristic field B_in, explained by the formation of labyrinthine domain patterns confirmed by MFM imaging showing ~200 nm domain size at 170 K [s:006][s:014].
7. **Thickness-temperature phase diagram:** A compiled phase diagram identified three regions—paramagnetic (PM), single-domain ferromagnetic (FM1), and labyrinthine-domain ferromagnetic (FM2)—as a function of flake thickness and temperature [s:014].

## 5. Concrete Walkthrough / Core Equation

The critical behavior of the ferromagnetic phase transition is characterized by the power-law scaling of the remanent magnetization near T_C: M(T) ∝ (1 − T/T_C)^β, where β is the critical exponent [s:013]. For the 2D Ising universality class, β = 0.125 (exactly 1/8), while for the 3D Heisenberg class, β ≈ 0.365 [s:013]. We can verify this algebraic identity using sympy: that (1 − T/T_C)^{1/8} correctly gives zero magnetization at T = T_C and a finite value below T_C, and that the exponent 1/8 is distinct from the 3D value. [d:toy_check]

```python
# [d:toy_check]
import sympy as sp

T, Tc = sp.symbols('T T_c', positive=True)
beta_2D = sp.Rational(1, 8)  # 2D Ising critical exponent
beta_3D = sp.Rational(365, 1000)  # approximate 3D Heisenberg

# Magnetization scaling: M(T) = (1 - T/Tc)^beta
M_2D = (1 - T / Tc) ** beta_2D
M_3D = (1 - T / Tc) ** beta_3D

# At T = Tc, magnetization must vanish for both
assert sp.simplify(M_2D.subs(T, Tc)) == 0, "2D M(Tc) should be 0"
assert sp.simplify(M_3D.subs(T, Tc)) == 0, "3D M(Tc) should be 0"

# Below Tc, 2D magnetization should be larger (smaller exponent -> slower decay)
# e.g., at T = 0.9*Tc
M2D_at_09 = sp.simplify(M_2D.subs(T, sp.Rational(9, 10) * Tc))
M3D_at_09 = sp.simplify(M_3D.subs(T, sp.Rational(9, 10) * Tc))
assert M2D_at_09 > M3D_at_09, "2D M should exceed 3D M near Tc"

# Verify exact 2D Ising value: (1/10)^(1/8) = 10^(-1/8)
assert sp.simplify(M2D_at_09) == sp.Rational(1, 10) ** sp.Rational(1, 8)
```
[d:toy_check]

## 6. Verification & Where It Breaks

The monolayer ferromagnetism was verified across four independent monolayer samples, all showing hysteresis vanishing at ~130 K, confirming reproducibility [s:005]. The critical exponent analysis used least-squares power-law fits to remanent RMCD data, with error bars from the standard deviation of the RMCD noise, and the extracted β values showed a clear trend from 3D toward the 2D Ising value of 0.125 for the thinnest flakes [s:013]. The labyrinthine domain behavior in thick flakes (>~15 nm) was independently confirmed by magnetic force microscopy, which directly imaged ~200 nm domain structures at 170 K in a 340-nm thick flake [s:014]. However, the Curie temperature drops substantially from bulk (~220 K) to monolayer (~130 K), meaning the material is not yet a room-temperature 2D ferromagnet [s:005]. The critical exponent fitting assumes equilibrium critical behavior and may be affected by finite-size effects or disorder near the transition [s:013]. The intermediate labyrinthine domain regime observed in thick flakes represents a distinct magnetic phase not present in ultrathin samples, and its precise boundaries in the thickness-temperature phase diagram carry finite uncertainty [s:014]. The RMCD technique measures only the out-of-plane magnetization component, so any in-plane magnetic reorientation would not be directly captured [s:012].
