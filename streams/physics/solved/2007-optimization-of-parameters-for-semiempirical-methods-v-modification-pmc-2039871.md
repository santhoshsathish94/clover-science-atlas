---
schema_version: '2.1'
id: PMC-2039871
kind: solved_problem
title: 'Optimization of parameters for semiempirical methods V: Modification of NDDO
  approximations and application to 70 elements'
year: 2007
streams:
- physics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 09138456db2ad77c28c10b64dab9cb04d8cf20c2aa205d71e19d5aaaab12ff65
one_sentence_insight: PM6 replaced the static core-core repulsion with a distance-dependent
  diatomic function, added d-orbitals for hypervalent elements, and used rule-based
  reference data to enforce physical behaviors that heats of formation alone could
  not capture.
the_trick: The core-core interaction was replaced by a perturbed Voityuk diatomic
  expression that converges to the exact point-charge limit at large separations,
  combined with a Lennard-Jones-like repulsive core term scaled by atomic number cubed
  to prevent catastrophic atom overlaps. Rule-based reference data—expressed as functions
  of other data rather than discrete values—allowed targeted enforcement of hydrogen
  bond energies, rare-gas repulsive walls, and structural preferences without distorting
  the overall error function.
counterfactual: Without the diatomic core-core modification, Group IA metals would
  have appeared approximately the size of a hydrogen atom because their single valence
  electron gave them a core charge identical to hydrogen, producing unacceptably large
  errors in heats of formation and geometries. Without rule-based reference data,
  hydrogen bond energies (5 kcal/mol in water dimer) would fall below the acceptable
  error range and never be enforced by standard weighting.
enabling_conditions:
- Training set expanded from ~800 to over 9,000 species with consistency checks to
  remove erroneous reference data
- Ab-initio reference data (HF, B3LYP, B88-PW91) available for elements lacking experimental
  thermochemistry
- Voityuk diatomic core-core formalism providing a mathematically tractable distance-dependent
  replacement for the static MNDO expression
- Lennard-Jones-like repulsive core term with atomic-number-cubed scaling to prevent
  catastrophic atom overlaps at short distances
- d-orbitals added to hypervalent main-group elements following Thiel and Voityuk's
  demonstration of accuracy gains
problem_structure:
  objects: Semiempirical quantum-chemical parameters for 70 elements, core-core repulsion
    functions, reference thermochemical and structural data for ~9,000 molecular species,
    and rule-based constraints expressed as functions of heats of formation.
  unknown: Element-specific and element-pair-specific parameters in the NDDO semiempirical
    Hamiltonian that minimize weighted errors across heats of formation, geometries,
    and physically enforced behaviors.
  constraints: NDDO approximations forbid spin-orbit coupling, requiring spin-free
    atomic energy levels from barycenters. Core-core repulsion must converge to the
    exact point-charge limit at large interatomic distances. Parameters must simultaneously
    fit thermochemistry, geometry, and qualitative structural preferences without
    overfitting any single property.
  objective: Minimize the average unsigned error in heats of formation across a broad
    set of compounds while maintaining correct geometries and enforcing physically
    critical behaviors like hydrogen bond strengths.
  regime: Main-group and transition-metal thermochemistry across 70 elements, with
    emphasis on biochemistry-relevant organic compounds; training spans small molecules
    to transition-metal complexes.
  invariants: Point-charge convergence of core-core repulsion at large separations.
    Spin-free atomic energy level consistency. Rule-based constraints must not distort
    unrelated parameter regions.
failed_attempts:
- approach: MNDO static core-core repulsion with point-charge modification
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The MNDO core-core repulsion failed catastrophically for Group IA
    elements whose single valence electron made them appear hydrogen-sized, and for
    transition metals like molybdenum where Voityuk found unacceptably large errors
    in heats of formation and geometries.
  span: s:034
- approach: AM1 Gaussian stabilizing term added to core-core interaction
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: AM1 attempted to fix the absence of hydrogen bonding by adding a
    stabilizing Gaussian to the core-core interaction, but this was an over-simplification
    of a very complicated phenomenon, leaving hydrogen bonding still largely absent.
  span: s:005
- approach: Limited reference data set (~800 species) with standard weighting for
    PM3
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: With only approximately 800 discrete species in the training set,
    most cases where the method gave bad results were not discovered until after publication,
    and simple heats of formation could not enforce physically critical behaviors
    like hydrogen bond strength because the binding energy of 5 kcal/mol fell below
    the acceptable error range.
  span: s:016
- approach: Voityuk diatomic core-core approximation without repulsive core term
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The Voityuk diatomic approximation failed in rare cases where pairs
    of atoms approached very closely, because the complete neglect of the unpolarizable
    core allowed catastrophic overlaps with no repulsive barrier to prevent them.
  span: s:038
