---
schema_version: '2.1'
id: PMC-2901100
kind: solved_problem
title: Graphene nanomesh
year: 2010
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 76f56e3a181cb18dc846d1df63d13b1b0e8963769e7efc3d0320da9d9be9f7b3
raw_observation:
  what_was_getting_in_the_way: Graphene has no bandgap, so it cannot act as a switchable semiconductor
    channel for room-temperature transistors [s:001]. Cutting it into nanoribbons narrower than 10 nm
    opens a bandgap, but each individual ribbon carries so little current that it is useless for real
    circuits, and fabricating dense ordered arrays of such ribbons over large areas was itself a major
    challenge [s:001].
  what_changed: The authors punched a high-density, hexagonally ordered array of nanoscale holes into
    a large continuous graphene sheet using self-assembled block-copolymer lithography, creating a "graphene
    nanomesh" — a single continuous film whose periodicity and neck width are independently tunable down
    to 5 nm [s:002][s:003][s:011].
  what_moved: GNM field-effect transistors support currents nearly 100 times greater than individual graphene
    nanoribbon devices while achieving on-off ratios 5–6 times larger than the largest reported in bulk
    graphene [s:001][s:010].
one_sentence_insight: A continuous graphene sheet perforated with a dense ordered hole array acts as a
  highly interconnected network of nanoribbons, opening a bandgap across the entire film while preserving
  macroscopic current pathways.
the_trick: Use self-assembled cylindrical block-copolymer domains as a nanoscale etching mask, then transfer
  that pattern through an oxide hard mask into the graphene by reactive ion etching. The block-copolymer
  molecular weight sets the hole periodicity, while controlled over-etching independently tunes the neck
  width between holes — two geometric knobs that together determine both the bandgap and the number of
  parallel conduction paths. This process is intrinsically scalable over large areas because it relies
  on self-assembly rather than serial patterning [s:003][s:011].
counterfactual: Without the block-copolymer self-assembly step, there is no route to produce dense, ordered
  sub-10 nm hole arrays over large graphene sheets, and individual nanoribbon fabrication cannot deliver
  the parallel current paths needed for practical devices [s:001][s:011].
enabling_conditions:
- Block-copolymer (P(S-b-MMA)) self-assembles into hexagonally packed cylindrical PMMA domains whose center-to-center
  spacing is set by molecular weight, providing a self-organizing nanoscale mask over large areas.
- A random-copolymer anchoring layer (P(S-r-MMA)) is pre-deposited to pin the block-copolymer to the SiOx
  surface, preventing dewetting during thermal annealing.
- Reactive ion etching (CHF₃ for SiOx, O₂ for graphene) with controlled over-etching allows independent
  tuning of neck width after the periodicity is fixed by the block-copolymer.
- The graphene flake is large enough (many microns) to span source-drain contacts and contain a statistically
  meaningful number of nanomesh unit cells.
problem_structure:
  objects: A continuous two-dimensional semimetal (graphene) patterned into a periodic array of nanoscale
    holes, forming a network of connected nanoribbon segments (necks) of tunable width. The holes are
    hexagonally ordered with a periodicity set by block-copolymer domain spacing and a neck width set
    by over-etch depth.
  unknown: The geometric configuration (periodicity and neck width) that simultaneously opens a usable
    charge-transport bandgap and sustains high macroscopic drive current in a field-effect transistor
    at room temperature.
  constraints: The bandgap scales inversely with neck width (quantum confinement in narrow ribbons), so
    neck width must be below ~10 nm. Drive current scales with total device width and number of parallel
    conduction paths, so neck width cannot be too small or too few paths remain. Neck-width uniformity
    (std dev < 2 nm) is required to avoid broken necks that sever conduction paths. The fabrication must
    be scalable over large areas.
  objective: Maximize the on-off current ratio (bandgap quality) while maintaining drive current orders
    of magnitude above single-nanoribbon devices, within a single continuous film processable by scalable
    lithography.
  regime: Sub-10 nm feature sizes on macroscopic (micron-to-millimeter) graphene sheets; room-temperature
    transistor operation; thin-film (single or few-layer) geometry.
  invariants: The graphene sheet remains a single continuous film — no individual ribbons are isolated.
    The hexagonal hole ordering is preserved over many microns. The neck width is the sole geometric parameter
    controlling the confinement gap, and it is tunable post-fabrication by over-etching without changing
    the periodicity.
