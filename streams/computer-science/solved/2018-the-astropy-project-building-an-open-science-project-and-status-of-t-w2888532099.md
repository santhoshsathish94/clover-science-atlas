---
schema_version: '2.1'
id: W2888532099
kind: solved_problem
title: 'The Astropy Project: Building an Open-science Project and Status of the v2.0
  Core Package *'
year: 2018
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: ece27c7caf26b1d0e1ca070db3b1b09bf21754d087330a05f2ef443149b4b552
one_sentence_insight: Astropy unified fragmented astronomical software into a single
  community-coordinated open-source Python foundation with a scalable governance model
  that prevents splintering.
the_trick: Astropy replaced the Benevolent Dictator For Life model with a coordination
  committee and a formalized proposal process (APE), modeled after Python Enhancement
  Proposals, so that large-scale design decisions are debated openly via pull requests
  before implementation begins. This turned a potential governance bottleneck into
  a scalable consensus mechanism that could absorb hundreds of contributors from dozens
  of institutions without stalling or forking.
counterfactual: Without the coordination committee and APE process, a project spanning
  coordinates, units, tables, cosmology, statistics, and visualization across hundreds
  of contributors would have stalled under ad-hoc decision-making or splintered into
  incompatible forks, leaving the community without a single interoperable foundation
  package.
enabling_conditions:
- Python as the common implementation language with an existing open-source ecosystem
- GitHub-based open pull-request workflow enabling transparent debate before implementation
- Coordination committee (expanded to four members in 2016) to distribute governance
  workload
- APE process modeled on PEPs to formalize and document major design decisions
- Package template infrastructure lowering the barrier for affiliated packages to
  meet quality standards
- Reliance on authoritative external standards (ERFA C library for coordinate transformations)
  where available
problem_structure:
  objects: Astronomical software capabilities — coordinate frames and transformations,
    physical units, tabular data containers, multi-dimensional image data, cosmological
    distance calculators, statistical tools, and visualization utilities — each previously
    implemented in isolated, incompatible packages.
  unknown: A unified architecture and governance model that allows hundreds of distributed
    contributors to coherently build, extend, and maintain a shared software foundation
    without fragmentation.
  constraints: No single leader can manage the full scope; decisions must scale across
    many contributors with competing interests; general-purpose Python ecosystem lacks
    astronomy-specific functionality (e.g., units, tables) requiring from-scratch
    development; WCS specification has known inflexibility for arbitrary distortions.
  objective: Deliver a single interoperable core package (astropy v2.0) spanning all
    foundational subpackages while maintaining a governance and infrastructure ecosystem
    that enables community extension without forking.
  regime: Large-scale distributed open-source collaboration spanning dozens of institutions
    and hundreds of contributors, operating in the regime where governance overhead
    and interoperability demands dominate over any single algorithmic bottleneck.
  invariants: The core package must remain a single interoperable foundation; affiliated
    packages must meet Astropy testing and documentation standards; coordinate transformations
    must remain grounded in authoritative standards (ERFA/SOFA); models and fitters
    must remain architecturally independent for extensibility.
failed_attempts:
- approach: Benevolent Dictator For Life (BDFL) governance model
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Astropy explicitly rejected the BDFL model because the project is
    a large-scale collaboration between many contributors with many interests, and
    the sheer amount of work needed to get done exceeded what any single leader could
    manage, making the model structurally unable to scale.
  span: s:004
- approach: Ad-hoc decision-making without a formal proposal mechanism
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Without a formal mechanism for proposing and debating major changes
    — such as adopting a new file format or a new organization-wide policy — decisions
    would have been made ad hoc, creating friction and inconsistency across the contributor
    base.
  span: s:005
- approach: Reliance solely on existing general-purpose Python ecosystem packages
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Some apparently general functionality simply did not exist in the
    wider Python ecosystem to meet the community's needs — for example, astropy.units
    and astropy.table had to be developed wholly from scratch using the developer
    resources available within the community, because no adequate general-purpose
    alternatives existed.
  span: s:006
