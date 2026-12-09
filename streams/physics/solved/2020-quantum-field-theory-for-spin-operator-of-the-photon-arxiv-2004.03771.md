---
schema_version: '2.1'
id: ARXIV-2004.03771
kind: solved_problem
title: Quantum field theory for spin operator of the photon
year: 2020
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 4a85e5492b0c2d268ef016e2c704b60e858b7bd0a535f11abd1b1e504af6cbba
one_sentence_insight: Covariantly quantizing the gauge field in Lorenz gauge yields
  full photon spin and orbital angular momentum operators that satisfy the standard
  SU(2) commutation relations, mirroring the Dirac fermion case.
the_trick: The authors replace the standard gauge-invariant Maxwell Lagrangian with
  the gauge-fixed Lorenz gauge form, which assigns a canonical conjugate momentum
  to every component of the four-potential including the scalar potential. This enables
  construction of spin operators that include longitudinal and scalar (virtual) photon
  contributions, which are mathematically necessary to close the SU(2) angular momentum
  algebra. The unphysical gauge-dependent pieces are then separated from observable
  transverse spin via a gauge-flow re-decomposition in the combined Dirac-Maxwell
  system.
counterfactual: Without longitudinal and scalar photons in the operator definition,
  the observable photon spin components commute with each other, failing to form a
  proper quantum angular momentum algebra. This would leave photon spin fundamentally
  different from fermion spin and unable to satisfy the SU(2) structure.
enabling_conditions:
- Lorenz gauge fixing of the Maxwell Lagrangian to assign canonical momenta to all
  four-potential components
- Equal-time commutation relations postulated for covariant field variables including
  scalar potential
- Noether's theorem applied to the gauge-fixed Lagrangian to derive spin and orbital
  angular momentum operators
- Combined Dirac-Maxwell system framework to absorb gauge-dependent contributions
  and recover physical observables
problem_structure:
  objects: The electromagnetic four-potential A^mu and its canonical conjugate momentum
    pi^mu, treated as covariant quantum field operators in a gauge-fixed Lorenz gauge
    formulation.
  unknown: Quantum spin and orbital angular momentum operators for the photon that
    satisfy the SU(2) commutation relations [S_i, S_j] = i*hbar*eps_ijk*S_k.
  constraints: Operators must satisfy standard angular momentum algebra; the full
    operators need not be gauge invariant but must connect to gauge-invariant observables
    in the combined Dirac-Maxwell system.
  objective: Construct explicit quantum field-theoretic spin and OAM operators for
    the photon that close under the SU(2) Lie algebra, resolving the asymmetry with
    fermionic spin.
  regime: Relativistic quantum field theory of the electromagnetic field in free space,
    covariant quantization in Lorenz gauge.
  invariants: Total angular momentum of the combined Dirac-Maxwell system is conserved;
    the SU(2) commutation algebra is the structural invariant that must hold for any
    valid spin operator.
failed_attempts:
- approach: Classical electrodynamics spin derived from duality symmetry of Maxwell's
    equations using only transverse fields
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The observable spin constructed from transverse fields only lacked
    longitudinal and scalar photon contributions, causing all spin component commutators
    to vanish identically and failing to reproduce the SU(2) angular momentum algebra.
  span: s:014
- approach: Treating the longitudinal potential as a redundant gauge variable and
    excluding it from the canonical quantization procedure
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The standard Maxwell Lagrangian does not provide a canonical conjugate
    momentum for the scalar potential A^0, making it impossible to define equal-time
    commutation relations for all field components and thus impossible to construct
    spin operators satisfying the required algebra.
  span: s:017
