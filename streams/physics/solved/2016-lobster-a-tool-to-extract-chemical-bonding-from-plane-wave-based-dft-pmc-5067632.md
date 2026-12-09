---
schema_version: '2.1'
id: PMC-5067632
kind: solved_problem
title: 'LOBSTER: A tool to extract chemical bonding from plane‐wave based DFT'
year: 2016
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 04a3af123690ddf9b0ef05616ff9c05e862a00b71e2580ca04ad6a68ed0a2311
one_sentence_insight: LOBSTER projects delocalized plane-wave PAW wavefunctions onto
  minimal localized Slater-type orbital bases via Löwdin orthonormalization, unlocking
  bond-resolved COOP and COHP analysis for plane-wave DFT.
the_trick: A transfer matrix is constructed between delocalized plane-wave representations
  and a carefully chosen minimal basis of contracted Slater-type orbitals, with optional
  polarization functions added where bonding demands them. Löwdin symmetric orthonormalization
  is then applied to both the projected wavefunctions and the basis functions themselves,
  ensuring properly projected densities of states and a reconstructed Hamiltonian
  matrix compatible with traditional COHP analysis.
counterfactual: Without this projection, bond-analytical approaches such as COOP and
  COHP remain unavailable in plane-wave frameworks because plane waves are delocalized
  by their very nature, leaving modern DFT codes unable to extract chemical interactions
  between specific atom pairs from band-structure calculations.
enabling_conditions:
- Minimal auxiliary basis sets of contracted Slater-type orbitals must carry correct
  nodal behavior in the core region to faithfully fit PAW wavefunctions.
- Polarization functions (orthogonalized against existing same-azimuthal functions)
  must be added when bonding involves orbitals absent from the free-atom configuration,
  e.g., 2p for beryllium.
- Löwdin symmetric orthonormalization must be applied to both projected wavefunctions
  and basis functions to guarantee properly projected densities of states and meaningful
  COHP correspondence.
- Projection quality must be assessed with absolute spilling and RMSp metrics that
  prevent error cancellation inherent in signed averaging.
problem_structure:
  objects: Delocalized one-electron Bloch wavefunctions and eigenvalues from plane-wave
    DFT (PAW formalism), minimal localized Slater-type orbital basis functions, overlap
    and transfer matrices between delocalized and localized representations, and the
    reconstructed coefficient and Hamiltonian matrices in the localized basis.
  unknown: The projected coefficient matrix and Hamiltonian matrix in a localized
    orbital basis, from which bond-resolved quantities (pDOS, pCOOP, pCOHP, IpCOHP)
    can be computed to characterize chemical bonding between specific atom pairs.
  constraints: Plane-wave wavefunctions are delocalized by construction and cannot
    be directly partitioned between atom pairs. Minimal basis sets are required by
    the analytic projection formalism, precluding straightforward use of multi-ζ basis
    sets. Basis-set superposition error and counterintuitive orbital mixing can inflate
    projected wavefunction norms above unity, breaking the spilling criterion.
  objective: Minimize projection error (absolute spilling and RMSp) while reconstructing
    a Hamiltonian matrix in a localized basis that faithfully reproduces chemical
    bonding information—specifically, energy-resolved bond populations (COHP) and
    orbital overlap populations (COOP).
  regime: Periodic solid-state systems computed with plane-wave DFT codes (VASP, ABINIT)
    using PAW pseudopotentials, spanning from simple covalent semiconductors to intermetallics
    and two-dimensional surface structures, at arbitrary atomic numbers where plane
    waves become impractical near-core.
  invariants: The total electron density and band-structure eigenvalues from the original
    plane-wave calculation are preserved; the projection is a change of representation,
    not a change of physics. The norm of a perfectly projected wavefunction is bound
    to unity, and RMSp is bound to zero for an exact projection independent of assumptions.
failed_attempts:
- approach: Direct use of plane-wave DFT wavefunctions for bond-analysis methods (COOP/COHP)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Plane waves are delocalized by their very nature, making bond-analytical
    approaches such as COOP and COHP unavailable in plane-wave frameworks because
    these methods require partitioning electrons or energies between specific atom
    pairs, which delocalized basis functions cannot provide.
  span: s:004
- approach: Tight-binding linear muffin-tin orbital atomic-sphere approximation (TB-LMTO-ASA)
    with localized basis sets
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: While TB-LMTO-ASA uses localized basis sets compatible with COHP
    analysis, it cannot handle densely packed systems such as intermetallics and is
    limited in scope compared to plane-wave methods, restricting its applicability
    for modern computational materials science.
  span: s:003
