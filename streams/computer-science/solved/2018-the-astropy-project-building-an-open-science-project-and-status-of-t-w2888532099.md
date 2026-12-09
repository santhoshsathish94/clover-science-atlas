---
schema_version: '2.1'
id: W2888532099
kind: solved_problem
title: 'The Astropy Project: Building an Open-science Project and Status of the v2.0 Core Package *'
year: 2018
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: ece27c7caf26b1d0e1ca070db3b1b09bf21754d087330a05f2ef443149b4b552
one_sentence_insight: Astropy unified fragmented astronomical software into a single open-governed Python
  core package with a community-driven proposal process, eliminating duplicated effort across observatories.
the_trick: Astropy replaced the Benevolent Dictator For Life governance model with a coordination committee
  and a formal, open proposal process (APEs) that lets hundreds of contributors debate and refine major
  design decisions before implementation begins. This governance mechanism, combined with a modular core
  package design (coordinates, units, tables, image handling, modeling, visualization, cosmology, statistics)
  and a shared package template for affiliated packages, created a sustainable foundation that individual
  groups could extend without duplicating effort.
counterfactual: Without coordinated open governance, each observatory and survey would continue building
  its own incompatible coordinate transforms, unit systems, and table I/O, multiplying maintenance cost
  and preventing interoperability across the growing volume of survey data. Development would risk becoming
  chaotic or stalled by unresolved disagreements with no formal mechanism to reach consensus.
enabling_conditions:
- Python as a common language with an existing ecosystem of general-purpose libraries to re-use
- A coordination committee providing distributed leadership suited to a large multi-institution collaboration
- A formal open proposal process (APEs) enabling community debate and consensus before implementation
- A modular core package architecture with clean interfaces that affiliated packages can extend
- Shared infrastructure (testing, documentation, CI) and a package template lowering the barrier for new
  affiliated packages
- Reliance on established standards (e.g., ERFA/SOFA for coordinate transformations) grounding correctness
problem_structure:
  objects: 'Astronomical software components: celestial coordinate frames and transformations, physical
    unit systems, FITS file I/O, tabular data structures, gridded image data (nddata), fitting models,
    WCS-aware visualization, cosmological distance calculators, and statistical tools — all represented
    as Python subpackages.'
  unknown: The optimal governance model, modular architecture, and ecosystem design that allows a large,
    distributed community to collaboratively build and maintain a shared scientific software foundation
    without duplication or fragmentation.
  constraints: Hundreds of contributors with diverse scientific interests and institutional affiliations;
    no single authority can dictate design; must interoperate with existing general-purpose Python libraries;
    must meet established fundamental astronomy standards (e.g., SOFA/ERFA); must accommodate rapidly
    evolving instrumentation and survey scales.
  objective: Maximize community consensus, minimize duplicated effort, and ensure interoperability and
    reproducibility of astronomical software across institutions and surveys.
  regime: Large-scale, multi-institution, open-source scientific software engineering with hundreds of
    contributors and international collaboration, operating in the regime where survey data volumes and
    instrument complexity are growing rapidly.
  invariants: Core subpackage interfaces (coordinates, units, tables, nddata, modeling, visualization,
    cosmology, statistics) remain stable and extensible; coordinate transformations are grounded in ERFA/SOFA
    standards; affiliated packages must meet shared testing and documentation standards; APE process ensures
    all major design changes have community consensus before implementation.
failed_attempts:
- approach: Benevolent Dictator For Life (BDFL) governance model
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Astropy's scale—hundreds of contributors with diverse scientific interests—made the BDFL
    model unworkable because no single individual could adequately represent or adjudicate the full range
    of scientific and technical concerns across a large, multi-institution collaboration.
  span: s:004
- approach: Ad-hoc locally maintained tools built independently by each group or observatory
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Individual groups and observatories built their own packages, often duplicating effort
    and producing incompatible data formats and coordinate systems, creating barriers to reproducible
    and interoperable science that could not keep pace with the scale of modern surveys.
  span: s:003
- approach: Re-use of existing general-purpose Python libraries without building domain-specific functionality
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: General-purpose libraries sometimes sufficed but lacked the domain-specific features
    astronomers needed—such as unit-aware coordinate frames and WCS-aware plotting—forcing each group
    to build solutions in isolation rather than sharing a common foundation.
  span: s:006
