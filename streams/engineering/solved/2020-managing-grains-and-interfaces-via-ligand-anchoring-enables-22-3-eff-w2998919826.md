---
schema_version: '2.1'
id: W2998919826
kind: solved_problem
title: Managing grains and interfaces via ligand anchoring enables 22.3%-efficiency inverted perovskite
  solar cells
year: 2020
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: cb62c1c0420032ec981dfbfb6649db95a9f66bfa0b43480b6e0f2544e630a00a
one_sentence_insight: Trace long-chain alkylamine ligands in the perovskite precursor enforce (100) grain
  orientation and eliminate facet-dependent trap states, closing the efficiency gap between inverted and
  regular perovskite solar cells to 22.3% certified PCE.
the_trick: Long alkyl chains (≥8 carbons) anchor to A-site vacancies via their amine group and self-assemble
  on growing perovskite grains through van der Waals interactions, physically restricting grain tilt so
  that (100) facets dominate—DFT confirms these facets host zero mid-gap trap states unlike (110), (111),
  and (211). Expelled ligands simultaneously form a dense insulating surface layer that passivates residual
  defects and raises ion-migration activation energy from 243 meV to 422 meV, locking in both electronic
  quality and operational stability.
counterfactual: Without AALs, grains retain random crystallographic orientations exposing defect-prone
  facets, yielding ~4× higher trap-state density in the 0.32–0.4 eV region, only 20.5% PCE, and rapid
  42% efficiency loss within 350 hours at maximum power point.
enabling_conditions:
- Long alkyl chain length (≥8 carbons) to generate sufficient van der Waals interaction strength for grain-tilt
  restriction
- Trace precursor incorporation (≤0.3 mol%) rather than post-treatment surface passivation, to simultaneously
  control bulk orientation and surface passivation
- FAPbI₃-based CsFAMA composition in p-i-n architecture where (100) facet trap-state elimination is most
  impactful
problem_structure:
  objects: Polycrystalline perovskite thin-film grains with facet-dependent surface defect densities,
    charge-carrier populations (electrons and holes), grain boundaries, and mobile ionic species within
    a p-i-n heterojunction device stack.
  unknown: The optimal grain crystallographic orientation distribution and surface defect passivation
    profile that jointly minimize non-radiative recombination and ion migration to maximize open-circuit
    voltage and operational lifetime.
  constraints: Additive concentration must remain below 0.3 mol% to avoid forming 2D/3D heterostructure
    phases; ligand chain length must exceed ~8 carbons for van der Waals self-assembly; the p-i-n architecture
    forbids ionically-doped hole transport layers that degrade stability in n-i-p devices.
  objective: Maximize certified stabilized power conversion efficiency and operational stability simultaneously
    by minimizing trap-state density and ion-migration rate through facet-selective defect elimination.
  regime: Thin-film polycrystalline regime at room-temperature processing with AM1.5G illumination; grain
    sizes in the micrometer range where grain-boundary and surface defect densities dominate over bulk
    point defects.
  invariants: The perovskite crystal structure (3D ABX₃) is preserved—no 2D phase forms at trace AAL concentrations;
    the p-i-n device architecture and its inherent stability advantage over n-i-p are maintained throughout
    processing.
failed_attempts:
- approach: Surface passivation by applying AALs as a post-treatment rather than mixing into the precursor
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Surface-only passivation improved VOC to 1.12 V and PCE to 21.1% but fell short of the
    >22% achieved by precursor incorporation, revealing that surface passivation alone cannot tune the
    bulk crystallographic grain orientation—a crucial additional degree of freedom needed to eliminate
    facet-dependent trap states throughout the film volume.
  span: s:019
- approach: Conventional 2D/3D perovskite heterostructure formation using large A-site cations
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Forming 2D/3D heterostructures requires >5 mol% large A-site cations, which fundamentally
    alter the perovskite crystal structure rather than merely selecting favorable grain orientation within
    the existing 3D phase, making the approach incompatible with preserving the high-quality 3D absorber
    needed for record efficiencies.
  span: s:011
