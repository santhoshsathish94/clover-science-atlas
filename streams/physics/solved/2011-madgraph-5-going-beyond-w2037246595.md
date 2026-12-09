---
schema_version: '2.1'
id: W2037246595
kind: solved_problem
title: 'MadGraph 5: going beyond'
year: 2011
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 68949d9b836a9af9dd5bff4b348d3711d04581935edd6451dad5f343b4df876a
one_sentence_insight: MadGraph 5 prunes invalid Feynman-diagram branches early by grouping external particles
  and discarding groupings that cannot form a valid vertex, yielding orders-of-magnitude faster multi-particle
  event generation.
the_trick: Instead of enumerating every topology and then checking each against model vertices, MadGraph
  5 groups external particles, replaces them via known interaction vertices, and immediately discards
  any grouping where only one particle carries a from_group flag—since a single grouped particle cannot
  form a valid multi-leg vertex. This recursive pruning eliminates the vast majority of dead-end branches
  before full topology enumeration, turning a combinatorial explosion into a tractable search.
counterfactual: Without early pruning, generating pp → W+jjjj would require checking 15,029,609 subprocess
  directories and take 2:54 h, versus 7 directories and 46:50 min with the grouping algorithm. The brute-force
  enumeration makes runtime explode combinatorially with external-particle count, rendering multi-jet
  collider simulation infeasible.
enabling_conditions:
- Known model interaction vertices (via UFO format) must be available before diagram generation begins,
  so groupings can be validated against real couplings.
- The pruning rule (exactly one from_group particle is invalid) must be a sound necessary condition that
  never discards a valid diagram.
- Colour algebra must be decomposable into colour-ordered subamplitudes with real or tractable colour
  coefficients to exploit symmetry among identical gluons.
- Output must be modular (Fortran 77, C++, Python) to interface with downstream event generators like
  Pythia 8 without hand-coded matrix elements.
problem_structure:
  objects: Feynman diagrams represented as topologies with external particle legs, internal propagators,
    and model-specific interaction vertices; colour-ordered subamplitudes with colour coefficients; helicity
    amplitudes; UFO model modules encoding particle content, couplings, and Lorentz structures.
  unknown: The complete set of valid Feynman diagrams for a given multi-particle scattering process, along
    with their spin-colour-decomposed matrix elements evaluated in phase space.
  constraints: Gauge invariance and Lorentz invariance must hold for all generated amplitudes. Colour
    algebra for multiparton amplitudes grows factorially with gluon count. Model vertices must respect
    the particle content and coupling structure defined by the input model (SM, MSSM, HEFT, RS, etc.).
  objective: Generate all valid diagrams for a multi-particle process as fast as possible, compute their
    squared matrix elements, and output in a form directly consumable by parton-shower and detector-simulation
    programs.
  regime: High-multiplicity collider processes at the LHC (up to ~7 gluons for explicit colour computation),
    spanning both Standard Model and beyond-the-Standard-Model physics with exotic colour representations
    and multi-particle vertices.
  invariants: Squared matrix elements must be gauge-invariant and Lorentz-invariant under boosts. Colour
    decomposition |M|^2 = C^T (A A†) C must hold identically. Helicity amplitude reuse across identical
    subdiagrams must preserve numerical accuracy.
failed_attempts:
- approach: MadGraph 4 brute-force topology enumeration followed by per-topology vertex checking
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: MadGraph 4 enumerated every topology with the correct number of external legs, then assigned
    particles to legs and checked whether model interactions could accommodate them, meaning even if only
    a tiny fraction of topologies yielded viable diagrams, every single one had to be explicitly checked,
    causing runtime to explode combinatorially with the number of external particles.
  span: s:006
- approach: MadGraph 4 colour algebra module for multiparton amplitudes
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The old colour module could not handle new-physics models with exotic colour representations
    or multi-particle vertices, and colour algebra for multiparton amplitudes grew factorially, making
    it intractable for processes with many gluons or non-standard colour flow.
  span: s:011
