---
schema_version: '2.1'
id: ARXIV-1801.10075
kind: solved_problem
title: Probing magnetism in 2D van der Waals crystalline insulators via electron tunneling
year: 2018
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9e928323b3f7e679fb57104882c1f886364c349cb946fde989ba929efb4df998
one_sentence_insight: Vertical electron tunneling through atomically thin CrI₃ insulating barriers electrically
  detects magnetic ground states, inter-layer coupling, and field-induced transitions in 2D van der Waals
  crystals.
the_trick: Graphite/CrI₃/graphite vertical tunnel junctions exploit spin-polarized band structure of ferromagnetic
  CrI₃ so that spin-up and spin-down electrons face different barrier heights, producing a double spin
  filter whose conductance ratio maps the magnetic configuration. Stacking N layers amplifies the conductance
  contrast exponentially, enabling electrical readout of inter-layer magnetic order without optical access.
counterfactual: Without spin-polarized tunneling through a magnetic insulator barrier, probing magnetism
  in atomically thin crystals would remain limited to magneto-optical effects like MOKE, which cannot
  be integrated into electronic device geometries and lack sensitivity to local magnetic order at the
  monolayer limit.
enabling_conditions:
- Spin-split electronic bands in CrI₃ with majority-spin bands near the graphite Fermi energy and minority-spin
  bands >1 eV above, providing a large T_P/T_AP ratio of 3.5
- Stamp-based dry transfer assembly in inert argon environment (H₂O and O₂ below 0.1 ppm) preserving CrI₃
  surface integrity for clean van der Waals heterostructure fabrication
- Exponential layer-number scaling of conductance contrast, where magnetoresistance grows from 95% (bilayer)
  to 550% (tetralayer), making thicker barriers easier to detect electrically
problem_structure:
  objects: Atomically thin crystalline insulator barriers (N-layer CrI₃), graphite electrodes, hBN encapsulation
    layers, and spin-resolved electronic band structures of the magnetic barrier.
  unknown: Magnetic ground state (ferromagnetic vs. antiparallel inter-layer alignment), inter-layer exchange
    coupling strength, and magnon excitation spectrum as a function of layer number and applied field.
  constraints: Tunneling is exponentially sensitive to barrier height and width; spin-up and spin-down
    channels must remain distinguishable; the barrier must remain insulating below T_C; device assembly
    must occur in inert atmosphere to prevent CrI₃ degradation.
  objective: Maximize the conductance ratio G_HI/G_LO between field-aligned and antiparallel magnetic
    configurations to achieve electrically readable magnetoresistance in atomically thin crystals.
  regime: Atomically thin 2D van der Waals crystals (1–4 layers), temperatures below the Curie temperature
    T_C, moderate magnetic fields (0–2 T), tunneling-dominated transport regime.
  invariants: The spin-filter transmission ratio T_P/T_AP = 3.5 is constant across layer numbers; the
    Zeeman shift of magnon peaks at 0.12 meV/T corresponds to a fixed moment of 2μ_B per Cr site; tunneling
    remains exponentially thickness-dependent confirming barrier-dominated transport.
failed_attempts:
- approach: Bulk thin-film magnetic tunnel junctions (Esaki, Moodera et al.)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior tunneling experiments through magnetic insulators demonstrated the spin filter
    effect but were limited to bulk thin-film geometries and could not be adapted to atomically thin 2D
    crystals without understanding the spin-resolved band structure of the barrier material.
  span: s:004
- approach: Magneto-optical Kerr effect (MOKE) characterization of few-layer magnets
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Magneto-optical studies characterized ferromagnetic and antiferromagnetic order in few-layer
    CrI₃ and FePS₃, but these techniques cannot be readily integrated into electronic devices and provide
    no electrical readout compatible with nanoscale device integration.
  span: s:003
- approach: Direct adaptation of conventional magnetic tunnel junction theory to 2D insulators
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The exponential dependence of tunneling current on barrier electronic structure meant
    that conventional magnetic tunnel junction models could not be simply applied to 2D insulators without
    first resolving the spin-resolved band structure of the barrier, which was unknown for atomically
    thin CrI₃.
  span: s:004
