---
schema_version: '2.1'
id: ARXIV-0803.2786
kind: solved_problem
title: Classification of topological insulators and superconductors in three spatial dimensions
year: 2008
streams:
- physics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: dcf423234d943a96831fe68bf8fd753d11fd8a6da9853c58a0a08ec741415a4d
one_sentence_insight: In three spatial dimensions, exactly five of the ten Altland-Zirnbauer symmetry
  classes host topologically non-trivial phases, and all five require time-reversal symmetry.
the_trick: Map the abstract random-matrix ten-fold classification of discrete symmetries (time-reversal,
  particle-hole, chiral) onto the concrete problem of gapped fermionic band structures, then compute bulk
  topological invariants (integer winding numbers or Z2 indices) in momentum space. Cross-check each bulk
  invariant by analyzing the gapless surface Dirac fermions that must appear at a 2D boundary, using the
  Bernard-LeClair classification of surface states to confirm robustness.
counterfactual: Without the AZ random-matrix framework, there is no systematic way to enumerate all possible
  discrete symmetries a non-interacting fermionic Hamiltonian can possess, making a complete 3D classification
  impossible. One would only know about the single Z2 topological insulator class and miss the other four
  non-trivial classes entirely.
enabling_conditions:
- Altland-Zirnbauer ten-fold way classification of discrete symmetries already established for random
  matrices
- Bulk-boundary correspondence linking bulk topological invariants to gapless surface modes
- Bernard-LeClair extension of the symmetry classification to 13 classes for surface Dirac fermions
- Non-interacting fermion approximation with a well-defined bulk energy gap
problem_structure:
  objects: Gapped Bloch Hamiltonians H(k) for non-interacting fermions on a 3D Brillouin zone torus, classified
    by the presence or absence of time-reversal symmetry, particle-hole symmetry, and chiral symmetry,
    where each antiunitary symmetry squares to +1 or -1 or is absent.
  unknown: The complete set of distinct topological phases (classified by integer-valued or Z2-valued
    invariants) for each of the ten symmetry classes in three spatial dimensions.
  constraints: Hamiltonians must respect the discrete symmetries of their assigned AZ class; bulk energy
    gap must remain open during any continuous deformation; classification is up to stable equivalence
    (adding trivial bands does not change the class).
  objective: Exhaustive enumeration and characterization of all topological phases of non-interacting
    fermions in 3D, assigning to each phase a topological invariant that cannot change without closing
    the bulk gap.
  regime: Three spatial dimensions, zero temperature, non-interacting (or weakly interacting) fermions
    with a bulk energy gap, disordered systems where spatial fluctuations do not close the gap.
  invariants: Integer winding number nu for classes AIII, DIII, CI (with CI restricted to even integers);
    Z2 invariant for classes AII and CII; trivial (no invariant) for classes A, AI, BDI, D, C in 3D.
failed_attempts:
- approach: Focus on 2D topological phases (integer quantum Hall effect and Z2 quantum spin Hall insulator)
    without a systematic symmetry classification framework
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work concentrated almost entirely on two-dimensional topological phases and could
    not systematically account for all possible discrete symmetries a non-interacting fermionic Hamiltonian
    might possess, leaving the full 3D landscape unexplored.
  span: s:008
- approach: Application of the Altland-Zirnbauer random-matrix classification without connecting it to
    topological band insulators
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The AZ classification existed in random-matrix theory for Anderson localization but the
    connection between this abstract ten-fold classification and concrete 3D topological phases of insulators
    and superconductors had not been made, so the framework sat unused for this purpose.
  span: s:010
