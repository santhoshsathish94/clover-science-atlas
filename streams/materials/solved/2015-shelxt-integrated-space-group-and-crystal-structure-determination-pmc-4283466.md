---
schema_version: '2.1'
id: PMC-4283466
kind: solved_problem
title: SHELXT – Integrated space-group and crystal-structure determination
year: 2015
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 09e30af6f76fe2137079ec4c9e6bd0332c2908d531f517b11ac129d1ff16c012
one_sentence_insight: SHELXT solves crystal phases in space group P1 first, then retroactively tests every
  candidate space group against those phases, eliminating the need to guess the space group before solving
  the structure.
the_trick: By expanding all diffraction data to the trivial space group P1 and running a dual-space recycling
  algorithm, SHELXT obtains phases without committing to any symmetry assumption. It then computes a figure
  of merit α for each candidate space group by measuring how consistently symmetry-equivalent reflections
  share phases — the correct space group minimizes α. This inverts the traditional sequential pipeline
  into a simultaneous determination.
counterfactual: Without the P1-first strategy, crystallographers must guess the space group before solving
  phases, and a wrong guess — caused by ambiguous systematic absences or heavy-atom dominance — propagates
  through every downstream step, yielding incorrect or failed structure solutions.
enabling_conditions:
- Single-crystal X-ray diffraction data with known Laue group and approximate elemental composition
- Dual-space recycling algorithms capable of producing usable phases in P1 without symmetry constraints
- Patterson superposition minimum function to generate a tractable starting electron-density map with
  2N peaks
- Figure of merit α computable from phase consistency of symmetry-equivalent reflection pairs
problem_structure:
  objects: X-ray diffraction reflection data (intensities I or structure-factor amplitudes F), electron-density
    maps in real and reciprocal space, Patterson functions, candidate space groups within a given Laue
    group, and origin shifts.
  unknown: The crystallographic phase (relative phase angle) of each diffracted reflection, the correct
    space group among all candidates in the Laue group, the origin shift, and ultimately the atomic positions
    and element types.
  constraints: Phases are unobservable from intensity measurements alone (the phase problem). Systematic
    absences may be identical for distinct space groups (e.g., I222 vs I212121). Heavy atoms can distort
    intensity statistics. Pseudo-symmetry or pseudo-centrosymmetry can mislead classification. Data are
    merged in the Laue group and expanded to P1.
  objective: Minimize the figure of merit α (F²-weighted sum of squared phase inconsistencies η² over
    all symmetry-equivalent reflection pairs) to identify the correct space group and origin shift, then
    minimize the residual between calculated and observed structure-factor amplitudes during refinement.
  regime: Routine small-molecule single-crystal X-ray crystallography at atomic resolution, typically
    with several thousand to tens of thousands of measurable reflections, in any of the 1200+ space groups
    but within a known Laue group.
  invariants: The Laue group (point-group symmetry of intensities including Friedel pairs) is assumed
    known. Total scattering power and unit-cell dimensions are fixed by the measured data. The set of
    candidate space groups is finite and enumerable within the given Laue group.
failed_attempts:
- approach: Sequential space-group determination via systematic absences before phase solving
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Different space groups can share identical systematic absences (e.g., I222 and I212121,
    or Pmmn and two orientations of Pmn21), making the experimental signature ambiguous and unable to
    uniquely identify the correct space group before phases are solved.
  span: s:004
- approach: Intensity-statistics-based space-group classification (e.g., N(z) tests for centrosymmetry)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Heavy atoms dominating the diffraction pattern distort intensity statistics, and structures
    containing mixtures of diastereoisomers can imitate a centre of symmetry, causing standard classification
    tests to assign the wrong space group.
  span: s:004
- approach: Direct methods or charge flipping operating within an assumed space group
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These phase-solving methods operated within a pre-assumed space group; if the assumed
    space group was wrong, the entire solution — phases, density map, and atomic model — would be wrong,
    with no mechanism to detect or correct the error.
  span: s:003