- approach: MadGraph 4 Fortran 77-only output pipeline
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior versions of MadGraph could only output Fortran 77, limiting interoperability with
    modern event generators like Pythia 8 and preventing direct integration into the broader simulation
    chain without hand-coded matrix elements.
  span: s:014
operator_interface:
  requires:
  - A finite set of external elements (particles, signals, or tokens) with a known set of valid pairwise
    or higher-order interaction rules
  - A model specification decoupled from the generation engine (abstract coupling/vertex definitions)
  - At least one valid interaction vertex that can merge two or more elements into a single intermediate
    element
  produces:
  - A pruned set of only viable composite structures (diagrams, decompositions, or groupings) with invalid
    branches eliminated before full enumeration
  - A decomposed representation where a full amplitude or quantity is expressed as a weighted sum of simpler
    sub-amplitudes sharing a common coefficient structure
  - Output in a target representation language independent of the generation logic
  conflicts_with:
  - When the number of identical external elements exceeds the threshold where the sub-amplitude decomposition
    itself grows factorially (e.g., >7 identical gluons in colour-space)
  - When no valid interaction vertex exists to merge any pair of elements, making all groupings dead from
    the start
  - When the model specification contains inconsistent or ambiguous coupling definitions that prevent
    unambiguous vertex lookup
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Replace brute-force enumeration of all candidate structures with a recursive grouping-and-pruning
    algorithm that constructs valid composites bottom-up by merging subsets via known interaction rules
    and immediately discarding branches that cannot satisfy a minimum-merge constraint, then decompose
    the resulting full quantity into a weighted sum of simpler sub-quantities exploiting symmetry among
    identical components.

    '
  before_state: 'A set of N external elements and a catalogue of valid interaction vertices, where the
    number of possible topological arrangements grows combinatorially (or factorially) with N, making
    exhaustive enumeration and post-hoc validation computationally intractable.

    '
  obstacle: 'The search space of candidate structures grows super-polynomially with the number of external
    elements, and the vast majority of enumerated candidates are invalid—checking each one individually
    after full enumeration wastes exponential effort on dead branches.

    '
  transformation: '(1) Enumerate all groupings of external elements into subsets of size ≥ 2. (2) For
    each grouping, replace the grouped subset with the intermediate element produced by a valid interaction
    vertex. (3) Immediately prune any branch where fewer than two elements carry the ''from_group'' flag
    (a necessary condition for a valid vertex). (4) Recurse on surviving reduced sets until all elements
    are consumed or all branches are pruned, yielding only viable structures. (5) Decompose the full amplitude
    into colour-ordered (or symmetry-ordered) sub-amplitudes with real coefficients, exploiting permutation
    symmetry among identical external elements to eliminate redundant computations.

    '
  invariant_exploited: 'The minimum-merge constraint (a valid vertex requires ≥ 2 grouped inputs) provides
    a cheap, local necessary condition that is both necessary and sufficient to prune dead branches without
    loss of completeness. Additionally, permutation symmetry among identical external elements allows
    factorization of the full amplitude into sub-amplitudes with shared colour (or structural) coefficients,
    reducing redundant evaluation by exploiting the identity |M|² = C^T (A A†) C.

    '
  cost_paid: 'The grouping enumeration itself is exponential in the number of external elements, but early
    pruning reduces the effective search space by orders of magnitude in practice. The colour decomposition
    remains exact but its sub-amplitude count still grows factorially with the number of identical elements,
    imposing a hard ceiling (~7 identical gluons) beyond which explicit colour-matrix computation becomes
    prohibitive.

    '
  preconditions:
  - A finite, enumerable set of valid interaction vertices (merge rules) defined over the external element
    types
  - At least one valid vertex exists that can merge any pair of elements that appear together in a viable
    structure
  - The symmetry group among identical external elements is known and exploitable for sub-amplitude factorization
  - The model specification (couplings, particle content, vertices) is provided in a generator-independent
    format decoupled from the enumeration engine
  failure_modes:
  - When the number of identical external elements exceeds the threshold where sub-amplitude decomposition
    grows factorially, the colour (or structural) decomposition becomes the new bottleneck
  - When the interaction vertex catalogue is incomplete or ambiguous, the pruning rule may incorrectly
    discard valid branches or retain invalid ones
  - When no valid vertex can merge any pair of elements in a given grouping, all branches die and the
    process is unsimulable within the given model
  - When external elements lack exploitable permutation symmetry, the sub-amplitude decomposition provides
    no speedup and the full amplitude must be evaluated per-diagram
