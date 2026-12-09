---
schema_version: '2.1'
id: W2037246595
kind: solved_problem
title: 'MadGraph 5: going beyond'
year: 2011
streams:
- physics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 68949d9b836a9af9dd5bff4b348d3711d04581935edd6451dad5f343b4df876a
one_sentence_insight: MadGraph 5 replaces brute-force topology enumeration with a
  model-aware recursive grouping algorithm that prunes dead branches early, cutting
  diagram generation time dramatically.
the_trick: Instead of generating every topology and then checking each against the
  model Lagrangian, MadGraph 5 groups external particles, replaces them with the intermediate
  particles allowed by actual model interactions, and immediately discards any grouping
  that yields fewer than two particles flagged from_group=True—the condition needed
  to form a valid vertex. This model-aware pruning eliminates wasted topology checks
  at every recursion level, so the search tree shrinks combinatorially rather than
  linearly.
counterfactual: Without this pruning, every topology must be explicitly checked even
  if only a small fraction contribute viable diagrams, and the time requirement grows
  quickly with the number of external particles. The brute-force approach becomes
  prohibitively slow for multi-particle final states typical of LHC collisions.
enabling_conditions:
- Model interaction vertices are known a priori and can guide particle grouping at
  each recursion step
- The from_group flag provides an immediate, local validity check that avoids full
  topology evaluation
- UFO (Universal FeynRules Output) format decouples model definitions from the diagram
  generator, enabling flexible model-aware grouping
- Helicity amplitude reuse across diagrams exploits subdiagram identity to reduce
  wavefunction calls by up to a factor of one hundred
problem_structure:
  objects: Feynman diagram topologies, external particle states, intermediate propagator
    particles, model Lagrangian interaction vertices, colour-ordered subamplitudes,
    colour factors, helicity wavefunctions, and subprocess directories for event generation.
  unknown: The complete set of valid Feynman diagrams (topologies plus particle assignments)
    for a given multi-particle scattering process, along with their colour-decomposed
    amplitudes and helicity structures.
  constraints: Every valid diagram must form proper vertices using only model-allowed
    interactions; colour decomposition must yield a Hermitian, positive semi-definite
    colour matrix; gauge invariance requires polarization-vector-to-momentum substitution
    to vanish; fermion-flow conservation must hold except at charge-conjugate or Majorana
    vertices.
  objective: Generate all physically valid diagrams for a scattering process as quickly
    as possible, compute their squared matrix elements efficiently, and produce event-generator
    output in modern formats.
  regime: High-multiplicity proton-proton collisions at the LHC with increasing numbers
    of external particles (jets, heavy-flavour quarks, leptons), where diagram count
    and colour complexity grow combinatorially or factorially.
  invariants: Gauge invariance (polarization vectors replaced by momenta yields zero
    amplitude), Lorentz invariance (matrix element unchanged under boosts), colour
    charge conservation, and the Hermitian positive semi-definiteness of the colour
    matrix.
failed_attempts:
- approach: MadGraph 4 brute-force topology enumeration followed by model Lagrangian
    checking
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The six-step procedure generated all topologies first, then checked
    each against the model Lagrangian, which was wasteful because every topology had
    to be explicitly checked even if only a small fraction contributed viable diagrams,
    and the time requirement grew quickly with the number of external particles.
  span: s:006
- approach: Old colour algebra module for multiparton amplitudes
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Multiparton amplitudes with many external quarks and gluons caused
    both computational complexity and storage to grow factorially, and new-physics
    models introduced exotic colour representations such as sextets and epsilon-tensors
    that the old colour module could not handle.
  span: s:011
- approach: Fortran 77 output pipeline with tightly coupled model definitions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Output was locked to Fortran 77 with no native support for modern
    event generators like Pythia 8, and model definitions were tightly coupled to
    MadGraph 4's specific format, making it difficult to incorporate new physics models.
  span: s:014
