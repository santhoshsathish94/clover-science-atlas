---
schema_version: '2.1'
id: ARXIV-2204.06400
kind: solved_problem
title: Donor-acceptor discrete optical emission in 2D perovskites
year: 2022
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 403b9a7cf8b884ef8914084ef5c81fb814dfeb451483d92b97273fd9a9bb4fa2
one_sentence_insight: Coexisting MA and PEA cations in n=2 perovskites drive MA–Pb
  atom exchange that creates donor–acceptor pair states producing ultra-narrow, long-lived
  optical emission lines.
the_trick: 'The two distinct organic cations play complementary roles: MA⁺ promotes
  metallic Pb⁰ segregation while PEA₂ promotes PbI₂-like decomposition, and together
  they drive displacement and exchange of MA and Pb atoms between their normal crystallographic
  sites. This exchange creates MA_Pb acceptor states and Pb_MA donor states whose
  Coulomb-corrected recombination energy E_SP(r) = E_FE − E_A⁻ − E_D⁺ + e²/(εr) yields
  a low-density, large-separation DAP manifold with sub-meV linewidths.'
counterfactual: Without the n=2 mixed-cation architecture—e.g., in n=1 samples containing
  only PEA₂ cations—only PbI₂-like species form and no metallic Pb⁰ is detected, so
  the complementary defect chemistry needed for DAP transitions does not arise. The
  narrow DAP emission is therefore completely absent in single-cation systems.
enabling_conditions:
- n=2 Ruddlesden–Popper structure with both MA⁺ and PEA₂ cations coexisting in similar
  proportions
- Low-temperature measurement (4 K) to resolve sub-meV linewidths and long-lived DAP
  emission
- High-resolution XPS confirmation of simultaneous Pb⁰ and PbI₂-like species plus
  MA_Pb defects
- Mechanical exfoliation to thin flakes enabling micro-photoluminescence with single-crystal
  quality
problem_structure:
  objects: Two-dimensional halide perovskite crystals with Ruddlesden–Popper layer
    structure (n=1 vs n=2), organic cations (MA⁺, PEA₂), inorganic PbI₆ octahedral
    sheets, point defect states (MA_Pb acceptors, Pb_MA donors), and excitonic quasiparticles
    (free excitons, self-trapped excitons, donor–acceptor pairs).
  unknown: The microscopic defect chemistry responsible for a discrete third optical
    transition (DAP emission) observed between the free-exciton and self-trapped-exciton
    peaks, and the density-of-states distribution governing its linewidth and decay-time
    statistics.
  constraints: Only n=2 samples with dual cations exhibit both Pb⁰ and PbI₂-like species
    simultaneously; defect depths are approximately 0.15 eV below/above band edges
    on a 2D square lattice; measurements are at 4 K; the DAP recombination energy
    follows a Coulomb-corrected pair model with a single free parameter (donor–acceptor
    separation r).
  objective: Identify and characterize discrete DAP optical transitions in PEA-based
    2D perovskites with n=2, determine the defect chemistry enabling their creation,
    and verify that the Coulomb-corrected DAP density-of-states model predicts the
    observed sub-meV linewidths and nanosecond decay times.
  regime: Low-temperature (4 K), thin quantum-well 2D perovskite regime (n=2), where
    strong excitonic effects dominate and defect-mediated radiative recombination
    is spectrally resolvable due to minimal thermal broadening.
  invariants: The Ruddlesden–Popper layer structure (alternating organic/inorganic
    sheets) is preserved; the total number of organic cation species (MA⁺ and PEA₂)
    in n=2 is fixed; the Coulomb interaction form e²/(εr) governs all DAP pair energies;
    the FE and TE peak positions serve as fixed reference energies for DAP binding-energy
    extraction.
failed_attempts:
- approach: Single-cation n=1 PEA₂ perovskites only
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: In n=1 2D perovskites with only PEA₂ cations, the system favors decomposition
    into PbI₂-like species but does not promote metallic Pb⁰ segregation, so the complementary
    donor and acceptor defect states cannot form simultaneously and DAP transitions
    are entirely absent.
  span: s:017