operator_interface:
  requires:
  - A domain with N independent contributors whose combined workload exceeds any single
    coordinator's capacity
  - A shared functional substrate (coordinates, units, containers, etc.) that multiple
    downstream projects can depend on
  - A formalized, open proposal mechanism (written rationale + interface spec) for
    debating major design changes before implementation
  - An external authoritative standard or library available for at least some foundational
    sub-problems (e.g., a C library for core transforms)
  produces:
  - A single interoperable foundation package with versioned subpackages serving as
    a shared dependency for downstream projects
  - A governance layer (coordination committee + open proposal process) that scales
    decision-making without a single point of failure
  - Reusable infrastructure templates (packaging, testing, documentation) that lower
    the barrier for affiliated extensions to meet quality standards
  conflicts_with:
  - When contributor engagement drops, the open-consensus proposal process slows to
    a stall (no BDFL fallback exists)
  - When the domain's data model has known specification gaps (e.g., WCS lacking flexibility
    for arbitrary distortions), the foundation package inherits and cannot resolve
    those gaps internally
  - When the external ecosystem already provides adequate general-purpose functionality,
    the overhead of building a parallel community-maintained foundation is wasteful
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace N fragmented, mutually incompatible independent toolchains
    with a single shared foundation package plus a formalized open-governance layer
    (coordination committee + written-proposal debate process), reducing the problem
    of large-scale distributed software coordination to a consensus mechanism that
    scales without a single decision-maker.

    '
  before_state: 'N independent contributors or teams each build their own solution
    to overlapping sub-problems (coordinate handling, unit management, data containers,
    etc.) within a single domain, with no shared interfaces, no agreed-upon data formats,
    and duplicated effort across the ecosystem.

    '
  obstacle: 'The sheer scale and diversity of contributors exceeds the capacity of
    any single leader (BDFL model fails), and no formal mechanism exists to debate
    and ratify major design decisions, so ad-hoc choices create friction, inconsistency,
    and splintering into incompatible forks.

    '
  transformation: '(1) Identify the set of commonly needed foundational sub-problems
    and build a single core package with modular subpackages for each. (2) Replace
    single-leader governance with a coordination committee. (3) Introduce a formalized
    open proposal process (written rationale, implementation plan, interface spec)
    debated publicly before implementation begins. (4) Provide reusable infrastructure
    templates so downstream projects can meet quality standards without rebuilding
    tooling. (5) Encourage re-use of external code where adequate, but build from
    scratch where the external ecosystem falls short.

    '
  invariant_exploited: 'The compositional structure of the domain: foundational sub-problems
    (units, coordinates, containers) are largely orthogonal and can be factored into
    independent subpackages that compose cleanly, allowing a shared foundation to
    serve diverse downstream consumers without coupling them to each other''s domain-specific
    logic.

    '
  cost_paid: 'Governance overhead: every major design decision requires a written
    proposal and open debate cycle, which is slower than unilateral decision-making.
    The coordination committee must be expanded (from 3 to 4 members) to handle workload.
    The project must maintain both the core package and infrastructure templates,
    increasing maintenance surface area.

    '
  preconditions:
  - At least N >= 2 independent contributors or teams with overlapping but non-identical
    needs in a shared domain
  - A common programming language or interface standard enabling interoperation
  - A version-control platform supporting open pull-request-based debate (e.g., GitHub)
  - At least some foundational sub-problems for which no adequate external solution
    exists, justifying community-built infrastructure
  failure_modes:
  - Contributor engagement drops below the threshold needed for open proposal debate,
    stalling governance with no fallback to unilateral authority
  - The domain's underlying specification has known gaps (e.g., a data model that
    cannot represent certain cases), which the foundation package inherits but cannot
    resolve
  - The external ecosystem later provides adequate general-purpose replacements, making
    the community-maintained foundation redundant and fragmenting effort again
sources:
- id: W2888532099
  title: 'The Astropy Project: Building an Open-science Project and Status of the
    v2.0 Core Package *'
  url: https://doi.org/10.3847/1538-3881/aabc4f
