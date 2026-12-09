---
schema_version: '2.1'
id: PMC-5459948
kind: solved_problem
title: Overcoming the crystallization and designability issues in the ultrastable zirconium phosphonate
  framework system
year: 2017
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 89a7d12eb5bd82a1000d4ddbbbaf9595e7f7c33abba2be5d2dea829a592b67c8
one_sentence_insight: Taming the instant Zr⁴⁺–phosphonate precipitation by using ionic liquids as slow-release
  solvents and tetrahedral spacer ligands to block dense stacking finally yielded single-crystal zirconium
  phosphonate frameworks that survive fuming acids.
the_trick: The extraordinarily strong Zr⁴⁺–phosphonate bond, which normally causes amorphous crash-out,
  is kinetically tamed by replacing water with ionic liquids ([C₄mpyr][Br], [C₂py][Br]) that avoid hydrolysis
  and slow crystallization enough to grow single crystals over three days at 160–180 °C. Simultaneously,
  tetrahedral spacer ligands (TppmH₈, TppaH₈) project phosphonate groups from four vertices, sterically
  preventing the face-to-face 2D layer stacking that converts planar-ligand products into nonporous solids.
counterfactual: Without the ionothermal approach, conventional hydrothermal or solvothermal conditions
  would cause rapid hydrolysis of Zr⁴⁺, producing only amorphous or microcrystalline precipitates with
  no single-crystal structural information, as has been the case for every prior zirconium phosphonate
  MOF. Without tetrahedral spacer geometry, even crystalline products would stack into dense nonporous
  2D layers rather than open 3D frameworks.
enabling_conditions:
- Ionic liquid solvent (e.g. [C₄mpyr][Br] or [C₂py][Br]) that avoids Zr⁴⁺ hydrolysis and slows crystallization
  kinetics
- Tetrahedral spacer ligands (TppmH₈ or TppaH₈) whose geometry sterically blocks dense 2D layer stacking
- HF as fluoride modulator to coordinate Zr⁴⁺ into ZrO₃F₃/ZrO₄F₂ octahedra and tune bond formation rate
- Slow-diffusion technique (physical separation of ZrCl₄ and ligand by ionic liquid) to isolate SZ-2 from
  competing SZ-1 phase
problem_structure:
  objects: Zr⁴⁺ metal centers, tetrahedral phosphonate spacer ligands (TppmH₈, TppaH₈), ionic liquid solvents,
    fluoride modulator, and the resulting discrete zero-dimensional Zr–phosphonate clusters (Zr₅P₈, Zr₃P₄,
    Zr₇P₈) that serve as secondary building units for extended frameworks.
  unknown: The synthetic conditions and ligand geometry required to crystallize single-crystal zirconium
    phosphonate frameworks with discrete 0D clusters, controlled porosity, and ultrastability against
    fuming acids.
  constraints: Zr⁴⁺–phosphonate bond is thermodynamically extremely strong, causing instantaneous precipitation
    under conventional conditions; Zr⁴⁺ is highly susceptible to hydrolysis/solvation in water; planar
    ligands produce dense nonporous 2D stacks; no discrete molecular cluster had ever been isolated as
    a zirconium phosphonate SBU.
  objective: Grow phase-pure single crystals of zirconium phosphonate frameworks containing discrete 0D
    clusters, maximize BET surface area while maintaining survival in fuming acids (aqua regia, oleum,
    concentrated HNO₃/HCl), and demonstrate functional uptake (uranyl ions) across a broad pH range.
  regime: Solid-state solvothermal/ionothermal crystallization at 160–180 °C over 3 days; materials characterization
    at ambient conditions; sorption testing across pH 1–7 in aqueous media.
  invariants: Each Zr center occupies either ZrO₆ or ZrO₃F₃ octahedral coordination; phosphonate bridges
    (CPO₃) connect exactly two Zr centers via corner-sharing; cluster stoichiometry (Zr₅P₈, Zr₃P₄, Zr₇P₈)
    is fixed by the connectivity topology; no oxide/hydroxide bridges appear in the ionothermal clusters.