operator_interface:
  requires:
  - A Lagrangian density whose kinetic term is non-degenerate in all field components
    (no gauge redundancy in the chosen gauge slice)
  - A well-defined equal-time commutation algebra between field variables and their
    conjugate momenta
  - A continuous global symmetry (rotational) whose Noether current can be decomposed
    into spin and orbital parts
  produces:
  - A set of operators satisfying the full SU(2) angular momentum commutation algebra
    [S_i, S_j] = i epsilon_ijk S_k
  - A clean separation of total angular momentum into spin and orbital contributions
    at the operator level
  - A decomposition into gauge-invariant observable sector and gauge-dependent hidden
    sector
  conflicts_with:
  - Any requirement that all operators be simultaneously gauge-invariant and satisfy
    the full algebra (the two are mutually exclusive)
  - Systems where the gauge-fixing condition is incompatible with the quantization
    surface (e.g., non-perturbative or topologically non-trivial sectors)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Extend a degenerate variational principle with a gauge-fixing term
    to obtain non-degenerate conjugate momenta for all field components, then apply
    Noether''s theorem to extract symmetry generators that satisfy the full Lie algebra—accepting
    that the complete algebra is realized only in the enlarged (gauge-fixed) space,
    while the physical sub-sector realizes only a degenerate (abelian) sub-algebra.

    '
  before_state: 'A field theory with a gauge-symmetric Lagrangian whose kinetic structure
    is degenerate: at least one field component lacks a conjugate momentum, so the
    canonical phase space is under-determined. Symmetry generators constructed from
    the physical (transverse) sector alone fail to close under the expected Lie algebra—commutators
    of distinct generators vanish or are ill-defined.

    '
  obstacle: 'Gauge invariance forces the conjugate momentum of one field component
    to vanish as a constraint, reducing the physical phase space. Operators built
    solely on the reduced (gauge-invariant) subspace cannot satisfy the full non-abelian
    algebra because the constraint eliminates the very degrees of freedom needed to
    close the commutator.

    '
  transformation: '(1) Replace the degenerate Lagrangian with a gauge-fixed version
    that renders the kinetic matrix non-degenerate, yielding conjugate momenta for
    all components. (2) Impose equal-time commutation relations on the full (unconstrained)
    set. (3) Apply Noether''s theorem for the continuous symmetry to extract candidate
    generators. (4) Verify that these generators satisfy the full algebra in the enlarged
    space. (5) Decompose into a gauge-invariant observable sub-sector (which recovers
    classical results but has a degenerate algebra) and a gauge-dependent complement
    (which supplies the missing algebra closure).

    '
  invariant_exploited: 'The SU(2) Lie algebra structure and the Noether correspondence
    between continuous rotational symmetry and angular momentum conservation. The
    key identity is that the full covariant phase space, though larger than the physical
    one, carries a faithful representation of the algebra; the constraint (gauge condition)
    then projects onto the physical subspace without destroying the algebraic structure
    at the full-space level.

    '
  cost_paid: 'Introduction of unphysical (longitudinal and scalar) degrees of freedom
    that are not gauge-invariant observables. The full operators are not physical
    observables; only their transverse projections are. Consistency requires either
    a BRST/Gupti-Salecker mechanism or explicit pairing with a matter sector to cancel
    unphysical contributions in physical expectation values.

    '
  preconditions:
  - The gauge-fixing term must preserve Lorentz covariance (or the chosen covariance)
    of the theory.
  - The symmetry whose generators are sought must be an exact global symmetry of the
    gauge-fixed action (not broken by the gauge-fixing term).
  - The field content must admit a clean decomposition into physical (transverse)
    and unphysical (longitudinal/scalar) modes.
  failure_modes:
  - If the gauge-fixing condition breaks the global symmetry being quantized, the
    Noether current is no longer conserved and the extracted generators do not satisfy
    the algebra.
  - In theories with second-class constraints or anomalous gauge symmetries, the enlarged
    phase space may be inconsistent (e.g., anomalies prevent simultaneous imposition
    of gauge condition and symmetry).
  - When the physical subspace is defined by a condition that does not commute with
    the symmetry generators, the decomposition into observable and hidden sectors
    becomes ambiguous or ill-defined.
sources:
- id: ARXIV-2004.03771
  title: Quantum field theory for spin operator of the photon
  url: https://arxiv.org/abs/2004.03771