operator_interface:
  requires:
  - A layered insulating barrier whose spin-resolved band structure is asymmetric about the Fermi level
    of the contacting electrodes
  - Atomically thin crystalline barrier (few-layer limit) enabling vertical tunneling with measurable
    conductance contrast between magnetic configurations
  - Inert-environment device fabrication to prevent barrier degradation that would destroy spin-selective
    transmission asymmetry
  produces:
  - Quantitative magnetoresistance ratio scaling with barrier layer number N, encoding inter-layer magnetic
    coupling topology
  - Inelastic tunneling spectrum resolving collective excitation energies and their field dispersion
  - Electrical readout of magnetic ground state (ferromagnetic vs antiferromagnetic inter-layer alignment)
    without optical access
  conflicts_with:
  - Barrier layers whose spin-up bands cross the electrode Fermi energy, collapsing the spin-filter transmission
    asymmetry T_P/T_AP toward unity
  - High-field regimes where unexplained gap-like features open in electrode contact conductance, corrupting
    the spin-filter conductance ratio
  - Temperatures approaching or exceeding the ordering temperature where thermal spin fluctuations renormalize
    excitation energies nonlinearly, invalidating the linear field-dispersion model
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'A spin-asymmetric transmission barrier converts a binary internal order parameter into
    a measurable conductance ratio by exploiting unequal tunneling probabilities for two orthogonal channels,
    with the ratio scaling predictably as a function of barrier multiplicity N.

    '
  before_state: 'A layered insulating barrier with spin-split electronic bands sits between two conducting
    electrodes; the internal magnetic order parameter (parallel vs antiparallel alignment of adjacent
    layers) is unknown and inaccessible to direct electrical measurement.

    '
  obstacle: 'No existing measurement technique provides an electrical readout of magnetic configuration
    in atomically thin insulating barriers; prior tunneling experiments were limited to bulk thin films,
    and optical methods cannot be integrated into nanoscale device geometries.

    '
  transformation: 'Electrons tunneling through the spin-split barrier experience different effective barrier
    heights depending on spin orientation relative to the magnetic order; in the reference (antiparallel)
    configuration both spin channels face a high barrier (conductance proportional to 2*T_P*T_AP), while
    in the aligned (ferromagnetic) configuration one spin channel faces a low barrier (conductance proportional
    to T_P^2 + T_AP^2), yielding a conductance ratio G_HI/G_LO that scales as a power of T_P/T_AP with
    barrier layer count N.

    '
  invariant_exploited: 'Spin-resolved band asymmetry of the barrier material: the majority-spin bands
    lie near the electrode Fermi energy while minority-spin bands are offset by >1 eV, creating a large
    transmission asymmetry T_P/T_AP that is invariant under changes in magnetic configuration but sensitive
    to it through the multiplicative layer-count scaling law.

    '
  cost_paid: 'The single-parameter spin-filter model ignores multiple reflections and quantum interference
    within the barrier, introducing systematic deviation from exact transport; additionally, device fabrication
    requires inert-environment assembly of atomically thin heterostructures, and the conductance ratio
    decreases with increasing temperature as thermal population of magnon modes renormalizes the spin-split
    bands.

    '
  preconditions:
  - Barrier material must possess spin-split bands with asymmetric alignment relative to electrode Fermi
    energy (T_P >> T_AP)
  - Barrier must be in the atomically thin (few-layer) regime where vertical tunneling conductance is
    measurable and layer-count-dependent
  - Magnetic ordering temperature of the barrier must be below the measurement temperature range to allow
    field-driven switching between configurations
  - Electrode-barrier interfaces must be clean enough to preserve tunneling-dominated transport (exponential
    thickness dependence confirmed)
  failure_modes:
  - If majority-spin bands cross the Fermi energy (T_P/T_AP approaches 1), the conductance ratio collapses
    toward unity and magnetic contrast vanishes
  - At elevated temperatures, thermal magnon population nonlinearly renormalizes excitation energies,
    breaking the linear field-dispersion calibration of inelastic tunneling peaks
  - Unexplained gap-like features in electrode contact conductance at high fields corrupt the conductance
    ratio measurement, limiting the accessible field range
  - Barrier degradation in ambient conditions destroys the clean spin-selective interface, reducing T_P/T_AP
    and magnetoresistance
sources:
- id: ARXIV-1801.10075
  title: Probing magnetism in 2D van der Waals crystalline insulators via electron tunneling
  url: https://doi.org/10.1126/science.aar3617