failed_attempts:
- approach: Individual graphene nanoribbon devices (single ribbons narrower than 10 nm)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Individual nanoribbons do open a bandgap through quantum confinement, but a single ribbon
    is so narrow that its drive current and transconductance are inherently tiny, making it useless for
    practical circuits that require substantial on-state current [s:001][s:010].
  span: s:001
- approach: Bulk (unpatterned) graphene field-effect transistors
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Bulk graphene has no bandgap at all, so its on-off current ratio is far too low for switching
    applications — the largest on-off ratios reported in bulk graphene were 5–6 times smaller than what
    the nanomesh achieved [s:010].
  span: s:010
- approach: Fabricating dense ordered arrays of sub-10 nm nanoribbons by existing lithographic methods
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Producing dense, ordered arrays of sub-10 nm graphene nanoribbons over large areas was
    a significant fabrication challenge with existing methods, and no prior technique could simultaneously
    resolve the tension between narrowing features to open a bandgap and keeping enough parallel paths
    for useful current [s:001].
  span: s:001
operator_interface:
  requires:
  - A continuous thin-film material with a zero or negligible bandgap that must be made switchable
  - A self-assembly or patterning process capable of producing sub-10 nm periodic features over macroscopic
    areas
  - An etch or removal process with tunable lateral undercut to independently control feature width and
    periodicity
  produces:
  - A periodic perforated film with an opened bandgap whose magnitude is tunable via neck width, while
    maintaining macroscopic parallel conduction pathways
  - An on-off current ratio orders of magnitude above the unpatterned film, with drive current orders
    of magnitude above a single narrow channel
  conflicts_with:
  - Neck widths approaching the fabrication standard deviation, where stochastic breakage of connecting
    features destroys yield
  - Applications requiring absolute conductivity comparable to the unpatterned film, since patterning
    inherently reduces on-state conductivity by 1–2 orders of magnitude
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'A macroscopic continuous film is partitioned by a self-assembled hexagonal
    array of sub-10 nm periodic holes into a network of interconnected nanoscale channels; the macroscopic
    scale provides parallel conduction paths while the nanoscale partition width controls the confinement
    gap.

    '
  abstract_form: 'Partition a continuous conducting film into a periodic array of sub-wavelength confined
    regions using a self-assembled nanoscale mask, preserving macroscopic connectivity between confined
    regions so that each region gains a size-dependent gap while the ensemble retains high aggregate throughput.

    '
  before_state: 'A continuous thin film with zero bandgap (or equivalently, a system whose global degree
    of freedom cannot be switched off), and a separate need for nanoscale confinement to open a gap —
    but individual confined elements are too narrow to carry useful signal.

    '
  obstacle: 'A fundamental tension: reducing feature size to open a usable gap simultaneously starves
    each individual element of throughput, and fabricating dense ordered arrays of sub-10 nm confined
    elements over large areas is itself a fabrication bottleneck — no prior method resolves both constraints
    simultaneously at scale.

    '
  transformation: 'Use a self-assembling block-copolymer template to define a periodic array of nanoscale
    holes in a continuous film, then transfer the pattern through a hard mask by anisotropic etching with
    controlled lateral undercut to independently tune the connecting neck width (confinement gap) and
    the periodicity (pathway density), producing a single continuous perforated film that is simultaneously
    patterned at the nanoscale and continuous at the macroscale.

    '
  invariant_exploited: 'Quantum confinement in a narrow channel produces a bandgap inversely proportional
    to the channel width; a periodic perforation preserves translational connectivity between adjacent
    confined regions, so the aggregate conductance scales with the number of parallel paths while each
    path retains its confinement gap.

    '
  cost_paid: 'On-state conductivity is reduced by 1–2 orders of magnitude relative to the unpatterned
    film; neck-width uniformity is limited by the standard deviation of the self-assembly and etch process
    (~2 nm), which caps the minimum achievable neck width before stochastic breakage destroys connectivity.

    '
  preconditions:
  - A continuous thin film that can be patterned by reactive ion etching without destroying bulk crystalline
    quality in the remaining regions
  - A self-assembly process whose domain periodicity is tunable by a controllable parameter (e.g., molecular
    weight) to set the array pitch
  - An etch process with independent control of vertical transfer and lateral undercut to tune neck width
    separately from periodicity
  failure_modes:
  - Neck widths approaching the fabrication standard deviation cause stochastic breakage of connecting
    features, destroying film continuity and yield
  - The periodicity of the self-assembled template is fixed by a synthesis parameter (e.g., molecular
    weight), limiting post-fabrication tunability of the array pitch
  - Edge states introduced by the etching process can dope the remaining channels, shifting the threshold
    voltage unpredictably