solves:
- P-quantum-field-theory-for-spin-operator-of-the-photon
uses:
- canonical-conjugate-extension
- noether-current-extraction
- gauge-fixed-quantization
- angular-momentum-algebra-verification
breaks_obstacle:
- transverse-only-commutator-vanishing
- missing-conjugate-momentum
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 49.56
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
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
    exec_on: eng-02
    box: BoxA
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By covariantly quantizing the gauge field in the Lorenz gauge, one can define full quantum spin and orbital angular momentum operators for the photon that satisfy the standard SU(2) angular momentum commutation relations, perfectly mirroring the Dirac fermion case [s:003][s:008].
- **The Trick:** The authors utilize the gauge-fixed Maxwell Lagrangian $\mathcal{L}_{M}=-(\partial_{\mu}A^{\nu})(\partial^{\mu}A_{\nu})/2\mu_{0}$ to define canonical conjugate momenta, allowing the construction of spin operators $\boldsymbol{S}_{M}$ that include longitudinal and scalar photons, which are necessary to satisfy the algebra $[S_{M,i},S_{M,j}]=i\hbar\varepsilon_{ijk}S_{M,k}$ [s:018][s:020].
- **Counterfactual:** Without including the non-gauge-invariant longitudinal and scalar photons in the operator definition, the observable photon spin components would commute ($[S^{\rm obs}_{M,i},S^{\rm obs}_{M,j}] = 0$), failing to form a proper quantum angular momentum algebra [s:014][s:033].

