---
schema_version: '2.1'
id: ARXIV-1611.05234
kind: solved_problem
title: Two-dimensional materials from high-throughput computational exfoliation of
  experimentally known compounds
year: 2018
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 2d3bf86e21fae1863a875ecf762078f60341d2bc69eb2ccc8ee5994fe45ffe22
one_sentence_insight: A geometry-based layered-structure detector applied to 108,423
  known 3D crystals, combined with vdW-DFT binding energies, uncovered 1,825 exfoliable
  2D materials.
the_trick: Build a 3×3×3 supercell for each crystal, identify chemically bonded manifolds
  via a distance-vs-vdW-radius criterion, and determine layer dimensionality from
  the rank of the periodic-image connectivity matrix—this works for any crystal orientation
  and any layer topology. Then use the discrepancy between interlayer distances computed
  with vdW and non-vdW functionals as a continuous, physically grounded exfoliability
  signal rather than relying on a single arbitrary binding-energy cutoff.
counterfactual: Without the supercell-based geometric screening, layered structures
  in low-symmetry systems (triclinic, monoclinic), interpenetrating layers, or layers
  spanning multiple unit cells would be missed entirely. Without the dual-functional
  discrepancy criterion, the continuous binding-energy distribution would force reliance
  on a single arbitrary cutoff, misclassifying borderline exfoliable materials.
enabling_conditions:
- Large curated 3D crystal databases (ICSD + COD) providing 108,423 unique structures
  as parent candidates
- Reliable vdW-inclusive DFT functionals (DF2-C09, rVV10) validated to 1.5% mean absolute
  percentage error on experimental interlayer distances
- A bond criterion tunable via Δ parameter calibrated against Alvarez's statistical
  interatomic-distance analysis
- Computational resources sufficient for structural relaxation and binding-energy
  evaluation of thousands of candidates
problem_structure:
  objects: 3D crystal structures from ICSD and COD, each represented as a periodic
    arrangement of atoms with fractional coordinates, lattice vectors, and species
    labels; derived supercells and connected-component graphs encoding bonded manifolds.
  unknown: A classification map from each 3D parent crystal to one of {non-layered,
    layered-but-not-exfoliable, potentially exfoliable, easily exfoliable}, plus per-material
    properties (binding energy, phonon stability, electronic structure) for the exfoliable
    subset.
  constraints: Bond detection must handle arbitrary crystal orientations and low-symmetry
    lattices; interlayer binding must be computed with vdW-corrected DFT because semi-local
    functionals (PBE, revPBE) carry 4–10% error in interlayer distances; the 3×3×3
    supercell bounds the maximum detectable layer periodicity.
  objective: Maximize the number of correctly identified exfoliable 2D materials while
    minimizing false positives (materials that cannot actually be isolated as monolayers)
    by combining geometric screening with a physically calibrated binding-energy criterion.
  regime: Bulk-to-monolayer exfoliation regime across all crystal systems; screening
    operates on the full inventory of known 3D crystals (~10^5), with downstream DFT
    applied to a filtered subset (~10^3).
  invariants: Chemical identity and stoichiometry of each parent crystal are preserved
    through screening; the rank of the periodic-image connectivity matrix is invariant
    under choice of supercell origin; interlayer distance is a conserved structural
    fingerprint used consistently across both functionals.
failed_attempts:
- approach: High-symmetry-only screening restricted to layers perpendicular to the
    [001] crystal axis
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Earlier screening efforts were limited to compounds whose layers
    aligned with a single high-symmetry crystallographic direction, missing layered
    structures in triclinic or monoclinic systems, interpenetrating layers with overlapping
    projections, and composite structures with mixed dimensionality.
  span: s:010
- approach: Semi-local DFT functionals (PBE, revPBE) for interlayer distance and binding
    energy prediction
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Standard semi-local DFT functionals were not designed to capture
    van-der-Waals interactions, yielding mean absolute percentage errors of 10% (PBE)
    and 4% (revPBE) in interlayer distances—far too large for reliable binding-energy
    assessment of weakly bonded layered systems.
  span: s:019