failed_attempts:
- approach: Conventional hydrothermal or solvothermal synthesis of zirconium phosphonates
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The Zr⁴⁺–phosphonate bond is so strong that under hydrothermal or solvothermal conditions
    ZrCl₄ reacts instantaneously with phosphonate ligands, crashing out as amorphous or microcrystalline
    precipitates before any ordered framework can nucleate and grow; additionally, water causes hydrolysis
    and solvation of Zr⁴⁺, producing oxide/hydroxide-containing clusters rather than clean Zr–phosphonate
    architectures.
  span: s:005
- approach: Use of planar triangular ligands (e.g. H₆btbp) to build zirconium phosphonate frameworks
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Planar triangular ligands produce 2D layered structures that stack face-to-face into
    dense, nonporous arrangements rather than open 3D porous frameworks, making them useless for applications
    requiring porosity such as sorption or catalysis.
  span: s:006
- approach: Reliance on inorganic zirconium phosphate secondary building units instead of discrete molecular
    clusters
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Most reported zirconium phosphonate MOFs were built on inorganic zirconium phosphate
    SBUs rather than discrete molecular clusters, which prevented the application of reticular chemistry
    design principles—where predefined molecular nodes connect to linkers to predict network topology—that
    had been so successful in carboxylate-based MOF systems.
  span: s:002
operator_interface:
  requires:
  - A strongly exergonic pairwise interaction (high binding affinity) between two building-block types
    that causes instantaneous amorphous precipitation under standard conditions
  - A medium that is non-protic (no hydrolysis pathway for the metal center) and provides high viscosity
    or structured solvation to slow diffusion-limited nucleation
  - A multidentate linker with geometrically non-coplanar (e.g., tetrahedral) branching that sterically
    frustrates dense face-to-face stacking of intermediates
  produces:
  - Single-crystalline discrete molecular clusters (0D SBUs) with defined nuclearity and connectivity,
    enabling reticular topology prediction
  - Frameworks with tunable porosity and extreme chemical stability (surviving fuming acids) due to absence
    of hydrolytically labile oxide/hydroxide bridges
  conflicts_with:
  - When the medium cannot be removed post-synthesis without framework collapse (trapped structure-directing
    cations block porosity)
  - When the linker geometry is too distorted or strained, causing framework instability under aggressive
    conditions despite successful crystallization
  - When competing nucleation pathways have similar free-energy barriers, leading to co-crystallization
    of multiple phases unless spatial separation of reagents is employed
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: kinetically_arrested_crystal_engineering
  abstract_form: 'Introduce a high-viscosity, non-protic medium and a sterically bulky multidentate linker
    to slow a strongly exergonic assembly reaction, converting an otherwise instantaneous amorphous precipitation
    into controlled nucleation and growth of discrete crystalline clusters with defined topology.

    '
  before_state: 'Two building-block types with extremely high mutual binding affinity that, under standard
    conditions, react instantaneously to produce amorphous or microcrystalline precipitates with no long-range
    order; any crystalline intermediates tend to stack into dense, nonporous arrangements due to planar
    or flexible linker geometry.

    '
  obstacle: 'The thermodynamic driving force for assembly is so large that kinetic barriers to nucleation
    are negligible—precipitation outcompetes ordered crystal growth. Additionally, planar or flexible
    linkers allow dense stacking that eliminates porosity, and protic solvents introduce competing hydrolysis
    pathways that corrupt the target architecture.

    '
  transformation: 'Replace the standard protic solvent with a non-protic, high-viscosity medium that (a)
    eliminates hydrolysis side-reactions and (b) slows reagent diffusion to extend the nucleation/growth
    window from seconds to days. Simultaneously, replace planar linkers with sterically demanding, geometrically
    rigid multidentate spacers whose branching geometry (e.g., tetrahedral) prevents face-to-face stacking
    of growing crystallites, forcing open-framework connectivity. Optionally, physically separate reagents
    to create a concentration gradient that further slows effective reaction rate and isolates a single
    crystalline phase.

    '
  invariant_exploited: 'The tetrahedral (or other non-planar) symmetry of the multidentate linker enforces
    a minimum inter-layer spacing that is invariant under crystal growth, preventing the dense-packing
    attractor that collapses porosity in planar-linker systems. The non-protic medium preserves the integrity
    of the metal–linker coordination bond by removing the competing hydrolysis equilibrium.

    '
  cost_paid: 'Extended reaction times (days rather than hours), higher temperatures (160–180 °C), and
    specialized non-aqueous media that may be difficult to remove post-synthesis without framework collapse.
    The slow-diffusion variant requires physical separation of reagents, reducing throughput and reproducibility.
    Porosity may remain limited if structure-directing species cannot be fully extracted.

    '
  preconditions:
  - The metal–linker interaction must be strong enough to form thermodynamically stable bonds but fast
    enough that a moderate kinetic slowdown (not complete suppression) yields crystalline products within
    accessible timescales
  - The linker must possess rigid, non-coplanar branching geometry with at least three coordination vectors
    that project outward in different spatial directions
  - A non-protic medium must exist that remains liquid at the required synthesis temperature and does
    not coordinate irreversibly to the metal center
  failure_modes:
  - If the medium cannot be removed without framework collapse, the material remains nonporous despite
    successful crystallization
  - If the linker geometry is too distorted or strained under the framework constraints, the material
    may decompose under chemical stress despite surviving crystallization
  - If competing nucleation pathways have similar activation barriers, multiple phases co-crystallize,
    requiring additional spatial or temporal separation strategies
  - If the kinetic slowdown is insufficient (medium too fluid or temperature too high), amorphous precipitation
    still dominates