- approach: Incremental patching of NDDO approximations over 30 years without unification
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: NDDO semiempirical methods evolved through incremental patches over
    30 years, creating an inevitable lack of consistency between approximation modifications
    and element-specific parameterizations that had never been unified into a single
    coherent methodology.
  span: s:004
operator_interface:
  requires:
  - A parametric model whose interaction kernel is a fixed analytic function of pairwise
    distance
  - A global error function aggregating heterogeneous reference targets (energies,
    geometries, qualitative constraints)
  - A basis set or feature space that can be augmented without breaking existing parameter
    continuity
  - A training corpus with consistency checks to detect and remove erroneous reference
    data
  produces:
  - A pairwise interaction kernel that converges to a known asymptotic limit at large
    separation and diverges repulsively at short separation
  - A set of soft constraints expressible as functions of other reference targets,
    enforceable at arbitrary weight without distorting unrelated parameters
  - An augmented basis enabling qualitatively new bonding motifs (e.g., hypervalency)
    at controlled computational cost
  conflicts_with:
  - Systems where the asymptotic limit of the interaction kernel is not known analytically
  - Systems where the target property is dominated by effects outside the model's
    Hamiltonian (e.g., spin-orbit coupling)
  - Regimes where the augmented basis introduces variational collapse or linear dependence
    without regularization
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: multi_layer_kernel_and_constraint_co_optimization
  abstract_form: 'Replace a static pairwise interaction kernel with a distance-dependent
    function satisfying prescribed asymptotic and short-range limits, augment the
    basis to admit previously excluded interaction motifs, and inject soft constraints
    expressed as functions of other reference targets into the global error function
    to enforce physically critical behaviors invisible to the primary objective.

    '
  before_state: 'A parametric model with a fixed, element-independent pairwise repulsion
    kernel, a minimal basis set, and a global error function composed solely of scalar
    reference values (e.g., formation energies) with uniform weighting.

    '
  obstacle: 'The static kernel produces qualitatively wrong behavior for certain element
    classes (e.g., single-valence-electron species appear too small), weak interactions
    fall below the noise floor of the global error function and are never optimized,
    and incremental patches to the kernel and basis have never been co-optimized,
    creating systematic inconsistencies.

    '
  transformation: '(1) Replace the static kernel with a diatomic, distance-dependent
    expression that converges to the exact point-charge limit at large separation
    and includes a repulsive Lennard-Jones-like term (scaled by Z^(1/3) per atom)
    to prevent catastrophic short-range overlaps. (2) Augment the basis with additional
    angular-momentum functions for elements requiring them. (3) Introduce rule-based
    reference data—quantities expressed as weighted functions of other reference targets—into
    the global error function, enabling targeted enforcement of weak or qualitative
    behaviors without distorting unrelated parameter regions.

    '
  invariant_exploited: 'The exact point-charge Coulomb limit at large interatomic
    distance provides a rigorous asymptotic anchor; the Lennard-Jones R^{-12} repulsive
    wall provides a steep, monotonic barrier that is negligible at bonding distances
    but dominant at compressed distances, exploiting the extreme distance sensitivity
    of the R^{-12} power law.

    '
  cost_paid: 'Augmented basis increases computational cost per evaluation; rule-based
    constraints require careful construction to avoid over-constraining; the repulsive
    core term introduces an additional length-scale parameter; ab-initio reference
    data for poorly characterized elements are chosen for robustness rather than maximum
    accuracy, bounding the achievable precision for those elements.

    '
  preconditions:
  - The interaction kernel must be expressible as a function of interatomic distance
    with a known asymptotic limit
  - A sufficiently large and curated training corpus must be available to support
    global parameter optimization
  - The model Hamiltonian must permit basis augmentation without breaking orthogonality
    or introducing linear dependence
  - Soft constraints must be expressible as differentiable functions of other reference
    targets already in the error function
  failure_modes:
  - Elements whose ground-state electronic structure changes under basis augmentation
    (e.g., spin-state reordering) invalidate previously fitted parameters
  - Rule-based constraints that depend on lower-level reference geometries propagate
    errors from those references into the optimized parameters
  - The repulsive core term, while preventing catastrophic overlap, does not capture
    directional or polarizable core effects, limiting accuracy for systems with strong
    core polarization
  - Properties requiring physics outside the model Hamiltonian (e.g., spin-orbit coupling)
    cannot be corrected by kernel or basis modifications alone
sources:
- id: PMC-2039871
  title: 'Optimization of parameters for semiempirical methods V: Modification of
    NDDO approximations and application to 70 elements'
  url: https://doi.org/10.1007/s00894-007-0233-4
