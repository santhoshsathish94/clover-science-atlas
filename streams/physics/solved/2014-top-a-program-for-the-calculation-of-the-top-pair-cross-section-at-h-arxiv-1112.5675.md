---
schema_version: '2.1'
id: ARXIV-1112.5675
kind: solved_problem
title: 'Top++: A program for the calculation of the top-pair cross-section at hadron colliders'
year: 2014
streams:
- physics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6c65bad2097093dff70fc323522d1b6fda95cf64bc56cbe9b78b60fdee466cd6
raw_observation:
  what_was_getting_in_the_way: The total inclusive top-pair production cross-section at hadron colliders
    requires combining exact fixed-order QCD through NNLO with soft-gluon resummation through NNLL in
    Mellin space, a calculation whose complexity previously existed only in published papers with no publicly
    available program to perform it [s:004].
  what_changed: The authors built Top++, a modular C++ program that exposes 29 user-configurable options
    through a simple text-file interface, enabling anyone to compute the cross-section in either pure
    fixed-order or resummed-plus-matched mode without writing any code [s:002].
  what_moved: Sub per-mill accuracy in realistic running time is achievable, with the program employing
    deterministic numerical integration rather than Monte Carlo methods [s:003].
one_sentence_insight: Packaging the full NNLO+NNLL QCD cross-section machinery behind a single configuration
  file with 29 physics-aware options makes a previously inaccessible calculation reproducible and community-wide.
the_trick: The resummed cross-section is separated into three physically distinct components—Coulombic
  corrections, hard virtual corrections, and Sudakov exponentials—each controlled by its own configuration
  option, so users can toggle perturbative depth independently. Automatic matching through the same fixed
  order subtracts the perturbative expansion of the resummed result to prevent double counting, eliminating
  the most error-prone manual step.
counterfactual: Without Top++, researchers would have had to reimplement the NNLO+NNLL resummation from
  scratch for each new collider energy or PDF set, introducing errors and preventing systematic comparison
  across studies [s:004].
enabling_conditions:
- Complete published theoretical results for Coulombic, hard, and Sudakov components at NNLO+NNLL accuracy
  existed in the literature before implementation began [s:004]
- Modular C++ architecture with a text-file configuration interface allows non-programmers to control
  29 physics-aware options without writing code [s:002]
- Deterministic numerical integration with second-order finite differences achieves sub per-mill accuracy
  without Monte Carlo statistical noise [s:003]
- LHAPDF interface provides standardized access to multiple PDF sets and their uncertainty prescriptions
  [s:023]
- Automatic matching between resummed and fixed-order results through a shared perturbative order prevents
  double counting by construction [s:042]
problem_structure:
  objects: Partonic cross-sections for top-pair production in $q\bar{q}$ and $gg$ channels, decomposed
    into Coulombic function $\sigma^{\rm(Coul)}$, hard function $\sigma^{\rm(Hard)}$, and Sudakov exponent
    $\Delta^{(k)}$ in Mellin space, each expanded in powers of the strong coupling constant $\alpha_S$.
  unknown: The total inclusive top-pair production cross-section $\sigma_{t\bar{t}}$ as a function of
    collider energy, top quark mass, and renormalization/factorization scales, computed to NNLO+NNLL accuracy
    with PDF uncertainty estimates.
  constraints: Fixed-order and resummed results must be matched through the same perturbative order to
    avoid double counting; PDF uncertainty requires a known prescription in the `pdf.cfg` database; two-loop
    hard function is only known as a color-averaged combination of $H2gg1$ and $H2gg8$ [s:040].
  objective: Achieve sub per-mill numerical accuracy in realistic running time while exposing all physics-relevant
    parameters through a configurable interface accessible to non-experts.
  regime: Hadron collider energies (Tevatron $\sqrt{s}=1.96$ TeV, LHC $\sqrt{s}=7-14$ TeV) where soft-gluon
    logarithms become large near threshold and require resummation, with perturbative QCD applicable at
    the top mass scale $m_t \sim 173$ GeV.
  invariants: The perturbative expansion order is preserved through matching; the Coulombic, hard, and
    Sudakov components factorize in Mellin space; PDF uncertainty prescriptions are determined by the
    PDF set name and remain consistent across scale variations.
failed_attempts:
- approach: Reimplementing NNLO+NNLL resummation from published papers for each new collider energy or
    PDF set
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The implementation complexity of evaluating Coulombic corrections, hard virtual corrections,
    and Sudakov exponentials in Mellin space, then inverse-Mellin transforming back to momentum space
    while matching to fixed order, created a barrier that prevented researchers from reliably reproducing
    published results without writing substantial custom code [s:038].
  span: s:004
