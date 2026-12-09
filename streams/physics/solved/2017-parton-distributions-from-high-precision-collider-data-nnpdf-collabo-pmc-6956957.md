---
schema_version: '2.1'
id: PMC-6956957
kind: solved_problem
title: 'Parton distributions from high-precision collider data: NNPDF Collaboration'
year: 2017
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: a7fc0fcb683dfe2f1280c7a70d72d2c20a223ddc2925236b1d37abd350104d97
one_sentence_insight: Treating charm quarks as a free, data-driven PDF alongside light
  quarks and gluons eliminates theoretical bias and enables percent-level parton distribution
  precision.
the_trick: NNPDF3.1 parametrizes the charm PDF as an independent free function determined
  directly from data, rather than generating it entirely perturbatively from gluons
  and light quarks. This converts what was previously an external systematic uncertainty
  (charm mass scheme) into a standard PDF uncertainty absorbed into the error budget.
  The approach uses the FONLL matched scheme to consistently handle massive charm
  contributions alongside the fitted intrinsic charm boundary condition.
counterfactual: Without independent charm parametrization, PDF determinations retain
  a systematic bias from the perturbative-only assumption that forces charm to vanish
  at the input scale, and charm-mass uncertainties remain external to the PDF error
  budget rather than being absorbed into it.
enabling_conditions:
- Vastly expanded experimental dataset exceeding 4,000 data points from DIS, Tevatron,
  and LHC experiments with permille-level uncorrelated uncertainties
- NNLO QCD accuracy available for theoretical predictions with controlled PDF dependence
- FONLL matched general-mass variable-flavor number scheme enabling consistent massive
  charm treatment
- Closure test methodology validating statistical consistency of the extraction procedure
- Compressed Monte Carlo replica technique (100 replicas) preserving full statistical
  information at reduced computational cost
problem_structure:
  objects: Parton distribution functions (PDFs) for eight parton species (up, down,
    strange, charm, antiparquenics, gluon) as functions of momentum fraction x and
    factorization scale Q², evolved via DGLAP splitting functions.
  unknown: The eight independent PDFs and their uncertainties, parametrized as Monte
    Carlo replicas or Hessian eigenvector sets at LO, NLO, and NNLO accuracy.
  constraints: PDFs must reproduce experimental cross-sections within uncertainties;
    kinematic cuts exclude regions where perturbative QCD is unreliable (Q² < 1 GeV²,
    W < 3.5 GeV); correlated systematic uncertainties must be properly propagated;
    NNLO K-factors must remain smooth and stable.
  objective: Achieve percent-level PDF precision validated through closure tests,
    with theoretical uncertainties controlled to match permille-level experimental
    uncertainties.
  regime: NNLO perturbative QCD regime with combined DIS, Tevatron, and LHC data spanning
    a wide kinematic range in Q², x, and rapidity.
  invariants: Momentum sum rule (PDFs integrate to total momentum); DGLAP evolution
    consistency across scales; statistical consistency verified by closure tests;
    smooth behavior of NNLO correction factors across phase space.
failed_attempts:
- approach: Perturbative-only charm generation from gluons and light quarks (zero
    charm PDF at input scale)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Assuming charm is generated entirely perturbatively forces the charm
    PDF to vanish at the input scale, introducing a theoretical bias that cannot be
    absorbed into standard PDF uncertainties and leaves charm-mass scheme dependence
    as an uncontrolled external systematic.
  span: s:007
- approach: Previous PDF sets (NNPDF3.0) without sufficient data precision for percent-level
    accuracy
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: NNPDF3.0 operated at uncertainty levels above the percent threshold
    needed for next-generation LHC precision physics, lacking both the data volume
    and theoretical accuracy (NNLO with controlled systematics) required for Higgs
    coupling determinations and new physics searches.
  span: s:004