operator_interface:
  requires:
  - A non-interacting fermionic band Hamiltonian with a bulk energy gap at the Fermi level
  - A complete specification of which discrete antiunitary symmetries (time-reversal, particle-hole, chiral)
    are present or absent, with their squares (+1 or −1)
  - A spatial dimension d for which the ten-fold classification table has been tabulated
  produces:
  - A unique topological class label (one of ten AZ classes) and a discrete topological invariant (Z2
    or integer winding number) for each gapped phase
  - '{''A bulk-boundary correspondence guarantee'': ''non-trivial bulk invariant implies an odd number
    of robust gapless surface modes on any 2D boundary''}'
  - A complete enumeration of all distinct topological phases in dimension d, proving no further classes
    exist
  conflicts_with:
  - Strong electron-electron interactions that close or renormalize the bulk gap invalidate the single-particle
    band classification
  - Explicit breaking of all protecting symmetries (e.g., breaking time-reversal symmetry) removes the
    five non-trivial classes from the topologically non-trivial list
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Exhaustive enumeration of topological phases of non-interacting fermions in d
    spatial dimensions, reduced to the pre-existing ten-fold Altland-Zirnbauer random-matrix symmetry
    classification
  abstract_form: 'Classify all gapped phases of a free-fermion system by mapping the Hamiltonian''s discrete
    symmetry content onto a finite set of equivalence classes, then assign a topological invariant (integer
    or Z2) to each class in each spatial dimension, yielding a complete periodic table of topological
    phases.

    '
  before_state: 'A gapped free-fermion Hamiltonian in d spatial dimensions whose discrete symmetry content
    (presence/absence and sign-squares of antiunitary symmetries) has not been systematically catalogued,
    leaving the number and nature of distinct topological phases unknown.

    '
  obstacle: 'Without a systematic enumeration of all possible discrete symmetry combinations a non-interacting
    fermionic Hamiltonian can possess, there is no way to determine whether the known topological phases
    are exhaustive or whether additional undiscovered phases exist in a given dimension.

    '
  transformation: 'Map the Hamiltonian onto one of ten symmetry classes defined by the algebra of its
    antiunitary symmetries (time-reversal, particle-hole, chiral), then within each class determine whether
    a continuous deformation preserving the gap and symmetries connects any two Hamiltonians, assigning
    a Z or Z2 topological invariant where non-trivial.

    '
  invariant_exploited: 'The discrete group structure of antiunitary symmetry operators (each squaring
    to ±1 or absent) partitions the space of gapped Hamiltonians into disconnected sectors; within each
    sector, a homotopy invariant (winding number or Z2 index) remains constant under any gap-preserving
    continuous deformation.

    '
  cost_paid: 'Requires exact knowledge of all protecting symmetries; the classification is exact only
    for non-interacting (or weakly interacting) fermions, so strong correlations that renormalize or break
    symmetries fall outside the classification''s validity.

    '
  preconditions:
  - The system is described by a quadratic (free-fermion) Hamiltonian or interactions are weak enough
    not to close the bulk gap
  - All discrete antiunitary symmetries are identified and their algebraic signs (square = +1 or −1) are
    known
  - The bulk energy gap at the Fermi level is nonzero and preserved under the continuous deformations
    used to define equivalence classes
  failure_modes:
  - Strong electron-electron interactions close the bulk gap or generate new symmetry-breaking orders,
    invalidating the single-particle band classification
  - Explicit symmetry-breaking perturbations (e.g., magnetic fields breaking time-reversal symmetry) move
    the system out of the protecting symmetry class, destroying the topological protection of boundary
    modes
  - For certain classes (e.g., CII), the protection of surface modes depends on the number of Dirac flavors
    being odd; an even flavor count allows symmetry-preserving mass terms to gap the surface
sources:
- id: ARXIV-0803.2786
  title: Classification of topological insulators and superconductors in three spatial dimensions
  url: https://doi.org/10.1103/physrevb.78.195125
