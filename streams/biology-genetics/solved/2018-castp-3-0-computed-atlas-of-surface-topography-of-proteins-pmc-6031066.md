---
schema_version: '2.1'
id: PMC-6031066
kind: solved_problem
title: 'CASTp 3.0: computed atlas of surface topography of proteins'
year: 2018
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 3d7780de91f8dfd194041941e861c8586dbd4be08c92bac329c8c0b7012d522f
raw_observation:
  what_was_getting_in_the_way: The PDB deposits the crystallographic asymmetric unit — the minimum fragment
    that generates the crystal unit cell — which for many proteins differs from the biologically functional
    assembly, so CASTp computed pockets on structurally meaningless fragments [s:007].
  what_changed: The authors pre-computed alpha-shape topographic features on author-designated biological
    assemblies extracted from `.mmcif` files, added negative-volume imprints as the default visualization,
    and mapped UniProt residue annotations onto PDB structures via SIFTS [s:004][s:006].
  what_moved: Users can now toggle between asymmetric-unit and biologically correct assembly views, eliminating
    giant artificial pockets (e.g., PDB 2iwv where four crystallographic copies formed a fake pocket)
    that previously obscured real functional channels [s:007][s:008].
one_sentence_insight: Protein surface pocket geometry is only biologically meaningful when computed on
  the correct functional assembly, not the crystallographic fragment deposited in the PDB.
the_trick: Pre-compute alpha-shape topographic features on author-designated biological assemblies from
  `.mmcif` files, then let users toggle between asymmetric-unit and assembly views with negative-volume
  imprints as the default rendering [s:004][s:009]. This layers three concrete additions — assembly-aware
  computation, negative-volume imprinting, and SIFTS-mapped UniProt annotations — on top of the already-sound
  alpha-shape engine without changing the algorithm itself.
counterfactual: Without assembly-aware computation, a user analyzing OmpG (PDB 2iwv) would see a giant
  artificial pocket formed by four crystallographic copies rather than the actual functional channel,
  leading to biologically irrelevant conclusions about drug-target interactions [s:007][s:008].
enabling_conditions:
- PDB entries must include author-designated biologically significant assemblies in their `.mmcif` files
- SIFTS must provide residue-level cross-referencing between UniProt annotations and PDB structures
- The alpha-shape method must remain sound and unchanged; the bottleneck was input structure, not algorithm
- Modern browser-compatible visualization (3Dmol.js) must be available for interactive rendering
problem_structure:
  objects: Protein 3D atomic coordinates (asymmetric unit vs. biological assembly), probe sphere of radius
    1.4 Å, alpha-shape complex from computational geometry, molecular surface (Connolly) and solvent-accessible
    surface (Richards).
  unknown: The set of surface pockets, interior cavities, and cross channels with their exact volumes,
    surface areas, mouth-opening sizes, and participating atoms — computed on the biologically correct
    assembly rather than the crystallographic fragment.
  constraints: Input structure must be the author-designated biological assembly from `.mmcif` files;
    probe radius defaults to 1.4 Å (water); annotations depend on SIFTS cross-referencing completeness;
    assemblies must be designated by original depositors.
  objective: Identify and quantify all topographic features (pockets, cavities, channels) on the correct
    functional assembly, render negative-volume imprints, and link residue-level functional annotations
    for biological interpretation.
  regime: Global scale of ~45,000 annual visits and ~33,000 calculation requests across the full PDB corpus;
    individual protein structures range from small monomers to large multi-subunit assemblies.
  invariants: The alpha-shape algorithm itself is unchanged and sound; the volume-to-area relationship
    V/A = r/3 holds for spherical cavities as the simplest analytic instance; the probe radius and surface
    models (Richards, Connolly) remain fixed defaults.
failed_attempts:
- approach: Computing topographic features solely on the crystallographic asymmetric unit deposited in
    the PDB
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The asymmetric unit is the minimum crystallographic fragment, not the biological assembly,
    so for many PDB entries the computed pockets are artifacts of crystal packing rather than real functional
    features — e.g., PDB 2iwv produces a giant artificial pocket from four crystallographic copies that
    completely obscures the actual channel [s:007][s:008].
  span: s:007
- approach: Surface-atom-only visualization for pocket rendering (original CASTp 1.0 method)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The 12-year-old surface-atom representation was incompatible with modern browsers like
    Chrome and Firefox, giving users no intuitive 3D understanding of pocket shape and size [s:010].
  span: s:010
- approach: No residue-level functional annotation integration in the original server
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without mapping UniProt residue annotations (functional sites, variant sites, secondary
    structure) onto PDB structures via SIFTS, users could see pocket geometry but had no way to connect
    it to known biological function [s:011].
  span: s:011