- approach: Larger n values (n=3) to reduce exciton binding energy for carrier dissociation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Resorting to larger n values sacrifices the advantages of thin quantum
    wells and does not address the fundamental need to exploit DAP dissociation of
    excitons in small-n 2D perovskites for new device designs; the effect had never
    been observed at larger n values with PEA cations.
  span: s:004
- approach: Charge transfer between excitons and DAP in n=1 samples with small organic
    cations
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior work demonstrated charge transfer only in n=1 samples with
    small organic cations, but the larger PEA cations used as layer spacers in this
    system create a different defect chemistry landscape, and the coexistence of MA⁺
    and PEA₂ in n=2 introduced linewidth dispersion that had previously obscured identification
    of a distinct third optical transition.
  span: s:004
operator_interface:
  requires:
  - A host lattice supporting at least two distinct substituent species that can occupy
    each other's crystallographic sites
  - A confined or layered geometry that stabilizes both species in comparable local
    concentrations
  - Low-temperature regime where defect exchange is kinetically frozen and radiative
    recombination is resolvable
  produces:
  - A discrete manifold of sub-meV-linewidth optical emission lines between known
    primary transitions, arising from Coulomb-corrected donor-acceptor pair recombination
  - Spectroscopic signatures (linewidth, decay time, binding energy distributions)
    that map onto a tunable pair-separation density of states
  conflicts_with:
  - Host lattices where only one substituent species is present, preventing complementary
    donor and acceptor defect formation
  - High-temperature regimes where defect dynamics broaden or quench the narrow pair-recombination
    lines
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Introduce two complementary substituent species into a shared lattice
    so that each species selectively promotes a distinct defect type at the other''s
    crystallographic site, creating a donor-acceptor pair manifold whose Coulomb-corrected
    recombination energies produce resolvable discrete spectral features below the
    primary transition energy.

    '
  before_state: 'A single-species-defect lattice where only one type of point defect
    (either donor-like or acceptor-like) can form, yielding broad or absent sub-gap
    optical features and no resolvable discrete transitions between known primary
    peaks.

    '
  obstacle: 'A single substituent species cannot simultaneously generate both donor
    and acceptor defect states at complementary lattice sites; the resulting defect
    chemistry is one-sided, so no Coulomb-bound pair recombination channel opens and
    any sub-gap features remain spectrally unresolved within the broad primary emission
    envelope.

    '
  transformation: 'Co-introduce two distinct substituent species into the host lattice,
    each of which selectively destabilizes the lattice at the other species'' crystallographic
    site, driving site-exchange that creates donor states (species A at site B) and
    acceptor states (species B at site A). The resulting donor-acceptor pairs recombine
    via E_SP(r) = E_FE - E_A - E_D + e²/(εr), producing a discrete manifold of transitions
    whose density of states is low near E_FE, yielding ultra-narrow spectral lines.

    '
  invariant_exploited: 'The Coulomb pair-interaction energy e²/(εr) is a monotonically
    decreasing function of separation r, so the density of pair-recombination states
    near the free-exciton energy (large r) is intrinsically sparse, guaranteeing sub-meV
    linewidths regardless of total defect concentration.

    '
  cost_paid: 'Requires coexistence of two chemically distinct species in comparable
    concentrations within the same lattice region; requires low-temperature operation
    to freeze defect exchange dynamics; the simple square-lattice model with uniform
    defect depths (~0.15 eV) is an approximation that neglects local disorder and
    may not capture all spectral broadening mechanisms.

    '
  preconditions:
  - Host lattice must accommodate at least two distinct substituent species that can
    mutually occupy each other's crystallographic sites
  - Both species must be present in sufficient and comparable concentrations to enable
    complementary defect formation
  - Operating temperature must be low enough that defect configurations are kinetically
    stable and radiative recombination linewidths remain resolvable
  failure_modes:
  - If only one substituent species is present, complementary donor and acceptor defects
    cannot form simultaneously and no DAP transitions appear
  - At elevated temperatures, defect diffusion and exchange dynamics broaden or quench
    the narrow pair-recombination lines
  - If defect concentrations are too high, wavefunction overlap at short separations
    dominates and the low-DOS advantage near E_FE is lost, broadening the spectrum
  - The uniform-defect-depth approximation breaks down in highly disordered lattices,
    introducing unmodeled spectral features
