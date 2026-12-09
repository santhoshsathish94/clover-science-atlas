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
one_sentence_insight: Vertical electron tunneling through atomically thin CrI₃ insulating
  barriers acts as a device-compatible electrical probe of magnetism via large spin-filter
  magnetoresistance effects.
the_trick: Graphite contacts are stacked with CrI₃ barriers inside hexagonal boron
  nitride to form van der Waals heterostructures where spin-up and spin-down electrons
  experience different tunneling barrier heights depending on the magnetic order of
  adjacent layers. In zero field, antiferromagnetic inter-layer coupling frustrates
  transport (low conductance), while a modest applied field aligns layers ferromagnetically,
  switching to high conductance—a "double spin filter" effect yielding magnetoresistances
  up to 550%.
counterfactual: Without the antiferromagnetic inter-layer coupling in zero field,
  the conductance would not exhibit sharp metamagnetic steps above 0.85 T, and the
  large magnetoresistance ratios central to the spin-filter readout would not manifest.
  Without graphite encapsulation in hBN, the atomically thin CrI₃ barriers would degrade,
  destroying the tunneling regime required for spin-dependent conductance discrimination.
enabling_conditions:
- Atomically thin CrI₃ crystals maintain insulating tunneling-barrier quality while
  exhibiting layer-dependent magnetic order (ferromagnetic monolayer, antiferromagnetic
  bilayer in zero field).
- Graphite contacts preserve their electronic structure in van der Waals heterostructures,
  enabling spin-polarized tunneling without chemical interdiffusion.
- Hexagonal boron nitride encapsulation protects 2D materials and prevents contamination
  or degradation of the tunneling junction.
- Applied magnetic fields above ~0.85 T are sufficient to overcome antiferromagnetic
  inter-layer exchange coupling and align spins ferromagnetically.
problem_structure:
  objects: Atomically thin crystalline insulating barriers (CrI₃, Cr₂Ge₂Te₆) with
    layer-dependent magnetic order, sandwiched between graphite electrodes in a vertical
    tunneling geometry, encapsulated in hBN.
  unknown: The magnetic ground state (ferromagnetic vs. antiferromagnetic inter-layer
    coupling), inter-layer exchange strength, and field-induced metamagnetic transition
    thresholds, read out electrically via conductance ratios.
  constraints: Tunneling regime requires barrier thickness sufficient to maintain
    exponential conductance-distance dependence; magnetic order must persist (no photoexcitation
    or excessive thermal disruption); spin-up and spin-down transmission probabilities
    T_P and T_AP must differ due to exchange splitting in the barrier.
  objective: Map applied magnetic field and layer number to a measurable conductance
    ratio G_HI/G_LO, identifying magnetic phase transitions and extracting spin-filter
    transmission parameters from magnetoresistance data.
  regime: Few-layer (1–4 layers) two-dimensional van der Waals insulators at cryogenic
    temperatures, in moderate magnetic fields (< 2 T), operating in the direct-tunneling
    regime where conductance depends exponentially on barrier electronic structure.
  invariants: The spin-filter transmission ratio T_P/T_AP is a material-intrinsic
    constant (best-fit 3.5) independent of layer number; the metamagnetic transition
    field scales with inter-layer exchange coupling; magnon excitation energies shift
    linearly with field at the Zeeman rate.
failed_attempts:
- approach: Bulk tunneling junctions on magnetic insulators (e.g., Esaki/Moodera Ag/EuSe/Al
    diodes)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Bulk tunneling experiments demonstrated the spin-filter effect but
    the exponential dependence of tunneling current on barrier electronic structure
    provided limited insight into the specific magnetic configuration in two-dimensional
    limits, making it impossible to distinguish inter-layer coupling geometries.
  span: s:004
- approach: Magneto-optical Kerr effect (MOKE) and related optical probes for 2D magnetism
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Magneto-optical studies successfully identified ferromagnetic order
    but were not device-oriented and could not integrate into electronic circuits,
    leaving no electrical readout mechanism for spintronic or topological device applications.
  span: s:003
- approach: General characterization of layered metal halides without transport geometry
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The vast family of layered metal halides contains diverse spin orders
    from multiferroics to spin liquids, but existing non-electrical probes could not
    simultaneously resolve magnetic ground states and inter-layer coupling in a way
    compatible with nanoscale device integration.
  span: s:003