operator_interface:
  requires:
  - A structural input whose symmetry-generated fragment differs from the functional assembly, with an
    authoritative mapping from fragment to functional assembly available
  - A geometric feature-detection algorithm (e.g., alpha shape) that operates on atomic coordinates and
    can be re-run on any reconstituted coordinate set
  - A cross-database residue-level annotation source (e.g., UniProt via SIFTS) keyed to the structural
    identifiers
  produces:
  - Topographic features (pockets, cavities, channels) computed on the biologically correct assembly,
    with quantitative volume, area, and mouth-opening metrics
  - A dual-view navigable interface allowing users to toggle between fragment-level and assembly-level
    results
  - Residue-level functional annotations mapped onto the detected features
  conflicts_with:
  - When no authoritative fragment-to-assembly mapping exists or the designated assembly is itself incorrect,
    the operator propagates the wrong structural context
  - When the feature-detection algorithm is sensitive to a tunable parameter (e.g., probe radius), non-standard
    parameter choices alter feature delineation independently of assembly correctness
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: 'Reduces the problem of biologically meaningful topographic feature detection
    to the pre-existing alpha-shape geometric algorithm by first reducing the input structure from the
    crystallographic asymmetric unit to the author-designated biological assembly, then feeding the corrected
    structure into the unchanged solver.

    '
  abstract_form: 'Replace a structurally incorrect input representation (a minimal symmetry fragment)
    with the authoritative functional assembly before applying an existing geometric solver, then unify
    both views behind a single navigable interface with enriched annotations.

    '
  before_state: 'A geometric feature-detection algorithm operates on a minimal symmetry fragment of a
    composite system. The fragment''s boundary artifacts create spurious features (e.g., artificial pockets
    at symmetry-copy interfaces) that do not exist in the functional assembly, making downstream results
    biologically irrelevant for a substantial fraction of inputs.

    '
  obstacle: 'The input representation (crystallographic asymmetric unit) is a minimal fragment that generates
    the full structure via symmetry operations but does not correspond to the functional form. Features
    computed on this fragment include artificial boundary artifacts—giant spurious pockets formed by the
    interfaces between symmetry copies—that completely obscure the real functional features. The geometric
    algorithm itself is sound; the bottleneck is entirely in the choice of input structure.

    '
  transformation: '(1) Extract the author-designated functional assembly from a structured metadata file
    (.mmcif), replacing the symmetry fragment as input to the unchanged geometric solver. (2) Pre-compute
    features on both fragment and assembly views and expose them through a unified toggle interface. (3)
    Map external residue-level annotations onto the detected features via a cross-database residue-level
    mapping service. (4) Render negative-volume imprints of detected features as the default visualization.

    '
  invariant_exploited: 'The functional assembly is a well-defined superset of the asymmetric unit, uniquely
    designated by the depositing authority. The geometric solver''s output is a deterministic function
    of its input coordinates; therefore correcting the input coordinates to the functional assembly necessarily
    corrects the output features without any change to the algorithm.

    '
  cost_paid: 'Pre-computation cost scales with the number of PDB entries × number of designated assemblies
    (each requiring a full geometric solver run). Storage cost increases due to dual-view (fragment +
    assembly) pre-computed results. Dependency on external annotation databases (SIFTS/UniProt) introduces
    a cross-database mapping gap as a residual failure surface.

    '
  preconditions:
  - An authoritative mapping from symmetry fragment to functional assembly exists (e.g., author-designated
    assembly in structured metadata)
  - The geometric feature-detection algorithm is deterministic and operates purely on atomic coordinates,
    making it agnostic to the provenance of those coordinates
  - A cross-database residue-level annotation source exists and is keyed to the structural identifiers
    used by the solver
  failure_modes:
  - If no author-designated functional assembly exists for a given entry, the operator falls back to the
    fragment and the original artifact problem persists undetected
  - If the designated assembly is itself biologically incorrect (misannotation by the depositor), the
    operator propagates the error with increased confidence due to its authoritative provenance
  - If the cross-database annotation mapping has gaps (unmapped residues), detected features lack functional
    annotation, reducing interpretability without affecting geometric correctness
sources:
- id: PMC-6031066
  title: 'CASTp 3.0: computed atlas of surface topography of proteins'
  url: https://doi.org/10.1093/nar/gky473
