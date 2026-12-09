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
one_sentence_insight: SHELXT solves crystal structures by first determining phases
  in space group P1, then testing every candidate space group against those phases
  to simultaneously identify both structure and symmetry.
the_trick: Rather than committing to a space group before solving phases, SHELXT defers
  the space-group decision by running a dual-space recycling algorithm entirely in
  P1 to obtain phases, then computes a figure of merit α for each candidate space
  group and origin shift. The correct combination is the one that makes the P1 phases
  most consistent with the proposed symmetry operations, effectively using the solved
  phases as evidence for symmetry rather than requiring symmetry as a prerequisite
  for solving.
counterfactual: Without this decoupling, ambiguous space groups (e.g., I222 vs. I212121,
  or two orientations of Pmn21) would force the user to guess wrong, corrupting the
  phase solution and yielding an incorrect or unsolvable structure. The rigid coupling
  between space-group assignment and phase solving means a wrong early commitment
  cannot be undone.
enabling_conditions:
- Dual-space recycling algorithms (charge flipping) can produce usable phases even
  in P1 without symmetry constraints
- Patterson superposition minimum function provides a reliable starting electron density
  for dual-space recycling
- A figure of merit α can quantify phase consistency with any candidate space group
  and origin shift
- The Laue group is determinable from diffraction intensities even when the full space
  group is ambiguous
- Computational parallelism makes it feasible to test all candidate space groups simultaneously
problem_structure:
  objects: X-ray diffraction intensities (measured observables), electron density
    maps (real-space functions), reciprocal-space structure factors (complex-valued
    amplitudes and phases), crystallographic space groups (discrete symmetry operations),
    and origin shifts (continuous translations).
  unknown: The crystallographic space group (discrete choice from candidates in the
    Laue group), the origin shift (continuous parameter), and the atomic structure
    (electron density or equivalently all phases of the structure factors).
  constraints: Measured intensities constrain |F| but not phase; systematic absences
    and Laue symmetry narrow but may not uniquely determine the space group; heavy
    atoms can distort intensity statistics; pseudo-symmetry can make distinct space
    groups indistinguishable by conventional tests.
  objective: Minimize the figure of merit α, which measures the F²-weighted inconsistency
    between P1 phases and the phase relationships imposed by each candidate space
    group and origin shift, thereby jointly identifying the correct symmetry and structure.
  regime: Routine single-crystal X-ray diffraction at atomic resolution; applies to
    small-molecule and macromolecular crystals where the phase problem is acute and
    space-group ambiguity is present.
  invariants: The Laue group of the diffraction pattern is invariant under the choice
    of space group within that Laue class; the total set of measured intensities is
    fixed regardless of space-group assignment; the P1 phases obtained from dual-space
    recycling are independent of any symmetry hypothesis.
failed_attempts:
- approach: Traditional workflow requiring space-group determination before phase
    solving begins, using systematic absences, Laue symmetry, and statistical intensity
    tests.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: When systematic absences are ambiguous (e.g., I222 and I212121 share
    identical absences) or heavy atoms distort intensity statistics, the wrong space
    group may be selected, and committing early to incorrect symmetry constraints
    cannot be undone, derailing the entire structure solution.
  span: s:004
- approach: Prior dual-space methods such as charge flipping applied within a pre-assigned
    space group.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Charge flipping already performed well when data were expanded to
    P1, but these methods did not systematically exploit the resulting P1 phases to
    determine the correct space group afterward, leaving the space-group ambiguity
    unresolved.
  span: s:005