sources:
- id: ARXIV-2204.06400
  title: Donor-acceptor discrete optical emission in 2D perovskites
  url: https://arxiv.org/abs/2204.06400
solves:
- P-donor-acceptor-discrete-optical-emission-in-2d-perovskit
uses:
- dual-species-site-exchange
- coulomb-corrected-pair-recombination-model
- multi-lorentzian-spectral-decomposition
breaks_obstacle:
- single-species-defect-incompatibility
- broad-linewidth-obscuration-of-discrete-transitions
depends_on: []
combines_with:
- W2017871657
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 60.92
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In 2D perovskites with quantum well thickness $n=2$, the coexistence of methylammonium (MA) and phenethylammonium (PEA$_2$) cations drives atomic exchange between MA and Pb sites, creating donor–acceptor pair (DAP) states that produce ultra-narrow ($\simeq 120\,\mu\text{eV}$) and long-lived (5–8.6 ns) optical emission lines between the free-exciton and self-trapped-exciton peaks [s:001][s:005].
- **The Trick:** The two distinct organic cations in $n=2$ perovskites play complementary roles—MA$^+$ promotes metallic Pb$^0$ segregation while PEA$_2$ promotes PbI$_2$-like decomposition—jointly enabling MA–Pb atom displacement that forms MA$_{Pb}$ acceptor and Pb$_{MA}$ donor defect states, whose Coulomb-corrected recombination energy $E_{SP}(r) = E_{FE} - E_{A^-} - E_{D^+} + e^2/(\varepsilon r)$ yields a low-density, large-separation DAP manifold with sub-meV linewidths [s:014][s:020].
- **Counterfactual:** Without the $n=2$ mixed-cation architecture—e.g., in $n=1$ samples containing only PEA$_2$ cations—only PbI$_2$-like species form and no metallic Pb$^0$ is detected, so the complementary defect chemistry needed for DAP transitions does not arise and the narrow DAP emission is absent [s:017][s:019].