operator_interface:
  requires:
  - A layered insulating barrier whose electronic transmission is spin-asymmetric
    (spin-up and spin-down electrons see different barrier heights)
  - Atomically thin crystalline layers stackable into van der Waals heterostructures
    with non-destructive contacts
  - An external conjugate field (e.g., magnetic field) capable of switching the barrier
    between symmetry-broken and symmetry-restored transport regimes
  produces:
  - Quantitative conductance ratio G_HI/G_LO encoding the discrete order parameter
    of the barrier (e.g., spin alignment state)
  - Field-dependent metamagnetic transition thresholds readable as sharp conductance
    steps
  - Inelastic tunneling spectra revealing excitation energies (e.g., magnon modes)
    with field-dependent shifts
  conflicts_with:
  - Barrier too thin or conductive, breaking the exponential tunneling dependence
    on barrier electronic structure
  - External perturbations (photoexcitation, excessive temperature) that destroy the
    ordered state required for spin-asymmetric transmission
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: spin_asymmetric_barrier_transduction
  abstract_form: 'A spin-asymmetric tunneling barrier whose transmission probability
    differs for two internal states of the charge carrier is placed between two reservoirs;
    an external conjugate field switches the barrier between a configuration that
    blocks one spin channel and a configuration that passes both, converting a hidden
    discrete order parameter into a measurable conductance ratio.

    '
  before_state: 'A layered insulating barrier with internal order (e.g., antiparallel
    alignment across sublayers) that creates spin-dependent transmission asymmetry,
    but whose order state is inaccessible to direct electrical readout because no
    device-compatible probe exists.

    '
  obstacle: 'The internal order parameter of the barrier is invisible to conventional
    transport because in zero field the antiparallel configuration causes destructive
    spin-blocking (high barrier for both spin channels in series), yielding a low
    conductance state that is indistinguishable from a trivially insulating barrier
    without a reference high-conductance state.

    '
  transformation: 'Apply an external conjugate field to switch the barrier from the
    blocked (antiparallel) configuration to the aligned (parallel) configuration,
    where one spin channel passes freely; measure the conductance ratio G_HI/G_LO
    as a function of field to extract the order parameter, transition threshold, and
    excitation spectrum via inelastic tunneling spectroscopy.

    '
  invariant_exploited: 'Spin-dependent transmission asymmetry: the barrier presents
    different effective heights T_P and T_AP for spin-up and spin-down electrons,
    so the total conductance through N series sublayers factorizes into products of
    T_P and T_AP, making G_HI/G_LO a monotone function of T_P/T_AP that scales predictably
    with layer count.

    '
  cost_paid: 'Requires atomically thin crystalline barriers with preserved van der
    Waals interfaces (no dangling-bond contamination); requires graphite or equivalent
    non-destructive contacts; limited to the tunneling regime where exponential barrier-height
    dependence holds; high-field conductance can vanish due to spurious gap features
    in the contact electrodes.

    '
  preconditions:
  - Barrier material must be a layered insulator with intrinsic spin-split electronic
    structure (nonzero T_P/T_AP ratio)
  - Sublayer coupling must be switchable by an external conjugate field (metamagnetic
    or analogous transition)
  - Contacts must form clean van der Waals interfaces preserving the barrier electronic
    structure
  failure_modes:
  - Barrier becomes too thin or conductive, exiting the tunneling regime and destroying
    exponential barrier-height sensitivity
  - External perturbations (photoexcitation, elevated temperature) destroy the ordered
    state, collapsing T_P/T_AP toward unity and erasing the conductance contrast
  - Spurious gap-like features in the contact electrodes at high field suppress conductance
    to zero, confounding the metamagnetic signal
sources:
- id: ARXIV-1801.10075
  title: Probing magnetism in 2D van der Waals crystalline insulators via electron
    tunneling
  url: https://doi.org/10.1126/science.aar3617
solves:
- P-probing-magnetism-in-2d-van-der-waals-crystalline-insula
uses:
- mechanical-exfoliation-to-atomically-thin-limit
breaks_obstacle:
- non-device-compatible-optical-only-probing-of-hidden-order
depends_on:
- id: ARXIV-1703.05892
  span: s:003
  reason: Span explicitly cites the discovery of layer-dependent ferromagnetism in
    monolayer CrI₃ as the motivating context for needing new electrical probing methods.