operator_interface:
  requires:
  - Diffraction intensity data merged to Laue-group symmetry with measurable |F(h)|^2
    for each reflection h
  - A finite set of candidate space groups within the specified Laue group, each with
    known symmetry operators R_m and centring translations t_m
  - Resolution-limited reciprocal-space data expandable to P1 (no pre-assigned higher
    symmetry constraints)
  produces:
  - A ranked list of (space_group, origin_shift) pairs scored by figure of merit α,
    with the best pair selected
  - P1 electron-density phases refined under the selected symmetry, yielding atomic
    peak positions and element assignments
  conflicts_with:
  - When the true space group is a supergroup of all candidates in the Laue group
    (e.g., higher-symmetry case missed by systematic absences), α cannot identify
    the correct group [s:027]
  - When a dominant heavy-atom substructure is centrosymmetric but the full structure
    is non-centrosymmetric, pseudo-centrosymmetry corrupts phase consistency and α
    ranking [s:029]
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Defer a discrete structural choice (symmetry assignment) by solving
    in the most general unconstrained space, then score every candidate choice against
    the unconstrained solution via a consistency figure of merit, selecting the candidate
    that maximizes agreement.

    '
  before_state: 'A set of measured intensities |F(h)|^2 on a reciprocal lattice, with
    an unknown discrete symmetry group G drawn from a finite candidate set {G_1, ...,
    G_k} within a known Laue class. The correct G is ambiguous due to identical systematic
    absences or pseudo-symmetry.

    '
  obstacle: 'The conventional pipeline requires committing to a specific G before
    solving phases; a wrong commitment imposes incorrect symmetry constraints on the
    phase solution, making it unsolvable or yielding a wrong structure. The commitment
    is irreversible within the pipeline.

    '
  transformation: '(1) Expand all data to the trivial (most general) space P1, removing
    all symmetry constraints. (2) Solve phases in P1 via iterative dual-space recycling
    from a Patterson superposition minimum function. (3) For each candidate G_m and
    origin shift, compute a figure of merit α measuring how well the P1 phases satisfy
    the symmetry relations imposed by G_m (phase consistency η across equivalent reflections).
    (4) Select the (G_m, shift) minimizing α. (5) Re-run density modification under
    the selected symmetry to refine the solution.

    '
  invariant_exploited: 'The correct space group''s symmetry operators R_m and centring
    translations t_m impose exact phase relationships ψ(h_m) − ψ(h) = 2π(h · t_m)
    (mod 2π) on the true P1 phases. The figure of merit α exploits this algebraic
    consistency: for the correct G, η → 0 across all equivalent pairs, while for incorrect
    G, η remains random. This is a group-theoretic consistency check that is invariant
    under the choice of origin shift when the shift is co-enumerated.

    '
  cost_paid: '(1) Solving in P1 rather than the true (higher-symmetry) space group
    increases the number of independent reflections by the multiplicity factor of
    the point group, raising computational cost. (2) Testing all candidate space groups
    and origin shifts requires O(k) figure-of-merit evaluations, where k is the number
    of candidates in the Laue group. (3) The dual-space recycling in P1 may require
    more cycles to converge than in the correct space group.

    '
  preconditions:
  - Measured diffraction intensities are available over a sufficient fraction of reciprocal
    space (typically >50% of reflections to resolution limit) to support phase determination.
  - The true space group is a subgroup of one of the candidates in the enumerated
    Laue group (i.e., the candidate set is not missing the true group).
  - The structure does not possess a dominant heavy-atom substructure whose symmetry
    exceeds that of the true full structure (which would create pseudo-symmetry misleading
    the α ranking).
  failure_modes:
  - The true space group is a supergroup of all enumerated candidates (e.g., higher
    symmetry not captured by systematic absences), so no candidate achieves low α
    [s:027].
  - Pseudo-centrosymmetry from a heavy-atom substructure causes α to favor a centrosymmetric
    candidate over the true non-centrosymmetric group [s:029].
  - Element assignment errors (e.g., C↔N confusion) propagate from incorrect electron-density
    peak heights, though the space group itself may still be correct [s:029].
  - Incomplete or low-quality diffraction data yield noisy P1 phases, degrading α
    discrimination between candidates.
sources:
- id: PMC-4283466
  title: SHELXT – Integrated space-group and crystal-structure determination
  url: https://doi.org/10.1107/s2053273314026370
solves:
- P-shelxt-integrated-space-group-and-crystal-structure-dete
uses:
- dual_space_recycling_density_modification
- exhaustive_symmetry_consistency_scoring
- Patterson_superposition_minimum_function
breaks_obstacle:
- premature_symmetry_commitment_blocks_phase_solution
- ambiguous_systematic_absences_prevent_unique_space_group_assignment
depends_on: []
combines_with:
- W1969360633
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 59.21
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** SHELXT solves the crystallographic phase problem by first expanding all data to space group P1, running a dual-space recycling algorithm to obtain phases, and then testing every space group in the Laue group against those P1 phases to simultaneously determine both the structure and the space group [s:002].
- **The Trick:** Rather than committing to a space group before solving phases, SHELXT defers the space-group decision by solving in P1 and then computing a figure of merit α for each candidate space group and origin shift, selecting whichever combination makes the P1 phases most consistent with the proposed symmetry [s:014].
- **Counterfactual:** Without this decoupling, ambiguous space groups (e.g., I222 vs. I212121, or two orientations of Pmn21) would force the user to guess wrong, corrupting the phase solution and yielding an incorrect or unsolvable structure [s:004].

## 1. What Was the Problem?
Crystal structure determination by X-ray diffraction requires solving the phase problem: intensities of diffracted X-rays can be measured, but their relative phases cannot be directly observed [s:003]. Before phases can be solved, the crystal's space group must typically be determined from Laue symmetry, systematic absences, and statistical tests [s:004]. However, this space-group determination can be upset by dominant heavy atoms, pseudo-symmetry, or genuinely ambiguous cases where different space groups share identical systematic absences [s:004]. For example, I222 and I212121 have the same systematic absences, as do Pmmn and two different orientations of Pmn21 [s:004]. The user must guess the space group before solving phases, and a wrong guess can derail the entire structure solution [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The traditional workflow demands that the space group be fixed before phase solving begins [s:004]. When systematic absences are ambiguous or heavy atoms distort intensity statistics, the wrong space group may be selected, leading to failed or incorrect solutions [s:004]. Prior dual-space methods like charge flipping already performed well when data were expanded to P1 [s:005], but they did not systematically exploit the P1 phases to determine the correct space group afterward [s:005]. The bottleneck was the rigid coupling between space-group assignment and phase solving: committing early to one space group meant committing to potentially wrong symmetry constraints that could not be undone [s:004].