operator_interface:
  requires:
  - A crystalline film whose constituent facets exhibit facet-dependent defect or trap-state densities
    (some facets intrinsically defect-free, others hosting detrimental mid-gap states)
  - A molecular ligand with an anchoring head-group that binds to a specific crystallographic site and
    a sufficiently long hydrophobic tail (≥8 carbons) to generate cooperative van der Waals self-assembly
  - A growth or deposition process during which grain orientation can be kinetically influenced by surface-adsorbed
    species
  produces:
  - Preferential grain orientation toward the intrinsically defect-free facet, reducing trap-state density
    by ~4×
  - A densely packed expelled-ligand surface layer that simultaneously passivates residual defects and
    raises ion-migration activation energy (~1.7×)
  - Enhanced carrier lifetime (~9×) and diffusion length (~2×), translating to open-circuit-voltage gain
    and certified efficiency improvement
  conflicts_with:
  - Ligand chain length below the van der Waals cooperative threshold (short-chain analogues yield only
    marginal orientation control and negligible trap reduction)
  - Systems where all facets are equally defective or where no facet-selective defect asymmetry exists
    (the orientational-selection mechanism has no leverage)
  - Architectures or compositions outside the demonstrated parameter space (e.g., n-i-p structures or
    non-demonstrated A-site compositions) where the ligand anchoring chemistry may not be compatible
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Introduce a trace concentration of amphiphilic molecular agents that selectively anchor
    to specific crystallographic facets during growth, exploiting cooperative intermolecular self-assembly
    to bias the system toward a thermodynamically or kinetically preferred low-defect configuration while
    simultaneously passivating residual defects at the boundary.

    '
  before_state: 'A polycrystalline film with randomly oriented grains, where a subset of exposed facets
    hosts detrimental mid-gap electronic states (trap states) that drive non-radiative recombination and
    serve as initiation sites for degradation.

    '
  obstacle: 'Facet-dependent defect density creates a heterogeneous energy-landscape: some crystallographic
    orientations are intrinsically defect-free while others host trap states. Random grain orientation
    leaves many grains with defect-prone facets exposed, and conventional surface passivation alone cannot
    correct the bulk orientational disorder, leaving a performance ceiling.

    '
  transformation: 'A trace additive (below the threshold for phase-separation or secondary-phase formation)
    anchors to specific A-site vacancies via its head-group; its long hydrophobic tail then self-assembles
    via cooperative van der Waals interactions, sterically restricting grain tilt during growth to enforce
    preferential alignment toward the defect-free facet. Expelled molecules form a dense surface layer
    that passivates remaining defects and raises the activation barrier for ion migration.

    '
  invariant_exploited: 'The intrinsic asymmetry in surface defect density across different crystallographic
    facets of the same crystal structure—specifically, that at least one facet orientation is free of
    mid-gap trap states while others are not—provides a selectable target for orientational biasing.

    '
  cost_paid: 'The additive must be kept below a concentration threshold (~0.3 mol%) to avoid forming a
    secondary phase that would alter the bulk crystal structure; chain length must exceed a cooperative
    self-assembly threshold (~8 carbons) to generate sufficient van der Waals interaction strength, narrowing
    the viable ligand library. The expelled surface layer is insulating, imposing a small trade-off in
    charge extraction at the interface.

    '
  preconditions:
  - The crystalline material must exhibit facet-dependent surface defect densities with at least one intrinsically
    low-defect facet
  - A molecular species must exist with site-selective anchoring capability and a tail long enough for
    cooperative intermolecular assembly
  - The film formation process must occur under conditions (solvent, temperature, kinetics) that permit
    kinetic orientational control by surface-adsorbed species
  failure_modes:
  - Short-chain ligands fail to generate sufficient cooperative van der Waals interactions, yielding negligible
    orientational bias and only marginal defect reduction
  - Exceeding the concentration threshold triggers secondary-phase formation (e.g., low-dimensional perovskite),
    fundamentally altering the bulk structure rather than merely selecting orientation
  - In materials where all facets are equally defective or where no facet-selective defect asymmetry exists,
    the orientational-selection mechanism provides no leverage
  - The insulating expelled-ligand surface layer can limit charge extraction if too thick or too densely
    packed, imposing a trade-off between passivation and transport
sources:
- id: W2998919826
  title: Managing grains and interfaces via ligand anchoring enables 22.3%-efficiency inverted perovskite
    solar cells
  url: https://doi.org/10.1038/s41560-019-0538-4