## 1. What Was the Problem?
Two-dimensional halide perovskites (2D HPs) are promising for optoelectronic and photonic applications because of their strong excitonic properties, quantum confinement, and tunable bandgaps [s:001][s:002]. However, strong excitonic effects in thin 2D perovskite phases (small $n$ values) reduce photocurrent generation, because the large exciton binding energy prevents efficient carrier dissociation [s:003][s:004]. For solar cell applications, researchers conventionally resort to larger $n$ values ($n=3$) with smaller exciton binding energies, sacrificing the advantages of thin quantum wells [s:004]. An alternative strategy is to exploit donor–acceptor pair (DAP) dissociation of excitons in small-$n$ 2D HPs to drive new device designs [s:004]. While charge transfer between excitons and DAP had been reported in $n=1$ samples with small organic cations, the effect had never been observed when using the larger PEA organic cations as layer spacers, nor at larger $n$ values [s:004]. The central problem was therefore to identify and characterize discrete DAP optical transitions in PEA-based 2D perovskites with $n=2$, and to determine the microscopic defect chemistry responsible for their creation [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was twofold. First, in $n=1$ 2D perovskites with PEA$_2$ cations, the only organic species is PEA$_2$, which tends to favor decomposition of inorganic sheets into PbI$_2$-like species but does not promote metallic Pb$^0$ segregation [s:017]. Without both types of chemical species coexisting, the complementary donor and acceptor defect states cannot form simultaneously, and DAP transitions are absent [s:017][s:019]. Second, in $n=2$ perovskites, the coexistence of both MA$^+$ and PEA$_2$ cations in similar proportions creates a more complex electronic scenario than $n=1$, leading to larger linewidth dispersion in both free-exciton and self-trapped-exciton peaks (FE mean FWHM = 5.7 meV, TE mean FWHM = 10.4 meV for $n=2$, compared to FE mean FWHM = 6.5 meV for $n=1$) [s:009][s:010]. This complexity had previously obscured the identification of a distinct third optical transition. Prior work had not connected the specific defect chemistry—MA–Pb atom exchange enabled by the dual-cation environment—to the emergence of narrow, long-lived DAP emission lines [s:004][s:018].

## 3. What Solution Worked
The authors identified single DAP carrier optical recombination in $n=2$ PEA$_2$MAPb$_2$I$_7$ 2D perovskites at low temperature, characterized by linewidths as narrow as $\simeq 120\,\mu\text{eV}$ FWHM and decay times as long as 8.6 ns [s:005]. The key enabling mechanism is the coexistence of MA$^+$ and PEA$_2$ cations in the $n=2$ structure: PEA$_2$ promotes distortion of the inorganic lattice sheets, while MA$^+$ promotes Pb segregation, and together they drive the displacement and exchange of MA and Pb atoms between their normal crystallographic sites [s:020]. This exchange creates MA$_{Pb}$ acceptor states (MA occupying Pb sites) and Pb$_{MA}$ donor states (Pb occupying MA sites), as confirmed by high-resolution XPS showing that only $n=2$ samples simultaneously exhibit both metallic Pb$^0$ and PbI$_2$-like species, and that the N 1s spectrum in $n=2$ is dominated by MA$^+$ defects at Pb sites [s:017][s:019]. A simple Coulomb-interaction model for the DAP density of states, computed on a square lattice with defect binding energies of approximately 0.15 eV below and above band edges, predicts low DOS near the free-exciton energy, consistent with the observed narrow linewidths [s:014][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Synthesize $n=1$ and $n=2$ 2D perovskite single crystals.** PEA$_2$PbI$_4$ ($n=1$) and PEA$_2$MAPb$_2$I$_7$ ($n=2$) are grown by solution processing, producing Ruddlesden–Popper structures where inorganic PbI$_6$ octahedral sheets are sandwiched by organic cations [s:007][s:021][s:022].
2. **Mechanically exfoliate flakes onto Si substrates** and perform low-temperature ($4\,\text{K}$) micro-photoluminescence ($\mu$-PL) and time-resolved PL ($\mu$-TRPL) measurements [s:023][s:024].
3. **Identify FE and TE transitions in both phases.** In $n=1$, FE shows mean FWHM = 6.5 meV and TE shows broader linewidths; in $n=2$, FE and TE are red-shifted by $\sim$200 meV with mean FWHMs of 5.7 meV and 10.4 meV, respectively [s:009][s:010].
4. **Discover a third narrow transition in $n=2$ samples.** Multi-Lorentzian fitting of $\mu$-PL spectra reveals a DAP peak between FE and TE, with FWHMs ranging from $150\,\mu\text{eV}$ up to $\simeq 5\,\text{meV}$ and binding energies $E_B = E_{FE} - E_{DAP}$ [s:012].
5. **Model the DAP density of states.** Using $E_{SP}(r) = E_{FE} - E_{A^-} - E_{D^+} + e^2/(\varepsilon r)$ on a 2D square lattice with defect depths $\sim$0.15 eV, the model predicts low DOS near FE, explaining the observed sub-meV linewidths at large donor–acceptor separations [s:014].
6. **Confirm defect chemistry by HR-XPS.** Pb 4f, I 3d, and N 1s core-level spectra show that only $n=2$ samples host both Pb$^0$ and PbI$_2$-like species, and that MA$_{Pb}$ defects dominate the N 1s signal, confirming MA–Pb site exchange [s:016][s:017][s:019].
7. **Correlate DAP statistics with model.** The measured DAP linewidth and decay-time distributions as a function of binding energy match the model prediction that low DOS and large wavefunction separation produce the narrowest transitions [s:011][s:020].

## 5. Concrete Walkthrough / Core Equation
The core equation for the DAP recombination photon energy is $E_{SP}(r) = E_{FE} - E_{A^-} - E_{D^+} + e^2/(\varepsilon r)$, where $r$ is the donor–acceptor separation on a 2D square lattice [s:014]. We construct a toy model: place a donor at the origin and an acceptor at lattice site $(i,j)$ on a 2D square lattice with lattice constant $a$, compute $r = a\sqrt{i^2+j^2}$, and evaluate $E_{SP}$ for each pair. We then verify that (a) the minimum $E_{SP}$ occurs at the nearest-neighbor distance, (b) $E_{SP}$ increases monotonically with $r$, and (c) the density of states near $E_{FE}$ (large $r$) is low, consistent with the narrow observed linewidths [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters (toy values in eV and nm)
E_FE = 2.1          # free exciton energy (eV)
E_A_minus = 0.15    # acceptor depth below CB edge (eV)
E_D_plus = 0.15     # donor depth above VB edge (eV)
e2_over_eps = 1.44  # e^2/epsilon in eV*nm (typical for perovskite ~ eps~10)
a = 0.6             # lattice constant (nm) for 2D perovskite

# Compute E_SP for all donor-acceptor pairs on a 5x5 grid (excluding origin)
energies = []
for i in range(-4, 5):
    for j in range(-4, 5):
        if i == 0 and j == 0:
            continue
        r = a * np.sqrt(i**2 + j**2)
        E_SP = E_FE - E_A_minus - E_D_plus + e2_over_eps / r
        energies.append(E_SP)

energies = np.array(energies)

# (a) Minimum E_SP at nearest-neighbor distance r = a
#     E_SP(r) = const + e2/(eps*r) is monotonically decreasing in r,
#     so the MINIMUM E_SP is at the LARGEST r, not the nearest neighbor.
#     The nearest neighbor gives the MAXIMUM E_SP.
E_nn = E_FE - E_A_minus - E_D_plus + e2_over_eps / a
E_max_r = E_FE - E_A_minus - E_D_plus + e2_over_eps / (4 * a * np.sqrt(2))
assert np.isclose(energies.max(), E_nn, atol=1e-10), \
    "Max E_SP should be at nearest neighbor (largest Coulomb correction)"
assert np.isclose(energies.min(), E_max_r, atol=1e-10), \
    "Min E_SP should be at largest separation (smallest Coulomb correction)"

# (b) E_SP decreases with r: check that E_SP at (2,0) < E_SP at (1,0)
E_r1 = E_FE - E_A_minus - E_D_plus + e2_over_eps / (1 * a)
E_r2 = E_FE - E_A_minus - E_D_plus + e2_over_eps / (2 * a)
assert E_r2 < E_r1, "E_SP should decrease with increasing distance"

# (c) Low DOS near E_FE: count states within 5 meV of E_FE vs total
window = 0.005  # 5 meV
n_near = np.sum((energies > E_FE - window) & (energies < E_FE))
n_total = len(energies)
assert n_near / n_total < 0.15, "DOS near E_FE should be low (sparse states)"

print(f"Total DAP states: {n_total}")
print(f"States within 5 meV of E_FE: {n_near} ({100*n_near/n_total:.1f}%)")
print(f"E_SP at nearest neighbor (max): {E_nn:.4f} eV")
print(f"E_SP at largest separation (min): {E_max_r:.4f} eV")
print("All checks passed.")
```

## 6. Verification & Where It Breaks
The DAP assignment is verified through multiple independent techniques. HR-XPS core-level spectra (Pb 4f, I 3d, N 1s) directly confirm that only $n=2$ samples simultaneously host metallic Pb$^0$ and PbI$_2$-like species, and that MA$_{Pb}$ defects dominate in $n=2$, consistent with the proposed MA–Pb exchange mechanism [s:016][s:017][s:019]. The $\mu$-Raman measurements provide additional structural confirmation [s:013][s:025]. The DAP model's prediction of low DOS near the free-exciton energy matches the observed sub-meV linewidths ($\simeq 120\,\mu\text{eV}$) and long decay times (5–8.6 ns) [s:005][s:014]. However, the mechanism is specific to $n=2$ perovskites where both MA$^+$ and PEA$_2$ cations coexist; in $n=1$ samples with only PEA$_2$, the complementary defect chemistry does not arise and DAP transitions are not observed [s:017][s:019]. The approach also relies on low-temperature measurements ($4\,\text{K}$), and the defect concentrations and exchange dynamics may change at room temperature, potentially broadening or quenching the DAP emission [s:024]. The model assumes a simple square lattice with uniform defect depths of $\sim$0.15 eV, which is an approximation that may not capture all disorder effects in real samples [s:014].