operator_interface:
  requires:
  - A domain with N or more independent groups producing overlapping functionality in incompatible formats
  - A programming language or platform with an existing package-distribution and version-control ecosystem
  - Sufficient contributor critical mass (hundreds) to justify shared governance over ad-hoc tooling
  produces:
  - A single modular core package with clean subpackage interfaces that affiliated packages can extend
    without duplicating foundational functionality
  - A governance mechanism (coordination committee + formal proposal process) that sustains multi-institution
    consensus and prevents stalled or chaotic development
  - A shared testing, documentation, and CI infrastructure that lowers the barrier for ecosystem packages
  conflicts_with:
  - Domains where a single maintainer or small team can sustain all needed functionality without coordination
    overhead
  - Rapidly evolving sub-domains where consensus-driven proposal processes introduce latency that outpaces
    instrumentation complexity growth
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace N independently maintained, mutually incompatible domain-specific toolkits with
    a single modular core package whose subpackages expose clean interfaces, governed by a distributed
    coordination committee and a formal open proposal process, while an affiliated-package ecosystem extends
    functionality without duplicating the shared foundation.

    '
  before_state: 'N independent groups each maintain their own implementations of overlapping foundational
    functionality (coordinate handling, unit systems, data I/O, statistical tools) in mutually incompatible
    formats, with no shared governance, testing, or documentation infrastructure.

    '
  obstacle: 'The absence of a governance model and shared infrastructure capable of sustaining a large-scale,
    multi-institution software project: a BDFL model is unworkable at scale, and without a formal mechanism
    for proposing, debating, and accepting major changes, development risks chaos or stalling on unresolved
    disagreements.

    '
  transformation: '(1) Establish a coordination committee to replace centralized authority with distributed
    leadership. (2) Introduce a formal open proposal process (analogous to domain-agnostic enhancement
    proposals) so that major design decisions are debated and refined via community consensus before implementation.
    (3) Build a modular core package with subpackages for each foundational concern, designed with clean
    interfaces that external packages can extend. (4) Provide a package template and shared CI/testing/documentation
    infrastructure to lower the barrier for affiliated packages. (5) Encourage re-use of existing general-purpose
    libraries but build domain-specific functionality when the wider ecosystem lacks it.

    '
  invariant_exploited: 'The compositional closure of the domain''s foundational operations: once a shared
    interface is established for the irreducible set of primitives (coordinate transforms, unit arithmetic,
    tabular data, gridded data, model fitting), all higher-level domain tasks can be expressed as compositions
    of these primitives, making duplication unnecessary.

    '
  cost_paid: 'Consensus latency: contentious or rapidly evolving areas may see slower progress than a
    centralized authority could achieve. The coordination committee and proposal process add organizational
    overhead. The core package must evolve to keep pace with instrumentation complexity, and some subpackages
    (e.g., WCS specification) may initially lack the flexibility needed for specialized use cases.

    '
  preconditions:
  - A domain with demonstrated fragmentation across N or more independent groups producing overlapping
    functionality
  - An existing package-distribution ecosystem (language, version control, CI) on which to build
  - Sufficient contributor critical mass to sustain a coordination committee and community debate
  - A well-defined set of foundational primitives that are stable enough to serve as a shared interface
  failure_modes:
  - When domain complexity grows faster than the consensus process can accommodate, the core package's
    interfaces become insufficiently flexible for specialized needs
  - When the coordination committee fails to reach consensus on a critical design decision, development
    stalls
  - When the affiliated-package ecosystem fragments again due to unclear boundaries between core and affiliated
    functionality
  - When the domain's foundational primitives are not stable enough to warrant a shared interface, leading
    to frequent breaking changes in the core package
sources:
- id: W2888532099
  title: 'The Astropy Project: Building an Open-science Project and Status of the v2.0 Core Package *'
  url: https://doi.org/10.3847/1538-3881/aabc4f
solves:
- P-the-astropy-project-building-an-open-science-project-and
uses:
- coordination-committee-governance
- formal-proposal-debate-consensus
- modular-subpackage-facade
- affiliated-package-template
breaks_obstacle:
- fragmented-duplicated-domain-tooling
- absent-shared-infrastructure-governance
- incompatible-data-formats-and-coordinate-systems
depends_on: []
combines_with:
- W2193503481
- PMC-1890991
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 58.73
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
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The Astropy Project solved the problem of fragmented, duplicated astronomical software by building a single, openly governed core Python package—`astropy`—that serves as a shared foundation for coordinates, units, tables, image handling, cosmology, and statistics, while a coordinated ecosystem of affiliated packages extends functionality without duplicating effort [s:003].
- **The Trick:** Rather than adopting a "Benevolent Dictator For Life" governance model, Astropy opted for a coordination committee and a formal proposal process (Astropy Proposal for Enhancement, or APE) that lets the community debate and refine major design decisions before implementation begins, ensuring broad consensus and avoiding wasted effort on contested features [s:004][s:005].
- **Counterfactual:** Without this coordinated, open-governance approach, each observatory and survey would continue building its own incompatible coordinate transforms, unit systems, and table I/O, multiplying maintenance cost and preventing interoperability across the growing volume of survey data [s:003][s:006].

## 1. What Was the Problem?