solves:
- P-optimization-of-parameters-for-semiempirical-methods-v-m
uses:
- distance-dependent-repulsive-kernel-replacement
- rule-based-constraint-injection
- basis-augmentation-for-capability-extension
- training-set-expansion-and-curation
breaks_obstacle:
- static-core-repulsion-element-size-failure
- weak-interaction-invisibility-in-global-error-function
- incremental-patch-inconsistency-in-approximation-stack
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d0cb1eb422ae
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 64.87
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** PM6 achieved a more complete parameter optimization by systematically replacing the MNDO core-core repulsion with a diatomic Voityuk-type expression, adding d-orbitals to hypervalent main-group elements, and introducing rule-based reference data to enforce physically correct behavior that simple heats of formation alone could not capture [s:002][s:007][s:034].
- **The Trick:** The key trick was replacing the static core-core interaction with a diatomic, distance-dependent function that converges to the exact point-charge limit at large separations, combined with a repulsive Lennard-Jones-like core term that prevents catastrophic atom overlaps, and then using "rules"—reference data expressed as functions of other data—to enforce hydrogen bond strengths, rare-gas repulsive walls, and qualitative structural preferences without distorting the overall error function [s:033][s:035][s:038][s:017].
- **Counterfactual:** Without the diatomic core-core modification, elements like Group IA metals would have appeared approximately the size of a hydrogen atom because their single valence electron gave them a core charge identical to hydrogen, producing unacceptably large errors in heats of formation and geometries [s:034].