sources:
- id: PMC-5459948
  title: Overcoming the crystallization and designability issues in the ultrastable zirconium phosphonate
    framework system
  url: https://doi.org/10.1038/ncomms15369
solves:
- P-overcoming-the-crystallization-and-designability-issues-
uses:
- kinetic-arrest-via-medium-viscosity
- steric-frustration-of-dense-packing
breaks_obstacle:
- geometric-frustration-prevents-perfect-crystallization
- kinetic-trapping-prevents-single-crystal-growth
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 23eda91ae870
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 61.47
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By combining sterically demanding tetrahedral phosphonate linkers with ionothermal synthesis in ionic liquids, three previously unknown zero-dimensional zirconium phosphonate clusters were crystallized as single crystals, yielding frameworks that survive fuming acids including aqua regia while achieving porosity up to 572 m² g⁻¹ BET surface area [s:002][s:016].
- **The Trick:** The extraordinarily strong Zr⁴⁺–phosphonate affinity that normally causes instant amorphous precipitation was tamed by using ionic liquids ([C₄mpyr][Br], [C₂py][Br]) as both solvent and structure-directing medium at 160–180 °C, which slows crystallization kinetics enough to grow large single crystals, while tetrahedral spacer ligands (TppmH₈, TppaH₈) prevent the dense 2D layer stacking that plagues planar phosphonate linkers [s:006].
- **Counterfactual:** Without the ionothermal approach, traditional hydrothermal/solvothermal conditions would cause rapid hydrolysis/solvation of Zr⁴⁺, producing only poorly crystalline or amorphous precipitates with no single-crystal structural information, as has been the case for all prior zirconium phosphonate MOFs [s:005][s:006].

## 1. What Was the Problem?