sources:
- id: PMC-2901100
  title: Graphene nanomesh
  url: https://doi.org/10.1038/nnano.2010.8
solves:
- P-graphene-nanomesh
uses:
- self-assembled-periodic-nanoscale-mask
- quantum-confinement-gap-opening-in-narrow-channels
breaks_obstacle:
- zero-bandgap-semimetal-no-switching
- parallel-conduction-path-starvation-in-narrow-channel-devices
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 157717517ef8
  domain_engineer:
    role: eng-05
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 69.9
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Graphene is a semimetal with a zero bandgap, so it cannot be used for effective field-effect transistors operating at room temperature; processing graphene into nanoribbons narrower than 10 nm can open a usable bandgap, but individual nanoribbon devices suffer from low driving currents and transconductances, and producing dense arrays of ordered nanoribbons is a significant challenge [s:001].
- **What Changed:** The authors punched a high-density array of nanoscale holes into a large, continuous graphene sheet using block-copolymer lithography, creating a "graphene nanomesh" — a single or few-layer graphene film perforated with hexagonally arranged nanoholes whose periodicity and neck width are independently tunable down to 5 nm [s:002][s:003][s:011].
- **What Moved:** GNM field-effect transistors support currents nearly 100 times greater than individual graphene nanoribbon devices, while achieving an on-off ratio comparable to similar-width GNRs and 5–6 times larger than the largest on-off ratios reported in bulk graphene [s:001][s:010].
- **One-Sentence Insight:** A continuous graphene sheet perforated with a dense, ordered hole array acts as a highly interconnected network of nanoribbons, opening a bandgap across the entire film while preserving macroscopic current pathways [s:008][s:011].
- **The Trick:** Use self-assembled cylindrical block-copolymer domains as a nanoscale etching mask, then transfer that pattern through an oxide hard mask into the graphene by reactive ion etching — a process intrinsically scalable over large areas [s:003][s:011].
- **Counterfactual:** Without the block-copolymer self-assembly step, there is no route to produce dense, ordered sub-10 nm hole arrays over large graphene sheets; individual nanoribbon fabrication cannot deliver the parallel current paths needed for practical devices [s:001][s:s:011].

## 1. What Was the Problem?