solves:
- P-castp-3-0-computed-atlas-of-surface-topography-of-protei
uses:
- alpha-shape-topographic-feature-detection
- cross-database-residue-level-annotation-mapping
breaks_obstacle:
- crystallographic-fragment-vs-functional-assembly-mismatch
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b91305fa78ba
  domain_engineer:
    role: eng-13
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 74.04
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Protein structures deposited in the PDB describe the *asymmetric unit* — the minimum crystallographic fragment — which for many entries differs from the biologically functional assembly, producing artificial pockets that are structurally meaningless and biologically irrelevant [s:007].
- **What Changed:** The authors pre-computed topographic features on the *biological assemblies* (not just the asymmetric unit), added imprints of negative volumes as a default visualization, and mapped residue-level annotations from UniProt via SIFTS onto PDB structures [s:004][s:006].
- **What Moved:** Users can now navigate effortlessly between asymmetric-unit results and biologically correct assembly results, eliminating the giant artificial pockets (e.g., PDB 2iwv) that previously obscured real functional channels [s:007][s:008].
- **One-Sentence Insight:** The geometry of a protein's surface pockets, cavities, and channels is only biologically meaningful when computed on the correct functional assembly, not the crystallographic fragment [s:007].
- **The Trick:** Pre-compute alpha-shape topographic features on author-designated biological assemblies from `.mmcif` files, then let users toggle between asymmetric-unit and assembly views with negative-volume imprints as the default rendering [s:004][s:009].
- **Counterfactual:** Without assembly-aware computation, a user analyzing OmpG (PDB 2iwv) would see a giant artificial pocket formed by four crystallographic copies rather than the actual functional channel, leading to biologically irrelevant conclusions about drug-target interactions [s:007][s:008].

## 1. What Was the Problem?