solves:
- P-managing-grains-and-interfaces-via-ligand-anchoring-enab
uses:
- facet-selective-defect-elimination
- self-assembled-orientational-alignment
- surface-passivation-and-migration-barrier
breaks_obstacle:
- facet-dependent-trap-state-density
- non-radiative-recombination-voltage-loss
- ion-migration-degradation-instability
depends_on: []
combines_with:
- W2896968078
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 53.72
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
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
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Adding a trace amount (0.1 wt%) of long-chain alkylamine ligands (AALs) to the perovskite precursor simultaneously promotes (100) grain orientation and suppresses trap-state density, closing the efficiency gap between inverted (p-i-n) and regular (n-i-p) perovskite solar cells to a certified 22.3% PCE [s:005].
- **The Trick:** Long alkyl chains (OA, OAm) self-assemble on growing perovskite grains via van der Waals interactions, restricting grain tilt during growth to enforce a dominant (100) orientation that DFT shows has no mid-gap trap states, while the expelled surface ligand layer passivates remaining defects and blocks ion migration [s:010][s:023][s:024].
- **Counterfactual:** Without AALs, the perovskite film retains random grain orientations with high trap-state density (~4× higher in the 0.32–0.4 eV energy region), yielding only 20.5% PCE and rapid 42% efficiency loss within 350 hours at MPP [s:017][s:021][s:026].