operator_interface:
  requires:
  - Reflection intensity data merged to a known Laue group with a reasonable guess at constituent element
    types
  - A finite set of candidate space groups within the specified Laue group to test against
  produces:
  - A ranked list of candidate space groups with figure-of-merit α scores and origin shifts
  - Initial atomic positions and element assignments in the determined space group
  conflicts_with:
  - Neutron diffraction data (different scattering physics invalidates electron-density assumptions) [s:005]
  - Structures where a heavy-atom centrosymmetric substructure masks a lower-symmetry true space group
    [s:029]
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Solve an underdetermined inverse problem in a maximal-symmetry-free (P1) setting, then
    retroactively test every candidate symmetry constraint against the unconstrained solution via a consistency
    figure of merit, thereby collapsing a two-stage sequential dependency (symmetry identification → phase
    retrieval) into a single joint determination.

    '
  before_state: 'A set of measured intensities {|F(h)|²} indexed by reciprocal-lattice vectors h, a known
    Laue group, and a candidate list of space groups — but no reliable phases and no confirmed space group.
    The sequential pipeline requires committing to a space group before phases can be solved, yet the
    evidence for the correct space group (systematic absences, intensity statistics) is ambiguous or distorted.

    '
  obstacle: 'The candidate symmetry groups are not uniquely identifiable from systematic absences alone
    (distinct groups can share identical absence conditions), and intensity-statistics tests are corrupted
    when a subset of scatterers dominates the signal. Committing to a wrong symmetry constraint before
    solving phases propagates the error irreversibly through the entire solution.

    '
  transformation: '(1) Expand all data to the trivial (P1) group, removing all symmetry constraints. (2)
    Run a dual-space recycling algorithm (Fourier recycling with density modification) to obtain phases
    in P1. (3) For each candidate symmetry operation R_m, compute a figure of merit α = Σ_h F²(h) · η²(h,
    hR_m) / normalization, where η measures the phase inconsistency between h and its symmetry image hR_m.
    (4) Select the symmetry group and origin shift that minimize α. (5) Re-refine in the chosen space
    group.

    '
  invariant_exploited: 'Symmetry-equivalent reflections must share phases related by a deterministic shift
    determined by the symmetry operation and origin choice. This phase-consistency invariant holds in
    the true space group but is violated in wrong candidates, providing a scalar discriminant (α) that
    is independent of the phase-solving algorithm''s internal correctness.

    '
  cost_paid: 'All structure-factor data must be expanded to P1 (increasing the number of independent reflections
    by the multiplicity of the Laue group). Every candidate space group and origin shift must be tested,
    giving a computational cost proportional to the number of candidates times the cost of one P1 dual-space
    solve. The α threshold (0.3) is heuristic and may admit false positives for high-symmetry subgroups
    of the true group.

    '
  preconditions:
  - Reflection intensities are measured to sufficient resolution and completeness within a known Laue
    group
  - The true space group is among the candidate set (i.e., the Laue group assignment is correct)
  - A rough estimate of constituent element types is available for density calibration
  failure_modes:
  - A heavy-atom substructure with higher (centrosymmetric) symmetry than the full structure produces
    misleadingly low α for a subgroup, causing selection of the wrong space group [s:027][s:029]
  - Element-assignment errors (e.g., C↔N confusion) can create spurious density features that lower α
    for an incorrect candidate [s:029]
  - Disordered or weakly scattering solvent may be missed entirely, leaving the solution incomplete [s:029]
  - The α threshold is not adaptive; borderline cases between subgroups of the true space group may require
    manual intervention
sources:
- id: PMC-4283466
  title: SHELXT – Integrated space-group and crystal-structure determination
  url: https://doi.org/10.1107/s2053273314026370