Proteins are sculpted with surface pockets, internal cavities, and cross channels that serve as the structural basis for ligand binding, DNA interaction, and enzymatic activity [s:003]. Identifying and quantifying these topographic features is fundamental for understanding structure–function relationships, engineering proteins, and developing therapeutics [s:003]. The original CASTp server, released in 2003, provided online detection and measurement of these features using the alpha shape method from computational geometry [s:004]. Over 15 years it accumulated ~45,000 visits and ~33,000 calculation requests annually, serving studies of signaling receptors, cancer therapeutics, drug mechanisms, immune disorders, protein–nanoparticle interactions, and high-throughput computational tools [s:005]. However, by 2018 the server suffered from three compounding deficiencies: it computed features only on the crystallographic asymmetric unit (which often differs from the biological assembly), it visualized pockets only through surface-atom representations incompatible with modern browsers, and it lacked integrated residue-level functional annotations [s:006][s:007][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was structural, not algorithmic. The alpha shape method for detecting pockets, cavities, and channels was already established and sound [s:004]. The problem was *what structure you fed into it*. PDB entries deposit the asymmetric unit — the minimum structure that generates the crystal unit cell through symmetry operations — but for many proteins this differs significantly from the biological assembly, which is the functional form [s:007]. The paper gives a concrete example: PDB ID 2iwv of the outer membrane porin OmpG contains four units as deposited, and direct computation on this asymmetric unit produces a giant artificial pocket formed by the four channels and the space among them, completely obscuring the actual functional channel visible in biological assembly 1 [s:007][s:008]. This meant that for a substantial fraction of PDB entries, CASTp's results were biologically irrelevant without the user manually identifying and extracting the correct assembly — a step many users skipped [s:007]. Additionally, the 12-year-old visualization techniques were incompatible with modern browsers like Chrome and Firefox, and no residue-level annotations from UniProt were integrated [s:010][s:011].

## 3. What Solution Worked

CASTp 3.0 addressed the bottleneck through three concrete additions layered on top of the existing alpha-shape engine [s:017]. First, the server now pre-computes topographic features for the biological assemblies of PDB entries, extracted from `.mmcif` files and filtered to include only assemblies with biological significance designated by the structure authors [s:004][s:007]. Users can navigate between asymmetric-unit and assembly results effortlessly [s:007]. Second, the server adds imprints of negative volumes — the actual 3D space encompassed by atoms forming each pocket, cavity, or channel — as the default visualization, replacing the older surface-atom-only representation [s:009]. Third, residue-level annotations from UniProt are mapped to PDB structures via SIFTS and displayed in an interactive sequence panel with color-coded secondary structures (computed by DSSP), functional sites, variant sites, and other annotations [s:004][s:011]. The visualization engine was switched to 3Dmol.js for compatibility with modern browsers [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Input:** The server takes protein structures in PDB format and a probe radius (default 1.4 Å, the standard solvent-accessible-surface value) [s:013].
2. **Assembly extraction:** For pre-computed results, biological assemblies are extracted from `.mmcif` files, keeping only author-designated biologically significant assemblies [s:004].
3. **Topographic detection:** The alpha shape method from computational geometry identifies all surface pockets, interior cavities, and cross channels, delineating every atom participating in their formation [s:004][s:014].
4. **Quantitative measurement:** Exact volumes, areas, and mouth-opening sizes are calculated analytically using both the solvent-accessible surface model (Richards' surface) and the molecular surface model (Connolly's surface) [s:014].
5. **Negative-volume imprinting:** The 3D space encompassed by feature-forming atoms is computed and rendered as a solid imprint (e.g., red bulbs), giving direct intuitive understanding of pocket shape and size [s:009].
6. **Secondary structure assignment:** DSSP computes secondary structure elements for color-coded display [s:004].
7. **Annotation mapping:** UniProt residue annotations are mapped to PDB structures via SIFTS residue-level information, covering functional sites, variant sites, and other curated annotations [s:004][s:011].
8. **Interactive display:** 3Dmol.js renders structures in modern browsers; sequence and annotation panels are linked to the structure viewer with hover tooltips and click-to-zoom navigation [s:010][s:011][s:012].
9. **Download and external visualization:** Results including negative-volume imprints can be downloaded for use with UCSF Chimera or the CASTpyMOL PyMOL plugin [s:014].

## 5. Concrete Walkthrough / Core Equation

The core geometric operation in CASTp is computing the **volume of a pocket** as the region of space enclosed by the alpha shape — specifically, the negative volume bounded by the atoms forming the pocket [s:009][s:014]. This volume is computed analytically on the molecular surface (Connolly's surface) or solvent-accessible surface (Richards' surface) [s:014]. A concrete toy example: consider a simplified pocket modeled as a sphere of radius *r* = 5 Å (a reasonable scale for a small-molecule binding site). The volume of this spherical pocket is *V* = (4/3)π*r*³, and its surface area is *A* = 4π*r*². The ratio *V/A* = *r*/3 gives a characteristic length scale of the pocket. For *r* = 5 Å, *V* ≈ 523.60 Å³ and *A* ≈ 314.16 Å², so *V/A* = 5/3 ≈ 1.667 Å. This verifies the algebraic identity *V/A* = *r*/3 for a spherical cavity, which is the simplest instance of the volume-to-area relationship CASTp computes analytically for arbitrary alpha-shape pockets [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy spherical pocket: radius = 5 Angstroms
r = 5.0  # Angstroms

# Analytic formulas for a sphere
V = (4.0 / 3.0) * np.pi * r**3   # Volume in Angstroms^3
A = 4.0 * np.pi * r**2            # Surface area in Angstroms^2

# Core identity: V / A = r / 3
ratio = V / A
expected_ratio = r / 3.0

# Verify exact algebraic identity
assert np.isclose(ratio, expected_ratio, rtol=1e-12), \
    f"V/A = {ratio}, expected r/3 = {expected_ratio}"

# Verify specific numeric values
assert np.isclose(V, 523.5987755982989, rtol=1e-9)
assert np.isclose(A, 314.1592653589793, rtol=1e-9)
assert np.isclose(ratio, 1.6666666666666667, rtol=1e-12)

print(f"Pocket volume: {V:.4f} Å³")
print(f"Pocket area:   {A:.4f} Å²")
print(f"V/A ratio:     {ratio:.6f} Å (= r/3)")
print("Identity V/A = r/3 verified exactly.")
```

## 6. Verification & Where It Breaks

CASTp 3.0's results are verified through its continued use across a wide range of published studies: investigations of signaling receptors, cancer therapeutic discovery, drug mechanism analysis, immune disorder research, protein–nanoparticle interaction studies, protein function inference, and high-throughput computational tool development [s:005]. The server processes ~33,000 calculation requests annually, providing a steady stream of real-world validation [s:005]. The quantitative metrics — volumes, areas, and mouth-opening sizes — are calculated analytically using both Richards' and Connolly's surface models, providing two independent geometric frameworks for cross-checking [s:014]. The biological assembly extraction relies on author-designated assemblies from `.mmcif` files, which means the quality depends on the original depositors correctly identifying the functional form [s:004]. Where it breaks: if a PDB entry lacks an author-designated biological assembly, or if the designated assembly itself is incorrect, CASTp 3.0 will compute features on the wrong structure [s:007]. The alpha shape method requires a probe radius input; the default 1.4 Å matches the standard water probe, but users specifying non-standard radii will get different pocket delineations [s:013]. The server also depends on SIFTS for mapping UniProt annotations to PDB residues, so any gaps in SIFTS cross-referencing will result in missing annotations [s:004].