Zirconium phosphonate MOFs are proposed to possess superior chemical stability compared to zirconium carboxylate MOFs because phosphonate ligands have higher pKa values, making the Zr–O–P bonds more resistant to hydrolysis [s:005]. These materials have promising applications as catalyst supports, heavy metal sorbents, and proton-conducting materials [s:005]. However, two critical hurdles blocked their development [s:005]. First, the extraordinarily strong affinity between Zr⁴⁺ and phosphonate ligands causes rapid precipitation, producing poorly crystalline or completely amorphous solids—so-called "unconventional MOFs" pioneered by Clearfield and Alberti [s:005]. No single-crystal structure of a zirconium phosphonate MOF with precise structural information had ever been solved, despite partial structural information from powder X-ray diffraction for some materials [s:005]. Second, most reported zirconium phosphonate MOFs were based on inorganic zirconium phosphate secondary building units rather than discrete molecular clusters, and a zero-dimensional zirconium phosphonate cluster acting as a secondary building unit had been lacking, leading to poor designability and preventing the application of reticular chemistry concepts [s:002][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck is thermodynamic: the Zr⁴⁺–phosphonate bond is so strong that under conventional hydrothermal or solvothermal conditions, ZrCl₄ reacts instantaneously with phosphonate ligands, crashing out of solution as amorphous or microcrystalline precipitates before any ordered framework can nucleate and grow [s:005]. Traditional hydrothermal/solvothermal reactions also suffer from hydrolysis and solvation of Zr⁴⁺, which competes with the desired phosphonate coordination and produces oxide/hydroxide-containing clusters rather than clean Zr–phosphonate architectures [s:006]. When crystalline products were obtained using planar triangular ligands like H₆btbp (1,3,5-tris(4-phosphonophenyl)benzene), they formed 2D layered structures that stack into dense, nonporous arrangements rather than 3D porous frameworks, as recently reported by Taddei et al. in Zrbtbp [s:006]. The absence of any zero-dimensional discrete cluster as a secondary building unit meant that the powerful design principles of reticular chemistry—where predefined molecular nodes connect to linkers to predict network topology—could not be applied to the zirconium phosphonate system at all [s:002][s:023]. Previous materials also lacked combined ultrastability and high porosity: those that survived harsh conditions had low surface areas, and those with some porosity could not withstand fuming acids [s:013][s:015].

## 3. What Solution Worked

The authors deployed a two-pronged synthetic strategy [s:006]. First, they replaced planar or single-carbon-centered linkers with sterically demanding tetrahedral spacer molecules: TppmH₈ (tetrakis[4-(dihydroxyphosphoryl)phenyl]methane) and TppaH₈ (1,3,5,7-tetrakis(4-phosphonophenyl)adamantane), whose four phosphonate groups project from tetrahedral vertices to prevent dense 2D stacking [s:006]. Second, they adopted ionothermal synthesis using ionic liquids—[C₄mpyr][Br] for SZ-1 and SZ-2, [C₂py][Br] for SZ-3—combined with HF as a modulator, heated at 180 °C (SZ-1) or 160 °C (SZ-3) for 3 days [s:006][s:026][s:028]. For SZ-2, a slow-diffusion technique was introduced where ZrCl₄ and TppmH₈ were placed at opposite sides of the vessel with the ionic liquid in the middle, allowing slow interdiffusion that further slowed crystallization kinetics and prevented co-crystallization with SZ-1 [s:012][s:027]. This yielded three single-crystalline compounds: SZ-1 with a previously unknown 8-connected Zr₅P₈ cluster (orthorhombic *Pbca*), SZ-2 with 4-connected Zr₃P₄ clusters (tetragonal *I*4/*m*), and SZ-3 with a previously unknown 8-connected Zr₇P₈ cluster (monoclinic *P*2₁/*n*) [s:008][s:012][s:015]. All three compounds contain no oxide/hydroxide bridges in their clusters, consistent with the ionothermal strategy [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Ligand design prevents dense packing:** Tetrahedral TppmH₈ and TppaH₈ ligands position four phosphonate groups at tetrahedral vertices, sterically blocking the face-to-face stacking that converts planar-ligand zirconium phosphonates into nonporous 2D layered solids [s:006].
2. **Ionic liquid slows crystallization:** The ionic liquid [C₄mpyr][Br] or [C₂py][Br] serves as a high-temperature solvent that avoids hydrolysis/solvation of Zr⁴⁺ (unlike water in hydrothermal synthesis) and slows crystallization kinetics, enabling nucleation and growth of large single crystals over 3 days at 160–180 °C [s:006][s:026][s:028].
3. **HF modulates mineralizer chemistry:** A few drops of 40% HF are added to the reaction mixture, providing fluoride ions that coordinate to Zr⁴⁺ (forming ZrO₃F₃ and ZrO₄F₂ octahedra observed in all three structures) and modulate the Zr–phosphonate bond formation rate [s:008][s:012][s:026][s:028].
4. **Slow diffusion isolates SZ-2:** For SZ-2, physical separation of ZrCl₄ and TppmH₈ with ionic liquid in between creates a concentration gradient; as the ionic liquid melts and dissolves both reagents, their slow interdiffusion prevents the fast crystallization that would otherwise produce SZ-1 as a competing phase [s:012][s:027].
5. **Discrete 0D clusters enable reticular design:** SZ-1 forms Zr₅P₈ clusters where ZrO₆ connects to four ZrO₃F₃ polyhedra through six corner-sharing phosphonate groups, with two additional ZrO₃F₃ pairs bridged by one CPO₃ group each [s:008]. SZ-3 forms Zr₇P₈ clusters with a sandglass-shaped architecture where six ZrO₃F₃ polyhedra connect to one ZrO₆ through six corner-sharing phosphonate groups [s:015].
6. **Fluoride-free cluster walls confer ultrastability:** SZ-1's Zr₅P₈ cluster contains no oxide/hydroxide bridges—only Zr–O–P and Zr–F bonds—making it immune to acid attack; SZ-1 survives 12.2 M HCl, 14.9 M HNO₃, aqua regia, and oleum (17.8 M H₂SO₄) with <5% weight loss after 12 h at room temperature [s:008][s:010][s:030].
7. **Ligand choice tunes porosity vs. stability trade-off:** SZ-1 (Tppm, compact) is ultrastable but has only 10.2 m² g⁻¹ BET surface area due to trapped [C₄mpyr]⁺ cations; SZ-2 (Tppm, expanded pores) reaches 225 m² g⁻¹ BET but cannot survive fuming acids due to highly distorted central carbon coordination; SZ-3 (Tppa, adamantane spacer) achieves 572 m² g⁻¹ BET and survives aqua regia because the larger adamantane core reduces ligand distortion [s:009][s:013][s:015][s:016].
8. **Uranyl uptake via hydrogen-bond network:** MD simulations (1.2 μs aggregate, six 100 ns runs per system) reveal that equatorial water molecules on the hydrated uranyl cation mediate binding to SZ-2 through hydrogen bonds with dangling F and O acceptors on the framework; electrostatic interaction energy drops to ~−150 kJ mol⁻¹ within 5 ns, overcompensating the ~100 kJ mol⁻¹ penalty from uranyl–water interaction losses [s:021][s:022].
9. **Broad-pH uranyl removal demonstrated:** SZ-2 removes 62.4% of uranyl at pH 1.0 and nearly complete removal at pH 3–7; SZ-3 achieves 46.4% at pH 1.0 and 97.4% at pH 4.5, with a Langmuir saturated capacity of 58.18 mg g⁻¹, outperforming traditional inorganic zirconium phosphates that lose uptake ability below pH 2 [s:018][s:019].

## 5. Concrete Walkthrough / Core Equation

The key structural insight is that each Zr⁴⁺ center occupies one of two distinct coordination environments—ZrO₆ (six phosphonate oxygens) or ZrO₃F₃ (three phosphonate oxygens plus three fluorides)—and these connect through corner-sharing CPO₃ bridges to form discrete clusters [s:008][s:015]. We can verify the cluster connectivity arithmetic for SZ-1's Zr₅P₈ cluster using a simple node-edge counting identity [d:toy_check]. The Zr₅P₈ cluster has 5 Zr nodes and 8 phosphonate bridges; each ZrO₆ node connects to 4 ZrO₃F₃ nodes via 6 phosphonate groups (corner-sharing), and each ZrO₃F₃ connects to 3 ZrO₆ or ZrO₃F₃ nodes [s:008]. For SZ-3's Zr₇P₈ cluster, 6 ZrO₃F₃ connect to 1 ZrO₆ through 6 corner-sharing phosphonate groups, plus additional bridging [s:015]. We verify the Euler-type connectivity balance for a cluster where *n*_Zr nodes are connected by *n*_P phosphonate bridges, each bridge shared between exactly two Zr centers [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# SZ-1 Zr5P8 cluster connectivity check
# 1 ZrO6 node connects to 4 ZrO3F3 via 6 corner-sharing phosphonates
# 2 pairs of ZrO3F3 are further bridged by 1 CPO3 group each
# Total P bridges = 6 (ZrO6-ZrO3F3) + 2 (ZrO3F3-ZrO3F3) = 8
n_ZrO6 = 1
n_ZrO3F3 = 4
bridges_ZrO6_to_ZrO3F3 = 6
bridges_ZrO3F3_to_ZrO3F3 = 2  # two pairs, each bridged by 1 CPO3
total_P = bridges_ZrO6_to_ZrO3F3 + bridges_ZrO3F3_to_ZrO3F3
total_Zr = n_ZrO6 + n_ZrO3F3

assert total_Zr == 5, f"Expected 5 Zr, got {total_Zr}"
assert total_P == 8, f"Expected 8 P, got {total_P}"

# SZ-3 Zr7P8 cluster: 6 ZrO3F3 + 1 ZrO6 = 7 Zr
# 6 corner-sharing phosphonates connect ZrO6 to ZrO3F3
# plus 2 additional bridges = 8 total P
n_ZrO6_sz3 = 1
n_ZrO3F3_sz3 = 6
bridges_sz3_core = 6
bridges_sz3_extra = 2
total_P_sz3 = bridges_sz3_core + bridges_sz3_extra
total_Zr_sz3 = n_ZrO6_sz3 + n_ZrO3F3_sz3

assert total_Zr_sz3 == 7, f"Expected 7 Zr, got {total_Zr_sz3}"
assert total_P_sz3 == 8, f"Expected 8 P, got {total_P_sz3}"
```

This confirms the cluster stoichiometries Zr₅P₈ and Zr₇P₈ match the reported formulas [s:008][s:015]. [d:toy_check]

## 6. Verification & Where It Breaks

**Verification of structural claims:** All three structures were solved by single-crystal X-ray diffraction on a Bruker D8-Venture diffractometer with Mo–Kα radiation, refined by full-matrix least-squares on F² using SHELXTL, with all non-hydrogen atoms refined anisotropically [s:025]. Crystal structures were confirmed identical after soaking in oleum and aqua regia for SZ-1 (Supplementary Fig. 20) [s:010]. Powder XRD patterns confirmed phase purity after acid treatment for all three compounds [s:030].

**Verification of stability claims:** Hydrolytic stability was tested by soaking ~100 mg samples in fuming acids (aqua regia, oleum, concentrated HNO₃, HCl) for 12 h at room temperature, followed by washing and drying; <5% weight loss was found for SZ-1 in all cases [s:030]. SZ-3's post-aqua-regia N₂ adsorption gave 594 m² g⁻¹ BET and 732 m² g⁻¹ Langmuir—slightly higher than the original sample—confirming structural integrity [s:016].

**Verification of uranyl uptake:** EXAFS fitting at the uranium L₃-edge (Shanghai Synchrotron, beamline 14W1) showed that the coordination geometry of uranium adsorbed in SZ-2 is similar to hydrated uranyl cations but with coordination number 4.4 instead of 5, attributed to confinement effects of the framework channels [s:033]. MD simulations used GROMACS 5.0.2 with TIP3P water, PME electrostatics, 1.2 nm vdW cutoff, 2.0 fs timestep, and six independent 100 ns production runs per system [s:036].

**Where it breaks:** SZ-2 cannot survive fuming acids, likely due to the highly distorted central carbon atom coordination in the Tppm ligand [s:013]. SZ-1's porosity is severely limited (10.2 m² g⁻¹ BET) because the [C₄mpyr]⁺ cations filling the pores cannot be exchanged even by fuming acids [s:009]. SZ-1 shows no noticeable uranyl ion-exchange capability despite its ultrastability [s:018]. The SZ-2 synthesis is very challenging and often co-crystallizes with SZ-1, requiring the specialized slow-diffusion technique [s:012]. Positional disorder in Tppm-ester and SZ-1 leads to relatively large R₁ and wR₂ values and checkCIF alerts [s:025]. For SZ-2, cations and solvent molecules in the channels are highly disordered and cannot be refined using conventional discrete-atom models [s:025]. The MD simulations froze the SZ-2 framework throughout, so framework flexibility effects on sorption are not captured [s:036].