- approach: Length-minimization diagram drawing procedure
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The old diagram drawing was limited to three- and four-point vertices
    and used a length-minimization procedure whose convergence was not guaranteed,
    sometimes creating lines with zero length.
  span: s:017
operator_interface:
  requires:
  - A finite set of external elements (particles, fields, or tokens) to be combined
  - A declarative specification of allowed interaction rules (model Lagrangian, grammar,
    or coupling table)
  - A validity predicate that can be evaluated on candidate groupings to accept or
    reject them early
  produces:
  - A pruned set of valid composite structures (diagrams, parse trees, or decomposed
    sub-amplitudes) with no dead branches
  - A decoupled intermediate representation (e.g., UFO-style module) consumable by
    downstream solvers without re-encoding the interaction rules
  - A structured coupling matrix over ordered sub-units amenable to analytic or numerical
    post-processing
  conflicts_with:
  - Systems where the number of valid groupings grows super-exponentially even after
    early pruning (e.g., >7 gluons in colour decomposition)
  - Interaction-rule sets that lack a local validity predicate, forcing full enumeration
    before rejection
  - Downstream consumers that cannot interpret non-standard representations (e.g.,
    exotic colour labels without agreed encoding)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Replace exhaustive enumeration-then-filter with a recursive grouping
    algorithm that applies a domain-specific validity predicate at each branching
    step, pruning invalid subtrees before they expand, and further reduces cost by
    reusing sub-results across distinct parent structures.

    '
  before_state: 'A combinatorial search space of candidate structures (topologies,
    groupings, or decompositions) whose size grows rapidly with input cardinality,
    where only a small fraction satisfy the governing interaction or coupling rules.

    '
  obstacle: 'Brute-force enumeration generates all candidates before any validity
    check, so computation time scales with the full (unpruned) search space rather
    than the viable subspace; additionally, coupled algebraic quantities (e.g., colour
    or symmetry factors) grow factorially with the number of external elements.

    '
  transformation: '(1) Recursively group external elements and substitute only those
    intermediate elements permitted by the interaction rules, discarding any grouping
    that fails to produce at least two newly generated elements (the minimum needed
    to form a valid vertex).

    (2) Decompose the full amplitude into a sum of ordered sub-amplitudes weighted
    by algebraic coupling factors, reducing the problem to computing a structured
    coupling matrix over a much smaller basis.

    (3) Cache and reuse sub-results (wavefunctions, sub-amplitudes) across distinct
    parent structures that share identical sub-components.

    (4) Merge related sub-problems into shared computational units to reduce redundant
    integration channels.

    '
  invariant_exploited: 'The interaction rules (model Lagrangian or coupling table)
    define a local validity predicate that can be evaluated on partial groupings before
    full expansion—any grouping that cannot satisfy the minimum vertex condition is
    guaranteed to never yield a valid complete structure, making late rejection unnecessary.

    '
  cost_paid: 'The recursive grouping still enumerates all valid groupings (exponential
    in the worst case), and the coupling-matrix decomposition becomes infeasible beyond
    a threshold number of external elements (e.g., >7 gluons). The pruning is exact
    (no approximation), but the overhead of evaluating the validity predicate at each
    node adds constant-factor cost compared to a naive loop when the viable fraction
    is high.

    '
  preconditions:
  - A finite, enumerable set of external elements
  - A declarative, machine-readable specification of allowed interactions (vertices,
    couplings, or rules)
  - A local validity predicate evaluable on partial groupings (not only on complete
    structures)
  - Sub-components (sub-diagrams, sub-amplitudes) are identifiable and hashable for
    reuse
  failure_modes:
  - When the number of external elements exceeds the threshold where the coupling-matrix
    decomposition becomes intractable (e.g., >7 gluons), the algebraic decomposition
    step fails and alternative methods are required
  - When interaction rules are non-local or context-dependent such that no valid partial
    grouping can be rejected early, the pruning degenerates to brute-force enumeration
  - When exotic representations (e.g., non-standard colour labels) lack a downstream
    encoding convention, the output cannot be consumed by downstream solvers despite
    correct generation