operator_interface:
  requires:
  - A curated database of discrete structures with known constituent-element identities
    and equilibrium coordinates in a periodic lattice
  - A bond-detection criterion parameterized by element-specific radii and a tunable
    offset delta
  - At least two levels of theory (one capturing weak inter-unit interactions, one
    not) for cross-validation
  produces:
  - A ranked candidate set of structures separable into sub-manifolds of reduced dimensionality,
    each annotated with a physically grounded exfoliability or separability score
  - Per-candidate binding-energy and interlayer-distance metrics validated against
    high-level reference data
  conflicts_with:
  - Structures where inter-unit interactions are dominated by charge transfer or ionic
    bonding that inflates binding energies beyond the physical criterion's valid range
  - Cases where the supercell size is insufficient to capture the true periodicity
    of the layered sub-manifold
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Systematically identify and extract lower-dimensional sub-manifolds
    from a large catalog of higher-dimensional discrete structures by combining a
    geometric connectivity-and-rank classifier with a physically calibrated inter-manifold
    binding criterion, then rank candidates by a dual-theory discrepancy metric rather
    than a single arbitrary threshold.

    '
  before_state: 'A large heterogeneous catalog of discrete structures embedded in
    a periodic lattice, with no systematic labeling of which structures contain separable
    lower-dimensional sub-units; prior screening restricted to structures aligned
    along a single high-symmetry axis.

    '
  obstacle: '(1) Prior geometric screening required layers perpendicular to a specific
    crystallographic axis, missing arbitrary-orientation and multi-cell-spanning sub-manifolds;
    (2) standard semi-local energy functionals carry 4–10% error in inter-unit distances,
    too large for reliable binding assessment; (3) the binding-energy distribution
    is continuous, making any single cutoff arbitrary.

    '
  transformation: 'Stage 1 — Build a supercell of each structure, detect bonds via
    a distance-vs-radii criterion, form connected components, and compute the rank
    of the periodic-image bond-vector matrix to classify each component''s dimensionality,
    reducing the catalog to layered candidates. Stage 2 — Relax candidate geometries
    with two levels of theory (one capturing weak inter-unit interactions, one not)
    and validate inter-unit distances against reference data. Stage 3 — Compute binding
    energies and apply a dual-functional discrepancy criterion: discard candidates
    whose binding energy exceeds a threshold AND whose inter-unit distances agree
    across both levels of theory (indicating strong, non-dispersive bonding); retain
    the rest as separable.

    '
  invariant_exploited: 'The rank of the matrix of periodic-image bond vectors is a
    topological invariant of the connected component that directly encodes its effective
    dimensionality (0, 1, 2, or 3), independent of crystal orientation or unit-cell
    choice. Additionally, the discrepancy between weak-interaction-aware and weak-interaction-blind
    energy functionals provides a physically grounded, continuous signal for inter-unit
    bond character.

    '
  cost_paid: '(1) 3×3×3 supercell construction scales as 27× per structure, limiting
    the supercell size for large unit cells; (2) two separate DFT relaxations per
    candidate (dual-functional) doubles computational cost; (3) the heuristic bond-criterion
    parameter delta is tuned over a narrow range and may fail for bonding types outside
    the parameterization (e.g., hydrogen or metallic bonding); (4) the binding-energy
    cutoff remains partially arbitrary, mitigated but not eliminated by the discrepancy
    criterion.

    '
  preconditions:
  - Structures must be representable as periodic lattices with well-defined equilibrium
    atomic coordinates and known constituent elements
  - A reliable bond-detection criterion must exist for the element set present (element-specific
    radii with a tunable offset)
  - At least two levels of theory must be available, differing in their treatment
    of weak inter-unit interactions
  - The supercell size must be large enough to capture the full extent of any sub-manifold
    within the unit cell
  failure_modes:
  - Structures with sub-manifolds spanning more than the supercell size are misclassified
    as higher-dimensional
  - Hydrogen-bonded or metallically-bonded inter-unit junctions fall outside the heuristic
    bond criterion's parameterization, leading to false positives or negatives
  - Charge-transfer or ionic intercalation between sub-units inflates binding energies,
    correctly flagging non-separability but potentially masking genuinely exfoliable
    sub-units in mixed-dimensionality composites
  - The continuous binding-energy distribution means borderline cases near the cutoff
    are sensitive to the exact functional choice and delta parameter