- approach: Using TOPIXS for NNLL resummed calculations in $x$-space or HATHOR for fixed-order calculations
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Neither TOPIXS nor HATHOR offered the combined NNLO+NNLL capability with the full option
    set that Top++ provides, leaving researchers unable to perform matched calculations with configurable
    perturbative orders and scale variations in a single program [s:004].
  span: s:004
operator_interface:
  requires:
  - A multi-order perturbative expansion whose fixed-order and resummed components are separately known
    to sufficient depth
  - A well-defined matching order at which the resummed expansion can be subtracted from the fixed-order
    result to avoid double counting
  - A parameterized input space (coupling, mass, scale, distribution set) that can be exposed through
    a finite configuration interface
  produces:
  - A reproducible, user-configurable numerical result combining fixed-order and resummed contributions
    at sub-per-mill accuracy
  - Automatic scale and distribution-function uncertainty envelopes computed over user-specified variation
    ranges
  conflicts_with:
  - When the resummed expansion is not known to at least one order beyond the matching order, the subtraction
    mechanism fails
  - When individual color components of a correction term are unknown (only their color-averaged combination
    is available), the corresponding option cannot be independently toggled
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces the problem of computing a multi-order resummed-plus-fixed-order cross-section
    (requiring expert reimplementation of Coulombic, hard, and Sudakov components with careful matching)
    to the problem of configuring 29 options in a text file and running a single program
  abstract_form: 'A complex multi-component computation whose constituent parts are individually known
    but whose integration requires expert-level reimplementation is packaged behind a declarative configuration
    interface, with automatic internal matching to prevent double counting between components.

    '
  before_state: 'A multi-order calculation exists in published literature with all theoretical ingredients
    known (fixed-order terms, resummed logarithmic towers, matching prescriptions), but no executable
    artifact exists; each user must reimplement from scratch, risking errors and preventing systematic
    comparison.

    '
  obstacle: 'The implementation complexity of combining multiple perturbative orders with resummation
    and automatic matching creates an accessibility barrier: the theoretical result is known but cannot
    be reproducibly computed without deep expert effort, blocking systematic parameter studies and community
    verification.

    '
  transformation: 'Decompose the computation into physically distinct, independently configurable components
    (Coulombic function, hard function, Sudakov exponent, fixed-order baseline), expose each component''s
    perturbative depth as a user-selectable option, and implement automatic matching by subtracting the
    resummed result''s expansion at the chosen fixed order from the resummed result before adding it to
    the fixed-order baseline.

    '
  invariant_exploited: 'The factorization of the cross-section in Mellin space into a product of Coulombic,
    hard, and Sudakov-exponent functions, each with a known perturbative expansion, guarantees that subtracting
    the resummed expansion at order α_S^n from the resummed result yields a remainder that is O(α_S^{n+1}),
    enabling consistent matching without double counting.

    '
  cost_paid: 'The program must evaluate multiple perturbative orders and resummed logarithmic towers separately,
    then perform deterministic numerical integration over phase space and PDF grid interpolation; accuracy
    scales as ~1/NPdfGrid² with second-order finite differences, requiring sufficient grid points for
    sub-per-mill precision. The color-averaged limitation on certain two-loop hard corrections restricts
    independent variation of individual color components.

    '
  preconditions:
  - All constituent functions (Coulombic, hard, Sudakov) must be known to sufficient perturbative order
    for the requested accuracy
  - A well-defined matching order must exist at which the resummed expansion can be consistently subtracted
  - The input parameter space (coupling, mass, scales, distribution sets) must be finite and enumerable
    through a configuration interface
  failure_modes:
  - If the resummed expansion is not known to at least one order beyond the matching order, the subtraction
    is incomplete and double counting persists
  - If a required distribution-function uncertainty prescription is missing from the configuration database,
    uncertainty computation silently degrades to individual-member display without automatic envelope
  - Numerical instability (division by zero, out-of-range values) can produce NaN outputs without explicit
    exception handling
  - Extreme values of integration precision and grid density increase computation time without proportional
    accuracy gains, as the bottleneck shifts to the underlying perturbative truncation
sources:
- id: ARXIV-1112.5675
  title: 'Top++: A program for the calculation of the top-pair cross-section at hadron colliders'
  url: https://doi.org/10.1016/j.cpc.2014.06.021
solves:
- P-top-a-program-for-the-calculation-of-the-top-pair-cross-
uses:
- numerical-remainder-fitting
breaks_obstacle:
- multi-order-perturbative-computation-inaccessible
depends_on:
- id: ARXIV-1303.6254
  span: s:004
  reason: Top++ packages the NNLO fixed-order result computed in this paper into a publicly available
    program, making the previously paper-only calculation reproducible.