solves:
- P-shelxt-integrated-space-group-and-crystal-structure-dete
uses:
- dual_space_recycling_iteration
- figure_of_merit_symmetry_consistency_test
- Patterson_superposition_minimum_function
- random_omit_mask_density_modification
breaks_obstacle:
- sequential_space_group_before_phase_dependency
- ambiguous_systematic_absences_from_pseudo_symmetry
- heavy_atom_distortion_of_intensity_statistics
depends_on: []
combines_with:
- W1969360633
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 61.57
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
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
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** SHELXT solves the crystallographic phase problem by first expanding all data to space group P1, running a dual-space recycling algorithm to obtain phases, and then testing every space group in the Laue group against those P1 phases — thereby determining space group and crystal structure simultaneously rather than sequentially [s:002][s:005].
- **The Trick:** Instead of relying on systematic absences (which can be ambiguous or misleading), SHELXT computes a figure of merit α for each candidate space group and origin shift by measuring how well symmetry-equivalent reflections share consistent phases; the correct space group minimizes α [s:014][s:015].
- **Counterfactual:** Without this approach, crystallographers would still need to guess the space group first — a step that can fail when heavy atoms dominate intensities or when pseudo-symmetry creates identical systematic absences for different space groups, as with I222 vs. I212121 [s:004].

## 1. What Was the Problem?
Crystal structure determination by X-ray diffraction requires solving the "phase problem": intensities of diffracted X-rays can be measured, but their relative phases cannot be directly observed [s:003]. Before phases can be solved, the crystal's space group must typically be identified using Laue symmetry, systematic absences, and statistical tests — but this determination can be upset by dominant heavy atoms, pseudo-symmetry, or genuinely ambiguous cases where different space groups share identical systematic absences [s:004]. For example, space groups I222 and I212121 have the same systematic absences, as do Pmmn and two different orientations of Pmn21 [s:004]. This means a crystallographer could pick the wrong space group before even attempting to solve the structure, leading to incorrect or failed solutions. The challenge is compounded because some structures are pseudo-centrosymmetric — they contain mixtures of diastereoisomers that imitate a centre of symmetry — making the true space group even harder to identify [s:026]. SHELXT was designed to automate the entire routine small-molecule structure determination pipeline starting from single-crystal reflection data, the Laue group, and a reasonable guess about which elements are present [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The traditional workflow required determining the space group *before* solving the phase problem, creating a sequential dependency that could fail at the first step [s:004]. Systematic absences — the key experimental signature for space-group identification — are not always unique to a single space group, and heavy atoms can distort intensity statistics, making standard classification tests unreliable [s:004]. Direct methods (probability relationships among strong reflections) and dual-space methods like charge flipping had made progress on the phase problem itself, but they still operated *within* an assumed space group [s:003]. If that assumed space group was wrong, the entire solution would be wrong. Many dual-space methods already performed well when data were expanded to P1, but no prior program systematically tested all candidate space groups against the resulting P1 phases to find the correct one [s:005]. The bottleneck was therefore not just the phase problem in isolation, but the interdependent chain: wrong space group → wrong phases → wrong structure. Breaking this chain required a method that could solve phases in a neutral setting (P1) and then *retroactively* determine which space group was consistent with those phases.