- approach: Signed-averaging spilling metric for projection quality assessment
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Averaging signed deviations over multiple bands and k-points may
    lead to error cancellation such that projection quality looks better than it actually
    is, because positive and negative deviations offset each other, masking the true
    magnitude of projection error.
  span: s:013
- approach: Targeted analytic projection methods bound to minimal basis sets
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Targeted analytic methods are bound to minimal basis sets on purpose
    and hence prevent using sophisticated multi-ζ basis sets easily, limiting the
    flexibility and accuracy of the localized representation for systems requiring
    richer basis descriptions.
  span: s:017
operator_interface:
  requires:
  - A delocalized eigenstate representation (e.g., plane-wave Bloch functions) whose
    inner products with a chosen localized auxiliary basis can be computed analytically
  - A minimal auxiliary basis set of contracted primitive functions with correct nodal
    behavior in the core region, plus optional polarization functions where bonding
    requires them
  - A well-defined Fermi level and eigenvalue spectrum from a converged self-consistent
    calculation
  produces:
  - A reconstructed coefficient matrix and Hamiltonian matrix in the localized basis,
    enabling pairwise bond-resolved density-of-states and energy-partitioning analysis
  - Projection-quality diagnostics (absolute spilling, RMSp) that are immune to signed
    error cancellation and bounded to zero under perfect projection
  conflicts_with:
  - Systems requiring multi-zeta or extended basis sets beyond minimal, since the
    analytic projection formalism is deliberately bound to minimal bases
  - Cases where the minimal basis lacks functions for orbitals actively involved in
    bonding (e.g., missing polarization functions), causing spilling to remain large
    and bond analysis to be unreliable
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: non_bijective_basis_projection
  dimension_preserving: false
  bijective: false
  abstract_form: 'Project a delocalized eigenstate representation onto a minimal localized
    auxiliary basis via an analytically constructed transfer matrix, then apply symmetric
    orthonormalization to recover a well-conditioned localized representation compatible
    with pairwise interaction analysis.

    '
  before_state: 'A set of eigenstates expressed in a delocalized global basis (e.g.,
    plane waves) that satisfies translational symmetry but cannot be partitioned into
    atom-pair contributions, making any localized interaction analysis structurally
    inaccessible.

    '
  obstacle: 'The delocalized basis functions have global support, so any attempt to
    assign electron density or energy to specific atom pairs requires decomposing
    a globally supported object into local contributions—a decomposition that is not
    intrinsic to the basis and cannot be achieved by simple restriction or truncation.

    '
  transformation: '(1) Construct a minimal auxiliary localized basis with correct
    nodal structure and optional polarization functions. (2) Compute the overlap and
    transfer matrices between the delocalized and localized representations analytically.
    (3) Apply Löwdin symmetric orthonormalization to the projected functions to ensure
    proper normalization and symmetric partitioning. (4) Reconstruct the coefficient
    and Hamiltonian matrices in the localized basis for downstream pairwise analysis.

    '
  invariant_exploited: 'The Löwdin symmetric orthonormalization preserves the symmetric
    (Hermitian) structure of the overlap and Hamiltonian matrices while distributing
    the orthonormalization cost equally among all basis functions, ensuring that the
    projected representation inherits the spectral properties of the original delocalized
    representation without bias toward any particular basis function ordering.

    '
  cost_paid: 'The projection is restricted to a minimal auxiliary basis by design,
    precluding straightforward use of multi-zeta or extended basis sets; projection
    quality degrades when the minimal basis lacks functions for orbitals actively
    involved in bonding, requiring manual augmentation with polarization functions;
    the transfer matrix construction adds a post-processing step whose cost scales
    with the number of bands and basis functions.

    '
  preconditions:
  - The delocalized eigenstates must be available with sufficient information (coefficients,
    eigenvalues, overlap integrals) to compute inner products with the auxiliary basis
    analytically
  - A minimal auxiliary basis must be chosen that captures the correct nodal behavior
    in the core region of each atomic species
  - The self-consistent calculation must have converged to yield well-defined eigenvalues
    and a Fermi level
  failure_modes:
  - If the minimal basis lacks functions for orbitals that participate in bonding
    (e.g., missing polarization functions for elements where sub-valence shells hybridize),
    the projection error remains large and bond-resolved analysis becomes unreliable
  - Signed averaging of projection error can mask true deviation through cancellation,
    leading to overconfident quality assessment unless absolute-value metrics are
    used
  - The method is limited to the specific delocalized-basis codes for which an interface
    exists; systems computed in codes without a transfer-matrix interface cannot be
    processed