solves:
- P-classification-of-topological-insulators-and-superconduc
uses:
- spin-orbit-driven-band-inversion
breaks_obstacle:
- non-magnetic-phase-assumed-insulator-but-is-metal
depends_on: []
combines_with:
- ARXIV-0707.1692
provenance:
  memory_snapshot_sha: d1694e09dd81
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 56.87
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In three spatial dimensions, exactly five out of the ten Altland-Zirnbauer symmetry classes host topologically non-trivial insulators or superconductors, and these five classes are all time-reversal invariant [s:002][s:012][s:013].
- **The Trick:** Map the random-matrix symmetry classification (ten AZ classes defined by time-reversal, particle-hole, and chiral symmetries) onto the topological band-insulator problem, then use two complementary strategies: an integer winding number for bulk invariants and gapless surface Dirac fermions as a boundary diagnostic [s:014][s:010].
- **Counterfactual:** Without the AZ random-matrix classification framework, there was no systematic way to enumerate all possible discrete symmetries a non-interacting fermionic Hamiltonian can possess, making a complete 3D classification impossible [s:009][s:010].

## 1. What Was the Problem?
The integer quantum Hall effect provided a canonical example of a topological phase characterized by a quantized Chern number in 2D systems with broken time-reversal symmetry [s:004]. By the late 2000s, the $\mathbb{Z}_2$ topological insulator had been identified in 2D (the quantum spin Hall state) and predicted in 3D for materials like strained HgTe and Bismuth-Antimony alloys, with photoemission experiments on Bi-Sb(111) revealing an odd number of Dirac points inside the Fermi surface [s:005][s:006][s:007]. However, the $\mathbb{Z}_2$ topological insulator belongs to just one symmetry class (AII, the symplectic class) [s:012]. The open problem was: how many distinct topological phases of non-interacting fermions exist in three spatial dimensions across all possible symmetry classes, and what characterizes each one? [s:008][s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work focused almost entirely on two-dimensional topological phases, particularly the integer quantum Hall effect and the $\mathbb{Z}_2$ quantum spin Hall insulator [s:008][s:005]. The classification of topological insulators required a framework that could systematically account for all possible discrete symmetries—time-reversal, particle-hole, and chiral—that a non-interacting fermionic Hamiltonian might possess, including in disordered systems with spatially inhomogeneous deformations [s:009]. This framework existed in the theory of random matrices, where Altland and Zirnbauer had already enumerated ten symmetry classes over a decade earlier [s:010][s:011], but the connection between this abstract classification and concrete 3D topological phases of insulators and superconductors had not been made. The bottleneck was recognizing that the AZ classification, originally developed for Anderson localization, directly applies to the topological band-problem and that five (not just one) of the ten classes support non-trivial topology in 3D [s:012][s:013].

## 3. What Solution Worked
The authors provided an exhaustive classification by asking, within each of the ten AZ symmetry classes, whether different Hamiltonians can be continuously deformed into each other without crossing a quantum phase transition [s:008]. They found that five classes—AII, AIII, CII, DIII, and CI—all possess time-reversal symmetry and support topologically non-trivial phases in 3D [s:012][s:013]. Three of these five (AIII, DIII, CI) are realizable as time-reversal invariant superconductors and are characterized by an integer winding number $\nu$ defined in momentum space [s:002][s:015]. The remaining two (AII and CII) are characterized by $\mathbb{Z}_2$ invariants [s:013]. Two complementary strategies were used: (1) constructing an integer-valued topological invariant (winding number) for the bulk ground state, and (2) studying 2D boundaries terminating 3D topological insulators and using the appearance of gapless surface Dirac modes as a diagnostic [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Enumerate all ten AZ symmetry classes by classifying Hamiltonians according to the presence or absence of time-reversal symmetry (TRS), particle-hole symmetry (PHS), and chiral (sublattice) symmetry (SLS), where each antiunitary symmetry squares to $+1$ or $-1$ or is absent [s:010][s:003].
2. Group the ten classes into three categories: three Wigner-Dyson classes {A, AI, AII}, three chiral classes {AIII, BDI, CII}, and four BdG superconductor classes {D, C, DIII, CI} [s:011][s:027].
3. For classes AIII, DIII, and CI (realizable as TR-invariant superconductors), introduce an integer winding number $\nu$ defined in momentum space, which exists because the Hamiltonian can be brought into block off-diagonal form via a chiral symmetry arising from combining PHS and TRS [s:015].
4. Determine which winding numbers are allowed: arbitrary integers for DIII and AIII, only even integers for CI, and no non-trivial winding number for BDI and CII [s:016].
5. For classes AII and CII, identify $\mathbb{Z}_2$ topological invariants analogous to the 2D quantum spin Hall case, where surface Dirac fermions are protected by Kramers degeneracy [s:012][s:019].
6. Use the Bernard-LeClair classification of 2D Dirac fermions (13 symmetry classes, not just 10) to analyze surface states, discovering that three extra symmetry classes beyond the AZ ten have gapless surface modes robust against any symmetry-preserving perturbation including disorder [s:018].
7. Confirm the bulk-boundary correspondence: the non-trivial bulk topology manifests as gapless Dirac (or Majorana) fermion modes at 2D surfaces, with the boundary physics faithfully reflecting the bulk topological features [s:017].
8. Connect to known physical systems: the Balian-Werthamer state of superfluid $^3$He-B is identified as a 3D topological insulator in class DIII with winding number $\nu = 1$ [s:015][s:039].

## 5. Concrete Walkthrough / Core Equation
We construct a minimal toy model verifying the particle-hole symmetry (PHS) condition for a BdG Hamiltonian in class DIII. The PHS condition for triplet pairing is $\mathcal{H}(-\bm{k}) = -t_x\,\mathcal{H}^T(-\bm{k})\,t_x$ where $t_x$ is a Pauli matrix acting in particle-hole space [s:034][s:037]. We build a simple 2-band BdG Hamiltonian in class DIII and verify that it satisfies this antiunitary symmetry constraint exactly. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Pauli matrices
s0 = np.eye(2, dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)

# t_x acts in particle-hole (Nambu) space as the PHS operator for class DIII
t_x = sx

# Class DIII BdG Hamiltonian: H(k) = eps(k)*sz + Delta(k)*sx
# PHS condition (triplet, eta_c = +1): H(-k) = -t_x @ H(k)^T @ t_x
# Both eps(k) and Delta(k) must be EVEN in k for this to hold,
# since t_x @ sz @ t_x = -sz and t_x @ sx @ t_x = +sx,
# giving -t_x @ H(k)^T @ t_x = eps(k)*sz + Delta(k)*sx = H(k).

def H(k_val):
    eps_k = np.cos(k_val)   # even in k
    Delta_k = np.sin(k_val)  # even in k
    return eps_k * sz + Delta_k * sx

k = 1.3
H_k = H(k)
H_negk = H(-k)

# Correct PHS: H(-k) == -t_x @ H(k).T @ t_x
lhs = H_negk
rhs = -t_x @ H_k.T @ t_x

assert np.allclose(lhs, rhs), f"PHS violated!\nLHS:\n{lhs}\nRHS:\n{rhs}"
print("PHS condition for class DIII BdG Hamiltonian verified exactly.")
```

[d:toy_check]

## 6. Verification & Where It Breaks
The classification is verified through two independent and complementary methods: bulk topological invariants (winding numbers for classes AIII, DIII, CI) and boundary-state analysis via the Bernard-LeClair classification of surface Dirac fermions [s:014][s:017]. The bulk-boundary correspondence is confirmed by showing that gapless surface modes appear precisely when the bulk topological invariant is non-trivial, and that these surface modes are robust against arbitrary symmetry-preserving perturbations including disorder [s:017][s:018][s:019]. The classification applies to non-interacting fermions but extends to interacting systems as long as the interaction strength is sufficiently small compared to the bulk gap [s:008]. The framework breaks down when interactions become strong enough to close the bulk gap or when symmetries are explicitly broken—for instance, breaking time-reversal symmetry removes classes AII, CII, DIII, and CI from the topologically non-trivial list, since all five non-trivial classes require some form of TRS [s:013]. Additionally, for class CII, when the number of surface Dirac fermion flavors is twice an even integer, the surface modes are not protected from acquiring a mass, showing that the protection is flavor-dependent [s:019].