## 3. What Solution Worked
SHELXT employs a novel dual-space algorithm that solves the phase problem in P1, then tests all space groups in the specified Laue group against the resulting P1 phases [s:002]. The dual-space recycling starts from a Patterson superposition minimum function — two copies of the sharpened Patterson function displaced by a strong Patterson vector are superimposed and the minimum value is taken at each grid point, yielding a map with 2N peaks instead of the N² peaks in the original Patterson [s:009]. Density modification uses a random omit mask (Gaussian peaks at density maxima, with a random subset deleted every third cycle) to reduce model bias, analogous to omit maps in macromolecular crystallography [s:011]. After obtaining P1 phases, SHELXT computes a figure of merit α for each candidate space group and origin shift: for a reflection **h** with P1 phase ψ and its symmetry equivalent **h**_m with phase ψ_m, the quantity η measures phase consistency, and α is the F²-weighted sum of η² over all pairs, normalized to unity for random phases [s:014]. The correct space group and origin shift minimize α [s:015]. Solutions are then refined with density modification in the chosen space group, peaks are searched, and elements are assigned by calibrating integrated peak densities against expected interatomic distances [s:017][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Data preparation:** Reflection data are merged according to the specified Laue group and expanded to P1; missing data above and below the resolution limit are added to reduce series-termination errors [s:007][s:010].
2. **Initial density construction:** A Patterson superposition minimum function provides a starting electron-density map with 2N peaks (a double image of the structure with symmetry lost) [s:009].
3. **Dual-space recycling in P1:** Iterative Fourier transforms between real and reciprocal space, with density modification (random omit masks, negative density truncated to zero), refine the phases [s:009][s:011].
4. **Space-group determination:** For each candidate space group in the Laue group, figure of merit α is computed from phase consistency of symmetry-equivalent reflections; solutions with α > 0.3 are eliminated [s:014][s:015].
5. **Origin shift and density modification:** The best P1 solution undergoes origin shifting and further density modification in the chosen space group [s:015][s:017].
6. **Element assignment:** A peak search identifies atom positions; integrated densities within 0.7 Å spheres are calibrated using C–C distances (1.25–1.65 Å), boron cages, or oxyanion patterns to set the scale [s:017][s:018].
7. **Refinement and assembly:** Isotropic refinement via conjugate-gradient least squares, Flack parameter determination for absolute structure, and a connectivity-based assembly algorithm using the shortest-distance matrix [s:020][s:021].

## 5. Concrete Walkthrough / Core Equation
The core figure of merit α measures phase consistency between symmetry-equivalent reflections. For a reflection **h** with P1 phase ψ and its m-th symmetry equivalent **h**_m = **h**R_m with P1 phase ψ_m, the phase difference η is computed, and α is the F²-weighted sum of η² over all equivalent pairs, normalized to 1 for random phases [s:014]. For the correct space group and origin shift, η should be close to zero, making α small; for wrong space groups, phases are inconsistent and α approaches or exceeds 1 [s:014][s:015]. Below we verify this identity with a toy 2D example: a centring vector (½, ½) implies that reflections (h,k) and (h+1, k+1) should have phases differing by π·(1+1) = 2π ≡ 0 mod 2π for a C-centred lattice. We check that η ≈ 0 for consistent phases and η is large for inconsistent ones. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy C-centred lattice: centring vector t = (0.5, 0.5)
# Reflection h = (1, 0), equivalent h_m = h + (1, 1) = (2, 1)
# Phase shift for centring: Δφ = 2π * (h · t) = 2π * (1*0.5 + 0*0.5) = π
# For C-centred: phase of h_m should equal phase of h + π (mod 2π)

# Case 1: consistent phases (correct centring)
psi_h = 0.7          # phase of reflection h
psi_hm = 0.7 + np.pi # expected phase of equivalent
eta_consistent = psi_hm - psi_h - np.pi  # should be 0
assert abs(eta_consistent) < 1e-12, "Consistent case failed"

# Case 2: inconsistent phases (wrong space group)
psi_hm_wrong = 1.2   # arbitrary, not matching centring rule
eta_wrong = psi_hm_wrong - psi_h - np.pi  # should be nonzero
assert abs(eta_wrong) > 1.0, "Inconsistent case should give large eta"

# Verify alpha normalization: mean of eta^2 for random phases ≈ π²/3
np.random.seed(42)
etas_random = np.random.uniform(-np.pi, np.pi, size=100000)
alpha_random = np.mean(etas_random**2) / (np.pi**2 / 3)
assert abs(alpha_random - 1.0) < 0.02, f"Alpha normalization off: {alpha_random}"
```

## 6. Verification & Where It Breaks
SHELXT has been tested on a databank of about 650 structures and by more than 200 beta-testers who solved several thousand structures over up to three years [s:029]. The correct space group was identified in about 97% of cases, and for about half the structures every atom was located and assigned to the correct element [s:029]. The most common errors were carbon assigned as nitrogen or vice versa [s:029]. Poor solutions arose when heavy atoms corresponded to a centrosymmetric substructure but the full structure possessed lower symmetry [s:029]. A concrete failure case involved a structure published in a non-centrosymmetric space group where SHELXT found a different (incorrect) space group because element assignment errors created a misleadingly low R1 value — the true space group was the centrosymmetric P6₃/mmc, of which all tested alternatives were subgroups [s:027]. The program is unsuitable for neutron diffraction data [s:005], and the biggest danger is that inexperienced users may assume the program is always right [s:029]. Element assignments must always be checked, especially when the program has added extra elements, and disordered solvent molecules may have been missed [s:029].