sources:
- id: W2037246595
  title: 'MadGraph 5: going beyond'
  url: https://doi.org/10.1007/jhep06(2011)128
solves:
- P-madgraph-5-going-beyond
uses:
- recursive_grouping_with_early_pruning
- colour_ordered_subamplitude_decomposition
- modular_model_driven_code_generation
breaks_obstacle:
- combinatorial_explosion_of_brute_force_enumeration
- factorial_growth_of_colour_algebra
- monolithic_code_output_limiting_interoperability
depends_on: []
combines_with:
- ARXIV-2304.09242
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 54.56
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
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
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** MadGraph 5 replaces brute-force topology enumeration with a model-driven, grouping-based diagram generation algorithm that prunes invalid branches early, yielding orders-of-magnitude faster process generation and matrix-element evaluation for multi-particle collider events [s:006][s:015].
- **The Trick:** Instead of generating every topology and then checking each against model vertices, MadGraph 5 groups external particles, replaces them via known interactions, and immediately discards groupings that leave only one particle with `from_group = True`—a flag that cannot yield a valid diagram [s:007][s:008].
- **Counterfactual:** Without this pruning, generating `pp → W+jjjj` would require checking 15,029,609 subprocess directories and take 2:54 h, whereas MadGraph 5 reduces this to 7 directories and 46:50 min [s:015].