sources:
- id: ARXIV-1611.05234
  title: Two-dimensional materials from high-throughput computational exfoliation
    of experimentally known compounds
  url: https://doi.org/10.1038/s41565-017-0035-5
solves:
- P-two-dimensional-materials-from-high-throughput-computati
uses:
- geometric-connectivity-dimensionality-classification
- vdw-dft-interlayer-relaxation
- dual-functional-discrepancy-exfoliation-criterion
breaks_obstacle:
- high-symmetry-axis-restricted-layered-search
- arbitrary-binding-energy-cutoff-instead-of-physical-criterion
- semi-local-dft-inaccuracy-for-interlayer-interactions
depends_on: []
combines_with:
- ARXIV-1908.08269
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 54.21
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
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By systematically screening 108,423 experimentally known 3D compounds with a geometry-based layered-structure detector and van-der-Waals DFT binding-energy calculations, the authors identified 1,825 exfoliable 2D materials—far exceeding the few dozen previously known—by exploiting the vast structural diversity already catalogued in crystallographic databases [s:002][s:039].
- **The Trick:** Build a supercell, rank connectivity via the matrix of periodic-image bond vectors, and use the discrepancy between vdW and non-vdW interlayer distances as a continuous, physically grounded exfoliability criterion rather than an arbitrary binding-energy cutoff [s:014][s:023].
- **Counterfactual:** Without the geometric screening that handles arbitrary crystal orientations, interpenetrating layers, and mixed-dimensionality composites, the search would have missed non-trivial layered structures in triclinic or monoclinic systems and compounds whose layers extend beyond the primitive cell [s:010][s:011].