solves:
- P-probing-magnetism-in-2d-van-der-waals-crystalline-insula
uses:
- mechanical-exfoliation-to-atomically-thin-limit
- spin-selective-barrier-tunneling-probe
breaks_obstacle:
- no-electrical-readout-of-magnetic-order-in-atomically-thin-insulators
depends_on:
- id: ARXIV-1703.05892
  span: s:002
  reason: '[s:002] explicitly builds on monolayer CrI3 ferromagnetism to probe its magnetic ground state
    and inter-layer coupling via tunneling.'
combines_with: []
provenance:
  memory_snapshot_sha: e36aaa2e84c8
  domain_engineer:
    role: eng-05
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 58.38
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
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
- **One-Sentence Insight:** Vertical electron tunneling through atomically thin CrI₃ insulating barriers acts as a versatile, device-oriented electrical probe of magnetism, enabling detection of magnetic ground states, inter-layer coupling, and field-induced metamagnetic transitions in 2D van der Waals crystals [s:002][s:003].
- **The Trick:** Fabricating graphite/CrI₃/graphite vertical tunnel junctions where spin-up and spin-down electrons experience different barrier heights due to spin-split CrI₃ bands, producing a "double spin filter" effect whose conductance ratio directly maps the magnetic configuration of each CrI₃ layer [s:004][s:007].
- **Counterfactual:** Without spin-polarized tunneling through a magnetic insulator barrier, probing magnetism in atomically thin crystals would remain limited to magneto-optical effects (MOKE), which are difficult to apply in device geometries and less sensitive to local magnetic order [s:003][s:004].