## 3. What Solution Worked
SHELXT decouples space-group determination from phase solving by running a dual-space recycling algorithm entirely in P1, starting from a Patterson superposition minimum function [s:009]. After obtaining P1 phases, it tests all space groups in the specified Laue group by computing a figure of merit α that measures how well the P1 phases are consistent with each candidate space group and origin shift [s:014]. The best solutions undergo further dual-space recycling in the chosen space group, followed by peak search, integrated density summation, and element assignment [s:002]. Isotropic refinement and Flack parameter calculation finalize the absolute structure [s:020]. The entire pipeline is parallelized for multiprocessor computers [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Data are merged according to the Laue group and expanded to P1; missing data above and below the resolution limit are added to reduce series-termination errors [s:007][s:010].
2. Dual-space recycling begins from a Patterson superposition minimum function, producing an initial electron density with 2N peaks (a double image of the structure) [s:009].
3. Each dual-space cycle applies density modification: a mask of Gaussian peaks is constructed, a random subset is deleted (omit map), and the density is multiplied by the mask to improve atomicity [s:011].
4. After convergence, three criteria (CC, R_weak, CHEM) are combined into CFOM to rank P1 solutions [s:012].
5. For each surviving P1 solution, α is computed for every candidate space group and origin shift; the correct combination minimizes α [s:014][s:015].
6. The best space group is applied, density modification continues, peaks are found, integrated densities are summed, and elements are assigned by calibrating against known bond distances (C–C, B cages, oxyanions) or heaviest-atom assumptions [s:017][s:018][s:019].
7. Isotropic refinement, Flack parameter determination, and structure assembly complete the solution [s:020][s:021].

## 5. Concrete Walkthrough / Core Equation
The key figure of merit α measures phase consistency with a candidate space group. For a reflection **h** with P1 phase ψ and its m-th symmetry equivalent **h**_m = **h**R_m with P1 phase ψ_m, the consistency measure η is defined such that for the correct space group and origin shift, η should be close to zero [s:014]. The figure of merit α is the F²-weighted sum of η² over all pairs of equivalents, normalized to unity for random phases [s:014]. Below is a toy verification of this formula with a simple 2D example: a centring vector (½,½) implies that reflections (h,k) and (h+1,k+1) should have phases differing by π (i.e., η ≈ 0 when phases are consistent). [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy: C-centred lattice, centring vector t = (0.5, 0.5)
# For reflection h=(1,0), equivalent h_m = h + centring translation in reciprocal space
# Phase difference for centring: delta_phi = 2*pi*(h1*t1 + h2*t2) mod 2*pi
# If P1 phases are consistent with C-centring, psi_m - psi_h = delta_phi

# Assign "true" phases consistent with C-centring
h = np.array([1, 0])  # reflection indices
t = np.array([0.5, 0.5])  # centring translation vector

# Expected phase shift for centring reflection
delta_phi = 2 * np.pi * (h[0]*t[0] + h[1]*t[1])  # = pi

# Suppose P1 phases are: psi_h = 0.3, psi_m = 0.3 + pi (consistent)
psi_h = 0.3
psi_m = 0.3 + delta_phi  # consistent case

# eta = psi_m - psi_h - delta_phi (should be ~0 for correct space group)
eta_consistent = psi_m - psi_h - delta_phi
assert np.isclose(eta_consistent, 0.0), "Consistent phases give eta=0"

# Now test inconsistent: psi_m_wrong = 0.3 + pi/3
psi_m_wrong = 0.3 + np.pi / 3
eta_wrong = psi_m_wrong - psi_h - delta_phi
assert not np.isclose(eta_wrong, 0.0), "Inconsistent phases give eta != 0"
assert np.isclose(eta_wrong, -2*np.pi/3), "Exact offset is -2pi/3"
```

## 6. Verification & Where It Breaks
SHELXT has solved many thousand structures with a high success rate; the correct space group was identified in about 97% of cases, and for about half of the structures every atom was located and assigned to the correct element [s:029]. The most common errors are carbon assigned as nitrogen or vice versa [s:029]. Poor solutions arise when heavy atoms correspond to a centrosymmetric substructure but the full structure possesses lower symmetry [s:029]. The Barkley et al. example shows a case where pseudo-centrosymmetry and incorrect element assignment (manganese misidentified) led SHELXT to suggest a wrong space group, while the true space group P63/mmc was a supergroup of all candidates tested [s:027]. The biggest danger is that inexperienced users may assume the program is always right [s:029]. Element assignments must always be checked, especially when extra elements are added, and disordered solvent molecules may be missed [s:029].