solves:
- P-the-astropy-project-building-an-open-science-project-and
uses:
- open-consensus-proposal-process
- shared-foundation-subpackage-architecture
- infrastructure-template-for-downstream-projects
breaks_obstacle:
- fragmented-duplicated-effort-across-independent-tools
- single-leader-governance-bottleneck-at-scale
- missing-general-purpose-functionality-in-external-ecosystem
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e6e6a188e132
  domain_engineer:
    role: eng-01
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 65.49
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The Astropy Project solved the fragmentation of astronomical software by building a single, community-coordinated, open-source Python core package — `astropy` — that serves as a shared foundation for coordinates, units, tables, data containers, cosmology, and visualization, while simultaneously creating a governance and infrastructure ecosystem (affiliated packages, APEs, package templates) that lets the broader community extend it without forking. [s:003] [s:004] [s:005]

- **The Trick:** Rather than adopting a "Benevolent Dictator For Life" model, Astropy opted for a coordination committee and a formalized proposal process called "Astropy Proposal for Enhancement" (APE), modeled after Python Enhancement Proposals (PEPs), so that large-scale design decisions are debated openly via pull requests before implementation begins — turning a potential governance bottleneck into a scalable consensus mechanism. [s:004] [s:005]

- **Counterfactual:** Without this coordinated committee-plus-APE structure, a project of this scale — spanning coordinates, units, tables, cosmology, statistics, and visualization across hundreds of contributors from dozens of institutions — would have stalled under ad-hoc decision-making or splintered into incompatible forks, leaving the community without a single interoperable foundation package. [s:003] [s:004] [s:006]

## 1. What Was the Problem?

Modern astronomical research relies heavily on software, and the field has long supported the development of tools for astronomical tasks, but these tools were scattered across many independent efforts with no shared foundation. [s:003] The Astropy Project was created to support and foster the development of open-source, openly developed Python packages that provide commonly needed functionality to the astronomical community. [s:003] The key element is the core package `astropy`, which serves as the foundation for more specialized projects and packages. [s:003] Without such a foundation, every new survey, instrument, or analysis pipeline risked reinventing basic capabilities — coordinate transformations, unit handling, table I/O, cosmological distance calculations — leading to duplicated effort, incompatible data formats, and a lack of interoperability across the ecosystem. [s:003] [s:006] The problem was not merely technical but organizational: how do you coordinate hundreds of contributors, many with competing interests, into a coherent, maintainable software project? [s:004]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The real bottleneck was not any single algorithm but the absence of a governance model and shared infrastructure capable of scaling to a large, distributed collaboration. [s:004] Many Python projects adopt a "Benevolent Dictator For Life" (BDFL) model, but Astropy explicitly rejected this because the project is a large-scale collaboration between many contributors with many interests, and the sheer amount of work needed to get done exceeded what any single leader could manage. [s:004] Without a formal mechanism for proposing and debating major changes — such as adopting a new file format or a new organization-wide policy — decisions would have been made ad hoc, creating friction and inconsistency. [s:005] Additionally, the boundaries of when to re-use existing general-purpose code versus when to build astronomy-specific functionality were often ambiguous, and some apparently general functionality simply did not exist in the wider Python ecosystem to meet the community's needs — for example, `astropy.units` and `astropy.table` had to be developed wholly from scratch using the developer resources available within the community. [s:006]

## 3. What Solution Worked

The solution was a layered architecture combining a rich core package with a governance framework and reusable infrastructure. [s:003] The core `astropy` package provides subpackages for coordinates (with support for celestial and Earth-location frames, proper motion, and velocity transformations), units, data containers (`nddata` for arbitrary-dimensional gridded data, `Table` for grouped and aggregated tabular data), modeling (with independent models and fitters), visualization (including WCS-aware plotting and image stretching), cosmology, and statistics. [s:007] [s:008] [s:009] [s:010] [s:011] [s:012] [s:013] [s:014] Governance is handled by a coordination committee (expanded from three to four members starting in 2016) and the APE process, where proposals are discussed openly via GitHub pull requests before implementation. [s:004] [s:005] Infrastructure packages — including a package template for setting up packaging, testing, and documentation — are maintained to assist affiliated packages and astropy-dependent projects. [s:015] The project explicitly encourages re-use of existing code where possible, while developing new functionality when the wider ecosystem falls short. [s:006]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Coordination committee replaces BDFL:** Astropy opted for a coordination committee rather than a single leader, because the project's scale and diversity of interests made a BDFL model unworkable; the committee was expanded from three to four members starting in 2016 to handle the workload. [s:004]