## 1. What Was the Problem?
At the LHC, proton-proton collisions produce final states with large numbers of jets, heavy-flavour quarks, leptons, and missing energy, creating overwhelming backgrounds to new-physics searches [s:003]. Accurate simulation of these multi-particle processes demands fast, automated matrix-element generation that scales to many external legs and accommodates both Standard Model and beyond-the-Standard-Model (BSM) physics with exotic colour structures, multi-particle vertices, and non-standard Lorentz structures [s:011]. Prior versions of MadGraph could only output Fortran 77, limiting interoperability with modern event generators like Pythia 8, and their diagram generation algorithm grew combinatorially with the number of external particles [s:006][s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
MadGraph 4’s diagram generation enumerated every topology with the correct number of external legs, then assigned particles to legs and checked whether model interactions could accommodate them [s:006]. This brute-force approach meant that even if only a tiny fraction of topologies yielded viable diagrams, every single one had to be explicitly checked, causing runtime to explode with the number of external particles [s:006]. For example, `pp → W+jjjj` required 15,029,609 subprocess directories and 2:54 h of event generation time in MadGraph 4 [s:015]. Additionally, colour algebra for multiparton amplitudes grew factorially, and new-physics models with exotic colour representations or multi-particle vertices broke the assumptions of the old colour module [s:011].

## 3. What Solution Worked
MadGraph 5 introduces a model-driven diagram generation algorithm that uses particle groupings and interaction vertices to prune invalid branches before full topology enumeration [s:006][s:007]. It also adds a modular output system supporting Fortran 77, C++, and Python, including dedicated C++ process libraries for Pythia 8 [s:014][s:016]. The colour algebra module was rewritten to handle multiparton amplitudes via colour-ordered (dual) subamplitudes, exploiting symmetry among identical external particles to reduce redundant computations [s:012]. Model input is standardized through the Universal FeynRules Output (UFO) format, decoupling model definition from any specific matrix-element generator [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Group external particles** into all possible subsets and replace each grouped subset with the intermediate particle produced by a valid interaction vertex [s:007][s:008].
2. **Prune immediately** any grouping where only one particle has `from_group = True`, since such a grouping cannot form a valid vertex [s:007].
3. **Iterate recursively** on reduced sets until all particles are ungrouped or all branches are pruned, yielding only viable diagrams [s:008].
4. **Generate helicity amplitudes** by reusing wavefunctions across identical subdiagrams, reducing calls by up to a factor of ~100 compared to naive per-diagram evaluation [s:009].
5. **Decompose colour** into colour-ordered subamplitudes $A_i$ with colour coefficients $C_i$, exploiting symmetry among identical gluons to cut redundant matrix entries [s:012].
6. **Output in multiple languages** (Fortran 77, C++, Python) from a modular codebase, enabling direct Pythia 8 integration without hand-coded matrix elements [s:014][s:016].
7. **Inherit models via UFO**, a generator-independent Python module format that stores particle content, couplings, and interactions abstractly [s:019].

## 5. Concrete Walkthrough / Core Equation
Consider the process $e^+ e^- \to u \bar{u} g$ with five external legs. The grouping algorithm starts by pairing particles and replacing them via known vertices [s:008]. For instance, grouping $(e^-, e^+)$ yields either a $\gamma$ or $Z$ via the electroweak vertex, giving reduced sets like $(\gamma), u, \bar{u}, g$ or $(Z), u, \bar{u}, g$ [s:008]. Grouping $(u, g)$ yields $\bar{u}$ (since $u + g \to \bar{u}$ is invalid, but $u + \bar{g} \to$ … actually the QCD vertex $u \to u + g$ means grouping $u$ with $g$ gives back $u$—but the paper shows $(u, g)$ grouped with $\bar{u}$ yields valid diagrams 1–4 [s:007][s:008]). The key pruning rule: if after replacement only one particle has `from_group = True`, the branch is dead [s:007]. In the second iteration, all four-particle reduced sets have exactly one `from_group = True` particle and are discarded [s:008]. Only the four diagrams surviving from the first iteration are kept [s:008].

```python
# [d:toy_check]
import numpy as np

# 2-particle colour space: C = (1, 0)^T, A = (1, 1)^T (deterministic)
C = np.array([1.0 + 0j, 0.0 + 0j])
A = np.array([1.0 + 0j, 1.0 + 0j])

# Method 1: |M|^2 = M * conj(M)  where M = C^T A
M = np.dot(C, A)
lhs = np.real(M * np.conj(M))

# Method 2: |M|^2 = C^T (A A^dagger) C
AA_dag = np.outer(A, np.conj(A))
rhs = np.real(np.dot(C, np.dot(AA_dag, C)))

assert np.isclose(lhs, rhs), f"Colour decomposition failed: {lhs} != {rhs}"
# lhs = |1|^2 = 1, rhs = C^T [[1,1],[1,1]] C = 1  ✓
```

## 6. Verification & Where It Breaks
Validation was performed by comparing squared matrix elements point-by-point in phase space between MadGraph 5 and MadGraph 4 across SM, MSSM, HEFT, and RS models, covering hundreds of process classes [s:021][s:022]. Symmetry checks (gauge invariance, Lorentz invariance under boosts) provide powerful automated validation of model implementations [s:021]. Speed benchmarks show dramatic improvements: `pp → W+jjj` drops from 24,438 MB to 64 MB directory size and from 9:15 min to 4:19 min event generation time [s:015]. However, the colour algebra module can handle up to 7 gluons via explicit colour matrix computation; beyond 7 gluons, the factorial growth of colour entries becomes prohibitive and a different approach is needed [s:012]. The UFO model format, while flexible, requires careful user-designed restriction files to avoid inconsistent parameter settings [s:020].