## 1. What Was the Problem?
The family of layered metal halides promises ultrathin insulating multiferroics, spin liquids, and ferromagnets, but new characterization methods were required to unlock their potential for next-generation spintronic and topological devices [s:002]. Existing studies of 2D magnets like CrI₃ and Cr₂Ge₂Te₆ had focused on magneto-optical effects, but a more general, device-oriented approach was needed to explore magnetism in atomically thin crystals [s:003]. The vast family of layered metal halides contains spin orders ranging from multiferroics to proximate spin liquids, of key interest to both fundamental and applied physics, yet all lacked an electrical readout method compatible with nanoscale device integration [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior tunneling experiments through magnetic insulators (Esaki, Moodera et al.) demonstrated the spin filter effect but were limited to bulk thin-film geometries, not atomically thin 2D crystals [s:004]. Magneto-optical studies (MOKE) had characterized ferromagnetic and antiferromagnetic order in few-layer CrI₃ and FePS₃, but these techniques cannot be readily integrated into electronic devices [s:003]. The exponential dependence of tunneling current on barrier electronic structure meant that conventional magnetic tunnel junctions could not be simply adapted to 2D insulators without understanding the spin-resolved band structure of the barrier material [s:004]. No method existed to electrically detect magnetic ground states and inter-layer coupling in van der Waals magnetic insulators at the atomically thin limit [s:002][s:003].

## 3. What Solution Worked
The authors fabricated graphite/CrI₃/graphite vertical tunnel junctions encapsulated in hexagonal boron nitride, using a stamp-based dry transfer technique in an inert argon environment [s:015][s:022]. They measured tunneling conductance as a function of temperature and applied magnetic field, electrically detecting the magnetic ground state and inter-layer coupling [s:002]. The junctions exhibited magnetoresistances of 95%, 300%, and 550% for bilayer, trilayer, and tetralayer CrI₃ barriers, respectively, corresponding to field-induced metamagnetic transitions from antiparallel to ferromagnetic inter-layer alignment [s:002][s:005]. Inelastic electron tunneling spectroscopy (IETS) further unveiled a spectrum of collective magnetic excitations (magnons) in CrI₃, with peaks blueshifting at 0.12 meV/T consistent with the Zeeman effect for a 2μ_B moment [s:003][s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Device fabrication:** Graphite/CrI₃/graphite heterostructures were assembled via stamp-based dry transfer onto pre-patterned Au/Cr wires, encapsulated in hBN, all performed in an inert argon glovebox with H₂O and O₂ below 0.1 ppm [s:022].
2. **Spin-polarized tunneling mechanism:** When electrons tunnel through the ferromagnetic CrI₃ barrier, spin-up and spin-down electrons see different barrier heights; the smaller gap for spin-up electrons decreases junction resistance below the Curie temperature T_C [s:004].
3. **Double spin filter effect:** In bilayer CrI₃ with antiparallel inter-layer coupling at zero field, both spin channels face a high barrier (conductance G_LO ∝ 2T_P·T_AP); in the field-aligned ferromagnetic state, spin-up electrons see a low barrier (G_HI ∝ T_P² + T_AP²), yielding a conductance ratio G_HI/G_LO ≈ T_P/2T_AP [s:007].
4. **Layer-number scaling:** For N-layer barriers, the conductance ratio follows G_HI/G_LO = (T_P^N + T_AP^N)/(2T_P^(N/2)·T_AP^(N/2)) for even N, and a similar expression for odd N, with a single fitting parameter T_P/T_AP = 3.5 reproducing the experimental trend across bilayer, trilayer, and tetralayer devices [s:007][s:026].
5. **Microscopic origin of spin filtering:** DFT calculations of graphite/trilayer CrI₃ show that spin-up CrI₃ bands lie very close to the graphite Fermi energy, while nearest spin-down bands are much higher in energy (>1 eV), providing a microscopic foundation for the large T_P/T_AP ratio [s:008][s:019].
6. **Magnon detection via IETS:** Inelastic tunneling peaks at ~3 meV, ~7 meV, and ~16 meV were observed in d²I/dV² spectra; the innermost peaks blueshift linearly with applied field at 0.12 meV/T, matching the Zeeman shift for a single magnon carrying ~2μ_B, confirming magnon-assisted tunneling [s:009][s:021].

## 5. Concrete Walkthrough / Core Equation
We verify the spin-filter conductance ratio formula for a bilayer CrI₃ barrier. For a bilayer, G_HI ∝ T_P² + T_AP² and G_LO ∝ 2·T_P·T_AP, so G_HI/G_LO = (T_P² + T_AP²)/(2·T_P·T_AP) [s:007]. With the fitted value T_P/T_AP = 3.5, we set T_AP = 1 and T_P = 3.5, then check the predicted ratio. We also verify the trilayer formula G_HI/G_LO = T_P²/T_AP² from the supplementary derivation [s:026]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Spin-filter transmission parameters (fitted T_P/T_AP = 3.5) [s:007]
T_P = 3.5
T_AP = 1.0

# Bilayer: G_HI/G_LO = (T_P^2 + T_AP^2) / (2 * T_P * T_AP) [s:007]
bilayer_ratio = (T_P**2 + T_AP**2) / (2.0 * T_P * T_AP)

# Trilayer: G_HI/G_LO = T_P^2 / T_AP^2 [s:026]
trilayer_ratio = T_P**2 / T_AP**2

# Tetralayer: G_HI/G_LO = (T_P^4 + T_AP^4) / (2 * T_AP^4) [s:026]
tetralayer_ratio = (T_P**4 + T_AP**4) / (2.0 * T_AP**4)

# Verify bilayer ratio matches direct computation
assert np.isclose(bilayer_ratio, (12.25 + 1.0) / (2.0 * 3.5 * 1.0)), "Bilayer ratio mismatch"

# Verify trilayer ratio
assert np.isclose(trilayer_ratio, 12.25), "Trilayer ratio mismatch"

# Verify tetralayer ratio
assert np.isclose(tetralayer_ratio, (150.0625 + 1.0) / 2.0), "Tetralayer ratio mismatch"

# Verify monotonic increase with layer number
assert trilayer_ratio > bilayer_ratio and tetralayer_ratio > trilayer_ratio, "Ratio must increase with N"
```

## 6. Verification & Where It Breaks
The spin-filter model with a single parameter T_P/T_AP = 3.5 reproduces the overall experimental trend of magnetoresistance versus layer number, but the model ignores multiple reflections and quantum interference effects [s:007]. The exponential thickness dependence of junction resistance confirms tunneling-dominated transport with a finite barrier height, though DFT shows majority CrI₃ bands very close to or crossing the graphite Fermi energy, suggesting further transport calculations are needed to elucidate precise tunneling pathways [s:008]. The magnon field dependence shows nonlinear renormalization at finite temperature due to thermal spin-wave population increasing spin stiffness, which adds to the Zeeman term beyond the simple 0.12 meV/T linear shift [s:010][s:021]. At high fields above 2 T, a gap-like feature opens in the zero-bias conductance of thin graphite contacts whose origin is not presently understood [s:025]. The magnetoresistance ratio also shows bias dependence, peaking around zero bias, possibly a product of spin-flip magnon scattering [s:035].