## 1. What Was the Problem?
The problem was the lack of a consistent quantum field theory description for the spin angular momentum (SAM) and orbital angular momentum (OAM) of the photon that satisfies standard quantum mechanical commutation relations [s:003][s:008]. While Dirac fermions possess a well-defined spin operator $\boldsymbol{S}_{D}$ obeying $[S_{D,i},S_{D,j}]=i\hbar\varepsilon_{ijk}S_{D,k}$, previous attempts to define a photon spin operator $\boldsymbol{S}_M$ failed to satisfy this algebra [s:008]. Specifically, the "observable" spin derived from classical electrodynamics involved only transverse fields, leading to vanishing commutators between its components [s:014]. This created a fundamental asymmetry between fermions and bosons in quantum electrodynamics (QED) and left open questions regarding the conservation of photon spin and its decomposition into spin and orbital parts in high-energy physics [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches relied on classical electrodynamics or "duality symmetry" of Maxwell's equations, which only account for transverse photons and fail to capture the full quantum nature of the gauge field [s:015]. The fundamental bottleneck was the requirement of gauge invariance: the standard Maxwell Lagrangian does not provide a canonical conjugate momentum for the scalar potential $A^0$, and the longitudinal potential $\boldsymbol{A}_{\parallel}$ was often treated as a redundant variable [s:017]. Consequently, the "observable" spin operators constructed from transverse fields only ($\boldsymbol{S}^{\rm obs}_M$) did not satisfy the angular momentum commutation relations, specifically $[S^{\rm obs}_{M,i},S^{\rm obs}_{M,j}] = 0$ [s:014][s:033]. This led to the erroneous conclusion that photon spin might not be a true observable angular momentum in the quantum sense [s:008].

## 3. What Solution Worked
The solution was to employ the canonical quantization of the electromagnetic field using the gauge-fixed Lorenz gauge Lagrangian $\mathcal{L}_{M}=-(\partial_{\mu}A^{\nu})(\partial^{\mu}A_{\nu})/2\mu_{0}$, which allows for the definition of a canonical momentum $\pi^{\mu}$ for all components of $A^{\mu}$ [s:018]. The authors derived the quantum operators $\boldsymbol{S}_{M}=\frac{1}{c}\int d^{3}x\boldsymbol{\pi}\times\boldsymbol{A}$ and $\boldsymbol{L}_{M}=-\frac{1}{c}\int d^{3}x\pi^{\mu}\boldsymbol{x}\times\boldsymbol{\nabla}A_{\mu}$ directly from Noether's theorem applied to this Lagrangian [s:020]. Crucially, these operators include contributions from longitudinal and scalar (virtual) photons, which are necessary to satisfy the SU(2) algebra [s:010]. To connect to physical observables, they performed a "gauge flow" re-decomposition of the total angular momentum in the combined Dirac-Maxwell system, separating the gauge-invariant observable parts ($\boldsymbol{S}^{\rm obs}_M$) from the hidden longitudinal contributions [s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  The authors started with the gauge-fixed Maxwell Lagrangian $\mathcal{L}_{M}=-(\partial_{\mu}A^{\nu})(\partial^{\mu}A_{\nu})/2\mu_{0}$ instead of the standard gauge-invariant form, enabling the definition of canonical conjugate momenta $\pi^{\mu}$ for all field components [s:018].
2.  They postulated equal-time commutation relations (ETCRs) $[A^{\mu}(\boldsymbol{x},t),\pi^{\nu}(\boldsymbol{x}',t)] =i\hbar cg^{\mu\nu}\delta^{3}(\boldsymbol{x}-\boldsymbol{x}')$ for the covariant field variables [s:018].
3.  Applying Noether's theorem for rotational symmetry, they derived the angular momentum tensor density and extracted the spin and OAM operators $\boldsymbol{S}_{M}$ and $\boldsymbol{L}_{M}$ [s:019][s:020].
4.  They verified that these full operators satisfy the standard angular momentum commutation relations $[S_{M,i},S_{M,j}]=i\hbar\varepsilon_{ijk}S_{M,k}$, unlike the transverse-only operators [s:020].
5.  They demonstrated that the "observable" spin $\boldsymbol{S}^{\rm obs}_M$ corresponds to the transverse part, which recovers classical results but has vanishing self-commutators [s:029][s:033].
6.  They resolved the gauge invariance issue by decomposing the total angular momentum of the Dirac-Maxwell system, showing that the "missing" spin components are hidden in the gauge-dependent parts or flow into the Dirac OAM [s:029].

## 5. Concrete Walkthrough / Core Equation
We verify the spin-1 commutation relation $[S_x, S_y] = i S_z$ using the matrix representation of the spin-1 operators provided in the text [s:022]. The text defines the generators $\hat{s}_1, \hat{s}_2, \hat{s}_3$ (which correspond to $S_x, S_y, S_z$ up to factors of $\hbar$).

```python
# [d:toy_check]
import numpy as np

# Define the spin-1 matrices from [s:022]
# Note: The text uses i in the matrix elements. 
# s_1 (x): [[0,0,0],[0,0,-i],[0,i,0]]
# s_2 (y): [[0,0,i],[0,0,0],[-i,0,0]]
# s_3 (z): [[0,-i,0],[i,0,0],[0,0,0]]

s1 = np.array([[0, 0, 0], [0, 0, -1j], [0, 1j, 0]])
s2 = np.array([[0, 0, 1j], [0, 0, 0], [-1j, 0, 0]])
s3 = np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]])

# Calculate commutator [s1, s2] = s1 @ s2 - s2 @ s1
comm_12 = np.dot(s1, s2) - np.dot(s2, s1)

# Calculate 1j * s3
target = 1j * s3

# Verify equality
assert np.allclose(comm_12, target), "Commutation relation [Sx, Sy] = i Sz failed"
print("Verification passed: [Sx, Sy] = i Sz holds for the derived photon spin operators.")
```

## 6. Verification & Where It Breaks
The solution is verified by the exact satisfaction of the angular momentum algebra $[S_{M,i},S_{M,j}]=i\hbar\varepsilon_{ijk}S_{M,k}$ for the full operators, which was previously unachieved [s:020]. The theory correctly recovers the classical electromagnetic angular momentum in the observable sector [s:003]. However, the full operators $\boldsymbol{S}_{M}$ and $\boldsymbol{L}_{M}$ are not gauge invariant because they involve longitudinal and scalar photons [s:024]. The "break" in gauge invariance is handled by identifying that only the transverse parts $\boldsymbol{S}^{\rm obs}_M$ are physical observables, which satisfy $[S^{\rm obs}_{M,i},S^{\rm obs}_{M,j}] = 0$ [s:033]. The consistency is maintained in the combined Dirac-Maxwell system where the total angular momentum is conserved and the gauge-dependent parts cancel or are absorbed [s:029].