sources:
- id: W2037246595
  title: 'MadGraph 5: going beyond'
  url: https://doi.org/10.1007/jhep06(2011)128
solves:
- P-madgraph-5-going-beyond
uses:
- model_aware_recursive_pruning
- subdiagram_wavefunction_reuse
- algebraic_decomposition_into_ordered_bases
- interface_decoupling_via_intermediate_format
- multiprocess_subdirectory_merging
breaks_obstacle:
- brute_force_enumeration_with_late_rejection
- factorial_scaling_of_coupled_algebra
- monolithic_coupling_of_model_to_code
depends_on: []
combines_with:
- W2092583264
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 55.41
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** MadGraph 5 replaces brute-force topology enumeration with a model-aware recursive grouping algorithm that prunes dead branches early, cutting diagram generation time and producing dramatically smaller, faster event-generation output across all tested processes [s:006][s:015].
- **The Trick:** Instead of generating every topology and then checking each against the model Lagrangian, MadGraph 5 groups external particles, replaces them with the intermediate particles allowed by actual model interactions, and immediately discards any grouping that yields fewer than two particles flagged `from_group = True`—the condition needed to form a valid vertex [s:006][s:007].
- **Counterfactual:** Without this pruning, every topology must be explicitly checked even if only a small fraction contribute viable diagrams, and the time requirement grows quickly with the number of external particles [s:006].