All modern astronomical research depends on software, and astronomy has long supported the development of tools for tasks like data reduction and analysis [s:003]. However, this software landscape was fragmented: individual groups and observatories built their own packages, often duplicating effort and producing incompatible data formats and coordinate systems [s:003]. There was no single, community-maintained foundation package that provided commonly needed functionality—such as celestial coordinate transformations, physical units, FITS file handling, and tabular data structures—in a shared, well-tested, and documented Python library [s:003]. The sheer scale of modern surveys and the international nature of the collaboration meant that ad-hoc, locally maintained tools could not keep pace, and the lack of shared infrastructure created barriers to reproducible, interoperable science [s:003][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was not any single algorithm but the absence of a governance model and shared infrastructure capable of sustaining a large-scale, multi-institution software project [s:004]. Many Python projects adopt a "Benevolent Dictator For Life" model, but Astropy's scale—hundreds of contributors with diverse scientific interests—made that approach unworkable [s:004]. Without a formal mechanism for proposing, debating, and accepting major changes, development risked becoming chaotic or stalled by unresolved disagreements [s:004][s:005]. Additionally, the boundary between re-using existing general-purpose libraries and building astronomy-specific functionality was ambiguous: sometimes general tools sufficed, but other times they lacked the domain-specific features (e.g., unit-aware coordinate frames, WCS-aware plotting) that astronomers needed, forcing each group to build solutions in isolation [s:006].

## 3. What Solution Worked

The Astropy Project addressed these bottlenecks through three interlocking strategies [s:003][s:004]. First, it established a coordination committee (expanded from three to four members starting in 2016) to guide the project's direction and resolve disagreements [s:004]. Second, it introduced the Astropy Proposal for Enhancement (APE) process, modeled after Python Enhancement Proposals, where anyone can propose changes via pull requests, the community debates them openly, and accepted APEs become the basis for implementation [s:005]. Third, the core `astropy` package was built as a modular foundation with subpackages for coordinates, units, tables, image handling (`nddata`), modeling, visualization, cosmology, and statistics, each designed with clean interfaces that affiliated packages can extend [s:007][s:009][s:010][s:011][s:014]. A package template and shared infrastructure (testing, documentation, CI) were also provided to lower the barrier for affiliated packages [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Governance via coordination committee:** Astropy replaced the BDFL model with a coordination committee, enabling distributed leadership suited to a large, multi-institution collaboration [s:004].
2. **Formal proposal process (APEs):** Major design decisions are proposed, debated, and refined through open pull requests before implementation, ensuring community consensus and preventing wasted effort [s:005].
3. **Modular core package design:** The `astropy` core provides subpackages for coordinates (with independent representation and frame concepts), units, tables (with grouping and aggregation), `nddata` (abstract interface for gridded data), modeling (decoupled models and fitters), visualization (WCS-aware plotting), cosmology, and statistics [s:007][s:009][s:010][s:011][s:012][s:013][s:014].
4. **Encouraging re-use, building when necessary:** The project encourages re-use of existing libraries but builds domain-specific functionality (e.g., `astropy.units`, `astropy.table`) when the wider ecosystem lacks what astronomers need [s:006].
5. **Affiliated package ecosystem and template:** A package template simplifies setup, testing, and documentation for affiliated packages, and the project maintains infrastructure packages that support the broader ecosystem [s:015][s:016].

## 5. Concrete Walkthrough / Core Equation

The paper describes the normalization transformation used in `astropy.visualization`: image values are mapped to the range [0, 1] using lower and upper limits (`vmin`, `vmax`) via the formula $v' = \frac{v - v_{\min}}{v_{\max} - v_{\min}}$ [s:012]. Below is a self-contained verification of this identity using a small fixed array. `[d:toy_check]`

```python
# [d:toy_check]
import numpy as np

# Original image values (e.g., a small 1-D slice of pixel data)
v = np.array([10.0, 50.0, 90.0, 30.0, 70.0])

# Define normalization limits
vmin, vmax = 10.0, 90.0

# Apply the normalization formula from [s:012]:
#   v' = (v - vmin) / (vmax - vmin)
v_normalized = (v - vmin) / (vmax - vmin)

# Verify: vmin maps to 0, vmax maps to 1
assert np.isclose(v_normalized[0], 0.0), "vmin should map to 0"
assert np.isclose(v_normalized[2], 1.0), "vmax should map to 1"

# Verify midpoint maps to 0.5
assert np.isclose(v_normalized[1], 0.5), "midpoint should map to 0.5"

# Verify all values are in [0, 1]
assert np.all((v_normalized >= 0.0) & (v_normalized <= 1.0)), "all values in [0,1]"

# Verify linearity: v_normalized[3] should be (30-10)/(90-10) = 0.25
assert np.isclose(v_normalized[3], 0.25), "linear interpolation check"

print("All assertions passed. Normalization identity verified.")
```

## 6. Verification & Where It Breaks

The paper itself serves as the primary verification artifact: the full paper, including the code to produce its figures, is available in a GitHub repository [s:004]. The `astropy` core package is tested through a shared testing framework provided by the package template, and affiliated packages must meet the testing and documentation standards of the Astropy Project to be recognized [s:015][s:016]. The coordinate subpackage relies on the ERFA C library (based on the SOFA effort) for critical transformation machinery, grounding its correctness in established fundamental astronomy standards [s:007]. However, the approach has limits: the modeling framework's WCS specification "lacks the flexibility to represent arbitrary distortions and does not meet the needs of many types of current instrumentation" [s:011], indicating that even a well-designed core package must evolve as instrumentation grows more complex. The project's reliance on community consensus through APEs means that contentious or rapidly evolving areas may see slower progress than a centralized authority could achieve [s:004][s:005].
