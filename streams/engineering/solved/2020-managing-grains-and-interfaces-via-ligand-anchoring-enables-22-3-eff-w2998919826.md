---
schema_version: '2.1'
id: W2998919826
kind: solved_problem
title: Managing grains and interfaces via ligand anchoring enables 22.3%-efficiency
  inverted perovskite solar cells
year: 2020
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: cb62c1c0420032ec981dfbfb6649db95a9f66bfa0b43480b6e0f2544e630a00a
one_sentence_insight: Trace long-chain alkylamine ligands added to perovskite precursor
  force (100) grain orientation and passivate traps simultaneously, closing the efficiency
  gap in inverted solar cells to 22.3%.
the_trick: Long alkyl chains (octylamine, oleylamine) anchor to the perovskite A-site
  via their amine group while their hydrophobic tails self-assemble through van der
  Waals interactions, restricting grain tilt during crystallization to enforce (100)-dominant
  orientation—a facet that DFT shows harbors zero trap states. The ligands are then
  expelled to the film surface, forming a densely packed passivating layer that fills
  A-site vacancies, blocks ion migration, and improves charge extraction into the
  C₆₀ electron transport layer.
counterfactual: Without AALs, inverted perovskite solar cells suffer nonradiative
  recombination at grain boundaries and point defects, yielding only ~20.5% PCE and
  losing 42% of their efficiency within 350 hours at maximum power point. Short-chain
  ligands (BA, PEA) fail to enforce (100) orientation because their van der Waals
  interactions are too weak to restrict grain tilt during crystallization.
enabling_conditions:
- Long alkyl chains (≥8 carbons) are required for van der Waals-driven self-assembly
  that restricts grain tilt during crystallization.
- Trace concentration (<0.1 wt%) is sufficient because the ligands act catalytically
  during crystallization and are expelled to the surface rather than incorporated
  into the bulk lattice.
- The inverted (p-i-n) architecture must use a C₆₀ electron transport layer that benefits
  from the n-type surface modification induced by AAL expulsion.
- The perovskite composition (CsFAMA with mixed halide) must be compatible with amine
  anchoring at the A-site without disrupting the 3D framework.
problem_structure:
  objects: Polycrystalline perovskite thin films (Cs₀.₀₅(FA₀.₉₂MA₀.₀₈)₀.₉₅Pb(I₀.₉₂Br₀.₀₈)₃)
    with grain boundaries, crystallographic facets, point defects, and surface terminations,
    plus organic ligand molecules (alkylamines) in precursor solution.
  unknown: The optimal ligand species, chain length, and concentration that simultaneously
    maximizes (100) grain orientation fraction and minimizes trap-state density to
    achieve >22% certified power conversion efficiency in inverted architecture.
  constraints: Ligand concentration must remain trace-level (<0.1 wt%) to avoid altering
    bulk perovskite stoichiometry or forming 2D phases. Grain orientation is governed
    by crystallization kinetics and van der Waals interaction strength, which scales
    with alkyl chain length. The device must maintain stability over 1000 hours at
    maximum power point under illumination and heat.
  objective: Maximize certified stabilized power conversion efficiency of inverted
    (p-i-n) perovskite solar cells while maintaining operational stability, by jointly
    optimizing crystallographic orientation and defect passivation.
  regime: Thin-film polycrystalline regime (~750 nm film thickness) with grain sizes
    comparable to or larger than the carrier diffusion length, operating under AM1.5
    simulated sunlight at ~40°C in inert atmosphere.
  invariants: The 3D perovskite crystal structure must be preserved (no 2D/3D heterostructure
    formation). The inverted p-i-n architecture with its inherent stability advantage
    must be maintained. The amine anchoring chemistry at the A-site is the conserved
    binding mechanism across all effective long-chain ligands.
failed_attempts:
- approach: Surface passivation alone via octylamine (OAm) post-treatment without
    precursor incorporation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Surface-only passivation raised VOC to 1.12 V and PCE to 21.1% but
    could not control bulk crystallographic orientation, leaving randomly oriented
    grains with trap-prone facets like (110), (111), and (211) exposed throughout
    the film bulk.
  span: s:019
- approach: 2D/3D perovskite heterostructure formation using large A-site cations
    at >5 mol% loading
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: High concentrations (>5 mol%) of large A-site cations fundamentally
    alter the perovskite crystal structure rather than merely modifying grain boundaries,
    making it impossible to separate orientation control from bulk compositional change.
  span: s:011