2. **APE process formalizes major decisions:** The "Astropy Proposal for Enhancement" (APE) mechanism, modeled after Python Enhancement Proposals, requires authors to describe proposed changes in detail — rationale, implementation plan, and interface — and these are debated openly via GitHub pull requests before any work is invested, ensuring community consensus. [s:005]

3. **Core package provides foundational subpackages:** The `astropy` core delivers coordinates (relying on the ERFA C library and `astropy.units`), `nddata` containers with abstract interfaces for subclassing, `Table` objects with grouping and aggregation, a modeling framework where models and fitters are independent, visualization with WCS-aware axes, cosmology classes, and statistics tools. [s:007] [s:009] [s:010] [s:011] [s:012] [s:013] [s:014]

4. **Re-use over reinvention, with deliberate exceptions:** The project encourages re-use of existing code, but when general-purpose tools lack astronomy-specific capabilities (e.g., `astropy.convolution` evolving from a simple wrapper, or `astropy.units` built from scratch), functionality is developed within the community. [s:006]

5. **Infrastructure packages lower the barrier for affiliated packages:** A package template (`astropy/package-template`) provides ready-to-go packaging, testing, and Sphinx documentation infrastructure, so new affiliated packages can meet Astropy's quality standards without building tooling from zero. [s:015]

6. **Affiliated packages extend the ecosystem:** Projects like `specutils` (spectroscopy), LSST software integration, and HEALPIX projection support are maintained as affiliated packages that meet Astropy's testing and documentation standards, extending the core without bloating it. [s:016]

## 5. Concrete Walkthrough / Core Equation

The `astropy.nddata` subpackage provides a normalization transformation that maps image values to the range [0, 1] using lower and upper limits (`vmin`, `vmax`) via the formula: `y = (x - vmin) / (vmax - vmin)`, where `x` represents the values in the original image. [s:012] This is a fundamental operation for preparing astronomical images for visualization. [d:toy_check] Below is a deterministic check verifying this normalization identity on a small fixed array:

```python
# [d:toy_check]
import numpy as np

# Fixed 1-D array of pixel values (simulating a small image strip)
x = np.array([10.0, 50.0, 90.0, 30.0, 70.0])

# Define normalization limits
vmin = 10.0
vmax = 90.0

# Apply the normalization formula from astropy.visualization
y = (x - vmin) / (vmax - vmin)

# Verify: vmin maps to 0, vmax maps to 1
assert y[0] == 0.0, "vmin should map to 0"
assert y[2] == 1.0, "vmax should map to 1"

# Verify midpoint maps to 0.5
assert y[1] == 0.5, "Midpoint should map to 0.5"

# Verify all values are in [0, 1]
assert np.all((y >= 0.0) & (y <= 1.0)), "All normalized values in [0,1]"

# Verify linearity: y should be a linear rescaling
expected = np.array([0.0, 0.5, 1.0, 0.25, 0.75])
assert np.allclose(y, expected), "Normalization matches expected linear map"
```

This confirms the exact algebraic identity described in the paper for image normalization. [s:012] [d:toy_check]

## 6. Verification & Where It Breaks

The Astropy Project's design choices are verified by the breadth and maturity of its v2.0 core package, which spans coordinates, units, tables, data containers, modeling, visualization, cosmology, and statistics — all released as a single interoperable foundation. [s:003] [s:007] [s:009] [s:010] [s:011] [s:014] The coordinate subpackage's reliance on the ERFA C library (based on the Standards Of Fundamental Astronomy effort) ensures that critical transformation machinery is grounded in authoritative standards rather than reimplemented ad hoc. [s:007] The modeling framework's separation of models and fitters — where a model can be fit with different fitters and new fitters can be added without changing existing models — demonstrates a clean architectural boundary that supports extensibility. [s:011] However, the project acknowledges that the WCS specification lacks the flexibility to represent arbitrary distortions and does not meet the needs of many types of current instrumentation, indicating a known limitation in the data model. [s:011] The governance model, while scalable, depends on sustained community participation in the open APE discussion process; if contributor engagement drops, consensus-building could slow. [s:005] The project's future directions include launching a "Learn Astropy" resource to lower the entry barrier for new users, acknowledging that the existing documentation, while comprehensive, is not the proper point of entry for learners. [s:016]