## 1. What Was the Problem?
Only a few dozen 2D materials had been experimentally synthesised or exfoliated, despite the enormous promise of 2D materials for electronics, thermoelectrics, spintronics, and van-der-Waals heterostructures [s:003]. The known 3D crystal databases—ICSD and COD combined—contained over half a million entries, yet 2D materials databases were scarce: an early scan of ICSD found only 92 two-dimensional compounds, a subsequent study identified 103 compounds among specific classes, and another focused on transition-metal dichalcogenides and oxides found only 51 stable ones [s:004]. The bottleneck was not a lack of candidate 3D parents but the absence of a systematic, general protocol to identify which of those parents could yield exfoliable monolayers, especially beyond high-symmetry hexagonal structures aligned along a single crystallographic axis [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Earlier screening efforts, such as the pioneering attempt by Lebègue and coauthors, were restricted to high-symmetry compounds having layers perpendicular to the [001] crystal axis [s:010]. This missed several realistic scenarios: layered structures in triclinic or monoclinic systems not aligned to a standard crystallographic direction, layers extending over multiple unit cells requiring supercells, interpenetrating layers with overlapping atomic projections and no vacuum gap, and composite structures containing subunits of different dimensionalities such as 2D layers intercalated with 0D molecules [s:009][s:011]. Additionally, standard semi-local DFT functionals like PBE and revPBE were not designed to predict van-der-Waals interactions, yielding mean absolute percentage errors in interlayer distances of 10% and 4% respectively—far too large for reliable binding-energy assessment [s:019].

## 3. What Solution Worked
The authors deployed a three-stage pipeline: (1) a geometric algorithm operating on 3×3×3 supercells that identifies chemically bonded manifolds of any dimensionality regardless of crystal orientation, reducing 108,423 unique 3D structures to 5,619 layered candidates [s:014]; (2) vdW-DFT structural relaxation using both DF2-C09 and rVV10 functionals, validated against experimental interlayer distances with mean absolute percentage errors of only 1.5% [s:019]; and (3) binding-energy computation with a dual-functional discrepancy criterion that separates easily exfoliable materials (binding energy below 130 meV·Å⁻² with large interlayer-distance discrepancy between vdW and non-vdW functionals) from non-exfoliable ones [s:023][s:024]. This yielded 1,036 easily exfoliable and 789 potentially exfoliable compounds, a total of 1,825 candidates [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Extract 108,423 unique 3D crystal structures from ICSD and COD, filtering syntax errors, partial occupancies, and duplicates [s:007][s:008].
2. Build a 3×3×3 supercell for each structure and identify chemical bonds using the criterion d_{i,j} < r_i^vdW + r_j^vdW − Δ, with Δ scanned over five values between 1.1 Å and 1.5 Å based on Alvarez's statistical analysis of interatomic distances [s:012][s:013].
3. Determine the dimensionality of each connected manifold from the rank of the matrix formed by vectors linking atoms to their chemically connected periodic images, yielding 5,619 layered candidates (set B) [s:014].
4. Relax 3,210 layered structures (set C) with DF2-C09 and rVV10 vdW functionals; validate interlayer distances against experiment, achieving 1.5% mean absolute percentage error [s:018][s:019].
5. Compute binding energies for 2,662 structures (set D) that remain layered after relaxation; validate against RPA reference values for graphite, h-BN, and TMDs [s:021][s:022].
6. Apply the dual-functional discrepancy criterion: compounds with binding energy above 130 meV·Å⁻² and similar interlayer distances under revPBE vs. vdW functionals are discarded; the remainder are classified as easily or potentially exfoliable [s:023][s:024][s:025].
7. For the 258 easily exfoliable compounds with ≤6 atoms per primitive cell, compute phonon dispersions, electronic band structures, magnetic ground states, and topological invariants, finding 37 ferromagnets, 19 antiferromagnets, 2 quantum spin Hall insulators, and 4 compensated semimetals [s:033][s:036][s:037].

## 5. Concrete Walkthrough / Core Equation
The core bonding criterion determines whether two atoms are chemically connected based on their interatomic distance relative to their van-der-Waals radii minus a tunable parameter Δ [s:013]. The paper states that covalent bonds are likely to form when the interatomic distance is smaller than the sum of the vdW radii minus Δ, where Δ averages 1.3 Å [s:013]. Below we verify this inequality with a constructed toy example using symbolic values [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def are_bonded(d_ij, r_i_vdw, r_j_vdw, delta):
    """Bond criterion from the paper: d_ij < r_i + r_j - delta."""
    threshold = r_i_vdw + r_j_vdw - delta
    return d_ij < threshold

# Toy case: two atoms with vdW radii 1.2 and 1.1, delta = 1.3 (paper's average)
r_i, r_j, delta = 1.2, 1.1, 1.3
threshold = r_i + r_j - delta  # = 1.0

# Case 1: close atoms → bonded
d_close = 0.9
assert are_bonded(d_close, r_i, r_j, delta) == True

# Case 2: far atoms → not bonded
d_far = 1.1
assert are_bonded(d_far, r_i, r_j, delta) == False

# Case 3: exactly at threshold → not bonded (strict inequality)
assert are_bonded(threshold, r_i, r_j, delta) == False

# Verify threshold value
assert np.isclose(threshold, 1.0)
```

## 6. Verification & Where It Breaks
The binding energies computed with DF2-C09 and rVV10 were validated against random-phase-approximation (RPA) reference calculations for well-known layered materials including graphite, hexagonal boron nitride, and several transition-metal dichalcogenides, showing very good agreement [s:021]. Over 80% of the 258 studied monolayers exhibited positive phonon dispersions, supporting the soundness of the exfoliation protocol [s:035]. However, the geometric screening uses a heuristic bond criterion with a tunable Δ parameter; special cases involving hydrogen bonding or metallic bonding are acknowledged but not considered [s:013]. The 3×3×3 supercell may not be large enough for all structures in principle [s:014]. The binding-energy distribution is quite continuous, making any single cutoff somewhat arbitrary—the authors mitigate this by correlating binding energy with interlayer-distance discrepancy between functionals [s:023]. Compounds with mixed dimensionality (0D intercalants with 2D layers) can exhibit charge transfer and ionic bonding that inflates binding energies, correctly flagging them as non-exfoliable [s:022].