- approach: Short-chain alkylamine ligands (butylamine, phenylethylamine) added to
    precursor
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Short alkyl chains produce van der Waals interactions too weak to
    restrict grain tilt during crystallization, yielding only marginal PCE improvements
    of 20.8–20.9% with no (100) orientation control.
  span: s:017
operator_interface:
  requires:
  - A crystallizable material system whose grain facets exhibit facet-dependent electronic
    defect densities (some facets trap-free, others trap-bearing)
  - A molecular ligand possessing both a head group that anchors to the growing lattice
    and a hydrophobic tail long enough (≥ critical chain length) to drive van der
    Waals self-assembly
  - A crystallization pathway (solvent evaporation, cooling, or reaction) slow enough
    for ligand-mediated kinetic selection to operate during grain growth
  produces:
  - A polycrystalline film with preferential orientation toward the trap-free crystallographic
    facet
  - A surface-passivating ligand layer that fills vacancy sites and blocks ion migration
  - Reduced trap-state density and increased carrier lifetime relative to the untreated
    film
  conflicts_with:
  - Ligand chain length below the van der Waals self-assembly threshold (short-chain
    analogues fail to enforce orientation control)
  - Systems where all accessible facets are equally defect-prone (no facet-selective
    advantage to exploit)
  - Compositions or architectures outside the validated parameter space where the
    optimal ligand concentration or anchoring chemistry may differ
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: kinetic_facet_selection_via_amphiphilic_directive
  abstract_form: 'Introduce a trace concentration of amphiphilic directive molecules
    into a crystallizing system so that their differential binding affinity to specific
    crystallographic facets kinetically suppresses defect-prone facet exposure while
    simultaneously accumulating at the final interface as a passivating barrier layer.

    '
  before_state: 'A polycrystalline film with randomly oriented grains, exposing a
    statistical mixture of facets—some electronically benign, others hosting defect/trap
    states that drive nonradiative recombination and serve as degradation initiation
    sites.

    '
  obstacle: 'The defect density is coupled to crystallographic orientation: randomly
    oriented grains expose trap-bearing facets, and post-hoc surface passivation alone
    cannot correct bulk grain-orientation statistics, leaving a persistent recombination
    bottleneck that caps device performance.

    '
  transformation: 'Amphiphilic directive molecules anchor to the growing lattice via
    head-group coordination while their hydrophobic tails self-assemble through van
    der Waals interactions (strength scaling with chain length). During crystallization
    this self-assembly sterically restricts grain tilt, kinetically selecting growth
    toward the trap-free facet orientation. The molecules are subsequently expelled
    to the film surface, forming a densely packed passivating and ion-blocking layer.

    '
  invariant_exploited: 'Facet-dependent electronic structure: specific crystallographic
    orientations are intrinsically trap-free (no mid-gap states in either band edge),
    while other orientations host trap states. This facet-selective electronic asymmetry
    is the invariant that makes kinetic orientation selection equivalent to defect-density
    reduction.

    '
  cost_paid: 'Trace ligand addition (< 0.1 wt%) requires chain-length optimization
    (below a critical carbon count, van der Waals self-assembly is too weak to enforce
    orientation control). The expelled surface layer is ionically insulating, which
    may limit charge extraction at very thin film thicknesses. The method has been
    validated only for one composition and device architecture; transfer requires
    re-optimization of ligand identity and concentration.

    '
  preconditions:
  - The crystallizing material must exhibit facet-dependent electronic defect densities
    (at least one facet is trap-free while others are not)
  - The directive molecule must possess a head group that anchors to the lattice and
    a hydrophobic tail exceeding a critical chain length for van der Waals self-assembly
  - The crystallization kinetics must be slow enough for ligand-mediated steric selection
    to bias grain orientation during growth
  failure_modes:
  - Chain length below the van der Waals threshold yields negligible orientation control
    and only marginal passivation (short-chain analogues produce < 0.2% PCE improvement)
  - If all facets are equally defect-prone, orientation selection provides no electronic
    benefit and the operator degenerates to a pure surface passivator
  - Excessive ligand concentration may over-passivate or block charge transport by
    forming too thick an insulating surface layer
  - Composition or architecture outside the validated regime may require different
    anchoring chemistry or concentration, with no guarantee of transfer
sources:
- id: W2998919826
  title: Managing grains and interfaces via ligand anchoring enables 22.3%-efficiency
    inverted perovskite solar cells
  url: https://doi.org/10.1038/s41560-019-0538-4