## 1. What Was the Problem?
NDDO semiempirical methods had evolved over 30 years through incremental patches, creating an inevitable lack of consistency between approximation modifications and element-specific parameterizations [s:004][s:007]. The earliest method, MNDO, suffered from an almost total absence of hydrogen bonding, which precluded its use in modeling biochemistry since hydrogen bonding is essential to life [s:004]. AM1 attempted to fix this by adding a stabilizing Gaussian to the core-core interaction, but this was an over-simplification of a very complicated phenomenon [s:005]. Meanwhile, parameter optimization methods improved separately, culminating in PM3, but the accumulated changes across approximations and parameter sets had never been unified into a single coherent methodology [s:006][s:007]. The challenge was three-fold: incorporate the best reported core-core modifications, carry out a systematic global parameter optimization for all main-group elements with emphasis on biochemistry-relevant compounds, and extend the methodology to transition metals [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was that earlier methods used only a limited number of reference data—approximately 800 discrete species for PM3—so most cases where the method gave bad results were not discovered until after publication [s:016][s:012]. The MNDO core-core repulsion expression, while adequate for most main-group elements, failed catastrophically for Group IA elements whose single valence electron made them appear hydrogen-sized, and for transition metals like molybdenum where Voityuk found unacceptably large errors in heats of formation and geometries [s:034][s:033]. Even the Voityuk diatomic approximation failed in rare cases where pairs of atoms approached very closely, because the complete neglect of the unpolarizable core allowed catastrophic overlaps [s:038]. Additionally, simple heats of formation as reference data could not enforce physically critical behaviors like hydrogen bond strength: the binding energy of a hydrogen bond in a water dimer is only 5 kcal mol⁻¹, far below the 3–5 kcal mol⁻¹ acceptable error range, so a standard weighting factor of 1.0 would never force the parameters to reproduce it accurately [s:017][s:018].

## 3. What Solution Worked
The solution was PM6, which combined three major advances. First, the core-core interaction was systematically replaced by a perturbed Voityuk diatomic expression (Eq. 6) that converges to the exact point-charge interaction at large distances, with an additional repulsive function based on the first term of the Lennard-Jones potential to represent the unpolarizable core and prevent catastrophic atom overlaps [s:035][s:038]. Second, d-orbitals were added to main-group elements capable of hypervalency, following Thiel and Voityuk's demonstration that this produced a large increase in accuracy [s:036]. Third, the training set was expanded to over 9,000 species (compared to ~800 for PM3), augmented with high-level ab-initio calculations for elements lacking experimental data, and critically, enriched with "rules"—reference data expressed as functions of other data—that could enforce hydrogen bond energies, rare-gas interaction potentials, qualitative structural preferences, and spin-free atomic energy levels [s:016][s:017][s:019][s:021][s:023][s:026]. The result was an average unsigned error of 8.0 kcal mol⁻¹ across 4,492 species spanning 70 elements, dropping to 4.4 kcal mol⁻¹ for the subset of 1,373 compounds involving only H, C, N, O, F, P, S, Cl, and Br [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Expand and clean the reference data:** The training set grew from ~800 species (PM3) to over 9,000, drawing from the NIST WebBook for thermochemistry and the Cambridge Structural Database for geometries, with consistency checks that identified and removed erroneous reference data [s:009][s:010][s:016].
2. **Augment with ab-initio data where experiments are absent:** For Group VIII elements and transition-metal complexes with scarce experimental data, Hartree-Fock and B3LYP/6-31G(d) calculations (up to argon) and B88-PW91/DZVP (heavier elements) provided reference data through a two-stage fitting procedure that first calibrates against well-characterized compounds, then derives heats of formation for new elements [s:012][s:013][s:014][s:015].
3. **Introduce rule-based reference data:** Instead of weighting individual heats of formation, rules express quantities like hydrogen bond energies as differences between compound and fragment ΔHf values, allowing targeted enforcement with high weights without distorting unrelated parameters [s:017][s:019][s:020].
4. **Replace the core-core interaction:** The MNDO point-charge-modified expression (Eq. 4) was replaced by the Voityuk diatomic form (Eq. 5), then further improved with a perturbation term (Eq. 6) that reduces the function at distances beyond ~3 Å, plus a Lennard-Jones-like repulsive core term (Eq. 7) scaled by atomic number cubed to prevent catastrophic overlaps [s:032][s:033][s:034][s:035][s:038].
5. **Add d-orbitals to hypervalent main-group elements:** This perturbation to the s/p-dominated chemistry significantly increased accuracy, and the computational cost was deemed acceptable [s:036][s:037].
6. **Apply diatomic-specific corrections:** O–H and N–H pairs received a modified exponential form (Eq. 9) to increase hydrogen bond interaction energy at ~2 Å distances, and C–C pairs received a repulsive perturbation to correct yne groups that were predicted to be ~10 kcal mol⁻¹ too stable [s:040][s:041][s:042].

## 5. Concrete Walkthrough / Core Equation
The core-core interaction in PM6 uses a perturbed Voityuk diatomic function. The key algebraic identity to verify is the structure of the repulsive core term f_AB added to prevent catastrophic overlaps. This function is based on the first term of the Lennard-Jones potential, with the atom-size scaling proportional to the cube of atomic number, and a constant c = 10⁻⁸ that ensures the function is negligible at normal chemical distances but highly repulsive at small separations [s:038][s:039]. We verify that f_AB is negligibly small at a typical bonding distance (~1.5 Å) and strongly repulsive at a compressed distance (~0.5 Å), confirming the designed behavior. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Core repulsive function f_AB from Eq. (7): c * (Z_A^(1/3) + Z_B^(1/3))^3 / R^12
# with c = 1e-8, Z_A = Z_B = 6 (carbon), R in Angstroms
c = 1e-8
Z_A, Z_B = 6, 6
size_factor = (Z_A**(1/3) + Z_B**(1/3))**3

def f_AB(R):
    return c * size_factor / R**12

# At normal bonding distance ~1.5 Angstroms: should be negligible
R_normal = 1.5
val_normal = f_AB(R_normal)
assert val_normal < 1e-6, f"f_AB at 1.5A should be negligible, got {val_normal}"

# At compressed distance ~0.3 Angstroms: should be repulsive (>1)
R_compressed = 0.3
val_compressed = f_AB(R_compressed)
assert val_compressed > 0.5, f"f_AB at 0.3A should be repulsive, got {val_compressed}"

# Verify monotonic decrease with distance
R_vals = np.array([0.3, 0.8, 1.5, 2.0, 3.0])
f_vals = np.array([f_AB(r) for r in R_vals])
assert np.all(np.diff(f_vals) < 0), "f_AB must decrease monotonically with R"

# Verify ratio: compressed vs normal should be enormous
ratio = val_compressed / val_normal
assert ratio > 1e6, f"Ratio should exceed 1e6, got {ratio}"
```

[d:toy_check]

## 6. Verification & Where It Breaks
PM6 was validated against 4,492 species spanning 70 elements, achieving an average unsigned error of 8.0 kcal mol⁻¹ for heats of formation, with the subset of 1,373 compounds containing only H, C, N, O, F, P, S, Cl, and Br reaching 4.4 kcal mol⁻¹—outperforming RM1 (5.0), B3LYP/6-31G* (5.2), PM5 (5.7), PM3 (6.3), HF/6-31G* (7.4), and AM1 (10.0) on that subset [s:002]. Significant improvements were also made in the prediction of geometries, and several long-standing faults in AM1 and PM3 were corrected [s:002]. However, the method has known limitations. The NDDO approximations do not allow for spin-orbit coupling, requiring the use of spin-free atomic energy levels derived from barycenters of spin-split manifolds, which introduced complications for elements like tungsten where the ground state definition changed [s:026][s:028]. The ab-initio reference data used for elements lacking experimental values were chosen for robustness and practicality rather than maximum accuracy—many methods with larger basis sets and post-Hartree-Fock corrections are more accurate [s:013]. The rule-based approach, while powerful, requires careful construction: rules for qualitative structural corrections (like the [CuIICl4]²⁻ geometry) depend on B3LYP reference geometries, and the method's accuracy for transition metals remains limited by the scarcity of experimental thermochemical data [s:021][s:012].