sources:
- id: PMC-5067632
  title: 'LOBSTER: A tool to extract chemical bonding from plane‐wave based DFT'
  url: https://doi.org/10.1002/jcc.24300
solves:
- P-lobster-a-tool-to-extract-chemical-bonding-from-plane-wa
uses:
- lowdin-symmetric-orthonormalization
- minimal-auxiliary-basis-projection
breaks_obstacle:
- delocalized-basis-local-analysis-incompatibility
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e36aaa2e84c8
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 64.32
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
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
- **One-Sentence Insight:** LOBSTER bridges the fundamental incompatibility between delocalized plane-wave DFT codes and localized chemical-bonding analysis by projecting PAW wavefunctions onto a minimal auxiliary LCAO basis, thereby making pDOS, pCOOP, and pCOHP accessible for state-of-the-art plane-wave simulations [s:002][s:031].
- **The Trick:** The method constructs a transfer matrix between delocalized and localized representations using carefully chosen minimal basis sets (contracted STOs with optional polarization functions), then applies Löwdin symmetric orthonormalization to ensure properly projected densities of states and a reconstructed Hamiltonian matrix compatible with traditional COHP analysis [s:007][s:017][s:018].
- **Counterfactual:** Without this projection, bond-analytical approaches such as COOP and COHP remain unavailable in plane-wave frameworks because plane waves are delocalized by their very nature, leaving modern DFT codes unable to extract chemical interactions between atoms from band-structure calculations [s:004].

## 1. What Was the Problem?
Many condensed-matter quantum-mechanical codes employ plane waves, which naturally fulfill Bloch's theorem but are delocalized by their very nature, making bond-analytical approaches such as COOP and COHP unavailable in plane-wave frameworks [s:004]. Methods for electron partitioning in molecules have existed since Mulliken's approach, and analogous schemes like Crystal Orbital Overlap Population (COOP) were introduced within non-variational extended Hückel theory, while Crystal Orbital Hamilton Population (COHP) partitions energies rather than electrons [s:003]. These COHP methods were implemented and widely used within tight-binding linear muffin-tin orbital atomic-sphere approximation (TB-LMTO-ASA) theory, which shares with extended Hückel theory the use of localized basis sets for periodic solids [s:003]. However, for large atomic numbers, plane waves become impractical for near-core regions, so the pseudopotential approach—and nowadays Blöchl's projector-augmented wave (PAW) method—became the most powerful descendant [s:004]. The problem: PAW calculations, now standard in computational materials science, produce delocalized wavefunctions that cannot directly feed into bond-analysis tools requiring localized orbitals [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was the mathematical incompatibility between plane-wave delocalization and chemical bonding analysis, which requires partitioning electrons or energies between specific atom pairs [s:004]. While projection schemes pioneered by Sánchez-Portal et al. offered ways to transfer plane waves to localized functions, large atomic numbers made plane waves impractical for near-core regions [s:004]. Existing bond-analytical approaches could not handle densely packed systems such as intermetallics [s:004]. Additionally, in a localized basis, unwanted effects such as basis-set superposition error or counterintuitive orbital mixing can lead to projected wavefunctions with a norm artificially larger than unity, breaking the original spilling criterion which correctly assumes that the norm of a projected wavefunction is bound to unity [s:013]. Averaging the spilling over multiple bands and points may lead to error cancellation such that projection quality looks better than it actually is [s:013]. Furthermore, targeted analytic methods are bound to minimal basis sets on purpose and hence prevent using sophisticated multi-ζ basis sets easily [s:017].