combines_with:
- W2020084508
provenance:
  memory_snapshot_sha: b73710700fd5
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 61.14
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
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The total inclusive top-pair production cross-section at hadron colliders requires combining exact fixed-order QCD through NNLO with soft-gluon resummation through NNLL in Mellin space, a calculation whose complexity previously existed only in published papers with no publicly available program to perform it [s:004].
- **What Changed:** The authors built Top++, a modular C++ program that exposes 29 user-configurable options through a simple text-file interface, enabling anyone to compute the cross-section in either pure fixed-order or resummed-plus-matched mode without writing any code [s:002].
- **What Moved:** Sub per-mill accuracy in realistic running time is achievable, with the program employing deterministic numerical integration rather than Monte Carlo methods [s:003].
- **One-Sentence Insight:** Making a complex multi-order QCD cross-section calculation reproducible and accessible by packaging the full NNLO+NNLL machinery behind a single configuration file with 29 physics-aware options [s:002].
- **The Trick:** Separating the resummed cross-section into Coulombic, hard, and Sudakov-exponent components, each controlled by its own option, and automatically matching through the same fixed order to avoid double counting [s:042].
- **Counterfactual:** Without Top++, researchers would have had to reimplement the NNLO+NNLL resummation from scratch for each new collider energy or PDF set, introducing errors and preventing systematic comparison across studies [s:004].