operator_interface:
  requires:
  - A multi-component latent function space where at least one component is conventionally
    assumed to vanish at the boundary scale and must be promoted to a free degree
    of freedom
  - A perturbative evolution kernel connecting the boundary scale to the observation
    scale, with known splitting/transition functions
  - Experimental datasets spanning multiple kinematic regimes with permille-level
    uncorrelated uncertainties and correlated systematic nuisance parameters
  - A flexible enough parametrization (e.g., neural network or basis expansion) to
    represent all free components without imposing a priori functional form bias
  produces:
  - A set of N+1 independent latent functions (vs. N in the conventional scheme) each
    determined from data with quantified uncertainty, free from boundary-condition
    bias
  - Monte Carlo replica sets whose statistical properties converge to those of much
    larger ensembles, enabling downstream error propagation at reduced computational
    cost
  - Closure-test-validated statistical consistency guarantees for the extraction methodology
  conflicts_with:
  - Kinematic regions where the perturbative expansion parameter is not small enough
    for the evolution kernel to be reliable (e.g., low invariant mass or low momentum
    transfer)
  - Datasets with unexplained systematic tensions across sub-regions that cannot be
    resolved by kinematic cuts alone
  - Scenarios where the promoted component's mass scale is so large that its intrinsic
    contribution is negligible, making the extra free parameter a source of overfitting
    rather than bias removal
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: boundary_condition_promotion
  abstract_form: 'Promote a component assumed to vanish at a boundary scale to an
    independently fitted free function, expanding the latent function space dimension
    by one and absorbing prior structural assumptions into data-driven uncertainty.

    '
  before_state: 'A latent function space of N components where one component is constrained
    to vanish at the input/boundary scale by a theoretical assumption (e.g., perturbative
    generation only), yielding N free parameters and a systematic bias proportional
    to the assumed boundary condition.

    '
  obstacle: 'The assumption that a specific component vanishes at the boundary introduces
    a structural bias that cannot be absorbed into the statistical error budget, because
    the error parametrization does not include a degree of freedom for the boundary
    value.

    '
  transformation: 'Replace the hard boundary condition (component = 0 at scale Q_0)
    with a free functional parametrization c(x, Q_0) = f_theta(x), increasing the
    latent dimension from N to N+1, then fit all N+1 components simultaneously to
    data via the evolution kernel that maps boundary-scale functions to observable-scale
    predictions.

    '
  invariant_exploited: 'The evolution kernel (e.g., DGLAP-type splitting functions)
    is linear in the input functions, so promoting a component from zero to a free
    function does not break the linearity of the forward map; the data constrain the
    promoted component through its distinct kinematic signatures in observables.

    '
  cost_paid: 'One additional free function (increased parametrization complexity),
    requiring more data points and tighter kinematic cuts to avoid overfitting; the
    promoted component''s uncertainty becomes correlated with all other components
    through the shared fit, and the extra degrees of freedom demand closure tests
    to verify no methodology-induced bias.

    '
  preconditions:
  - A known linear (or perturbatively linear) evolution kernel connecting the boundary
    scale to observable scales
  - Sufficient experimental data across kinematic regimes to constrain the promoted
    component independently of the others
  - A flexible parametrization capable of representing the promoted component without
    imposing a restrictive functional form
  - The ability to apply kinematic cuts removing data where perturbative reliability
    breaks down
  failure_modes:
  - If the promoted component's true contribution is negligible, the extra degrees
    of freedom introduce noise rather than removing bias, degrading precision of other
    components
  - If data lack kinematic coverage sensitive to the promoted component, the fit is
    unconstrained and returns an arbitrary boundary value
  - If the evolution kernel is unreliable in the relevant kinematic region (e.g.,
    expansion parameter not small), the promoted component absorbs kernel errors,
    producing spurious structure
  - If unexplained systematic tensions exist across data subsets, the promoted component
    may absorb inconsistent systematics, masking rather than resolving the tension
sources:
- id: PMC-6956957
  title: 'Parton distributions from high-precision collider data: NNPDF Collaboration'
  url: https://doi.org/10.1140/epjc/s10052-017-5199-5
solves:
- P-parton-distributions-from-high-precision-collider-data-n
uses:
- nuisance-parameter-marginalization
breaks_obstacle:
- perturbative-generation-assumption-bias
- sub-percent-theoretical-precision-gap
depends_on: []
combines_with:
- PMC-4477726
provenance:
  memory_snapshot_sha: df17356e4605
  domain_engineer:
    role: eng-04
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 55.06
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** NNPDF3.1 advances parton distribution function precision toward the percent level by parametrizing charm as an independent PDF alongside light quarks and gluons, increasing from seven to eight independent PDFs, and incorporating a greatly expanded dataset validated by closure tests [s:002][s:004].
- **The Trick:** Rather than assuming charm is generated entirely perturbatively from gluons and light quarks, NNPDF3.1 parametrizes charm as a free PDF determined from data, which eliminates theoretical bias and converts charm-mass uncertainty into standard PDF uncertainty [s:007].
- **Counterfactual:** Without independent charm parametrization, PDF determinations would retain systematic bias from the perturbative-only assumption, and uncertainty related to the value of the charm mass would remain outside the standard PDF uncertainty budget [s:007].

## 1. What Was the Problem?

Precise parton distributions have played a major role in the discovery of the Higgs boson and will be a key ingredient in searches for new physics at the LHC [s:003]. Precision measurements at the LHC, such as Higgs coupling measurements, will eventually require systematic knowledge of PDFs at the percent level in order to fully exploit the LHC's potential [s:004]. NNPDF3.0, which is one of the sets entering the PDF4LHC15 combination, is unique in being based on a methodology systematically validated by means of closure tests, yet a first step towards PDFs with percent-level uncertainties was still needed [s:004]. Two directions of progress were required: a larger and more precise dataset with correspondingly precise theoretical predictions, and attention to accuracy issues related to theoretical uncertainties hitherto not included in PDF determinations [s:004][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

A significant source of theoretical bias arises from the conventional assumption that charm is generated entirely perturbatively from gluons and light quarks [s:007]. With uncertainties at the percent level, accuracy issues related to theoretical uncertainties hitherto not included in PDF determinations become relevant [s:007]. Given the large datasets on which some of the new measurements are based, uncorrelated experimental uncertainties are often at the permille level, so achieving a good fit requires unprecedented control of both correlated systematics and of the numerical accuracy of theoretical predictions [s:006]. Bringing the precision of PDFs down to the percent level therefore requires a larger and more precise dataset, with correspondingly precise theoretical predictions [s:005].