## 3. What Solution Worked
LOBSTER employs an analytical formalism to project PAW functions onto localized orbitals of the Slater type, making COOP and COHP analyses feasible beyond densely packed systems [s:004]. The software first selects a suitable local auxiliary basis—minimal basis sets carrying correct nodal behavior in the core region, necessary to fit PAW wavefunctions [s:008]. For systems where bonding requires additional basis functions deviating from free-atom functions, such as elemental beryllium where 2p levels get involved in bonding, LOBSTER adds polarization functions orthogonalized with regard to existing functions of the same azimuthal quantum number [s:008][s:011]. To assess projection quality, LOBSTER 2.0.0 introduced "absolute spilling" and "absolute charge spilling," defined analogously to the predecessor but averaging absolute values to prevent error cancellation [s:013]. Additionally, a root-mean-square error (RMSp) of projected wavefunctions was introduced, which is bound to zero independent of assumptions, making it a well-suited optimization criterion [s:016]. Finally, Löwdin's symmetric orthonormalization (LSO) is applied to both projected wavefunctions and basis functions themselves to ensure properly projected densities of states and improve correspondence between traditional COHP and its projected analogue [s:017][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. A quantum-chemical system is brought to self-consistency using a plane-wave DFT program such as VASP or ABINIT, yielding one-electron Bloch wavefunctions and eigenvalues [s:007][s:021].
2. A local auxiliary basis is selected—minimal basis sets of contracted primitive Slater-type orbitals fitted to atomic functions, with optional polarization functions added where bonding requires them (e.g., 2p functions for bulk Be) [s:008][s:009].
3. The overlap matrix and transfer matrix between delocalized and localized representations are computed, enabling access to projected coefficient and Hamiltonian matrices [s:007].
4. Projection quality is assessed using absolute spilling (averaging absolute values to prevent error cancellation) and RMSp (bound to zero independent of assumptions) [s:013][s:016].
5. Löwdin symmetric orthonormalization is applied to projected wavefunctions to ensure properly projected densities of states, and also to basis functions themselves to improve correspondence with traditional COHP analysis [s:017][s:018].
6. Once the coefficient matrix is reconstructed, LOBSTER calculates pDOS and pCOOP by space integration, and energy integration up to the Fermi level yields IpCOHP for bond-weighting analysis [s:022].
7. The reconstructed Hamiltonian matrix facilitates pCOHP analysis, enabling chemical-bonding interpretation of phenomena such as ferromagnetism in α-Fe and Ru monolayers through exchange splitting and bond strengthening [s:027][s:029].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example where we verify the absolute charge spilling formula. The absolute charge spilling averages absolute values of the difference between identity and the product of coefficient and overlap matrices, preventing error cancellation that could occur with signed averaging [s:013]. Let's construct a simple 2×2 case where signed averaging would show zero error but absolute averaging reveals the true deviation [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy 2x2 coefficient-overlap product (should be identity for perfect projection)
C_times_S = np.array([[0.95, 0.03], [0.02, 0.97]])

# Identity matrix for comparison
I = np.eye(2)

# Signed deviation (original spilling approach)
signed_deviation = I - C_times_S
signed_mean = np.mean(signed_deviation)

# Absolute deviation (LOBSTER's improved metric)
absolute_deviation = np.abs(I - C_times_S)
absolute_mean = np.mean(absolute_deviation)

# Verify: signed mean can be near-zero while absolute mean reveals error
# Manual: signed_deviation = [[0.05, -0.03], [-0.02, 0.03]], mean = 0.03/4 = 0.0075
# Manual: absolute_deviation = [[0.05, 0.03], [0.02, 0.03]], mean = 0.13/4 = 0.0325
assert np.isclose(signed_mean, 0.0075, atol=0.0001), f"Expected ~0.0075, got {signed_mean}"
assert np.isclose(absolute_mean, 0.0325, atol=0.0001), f"Expected ~0.0325, got {absolute_mean}"
assert absolute_mean > abs(signed_mean), "Absolute metric must exceed signed metric"
print(f"Signed mean: {signed_mean:.4f}, Absolute mean: {absolute_mean:.4f}")
```

## 6. Verification & Where It Breaks
LOBSTER's projection quality is verified through multiple metrics: absolute charge spilling prevents error cancellation by averaging absolute values, while RMSp provides a criterion bound to zero independent of assumptions [s:013][s:016]. Visual evaluation of density-difference plots enables examination of where projected and PAW wavefunctions deviate, as demonstrated with beryllium where adding 2p functions reduced absolute charge spilling from roughly 19% to 1.73% and density-difference maxima decreased by two orders of magnitude [s:009]. The method has been validated against traditional TB-LMTO-ASA calculations, recovering known results for α-iron ferromagnetism while extending to open systems such as two-dimensional surface structures that TB-LMTO-ASA cannot easily handle [s:027][s:029]. However, the method requires careful basis set selection—for instance, elemental beryllium requires 2p polarization functions because its 2p levels get involved in bonding and define the metallic character, which free-atom basis sets lack [s:008]. The targeted analytic methods are bound to minimal basis sets on purpose and hence prevent using sophisticated multi-ζ basis sets easily [s:017]. At present, LOBSTER 2.0.0 processes PAW results from only two third-party codes, VASP and ABINIT, though further interfaces are possible [s:021].