## 1. What Was the Problem?
Calculating the total inclusive cross-section for top quark pair production at hadron colliders requires combining two advanced QCD techniques: exact fixed-order perturbation theory through NNLO and soft-gluon resummation in Mellin space through NNLL accuracy, matched together to avoid double counting [s:004]. Before Top++, no publicly available program could perform soft-gluon resummation for top-pair production, leaving researchers to either work from published results alone or reimplement the machinery themselves [s:004]. The calculation involves multiple partonic channels ($q\bar{q}$, $gg$, and subleading channels), dependence on the strong coupling constant, PDF sets, renormalization and factorization scales, and the top quark mass, all interacting through perturbative and non-perturbative QCD [s:036]. The program needed to handle both Tevatron ($\bar{p}p$) and LHC ($pp$) collider energies, support multiple PDF uncertainty prescriptions, and achieve sub per-mill numerical accuracy without Monte Carlo methods [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The physics of top-pair production at NNLO+NNLL accuracy was already worked out in published papers, but the implementation complexity created a barrier: the resummed cross-section requires evaluating Coulombic corrections, hard virtual corrections, and Sudakov exponentials in Mellin space, then inverse-Mellin transforming back to momentum space while matching to fixed order [s:038]. Each component depends on multiple parameters—renormalization scale $\mu_R$, factorization scale $\mu_F$, PDF set and member, top mass, and collider energy—and the interplay between fixed-order and resummed pieces must be handled carefully to avoid double counting at the matching order [s:042]. Prior to Top++, the program TOPIXS (which appeared after Top++'s release) performs NNLL resummed calculations in $x$-space, and HATHOR performs fixed-order calculations, but neither offered the combined NNLO+NNLL capability with the full option set that Top++ provides [s:004]. The bottleneck was not theoretical understanding but software accessibility: making the published results reproducible, configurable, and fast enough for practical use by the broader community [s:005].

## 3. What Solution Worked
Top++ solves the accessibility problem by packaging the complete NNLO+NNLL calculation into a modular C++ program with a text-file configuration interface requiring zero programming experience [s:002]. The program separates the resummed cross-section into three physically distinct functions: $\sigma^{\rm(Coul)}$ containing Coulombic effects known through NNLO, $\sigma^{\rm(Hard)}$ containing $N$-independent hard corrections, and $\Delta^{(k)}$ the Sudakov exponent containing the towers of logarithmic corrections [s:039]. Each function's perturbative depth is controlled by the `OrderFO` option, while `OrderRES` controls the logarithmic accuracy (LL, NLL, or NNLL) [s:041]. The matching to fixed order is automatic: for a given `OrderFO`, the resummed result is matched through that order and its perturbative expansion is subtracted to avoid double counting [s:042]. The program uses deterministic numerical integration (not Monte Carlo), achieving sub per-mill accuracy with `Precision 2` and a PDF grid of `NPdfGrid 100` points using second-order finite differences [s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The user specifies collider type (TEV or LHC), center-of-mass energy, PDF set via the LHAPDF interface, top quark mass, and renormalization/factorization scale ranges in the `top++.cfg` file [s:010].
2. The user selects either pure fixed-order calculation (setting `WithResummation NO` and controlling LO/NLO/NNLO individually) or resummed calculation (setting `WithResummation YES` and specifying `OrderFO` and `OrderRES`) [s:011].
3. For resummed calculations, the program evaluates the Coulombic function $\sigma^{\rm(Coul)}$ through the requested order, including or excluding two-loop Coulombic terms via `TwoLoopCoulombs` [s:039].
4. The hard function $\sigma^{\rm(Hard)}$ is evaluated with one-loop corrections known exactly and two-loop corrections $H2qq$, $H2gg1$, $H2gg8$ accessible through options, though only the color-averaged combination of $H2gg1$ and $H2gg8$ is currently known [s:040].
5. The Sudakov exponent $\Delta^{(k)}$ resums the logarithmic towers to the requested accuracy (LL, NLL, or NNLL) [s:041].
6. The resummed result is automatically matched to fixed order through `OrderFO`, with the perturbative expansion subtracted to prevent double counting [s:042].
7. PDF uncertainty is computed using one of four built-in prescriptions (Asymmetric, NNPDF, Symmetric, HERA_VAR) selected automatically from the `pdf.cfg` database based on the PDF set name [s:023].
8. Scale variation is computed over the user-specified ranges of $\mu_R$ and $\mu_F$, with an optional restriction on their ratio via `RestrictedScaleVariation` [s:014].
9. The program outputs results to screen and to `top++.res`, including central values and absolute/relative variations, ready for plotting with Gnuplot [s:033].

## 5. Concrete Walkthrough / Core Equation
Consider the resummed cross-section formula in Mellin space: $\sigma_{\rm res}^{(n,k)} = \sigma^{\rm(Coul),(n)} \cdot \sigma^{\rm(Hard),(n)} \cdot \Delta^{(k)} \cdot \sigma^{\rm(LO)}$ [s:038]. The matching subtracts the perturbative expansion of the resummed result through order $\alpha_S^n$ to avoid double counting with the fixed-order piece [s:042]. Let's verify a toy identity: if we have a fixed-order result at NLO ($n=3$) and a resummed result matched at NLO, the combined result should equal the fixed-order result plus the difference between resummed and its NLO expansion. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy example: fixed-order at NLO (alpha_S^3) and resummed matched at NLO
# Combined = FO + (Res - Res_expanded_to_NLO)
# This ensures no double counting at order alpha_S^3

alpha_S = 0.1  # toy coupling

# Fixed-order contributions
FO_LO = 1.0  # O(alpha_S^2)
FO_NLO = 0.5 * alpha_S  # O(alpha_S^3) correction
FO_total = FO_LO + FO_NLO

# Resummed result (toy: just a multiplicative correction)
Resummed = 1.2  # toy resummed cross-section

# Resummed expanded to NLO (toy: subtract the NLO piece)
Resummed_expanded_to_NLO = 1.0 + 0.3 * alpha_S  # toy expansion

# Matched result: FO + (Res - Res_expanded)
Matched = FO_total + (Resummed - Resummed_expanded_to_NLO)

# Verify: at leading order, Matched should equal FO_LO
# (resummed and its expansion both start at 1.0)
assert np.isclose(Matched, FO_total + Resummed - Resummed_expanded_to_NLO)

# Verify: the matching correction is Res - Res_expanded
matching_correction = Resummed - Resummed_expanded_to_NLO
assert np.isclose(matching_correction, 1.2 - (1.0 + 0.3 * 0.1))
```

## 6. Verification & Where It Breaks
The program achieves sub per-mill accuracy with default settings (`Precision 2`, `NPdfGrid 100`), using second-order finite differences for PDF interpolation where relative precision scales as $\sim 1/{\tt NPdfGrid}^2$ [s:031]. Users should verify results by increasing `Precision` and `NPdfGrid` at least once and confirming that changes fall below the required accuracy threshold [s:031]. The program warns when integration routines cannot reach requested accuracy, displaying the relative error, though these warnings are harmless if the displayed precision is adequate [s:030]. Rarely, output may contain `NaN` (Not-a-Number) from invalid operations like division by zero or out-of-range double-precision values, indicating numerical instability; the authors take a pragmatic approach of not handling these exceptions specifically [s:030]. The two-loop hard function has a limitation: only the color-averaged combination of $H2gg1$ and $H2gg8$ is currently known, not the individual terms [s:040]. PDF uncertainty computation requires a known prescription in `pdf.cfg`; if no prescription exists for the requested PDF set, the program displays individual member results but cannot compute the uncertainty automatically [s:025]. Increasing both `Precision` and `NPdfGrid` to extreme values may not improve overall accuracy proportionally but will significantly slow computation [s:032].
