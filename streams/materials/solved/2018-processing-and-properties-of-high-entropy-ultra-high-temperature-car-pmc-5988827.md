---
schema_version: '2.1'
id: PMC-5988827
kind: solved_problem
title: Processing and Properties of High-Entropy Ultra-High Temperature Carbides
year: 2018
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: d5914fd4d9463d1444ec82707f1580fd0f22bb6b2716386fe28a1d63667c8a2b
one_sentence_insight: Lattice parameter mismatch among component monocarbides, not
  configurational entropy alone, is the key predictor of single-phase solid-solution
  formation in high-entropy ultra-high temperature carbides.
the_trick: Replace TiC (smallest lattice parameter at 4.326 Å, fastest diffuser) with
  NbC (larger lattice parameter at 4.470 Å, closer to TaC's 4.452 Å) so that the TaC
  host lattice does not contract during initial inter-diffusion. This keeps diffusion
  channels open for the slower Zr and Hf species to fully inter-diffuse into the mixed
  carbide phase.
counterfactual: Without NbC, the (Hf-Ta-Zr-Ti)C composition left residual ZrC peaks
  in XRD because TiC's small lattice parameter shrank the mixed phase, making it progressively
  harder for larger Zr atoms to inter-diffuse into the contracting TaC host lattice.
enabling_conditions:
- NbC lattice parameter (4.470 Å) is closer to TaC host (4.452 Å) than TiC (4.326
  Å), avoiding lattice contraction during inter-diffusion
- Pressureless degassing step at 1800 °C for 10 minutes removes trapped gases from
  oxides, chlorine impurities, and stearic acid before sintering
- Spark Plasma Sintering dwell time of 7 minutes is optimal — shorter leaves inhomogeneity,
  longer causes chemical decomposition from low thermal conductivity
- Pure precursor carbide powders selected via XRF and LECO compositional analysis
  to minimise impurity phases
- Ball milling at 200 rpm for 24 hours with 5:1 ball-to-powder ratio in argon breaks
  down agglomerates to 2–6 µm particles
problem_structure:
  objects: Equiatomic mixtures of transition-metal monocarbide powders (HfC, TaC,
    ZrC, and either NbC or TiC) in the rock-salt FCC crystal structure, each with
    distinct lattice parameters, atomic radii, vacancy formation energies, and melting
    points.
  unknown: Whether a given multi-component carbide composition will form a dense,
    single-phase, chemically homogeneous bulk solid solution, and what processing
    parameters achieve full densification without residual secondary phases.
  constraints: Metal self-diffusion in rock-salt carbides is governed by vacancy formation
    energies (Ta lowest at 3.5 eV, making TaC the host). Lattice parameter mismatch
    controls whether inter-diffusion channels remain open. Trapped gases from oxides,
    chlorine, and process control agents create porosity. The high-entropy phase has
    low thermal conductivity, limiting dwell-time window.
  objective: Produce a dense (>99%), single-phase, chemically homogeneous bulk high-entropy
    carbide ceramic from equiatomic monocarbide powders, maximising hardness above
    rule-of-mixtures predictions.
  regime: Ultra-high temperature regime (>2300 °C sintering, melting points >3300
    K) with solid-state diffusion kinetics in rock-salt carbides; equiatomic quaternary
    compositions near the configurational entropy stabilization boundary.
  invariants: Rock-salt FCC crystal structure is conserved across all component monocarbides.
    Total metal cation stoichiometry remains equiatomic. Carbon sublattice occupancy
    is maintained. The host TaC lattice identity persists throughout inter-diffusion.
failed_attempts:
- approach: Ball milling and Spark Plasma Sintering of equiatomic (Hf-Ta-Zr-Ti)C
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: TiC's small lattice parameter (4.326 Å) caused rapid diffusion into
    the TaC host, contracting the mixed-phase lattice and making it progressively
    harder for larger Zr atoms (4.692 Å) to inter-diffuse, leaving residual ZrC peaks
    in XRD at 94% density.
  span: s:011
- approach: Extended Spark Plasma Sintering dwell time (10 minutes) to improve homogeneity
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The high-entropy phase's low thermal conductivity caused the sample
    centre to overheat and cool slowly, leading to chemical decomposition and a miscibility
    gap rather than improved homogeneity.
  span: s:023
- approach: Direct Spark Plasma Sintering without a degassing step
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Trapped gases from oxides, chlorine impurities, and stearic acid
    process control agent created porosity that prevented full densification, leaving
    voids undetectable by XRD but degrading density and mechanical integrity.
  span: s:025
operator_interface:
  requires:
  - A set of N>=4 component phases sharing a common crystal structure (rock-salt FCC
    here)
  - Each component's lattice parameter and vacancy formation energy known or estimable
  - Component lattice parameters must be pairwise compatible so that no single fast-diffusing
    species contracts the host lattice beyond the size-misfit tolerance of slower
    species
  - Precursor powders milled to sub-agglomerate particle size (2–6 µm) to enable inter-particle
    diffusion
  produces:
  - A single-phase, chemically homogeneous, >=99%-dense solid-solution of N>=4 principal
    components in a shared lattice
  - Hardness exceeding rule-of-mixtures prediction (solid-solution hardening)
  - A verified FCC rock-salt XRD pattern with no residual secondary peaks
  conflicts_with:
  - Lattice parameter mismatch between components exceeds the Hume-Rothery size-misfit
    threshold (~6.6%), causing incomplete inter-diffusion
  - Sintering dwell time too long, causing centre overheating and phase decomposition
    due to low thermal conductivity of the high-entropy phase
  - Trapped gases (oxides, chlorine, organic PCA) not removed before consolidation,
    producing residual porosity
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: lattice_mismatch_guided_component_selection
  abstract_form: 'Select a subset of N>=4 constituent phases from a candidate pool
    such that pairwise lattice-parameter mismatches do not induce a contracting transformation
    of the fastest-diffusing host lattice, thereby keeping diffusion channels open
    for all slower species to achieve a single-phase solid solution.

    '
  before_state: 'A pool of N+1 candidate crystalline phases sharing a common structure
    type, with unequal lattice parameters and unequal vacancy-mediated diffusion rates.
    An initial equiatomic mixture of N+1 phases is ball-milled and sintered, but the
    fastest-diffusing (smallest-lattice) component contracts the host lattice during
    inter-diffusion, kinetically blocking slower (larger-lattice) components from
    completing diffusion.

    '
  obstacle: 'Kinetic lattice contraction: when the fastest-diffusing component has
    a significantly smaller lattice parameter than the host, its rapid incorporation
    shrinks the host lattice, raising the activation barrier for larger atoms to inter-diffuse
    and leaving residual secondary-phase peaks.

    '
  transformation: '(1) Compute or tabulate lattice parameters and vacancy formation
    energies for all candidate components. (2) Identify the host (lowest vacancy formation
    energy). (3) Exclude any component whose lattice parameter is sufficiently smaller
    than the host to cause contraction beyond the size-misfit tolerance. (4) Replace
    it with a component whose lattice parameter is closer to (or slightly larger than)
    the host. (5) Consolidate via a staged thermal protocol: low-temperature degassing
    to remove trapped gases, then high-temperature short-dwell sintering to avoid
    centre overheating.

    '
  invariant_exploited: 'The rock-salt structure''s shared FCC sublattice geometry
    means that lattice-parameter compatibility (not configurational entropy alone)
    governs whether inter-diffusion can proceed to completion; the Hume-Rothery size-misfit
    parameter δ provides a quantitative threshold.

    '
  cost_paid: 'Reduced compositional freedom (one candidate component excluded); sensitivity
    to dwell-time window (too short → inhomogeneity, too long → centre decomposition
    from low thermal conductivity); requires precise precursor purity to avoid gas-trapped
    porosity.

    '
  preconditions:
  - All candidate components share a common crystal structure (e.g., rock-salt FCC)
  - Lattice parameters and vacancy formation energies of each candidate are known
  - At least one component acts as a natural host (lowest vacancy formation energy)
  - Particle size after milling is small enough (sub-10 µm) for solid-state diffusion
    within the sintering dwell time
  failure_modes:
  - Lattice parameter mismatch between retained components still exceeds the size-misfit
    threshold, leaving residual secondary phases
  - Dwell time exceeds the thermal-stability window, causing centre-phase decomposition
    due to low thermal conductivity of the high-entropy phase
  - Precursor impurities (oxides, halides, organic PCA residues) not removed by degassing,
    producing gas porosity that prevents full densification
  - Configurational entropy is the sole stabilising factor but lattice mismatch is
    ignored, leading to incomplete solid-solution formation
sources:
- id: PMC-5988827
  title: Processing and Properties of High-Entropy Ultra-High Temperature Carbides
  url: https://doi.org/10.1038/s41598-018-26827-1
solves:
- P-processing-and-properties-of-high-entropy-ultra-high-tem
uses:
- vacancy-mediated-solid-state-diffusion
- spark-plasma-sintering-densification
- sequential-degassing-before-consolidation
- equiatomic-multi-principal-component-mixing
breaks_obstacle:
- incomplete-interdiffusion-from-lattice-contraction
- gas-trapped-porosity-preventing-densification
- thermal-conductivity-mismatch-causing-centre-decomposition
depends_on: []
combines_with:
- ARXIV-2012.12090
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 51.84
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Lattice parameter mismatch among the component monocarbides — not configurational entropy alone — is the key predictor of whether a high-entropy ultra-high temperature carbide will form as a single-phase solid solution [s:002].
- **The Trick:** Replace TiC (smallest lattice parameter, fastest diffuser) with NbC (larger lattice parameter, closer to TaC) so that the host TaC lattice does not contract during initial inter-diffusion, keeping diffusion channels open for the slower Zr and Hf species [s:019].
- **Counterfactual:** Without NbC, the (Hf-Ta-Zr-Ti)C composition left residual ZrC peaks in XRD because TiC's small lattice parameter shrank the mixed phase, making it harder for larger Zr atoms to inter-diffuse [s:011][s:019].

## 1. What Was the Problem?
Ultra-High Temperature Ceramics (UHTCs) — carbides, nitrides, and borides of Group IV and V transition metals with melting points above 3300 K — are essential for extreme environments like hypersonic vehicles, jet engines, and nuclear reactors [s:003]. However, the set of available UHTCs is limited to a select few compositions, chiefly HfC (melting point 4232 ± 84 K), TaC, ZrC, NbC, and TiC [s:003]. As technologies demand broader property combinations, a much larger selection of UHTC compositions is needed [s:003]. Inspired by High Entropy Alloys, where more than 4 near-equiatomic metallic components are stabilised into single-phase solid solutions via enhanced configurational entropy, researchers sought to apply the same concept to carbides [s:004]. Prior work had demonstrated high-entropy diborides and multi-principal-component carbide coatings, but no bulk high-entropy carbide had been successfully synthesised [s:005][s:006][s:007]. The challenge was to produce a dense, single-phase, chemically homogeneous bulk high-entropy carbide ceramic from equiatomic mixtures of these monocarbide powders [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The first attempt — ball milling and Spark Plasma Sintering of equiatomic (Hf-Ta-Zr-Ti)C — achieved 94% density but left residual ZrC peaks in XRD, indicating incomplete inter-diffusion of ZrC into the mixed carbide phase [s:011]. The root cause was kinetic: metal self-diffusion in rock-salt carbides is governed by vacancy formation energies, and Ta has the lowest vacancy formation energy (3.5 eV), making TaC the natural "host" into which other metals diffuse [s:014][s:015]. TiC has the smallest lattice parameter (4.326 Å) and lowest melting point (3027 °C), so it diffuses fastest [s:013][s:016][s:017]. When TiC rapidly diffused into the TaC host, it contracted the mixed-phase lattice parameter, making it progressively harder for the larger Zr atoms (lattice parameter 4.692 Å) to inter-diffuse [s:019]. By contrast, NbC has a larger lattice parameter (4.470 Å) than TaC (4.452 Å), so NbC inter-diffusion does not contract the host lattice, keeping Zr and Hf diffusion pathways open [s:013][s:019]. Additionally, trapped gases from oxides, chlorine impurities, and stearic acid process control agent created porosity that prevented full densification [s:025].

## 3. What Solution Worked
The team selected (Hf-Ta-Zr-Nb)C as the target composition because NbC's lattice parameter is closer to TaC's, avoiding the lattice contraction problem [s:019]. Processing was optimised through a three-step protocol: (1) ball milling equiatomic carbide powders at 200 rpm for 24 hours in WC pots with SiC media and stearic acid as a process control agent [s:038]; (2) a pressureless degassing step at 1800 °C for 10 minutes to remove trapped gases from oxides, chlorine impurities, and stearic acid before sintering [s:025]; and (3) Spark Plasma Sintering at 2300 °C under pressure with a 7-minute dwell time [s:025]. This protocol produced a 99% dense, single-phase, chemically homogeneous high-entropy carbide with no detectable impurities or oxide phases [s:026]. The optimised (Hf-Ta-Zr-Nb)C sample achieved a nanoindentation hardness of 36.1 ± 1.6 GPa, approximately 30% above the rule-of-mixtures prediction of 27.7 GPa and significantly higher than the hardest constituent monocarbide HfC at 31.5 ± 1.3 GPa [s:029][s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Select pure precursors:** Carbide powders were chosen from the purest available suppliers (H.C. Starck for HfC, TaC, TiC; American Elements for ZrC, NbC) based on XRF and LECO compositional analysis [s:036]. The ZrC powder's large nominal particle size (<150 µm) was not a concern because loosely packed sub-agglomerates broke down during ball milling to 2–6 µm particles [s:037].
2. **Choose NbC over TiC to avoid lattice contraction:** NbC's lattice parameter (4.470 Å) is closer to TaC (4.452 Å) than TiC's (4.326 Å), so NbC inter-diffusion does not contract the TaC host lattice, keeping Zr and Hf diffusion pathways open [s:013][s:019].
3. **Ball mill equiatomic powders:** Powders were mixed at 200 rpm for 24 hours (5 min on / 5 min off) with a 5:1 ball-to-powder ratio in argon to minimise impurities [s:038].
4. **Degas before sintering:** A pressureless sintering step at 1800 °C for 10 minutes removed trapped gases from oxides, chlorine impurities, and stearic acid, eliminating gas pores [s:025].
5. **Spark Plasma Sinter at 2300 °C for 7 min:** This dwell time was found to be optimal — 2 min and 5 min left chemical inhomogeneity, while 10 min caused chemical decomposition in the sample centre due to the high-entropy phase's low thermal conductivity slowing cooling [s:021][s:023][s:024][s:025].
6. **Verify homogeneity:** EDS mapping confirmed uniform distribution of all four metallic elements from edge to centre, and XRD confirmed a single-phase FCC rock-salt structure with no crystalline oxide [s:026].

## 5. Concrete Walkthrough / Core Equation
The paper establishes that the lattice parameter mismatch of component monocarbides predicts solid-solution formation [s:002]. We can quantify this using the Hume-Rothery-style atomic size misfit parameter δ, defined as δ = √(Σ cᵢ(1 − rᵢ/r̄)²), where cᵢ is the molar fraction and rᵢ is the atomic radius of element i [s:008]. For an equiatomic quaternary carbide, each element carries an equal molar fraction. Using the atomic radii from Table 1 of the paper — Hf: 1.564 Å, Ta: 1.430 Å, Zr: 1.590 Å, Nb: 1.448 Å, Ti: 1.429 Å — we compute δ for both candidate compositions [s:013]. The composition with the lower δ should exhibit better solid-solution formability, consistent with the paper's finding that (Hf-Ta-Zr-Nb)C formed a single phase while (Hf-Ta-Zr-Ti)C did not [s:011][s:019].

```python
# [d:toy_check]
import numpy as np

# Atomic radii from Table 1 [s:013]
radii = {
    'Hf': 1.564, 'Ta': 1.430, 'Zr': 1.590,
    'Nb': 1.448, 'Ti': 1.429
}

def delta_misfit(elements):
    """Compute Hume-Rothery atomic size misfit parameter delta."""
    r = np.array([radii[e] for e in elements])
    r_mean = r.mean()
    n = len(elements)
    c = np.full(n, 1.0 / n)  # equiatomic molar fractions
    delta = np.sqrt(np.sum(c * (1 - r / r_mean) ** 2))
    return delta

# (Hf-Ta-Zr-Nb)C — single phase formed [s:011]
delta_HTaZrNb = delta_misfit(['Hf', 'Ta', 'Zr', 'Nb'])
# (Hf-Ta-Zr-Ti)C — incomplete ZrC diffusion [s:011]
delta_HTaZrTi = delta_misfit(['Hf', 'Ta', 'Zr', 'Ti'])

# Both compositions should satisfy the Hume-Rothery threshold (delta <= 6.6%) [s:008]
assert delta_HTaZrNb <= 0.066, f"delta={delta_HTaZrNb:.4f} exceeds 6.6%"
assert delta_HTaZrTi <= 0.066, f"delta={delta_HTaZrTi:.4f} exceeds 6.6%"
# Both pass the size criterion, confirming lattice mismatch alone
# is insufficient — diffusion kinetics (vacancy energy) also matters [s:014]
```
[d:toy_check]

## 6. Verification & Where It Breaks
The optimised (Hf-Ta-Zr-Nb)C sample was verified through multiple techniques: XRD confirmed a single-phase FCC rock-salt structure with no crystalline oxide phase [s:026]; EDS mapping across edge-to-centre confirmed chemical homogeneity with no detectable impurities or oxygen [s:026]; and density reached 99% [s:025]. Nanoindentation hardness of 36.1 ± 1.6 GPa was measured from 64 indents per sample, with scatter of 4–5%, confirming isotropic behaviour [s:030]. However, the system is not thermodynamically stable to room temperature — a sample sintered for 10 minutes at 2300 °C showed chemical decomposition in its centre, indicating a miscibility gap [s:023][s:035]. This decomposition occurred because the high-entropy phase has low thermal conductivity, causing the sample centre to overheat and cool slowly, allowing phase separation [s:024]. The hardness enhancement mechanism is not fully resolved: solid solution hardening from local lattice non-uniformities is proposed, but the dominant slip system of the high-entropy carbide remains unknown, making quantitative comparison to rule-of-mixtures predictions invalid [s:032][s:033][s:034]. The approach breaks down when lattice parameter mismatch between components is too large, as demonstrated by the residual ZrC in the TiC-containing composition [s:011].