## 1. What Was the Problem?
At the LHC, proton-proton collisions produce final states with large numbers of jets, heavy-flavour quarks, leptons, and missing energy, creating overwhelming backgrounds to new-physics searches [s:003]. Accurate simulation of these processes requires efficient matrix-element computation for increasingly complex multi-particle final states [s:003]. The existing MadGraph 4 diagram generation algorithm enumerated all topologies first, then checked each against the model Lagrangian, which became prohibitively slow as the number of external particles grew [s:006]. Additionally, colour computation for multiparton amplitudes grew factorially, and new-physics models introduced exotic colour representations (sextets, εijk tensors) that the old colour module could not handle [s:011]. Output was limited to Fortran 77, with no native support for modern event generators like Pythia 8 [s:014][s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The MadGraph 4 diagram generation algorithm followed a six-step procedure: generate all topologies, assign particles to external legs, identify vertices, check model interactions, and either accept or reject each topology [s:006]. This approach was straightforward but wasteful—every topology had to be explicitly checked even if only a small fraction contributed viable diagrams, and the time requirement grew quickly with the number of external particles [s:006]. For colour algebra, multiparton amplitudes with many external quarks and gluons caused both computational complexity and storage to grow factorially [s:011]. The old diagram drawing was limited to three- and four-point vertices and used a length-minimization procedure whose convergence was not guaranteed, sometimes creating lines with zero length [s:017]. Output was locked to Fortran 77, and model definitions were tightly coupled to MadGraph 4's specific format, making it difficult to incorporate new physics models [s:014][s:019].

## 3. What Solution Worked
MadGraph 5 introduced a model-aware recursive grouping algorithm for diagram generation that eliminates wasted topology checks by using the model's interaction vertices to guide particle grouping at each iteration [s:006][s:007]. It added a modularized design supporting output in Fortran 77, C++, and Python, including dedicated matrix element libraries for Pythia 8 [s:014][s:016]. The colour algebra module was extended to handle non-standard structures like εijk tensors and colour sextets [s:011][s:013]. Model definitions were decoupled via the Universal FeynRules Output (UFO) format, a generator-independent Python module that any matrix element code can consume [s:019]. A multiprocess optimization in MadEvent reduced subprocess directories and integration channels dramatically—for example, pp → W+jjj went from 73 subprocess directories in MG4 to just 5 in MG5, with event generation time dropping from 21:41 min to 8:14 min [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Recursive grouping replaces brute-force enumeration:** External particles are grouped in all possible combinations; each group is replaced by the intermediate particles allowed by actual model interactions; groupings that fail to produce at least two particles with `from_group = True` are immediately discarded [s:006][s:007].
2. **Helicity amplitude reuse across diagrams:** Wavefunctions corresponding to identical subdiagrams contributing to different diagrams are reused, giving up to a factor hundred fewer wavefunction calls than naively expected by the number of Feynman diagrams [s:009].
3. **Fermion-flow violation handled via charge-conjugate flags:** For Majorana particles or fermion-number-violating vertices, fermion-flow flags are set to −1, triggering use of charge-conjugate amplitudes, with multifermion vertices grouped into fermion line pairs [s:010].
4. **Colour decomposition into dual amplitudes:** Amplitudes are decomposed into colour-ordered subamplitudes $A_i$ with colour factors $C_i$, squared analytically via the colour matrix $C_{ij} = \sum_{\text{colours}} C_i C_j^*$, with symmetry exploitation reducing computations for identical external gluons up to 7 gluons [s:012].
5. **UFO model format decouples physics from code:** FeynRules translates a Lagrangian into a Python module (UFO) that is independent of any specific matrix element generator, enabling full flexibility [s:019].
6. **Multiprocess optimization merges subprocess directories:** Related subprocesses are combined, reducing directory count and integration channels, yielding dramatic speedups—for instance, pp → t̄tjjj went from 34 subprocess directories to 6, with event generation time dropping from 2:45 h to 23:15 min [s:015].

## 5. Concrete Walkthrough / Core Equation
Consider the colour decomposition $M = \sum_i C_i A_i$ from equation (2.2) [s:012]. For a toy process with two colour-ordered subamplitudes, we verify that the colour matrix $C_{ij} = \sum_{\text{colours}} C_i C_j^*$ is Hermitian and positive semi-definite, as required for a physical squared amplitude. We construct a simple $2 \times 2$ colour matrix from two colour flows and check that $C_{ij} = C_{ji}^*$ and all eigenvalues are non-negative. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy colour matrix from two colour flows (analogous to C_ij = sum C_i C_j*)
# Constructed from two simple colour-ordered amplitude structures
C1 = np.array([1, 0])  # colour flow 1
C2 = np.array([0, 1])  # colour flow 2

# Colour matrix C_ij = sum_k C_i^(k) * conj(C_j^(k))
C_flows = np.array([C1, C2])  # shape (2 flows, 2 colour indices)
C_matrix = C_flows.T @ C_flows.conj()  # 2x2 matrix

# Check Hermitian symmetry: C_ij = C_ji*
assert np.allclose(C_matrix, C_matrix.conj().T), "Not Hermitian"

# Check positive semi-definiteness (all eigenvalues >= 0)
eigenvalues = np.linalg.eigvalsh(C_matrix)
assert np.all(eigenvalues >= -1e-12), "Negative eigenvalue found"

# Verify diagonal entries are real and positive (sum of |C_i|^2)
assert np.allclose(np.diag(C_matrix).real, [1.0, 1.0]), "Diagonal mismatch"
```

## 6. Verification & Where It Breaks
Validation was performed by comparing squared matrix elements point-by-point in phase space between MadGraph 5 and MadGraph 4 across SM, MSSM, HEFT, and RS models, covering hundreds of process classes (e.g., 249 SM processes with first-generation fermions only, 589 without, 50 MSSM neutralino processes) [s:021][s:022]. Automated checks include gauge invariance (replacing polarization vectors with momenta must yield zero), Lorentz invariance (matrix element unchanged under boosts), and symmetry checks [s:021]. Speed benchmarks show dramatic improvements: pp → W+jjj directory size dropped from 842 MB to 110 MB, and pp → W+jjjj event generation time fell from 2:54 h to 46:50 min [s:015]. The colour matrix approach breaks down beyond 7 gluons, where explicit calculation of $C_{ij}$ becomes infeasible and alternative methods are needed [s:012]. For colour sextets, no established convention exists for writing events into the Les Houches Accord format, requiring a workaround using negative antitriplet labels that downstream parton showers must interpret correctly [s:013].