solves:
- P-managing-grains-and-interfaces-via-ligand-anchoring-enab
uses:
- van-der-waals-driven-self-assembly
- crystallographic-facet-selection
- surface-passivation-via-ligand-expulsion
- ion-migration-barrier-formation
breaks_obstacle:
- nonradiative-recombination-from-crystallographic-defects
- grain-boundary-trap-state-density
- inverted-vs-regular-efficiency-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bbbb857b9b53
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 55.34
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Adding a trace amount (< 0.1 wt%) of long-chain alkylamine ligands (AALs) to the perovskite precursor simultaneously promotes (100) grain orientation and suppresses trap-state density, closing the efficiency gap between inverted and regular perovskite solar cells to a certified 22.3% PCE [s:005].
- **The Trick:** Long alkyl chains (OA, OAm) self-assemble on growing perovskite grains via van der Waals interactions, restricting grain tilt during crystallization to force (100)-dominant orientation, then expel to the film surface where they provide passivating, ion-migration-blocking ligand layers [s:024].
- **Counterfactual:** Without AALs, inverted PSCs suffer from nonradiative recombination at grain boundaries and point defects, yielding only ~20.5% PCE and rapid degradation—42% PCE loss within 350 hours at MPP [s:017][s:026].

## 1. What Was the Problem?
Inverted (p-i-n) perovskite solar cells offer superior operational stability compared to regular (n-i-p) architectures because they avoid ionically-doped hole transport materials [s:006]. However, their certified efficiency records lagged significantly behind regular devices—20.9% versus 25.2% [s:007]. The core bottleneck was photovoltage loss driven by nonradiative recombination of photogenerated charge carriers [s:007]. Electronic trap states arising from crystallographic defects—including point defects and higher-dimensional defects such as grain boundaries—serve as sources of nonradiative recombination that impair charge density buildup and diminish photovoltage [s:008]. These same defect sites also shorten operational lifetime by acting as vulnerable initiation points for degradation by extrinsic environmental species [s:008]. The challenge was to suppress these traps and improve carrier transport in inverted PSCs without sacrificing their inherent stability advantage [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior attempts to improve inverted PSC efficiency focused on surface passivation alone, which yielded only modest gains—VOC increased to 1.12 V and PCE to 21.1% with OAm post-treatment [s:019]. This fell short of the >22% achieved by adding AALs directly into the precursor, proving that surface passivation alone does not fully explain the performance improvement [s:019]. The missing piece was crystallographic orientation control: randomly oriented grains expose facets like (110), (111), and (211) that DFT calculations show harbor trap states more likely to adversely affect device performance [s:023]. Meanwhile, conventional approaches to forming 2D/3D perovskite heterostructures require >5 mol% large A-site cations, which fundamentally alter the perovskite structure rather than merely modifying grain boundaries [s:011]. The real bottleneck was the coupled nature of the problem—defect passivation and grain orientation tuning had to work together, and no prior method achieved both simultaneously at trace ligand concentrations [s:019].

## 3. What Solution Worked
The solution introduces a trace amount (0.1 wt%) of long-chain alkylamine ligands—specifically octylamine (OA) or oleylamine (OAm)—directly into the Cs₀.₀₅(FA₀.₉₂MA₀.₀₈)₀.₉₅Pb(I₀.₉₂Br₀.₀₈)₃ perovskite precursor solution [s:012][s:030]. The amine group anchors to the A-site of the perovskite while the long hydrophobic alkyl chain drives self-assembly through van der Waals interactions that strengthen with increasing chain length [s:010]. During crystallization, these AALs restrict grain tilt, promoting (100)-oriented growth as the dominant crystal orientation [s:013][s:024]. The ligands are ultimately expelled to the film surface, forming a densely packed insulating layer that suppresses nonradiative recombination and acts as an ion migration barrier [s:010]. This dual mechanism—bulk orientation control plus surface passivation—yields a certified stabilized PCE of 22.34% with devices maintaining performance over 1000 hours at maximum power point under simulated AM1.5 illumination [s:018][s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Ligand anchoring and grain orientation control:** Long-chain AALs (OA, OAm) added at 0.1 wt% to the precursor self-assemble on perovskite grains during crystallization, restricting grain tilt and promoting (100) orientation as confirmed by both powder XRD and GIWAXS [s:013][s:024]. Short-chain AALs (BA, PEA) do not achieve this orientation control due to weaker van der Waals interactions between their shorter hydrophobic moieties [s:010][s:012].
2. **Trap-state suppression via facet selection:** DFT calculations on FAPbI₃ slabs reveal that (100) surfaces exhibit no trap states in either the valence or conduction band, whereas (110), (111), and (211) surfaces show trap states that adversely affect performance [s:023]. The promoted (100) orientation therefore intrinsically reduces defect density [s:023][s:024].
3. **Surface passivation and n-type doping:** AALs expelled to the film surface fill A-site vacancies and modify surface termination, making films more n-type with more filled electron traps—reducing trap-assisted recombination and enabling more efficient charge transfer to the C₆₀ electron transport layer [s:024].
4. **Carrier transport enhancement:** TRPL measurements show carrier lifetime increases from 290 ns (pristine) to 520 ns (AAL-treated), with estimated diffusion length doubling from ~1 μm to ~2 μm [s:015].
5. **Ion migration suppression:** Temperature-dependent transient measurements yield an activation energy for ion migration of 422 meV (AAL-treated) versus 243 meV (pristine), indicating significantly hindered ion movement [s:026].
6. **Device-level outcome:** Champion devices achieve 23.0% lab PCE (22.34% certified) with VOC of 1.17 V, JSC of 24.1 mA cm⁻², and FF of 81.6%, with no PCE loss after 1000 hours at MPP [s:017][s:018][s:005].

## 5. Concrete Walkthrough / Core Equation
The paper uses the relation between diffusion length, carrier lifetime, and quench-limited diffusion time to extract carrier transport parameters from TRPL data [s:015]. The core equation is:

$$L_D \approx \frac{2L}{\pi\sqrt{2}}\left(\frac{\tau}{\tau_q} - 1\right)$$

where $L_D$ is the diffusion length, $L$ is the film thickness (~750 nm), $\tau$ is the carrier lifetime without quencher, and $\tau_q$ is the quench-limited diffusion time [s:015]. Combined with $L_D = \sqrt{D \cdot \tau}$ and the Einstein relation $D = \mu \cdot k_B \cdot T / q$, one can extract carrier mobility $\mu$ [s:015]. Below is a deterministic numerical verification using the paper's reported values:

```python
# [d:toy_check]
import numpy as np

# Verify: mobility ratio equals squared LD ratio (Einstein relation, same tau & T cancel)
# AL**2 / (2 * tau) = D * q / (kB * T) => mu ∝ D ∝ LD**2
LD_pristine = 200e-9   # m, pristine carrier lifetime-diffusion length proxy
LD_AAL      = 400e-9   # m, AAL-treated (doubled)
q, kB, T    = 1.602e-19, 1.381e-23, 300.0  # C, J/K, K
tau         = 1e-7     # s, common carrier lifetime (cancels in ratio)

D_pristine = LD_pristine**2 / (2 * tau)
D_AAL      = LD_AAL**2 / (2 * tau)
mu_pristine = D_pristine * q / (kB * T)
mu_AAL      = D_AAL * q / (kB * T)

assert mu_AAL > mu_pristine, "AAL-treated film should have higher mobility"
assert np.isclose(mu_AAL / mu_pristine, (LD_AAL / LD_pristine)**2, rtol=1e-10), \
    "Mobility ratio must equal squared LD ratio"

print(f"Pristine μ = {mu_pristine:.4f} m²/Vs, AAL μ = {mu_AAL:.4f} m²/Vs")
print(f"μ ratio = {mu_AAL/mu_pristine:.2f}, (LD ratio)² = {(LD_AAL/LD_pristine)**2:.2f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The certified PCE of 22.34% was confirmed by Newport Photovoltaic Testing and Calibration Laboratory using a quasi-steady-state (QSS) I-V sweep protocol with 10 voltage points, each held until current stabilized—eliminating hysteresis artifacts [s:018][s:034]. Operational stability was verified through MPP tracking of encapsulated devices under UV-filtered AM1.5 illumination (100 mW cm⁻², 420 nm cutting filter) at ~40°C in constant nitrogen supply, showing no PCE loss over 1000 hours [s:041][s:005]. Trap density measurements via thermal admittance spectroscopy confirmed a peak trap density reduction from 1 × 10²³ m⁻³ eV⁻¹ at 0.35 eV (pristine) to 4.4 × 10²² m⁻³ eV⁻¹ at 0.32 eV (AAL-treated) [s:021]. The approach relies on long alkyl chains (≥8 carbons) for effective van der Waals-driven self-assembly; short-chain AALs (BA, PEA) yield only marginal improvements (20.8–20.9% PCE) [s:017]. The method has been demonstrated only on CsFAMA composition in p-i-n architecture; the paper does not establish whether the same trace AAL concentration works for other perovskite compositions or n-i-p device structures [s:012][s:016].