## 1. What Was the Problem?
Inverted (p-i-n) perovskite solar cells offer superior operational stability compared to regular (n-i-p) architectures because they avoid ionically-doped hole transport materials [s:006]. However, their certified efficiency records lagged significantly behind: 20.9% for inverted versus 25.2% for regular structures [s:007]. The key factor behind this inferior performance was photovoltage loss driven by non-radiative recombination of photogenerated charge carriers [s:007]. Electronic trap states arising from crystallographic defects—including point defects and higher-dimensional defects such as grain boundaries—serve as sources of non-radiative recombination [s:008]. These defect sites not only suppress photovoltage but also shorten operational lifetime by acting as vulnerable initiation sites for degradation by extrinsic environmental species [s:008]. The challenge was to suppress these traps and improve carrier transport in inverted PSCs without sacrificing their inherent stability advantage [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Various attempts had been made to address non-radiative recombination in inverted PSCs, but the PCE gap persisted [s:007]. Surface passivation alone—applying AALs as a post-treatment rather than mixing them into the precursor—improved VOC to 1.12 V and PCE to 21.1%, but this fell short of the >22% achieved by precursor incorporation [s:019]. This gap revealed that surface passivation by itself does not fully explain the performance improvement; a crucial additional role is tuning the crystallographic orientation of the perovskite film [s:019]. Furthermore, conventional approaches to forming 2D/3D perovskite heterostructures require >5 mol% large A-site cations, which fundamentally alter the perovskite structure [s:011]. The real bottleneck was the facet-dependent surface defect density: DFT calculations showed that (110), (111), and (211) surfaces host trap states that adversely affect device performance, while the (100) surface has no such trap states [s:023]. Random grain orientation in pristine films thus left many grains with defect-prone facets exposed [s:024].

## 3. What Solution Worked
The solution was adding a trace amount (0.1 wt%) of long-chain alkylamine ligands—specifically octylamine (OA) or oleylamine (OAm)—directly into the perovskite precursor solution [s:012][s:030]. These AALs possess a long alkyl hydrophobic chain and an amine group capable of anchoring to the A-site of the perovskite [s:010]. During film growth, the long alkyl chains self-assemble on perovskite grains, restricting grain tilt and promoting (100) orientation, as confirmed by both powder XRD and GIWAXS [s:013]. The trace concentration (<0.3 mol%) is far below the >5 mol% needed for 2D/3D heterostructure formation, and no 2D component signal was detected [s:011][s:013]. The resulting films exhibited a carrier lifetime of 1049 ns (OAm) versus 114 ns for pristine films, a diffusion length of ~2 μm versus ~1 μm, and a peak trap density reduced from 1 × 10²³ m⁻³ eV⁻¹ to 4.4 × 10²² m⁻³ eV⁻¹ at shallower energy [s:012][s:015][s:021]. Champion devices reached 23.0% PCE (lab-measured) and 22.34% certified stabilized PCE [s:017][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Ligand anchoring and grain orientation control:** AALs anchor to A-site vacancies via their amine group; the long alkyl chains then self-assemble via van der Waals interactions (which strengthen with chain length), restricting grain tilt during growth and enforcing (100) orientation [s:010][s:024].
2. **Facet-selective trap elimination:** DFT calculations on FAPbI₃ slabs show that (100) surfaces have no trap states in either the valence or conduction band, whereas (110), (111), and (211) surfaces host detrimental trap states [s:023]. Promoting (100) orientation thus intrinsically reduces defect density [s:024].
3. **Surface passivation and ion-migration barrier:** As growth proceeds, expelled AALs form a densely packed insulating layer on the film surface that suppresses non-radiative recombination and acts as an ion migration barrier [s:010]. The ion migration activation energy increased from 243 meV (pristine) to 422 meV (AAL-treated) [s:026].
4. **Enhanced carrier transport:** The combined reduction in trap density and improved grain orientation yielded carrier mobility and diffusion length enhancements, translating into a 110 mV VOC improvement and a champion PCE of 23.0% [s:015][s:017].
5. **Operational stability:** Encapsulated AAL-treated devices showed no PCE loss after 1000 hours at MPP under simulated AM1.5 illumination, while pristine devices lost 42% of initial PCE within 350 hours [s:026].

## 5. Concrete Walkthrough / Core Equation
The paper uses the relation $L_D = \sqrt{D \cdot \tau}$ combined with the Einstein relation $D = \mu \cdot k_B T / q$ to extract carrier mobility from measured diffusion lengths and lifetimes [s:015]. We verify this identity with a toy numerical check using the paper's reported values for the AAL-treated film: diffusion length $L_D \approx 2\;\mu\text{m}$, carrier lifetime $\tau = 520\;\text{ns}$, and room temperature $T = 300\;\text{K}$ [s:015][d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Constants and measured values from the paper [s:015]
kB = 1.380649e-23   # Boltzmann constant (J/K)
T  = 300.0           # Temperature (K)
q  = 1.602176634e-19 # Elementary charge (C)

# Measured quantities for AAL-treated film [s:015]
tau = 520e-9         # carrier lifetime (s)
LD  = 2e-6           # diffusion length (m)

# Einstein relation: D = mu * kB * T / q
# Diffusion relation: LD = sqrt(D * tau)
# => D = LD^2 / tau
D_measured = LD**2 / tau

# Solve for mobility: mu = D * q / (kB * T)
mu = D_measured * q / (kB * T)

# Verify the identity LD = sqrt(mu * kB * T / q * tau)
LD_check = np.sqrt(mu * kB * T / q * tau)

assert np.isclose(LD_check, LD, rtol=1e-10), \
    f"Identity failed: {LD_check} != {LD}"
print(f"Diffusion coefficient D = {D_measured:.3e} m^2/s")
print(f"Carrier mobility mu     = {mu:.4e} m^2/(V·s)")
print(f"LD identity verified:   {LD_check:.3e} m == {LD:.3e} m")
```

## 6. Verification & Where It Breaks
The certified stabilized PCE of 22.34% was confirmed by Newport Photovoltaic Testing and Calibration Laboratory using a quasi-steady-state (QSS) I-V sweep protocol with 10 voltage points, each held until current stabilized [s:018][s:034]. Trap-state density profiles were independently verified by thermal admittance spectroscopy (TAS) across 280–320 K, showing consistent ~4× reduction in the 0.32–0.4 eV energy region for AAL-treated devices [s:021]. The approach relies on long alkyl chains (≥8 carbons, as in OA and OAm); short-chain AALs (BA, PEA) yielded only marginal improvements (20.8–21.3% PCE) because their weaker van der Waals interactions fail to enforce (100) orientation effectively [s:012][s:017]. The method has been demonstrated on CsFAMA composition in p-i-n architecture; extension to other compositions or n-i-p structures is not established in the paper [s:016]. The stability test was conducted at ~40 °C under UV-filtered illumination with encapsulation; long-term behavior under harsher conditions (e.g., 70–75 °C without encapsulation) was not reported here [s:041][s:042].