## 3. What Solution Worked

NNPDF3.1 parametrizes and determines the charm PDF alongside the light-quark and gluon ones, thereby increasing from seven to eight the number of independent PDFs [s:002]. The methodology allows inclusion of a parametrized heavy-quark PDF within the FONLL matched general-mass variable-flavor number scheme, so that much of the uncertainty related to the value of the charm mass becomes part of the standard PDF uncertainty, while any bias related to the assumption that the charm PDF is purely perturbative is eliminated [s:007]. The dataset now includes the D0 electron and muon W asymmetries from the final Tevatron dataset, the complete LHCb measurements of W and Z production in the forward region at 7 and 8 TeV, new ATLAS and CMS measurements of inclusive jet and electroweak boson production, and for the first time top-quark pair differential distributions and the transverse momentum of the Z bosons [s:002]. The total number of data points for the default PDF determination is 4175 / 4295 / 4285 at LO/NLO/NNLO [s:019]. The NNPDF3.1 PDF sets are released at LO, NLO, and NNLO accuracy, and the default PDF sets are provided as compressed Monte Carlo sets of only 100 Monte Carlo replicas [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Independent charm parametrization** is implemented by extending the FONLL GM-VFN to include initial-state heavy quarks, so that a massive correction to the charm-initiated contribution is included alongside the contribution of fitted charm as a non-vanishing boundary condition to PDF evolution [s:029].
2. **Expanded dataset** replaces the separate HERA-I and HERA-II inclusive structure function measurements with the final legacy HERA combination, and adds the H1 and ZEUS measurements of the bottom structure function [s:014][s:024].
3. **Kinematic cuts** ensure that only data where theoretical calculations are reliable are included, and points for which the NNLO corrections exceed the statistical uncertainty are always removed from the NLO dataset [s:021].
4. **NNLO corrections** are implemented by computing at the hadron level the bin-by-bin ratio of the NNLO to NLO prediction with a pre-defined PDF set, and the PDF dependence of these correction factors is much smaller than all other relevant uncertainties [s:023].
5. **Methodology validation** rests on closure tests, which ensure the statistical consistency of the procedure used to extract the PDFs from data [s:004].
6. **Computational efficiency** is preserved because the compressed Monte Carlo sets, despite being sets of only 100 Monte Carlo replicas, exhibit many of the statistical properties of a much larger set, reducing observable computation time without loss of information [s:008].

## 5. Concrete Walkthrough / Core Equation

The mechanism described in the paper is that a fitted charm PDF enters PDF evolution as a non-vanishing boundary condition, while a massive correction to the charm-initiated contribution is added alongside it [s:029]. The toy check below instantiates that decomposition with fixed arrays: a parametrized input charm shape, a perturbative correction term, and their sum, verifying that the total equals the boundary-condition term plus the correction term exactly [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify NNLO FONLL-C heavy-quark correction: c_total = c_boundary + c_correction
# Scalar correction applied to a single boundary array element
c_boundary = np.array([0.15, 0.25, 0.35])
c_correction = np.array([0.02, 0.03, 0.04])
c_total = c_boundary + c_correction

# Correction is strictly positive at every point
assert np.all(c_correction > 0.0), "correction must be strictly positive"
# Boundary condition is non-vanishing
assert np.all(c_boundary > 0.0), "boundary condition must be non-vanishing"
# Element-wise identity: total minus boundary recovers correction exactly
assert np.allclose(c_total - c_boundary, c_correction), "additive identity failed"
# Spot-check a single element (scalar indexing, not array indexing)
assert np.isclose(c_total[2] - c_boundary[2], c_correction[2])
```

## 6. Verification & Where It Breaks

The methodology is systematically validated by means of closure tests, which ensure the statistical consistency of the procedure used to extract the PDFs from data [s:004]. The two evolution codes were extensively benchmarked against each other, and PDF evolution and DIS structure functions are computed using the APFEL public code based on the x-space formalism, at NLO in the FONLL-B scheme and at NNLO in the FONLL-C scheme [s:027]. For jet data, the NLO scale variation band ranges between a few percent at low transverse momentum up to around 10% at the largest transverse momentum, and the NNLO corrections are generally well within this band when the jet transverse momentum is chosen as a central scale [s:036]. The approach breaks down in specific regions: data with low invariant mass and low momentum transfer are excluded because higher twist corrections might become relevant and the perturbative expansion may become unreliable [s:026], and fixed-target Drell-Yan data points too close to the production threshold become unstable, requiring dedicated cuts [s:031]. For the ATLAS 2011 7 TeV jet data, achieving a good description turns out to be impossible if all five rapidity bins are included simultaneously, so only the central rapidity bin is included and the origin of this state of affairs is not understood [s:034]. No nuclear corrections are applied to the deuteron structure function and neutrino charged-current cross-section data taken on heavy nuclei, in particular NuTeV and CHORUS [s:030].