combines_with: []
provenance:
  memory_snapshot_sha: e71dd9a14667
  domain_engineer:
    role: eng-05
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 59.34
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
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
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Vertical electron tunneling through atomically thin CrI₃ barriers electrically detects the magnetic ground state, inter-layer coupling, and field-induced metamagnetic transitions in 2D van der Waals insulators [s:002].
- **The Trick:** Antiferromagnetic inter-layer coupling in zero field frustrates spin-polarized transport, while an applied field aligns layers into a ferromagnetic state, producing magnetoresistances of 95%, 300%, and 550% for bilayer, trilayer, and tetralayer CrI₃ barriers respectively [s:002][s:010].
- **Counterfactual:** Without the antiferromagnetic inter-layer coupling that frustrates transport in the zero-field configuration, the sharp conductance step above 0.85 T and the large magnetoresistance ratios would not appear [s:005][s:010].

## 1. What Was the Problem?
Magnetic insulators are a key resource for next-generation spintronic and topological devices, and the family of layered metal halides promises ultrathin insulating multiferroics, spin liquids, and ferromagnets [s:002]. The recent isolation of few-layer magnets with either ferromagnetic (CrI₃, Cr₂Ge₂Te₆) or antiferromagnetic order is described as "just the tip of the iceberg" of this vast family of layered metal halides [s:003]. This diversity of spin orders requires new tools for exploring magnetism in atomically thin crystals [s:003]. Existing studies have focused on magneto-optical effects, but a more general, device-oriented approach is needed to probe magnetism on the nanoscale [s:003]. The specific gap was a method to electrically detect the magnetic ground state and inter-layer coupling of these insulating barriers and to observe field-induced metamagnetic transitions [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Tunneling through magnetic insulators was first studied in pioneering experiments and later extended by subsequent groups working on ferromagnetic and antiferromagnetic barrier junctions [s:004]. In those junctions, spin-up and spin-down electrons see different barrier heights, so the tunneling rate can vary by orders of magnitude for electrons of opposite spins, which is called the spin filter effect [s:004]. However, in every case the exponential dependence of the tunneling current on the barrier electronic structure provides limited access to the magnetic configuration itself [s:004]. For spatially textured magnetism the behavior can even invert, as when the resistance of Ag/EuSe/Al tunnel junctions increases significantly when the EuSe becomes antiferromagnetic [s:004]. Meanwhile, existing studies of few-layer magnets focused on magneto-optical effects, which are not device-oriented, leaving a need for a transport-based probe of magnetism in atomically thin crystals [s:003].

## 3. What Solution Worked
The authors fabricated graphite/CrI₃/graphite tunnel junctions, with the entire stack encapsulated in hexagonal boron nitride, and measured conductance as a function of magnetic field and temperature [s:003][s:015]. In a bilayer device the junction conductance increases almost twofold in a sharp step as the external field is increased above 0.85 T, corresponding to a magnetoresistance of 95%, and no further steps are observed up to 8 T [s:005]. The metamagnetic transition results in magnetoresistances of 95%, 300%, and 550% for bilayer, trilayer, and tetralayer CrI₃ barriers, respectively [s:002]. Inelastic tunneling spectra further unveil a spectrum of collective magnetic excitations (magnons) in CrI₃, establishing vertical tunneling as a versatile probe of magnetism in atomically thin insulators [s:002][s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Device construction:** The stack is assembled by sequentially picking up top boron nitride, top graphite, CrI₃, bottom graphite, and bottom boron nitride in an inert argon environment, with graphite contacts contacted by Au/Cr wires in a four-point geometry [s:022][s:015].
2.  **Magnetic order detection:** Zero bias junction resistance versus temperature begins to deviate around the bulk Curie temperature (61 K), giving evidence for magnetic order in the CrI₃ barrier and for spin polarized tunneling [s:016].
3.  **Metamagnetic switching:** In zero field the bilayer layers are antiparallel and both spins see a high barrier; increasing the field above a critical value aligns the layers, and spin-up electrons then see a low energy barrier, increasing conductance [s:017].
4.  **Spin-filter model:** Ignoring multiple reflections and quantum interference, transmission through the crystal is a product of per-layer transmission coefficients, so for a bilayer G_HI ∝ T_P² + T_AP² and G_LO ∝ 2·T_P·T_AP, giving G_HI/G_LO ≈ T_P/2T_AP [s:007].
5.  **Layer-number scaling:** The measured magnetoresistance versus layer number N is reproduced by a one-parameter fit to the spin filter model with a best fit value of T_P/T_AP = 3.5 [s:007].
6.  **Microscopic origin:** DFT calculations show that in the fully ferromagnetic configuration spin-up bands of CrI₃ lie very close to the graphite Fermi energy, whereas the nearest spin-down bands are much higher in energy (>1 eV), providing a microscopic foundation for the large T_P/T_AP [s:008].
7.  **Magnon confirmation:** Magnon-assisted tunneling is confirmed by stiffening of the magnon modes under applied field, with a single magnon carrying a magnetic moment of approximately 2µ_B, so magnon peaks should blueshift at 0.12 meV/T by the Zeeman effect, which is observed [s:009].

## 5. Concrete Walkthrough / Core Equation
The bilayer spin-filter model gives the high-field-to-low-field conductance ratio as G_HI/G_LO = (T_P² + T_AP²)/(2·T_P·T_AP) ≈ T_P/2T_AP, where T_P and T_AP are the spin-up and spin-down transmission probabilities through a monolayer [s:007]. The paper reports a best fit value of T_P/T_AP = 3.5, and the measured bilayer magnetoresistance is 95% [s:007][s:005]. The toy check below instantiates T_AP = 1 and T_P = 3.5 and verifies the exact algebraic identity for the bilayer conductance ratio, plus the corresponding trilayer ratio (T_P³ + T_AP³)/(2·T_P·T_AP²) from the supplementary derivation [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# One-parameter spin-filter fit value from the paper [s:007]
T_P, T_AP = 3.5, 1.0

# Bilayer: G_HI ~ T_P^2 + T_AP^2 ; G_LO ~ 2*T_P*T_AP  [s:007]
G_HI_2L = T_P**2 + T_AP**2          # 12.25 + 1.0 = 13.25
G_LO_2L = 2.0 * T_P * T_AP          # 7.0
ratio_2L = G_HI_2L / G_LO_2L        # 13.25 / 7.0

# Exact identity check for the bilayer ratio
assert np.isclose(ratio_2L, 13.25 / 7.0)

# Trilayer: G_HI ~ T_P^3 + T_AP^3 ; G_LO ~ 2*T_P*T_AP^2  [s:026]
G_HI_3L = T_P**3 + T_AP**3          # 42.875 + 1.0 = 43.875
G_LO_3L = 2.0 * T_P * T_AP**2       # 7.0
ratio_3L = G_HI_3L / G_LO_3L        # 43.875 / 7.0

# Exact identity check for the trilayer ratio
assert np.isclose(ratio_3L, 43.875 / 7.0)

# Approximation quoted in the paper: G_HI/G_LO ~ T_P / (2*T_AP) [s:007]
assert np.isclose(T_P / (2.0 * T_AP), 1.75)
```

## 6. Verification & Where It Breaks
Verification comes from two independent channels. First, the magnetoconductance traces match previous magnetometry data for bilayer CrI₃, confirming that the conductance change arises from the metamagnetic transition [s:006]. Second, inelastic tunneling spectra show three peaks that increase in energy with applied field, and the zero-field-subtracted energies of the innermost peaks roughly match the expected Zeeman energy shift of a 2 Bohr magneton magnetic moment (0.12 meV/Tesla) [s:021][s:009]. The thermal activation gap of approximately 158 meV extracted from thermally activated transport above the magnetic transition is consistent with data from other devices [s:023]. The approach has limits: in one bilayer device the zero bias conductance drops to zero as the field is increased above 2 T, corresponding to a gap-like feature whose origin is not presently understood [s:025]. Little to no hysteresis was previously observed in MOKE results for bilayer CrI₃, while clear hysteresis appears in tunneling, possibly related to the lower temperature and the absence of photoexcitation [s:006]. Finally, although DFT shows a majority band very close to or crossing the graphite Fermi energy, the exponential thickness dependence of the junction resistance proves the junctions remain in the tunneling-dominated regime with a finite barrier height [s:008].