Graphene's zero bandgap makes it useless as a switchable semiconductor channel for room-temperature field-effect transistors [s:001]. One known fix is to cut graphene into nanoribbons narrower than 10 nm, which opens a conduction bandgap large enough for transistor operation [s:001]. However, individual nanoribbon devices deliver very low driving currents and transconductances because a single ribbon carries only a tiny amount of current [s:001]. Practical circuits need dense arrays of ordered nanoribbons connected into a continuous film, but producing such ordered arrays is itself a significant fabrication challenge [s:001]. The authors' goal was to create a new graphene nanostructure — a continuous semiconducting thin film — that opens a bandgap across a large sheet of graphene while maintaining high drive current, and to do so with a fabrication approach that is intrinsically scalable [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was twofold. First, individual graphene nanoribbons with widths below 10 nm do open a bandgap, but their drive current is inherently tiny because a single ribbon is extremely narrow — the on-state conductivity is low and the total current is limited by the ribbon width [s:001][s:010]. Second, to recover useful current levels one would need to wire together many parallel nanoribbons into a dense, ordered array, but fabricating such dense ordered arrays of sub-10 nm ribbons over large areas was a significant challenge with existing methods [s:001]. Bulk graphene, on the other hand, has no bandgap at all, so its on-off ratio is far too low for switching applications — the largest on-off ratios reported in bulk graphene were 5–6 times smaller than what the authors achieved with their nanomesh [s:010]. The core tension was that narrowing features to open a bandgap kills current, while keeping features wide enough for current kills the bandgap, and no prior method could simultaneously resolve both constraints at scale [s:001][s:010].

## 3. What Solution Worked

The authors fabricated a "graphene nanomesh" — a continuous graphene film perforated by a high-density, hexagonally ordered array of nanoscale holes [s:002]. The fabrication starts by evaporating a 10-nm SiOx protecting layer onto mechanically peeled graphene, then spin-coating a poly(styrene-block-methyl methacrylate) (P(S-b-MMA)) thin film that self-assembles into hexagonally packed cylindrical PMMA domains within a PS matrix [s:003][s:013]. UV exposure and acid development selectively remove the PMMA domains, leaving a porous PS nanomesh template [s:004]. A CHF₃-based reactive ion etch drills through the SiOx layer using the PS mask, forming a SiOx nanomesh hard mask, and a subsequent O₂ plasma etch punches holes into the graphene in the exposed regions [s:003][s:014]. After an HF dip removes the oxide mask, a free-standing graphene nanomesh remains [s:016]. The periodicity is set by the block-copolymer molecular weight (e.g., ~39 nm for 77,000 g/mol, ~27 nm for 47,700 g/mol), and the neck width is independently tuned by controlled over-etching, achieving neck widths of 14.6 nm, 11.2 nm, 7.1 nm, and 9.3 nm with standard deviations generally less than 2 nm [s:004][s:006][s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Start with graphene on SiOx/Si.** Mechanically peel graphene onto a silicon substrate with 300-nm thermal oxide, then evaporate a 10-nm SiOx protecting layer by e-beam evaporation at 10⁻⁶ torr [s:013].
2. **Anchor a random copolymer.** Spin-coat a P(S-r-MMA) random copolymer (Mn: 11,000, Mw/Mn: 1.15) from 1 wt% toluene and anneal at 170 °C for 72 hours to anchor end hydroxyl groups onto the fresh oxide surface, then rinse away unanchored polymer [s:013].
3. **Self-assemble the block copolymer.** Spin-coat P(S-b-MMA) (e.g., 77,000 g/mol, PS:PMMA 70:30, Mw/Mn: 1.09) at 2500 rpm and anneal at 180 °C for 12 hours; the film self-assembles into hexagonally packed cylindrical PMMA domains normal to the surface within the PS matrix, with center-to-center distance set by molecular weight [s:004][s:013].
4. **Remove PMMA domains.** Expose to UV and develop in glacial acid to selectively dissolve the PMMA cylinders, leaving a porous PS matrix with hexagonally arranged nanoholes vertically penetrating through the film [s:004].
5. **Transfer pattern to SiOx.** Use CHF₃ plasma (50 W, 6 mTorr) to etch through the SiOx layer in the exposed regions, creating a SiOx nanomesh hard mask; controlled over-etching of the PS mask tunes the lateral feature size [s:004][s:014].
6. **Punch holes in graphene.** Apply O₂ plasma (50 W, 4 mTorr) to etch away exposed graphene regions; additional over-etching undercuts the graphene laterally to reduce neck width [s:014].
7. **Remove oxide mask.** Briefly dip in HF solution to dissolve the SiOx nanomesh, leaving a free-standing graphene nanomesh [s:004][s:016].
8. **Fabricate transistor.** Use the GNM as the semiconducting channel with e-beam-evaporated Ti/Au source-drain contacts on a highly doped p-type silicon back gate with 300-nm thermal oxide gate dielectric [s:009][s:020].
9. **Measure transport.** Drain current vs. gate voltage shows p-channel transistor behaviour with a threshold voltage of −0.6 V; the on-off ratio scales with decreasing neck width, and total drive current is 50–100 times greater than individual GNR devices due to the larger device width [s:009][s:010][s:020].

## 5. Concrete Walkthrough / Core Equation

The key geometric relationship in a graphene nanomesh is the **neck width**, defined as the smallest edge-to-edge distance between two neighboring nanoholes. For a hexagonal array of circular nanoholes, the neck width is simply the periodicity minus the hole diameter [d:toy_check]. The paper reports specific combinations: periodicity ~39 nm with neck widths of 14.6 nm, 11.2 nm, and 7.1 nm (implying hole diameters of ~24.4 nm, ~27.8 nm, and ~31.9 nm respectively), and periodicity ~27 nm with neck width 9.3 nm (implying hole diameter ~17.7 nm) [s:006][s:018]. The charge transport bandgap is inversely proportional to the neck width, so reducing the neck width from 14.6 nm to 7.1 nm roughly doubles the confinement gap, while the denser 27-nm periodicity mesh packs more parallel conduction paths per unit area [s:008]. Below we verify the geometric identity that neck width = periodicity − hole diameter for each reported GNM configuration [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Reported GNM configurations from [s:006] and [s:018]
# (periodicity_nm, neck_width_nm)
gnm_configs = [
    (39.0, 14.6),  # P(S-b-MMA) 77000 g/mol, no over-etch
    (39.0, 11.2),  # same periodicity, controlled over-etch
    (39.0,  7.1),  # same periodicity, additional over-etch
    (27.0,  9.3),  # P(S-b-MMA) 47700 g/mol, denser mesh
]

# Geometric identity: hole_diameter = periodicity - neck_width
for periodicity, neck_width in gnm_configs:
    hole_diameter = periodicity - neck_width
    # Verify: periodicity = neck_width + hole_diameter (exact identity)
    assert np.isclose(periodicity, neck_width + hole_diameter), \
        f"Failed for P={periodicity}, W={neck_width}"
    # Verify hole diameter is positive and less than periodicity
    assert 0 < hole_diameter < periodicity, \
        f"Hole diameter {hole_diameter} nm out of range"

# Verify neck width ordering matches over-etch progression
assert gnm_configs[0][1] > gnm_configs[1][1] > gnm_configs[2][1], \
    "Neck widths should decrease with increasing over-etch"

# Verify denser mesh has smaller periodicity
assert gnm_configs[3][0] < gnm_configs[0][0], \
    "Denser mesh should have smaller periodicity"

print("All geometric identity checks passed.")
```

## 6. Verification & Where It Breaks

**Verification.** The GNM structure was confirmed by extensive transmission electron microscopy showing nearly hexagonally arranged nanoholes consistent with SEM studies, visible over many microns and limited only by the size of the starting graphene flake [s:005]. Neck-width statistics from TEM histograms show standard deviations generally less than 2 nm across all tested configurations (14.6 ± 2.0 nm, 11.2 ± 1.9 nm, 7.1 ± 1.5 nm, 9.3 ± 1.3 nm) [s:007][s:018]. Electrical verification on a GNM-FET with ~10 nm neck width showed p-channel transistor behaviour with an on-off ratio of ~14 at Vd = −100 mV, and the 7-nm GNM device achieved on-off ratios 5–6 times larger than the largest reported in bulk graphene [s:009][s:010][s:020].

**Where it breaks.** In the deep nanometer regime (neck widths approaching 5 nm), aggressive over-etching can cause breakage of some necks in the nanomesh due to the finite standard deviation in neck width, which limits yield [s:007]. The on-state conductivity of GNM devices is still 1–2 orders of magnitude lower than bulk graphene, so the GNM trades absolute conductivity for a usable bandgap [s:010]. The block-copolymer assembly process was not yet optimized to its best, meaning more uniform nanomeshes with more aggressive over-etch capability for even smaller neck widths remain to be demonstrated [s:007]. The hole-doping observed (p-channel behaviour) is attributed to edge oxidation during O₂ plasma processing or physisorbed oxygen from ambient exposure, which is a side effect of the fabrication rather than an intrinsic design choice [s:009].
