---
schema_version: '2.1'
id: W4226083230
kind: solved_problem
title: Population of Merging Compact Binaries Inferred Using Gravitational Waves through
  GWTC-3
year: 2023
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 56dff4907fc1e382cec2aaf0434612f8b2d51da410f83c7630b55d4f05932ebb
one_sentence_insight: A joint hierarchical Bayesian analysis of all three compact-binary
  classes in GWTC-3 reveals a relative dearth of sources between roughly 2 and 5 solar
  masses without requiring a completely empty mass gap.
the_trick: A POWER LAW+DIP+BREAK model layers a tunable-depth notch filter (parameter
  A) onto a broken power-law mass distribution, allowing the data itself to determine
  whether a mass gap exists and how deep it is rather than assuming one. Crucially,
  the hierarchical likelihood is applied simultaneously across BNS, NSBH, and BBH
  populations so that the much larger NSBH merger rate does not overwhelm the BBH
  signal in the marginal primary-mass distribution.
counterfactual: Without joint multi-class analysis, the NSBH merger rate—which substantially
  exceeds the BBH rate—would dominate the low-mass end of the marginal primary-mass
  distribution p(m₁), obscuring the true BBH mass spectrum. Without the tunable notch
  depth, rigid models with either no gap or a completely empty gap yield Bayes factors
  of 0.073 and 1.4 respectively, showing no clear preference and leaving the gap's
  nature unresolved.
enabling_conditions:
- First detection of NSBH systems (GW200105_162426 and GW200115_042309) during O3,
  enabling three-class joint analysis for the first time.
- Hierarchical Bayesian likelihood with importance-sampled detection efficiency ξ(Λ)
  from simulated injections spanning 1–100 M⊙ and redshifts up to z = 1.9.
- Precessing waveform models (SEOBNRv4PHM, IMRPhenomXPHM) providing beyond-quadrupole
  parameter estimation for each event.
- Multiple complementary population models (PDB, BGP, PP, FM) whose independent agreement
  validates broad spectral features.
problem_structure:
  objects: Sets of gravitational-wave events classified into three binary classes
    (BNS, NSBH, BBH), each described by component masses, spin magnitudes, spin tilts,
    luminosity distance, and redshift. Population-level hyperparameters describe the
    underlying mass, spin, and redshift distributions for each class.
  unknown: The merger rate density, primary and secondary mass distributions, spin
    distributions, and redshift evolution for each of the three binary classes, plus
    the depth and location of any mass gap between approximately 2 and 5 M⊙.
  constraints: Detection selection effects must be marginalized over via injection-based
    efficiency ξ(Λ). Classification near the NS/BH boundary is ambiguous because gravitational-wave
    data do not identify neutron stars through tidal deformability alone. The maximum
    NS mass M_max,TOV = 2.21 (+0.40, −0.18) M⊙ introduces uncertainty into class assignment.
  objective: Maximize the joint hierarchical likelihood across all three binary classes
    simultaneously, producing posterior distributions over population hyperparameters
    that are consistent across multiple independent population models.
  regime: Component masses spanning 1–100 M⊙, redshifts up to z ≈ 1.9, with roughly
    90 candidate events from O1–O3. The sample is large enough to distinguish broad
    spectral features but too small to resolve fine structure in the mass gap.
  invariants: The total number of astrophysical events and their per-event posterior
    samples are fixed by the detection pipeline. The detection efficiency function
    ξ(Λ) is determined by the detector network's sensitivity and injection campaign,
    independent of the population model chosen.
failed_attempts:
- approach: Fixed redshift distribution assuming constant comoving merger rate (κ
    = 0)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous population studies fixed the redshift distribution of binaries
    to a source-frame merger rate that was constant and uniform in comoving volume,
    which could not capture the observed evolution of the BBH merger rate with redshift.
  span: s:011
- approach: Single-class BBH-only marginal mass distribution analysis
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Single-class analyses of BBHs alone produced marginal mass distributions
    p(m₁) that missed the dominant low-mass contribution from NSBH systems, whose
    merger rate is substantially larger than the BBH rate, confounding the inferred
    BBH mass spectrum.
  span: s:006
- approach: Simple power-law mass models without gap structure
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Simple power-law mass models could not represent a potential gap
    or substructure in the mass spectrum between approximately 2 and 5 M⊙, and Bayes
    factors for no-gap (A = 0) and empty-gap (A = 1) models were 0.073 and 1.4 respectively,
    showing no clear preference and indicating an inability to resolve the gap's nature.
  span: s:017
operator_interface:
  requires:
  - Per-event posterior samples from a generative likelihood model (parameter estimation
    stage completed)
  - A known or estimable detection efficiency function over the parameter space (via
    injection campaigns)
  - A partition of events into at least two distinguishable sub-populations sharing
    a common parameter space
  - A parametric family flexible enough to represent both smooth and non-smooth features
    (gaps, peaks, breaks) in the underlying distribution
  produces:
  - Joint population-level posterior over mixture weights, rate parameters, and shape
    parameters for each sub-population
  - A tunable-depth suppression parameter quantifying the degree of any deficit region
    in the shared parameter space
  - Redshift-evolved merger rate density per sub-population, marginalized over selection
    effects
  conflicts_with:
  - When sub-populations are not separable in the shared parameter space (classification
    boundary is fuzzy), the mixture components become degenerate and the joint inference
    loses discriminating power
  - When the detection efficiency function is poorly estimated or the injection campaign
    does not cover the full parameter space, the hierarchical likelihood reweighting
    introduces bias
  - When the number of events per sub-population is too small, the flexible model
    overfits and the notch/gap parameters are unconstrained
operator_card:
  operator_class: empirical_bayes_shrinkage
  abstract_form: 'A hierarchical Bayesian mixture model jointly infers population-level
    hyperparameters across multiple sub-populations by dividing out per-event priors,
    reweighting by detection efficiency, and fitting a piecewise parametric density
    with a tunable-depth suppression notch to a shared parameter space.

    '
  before_state: 'A set of individually detected events, each with posterior samples
    over a shared parameter space, but analyzed in isolation; no joint population-level
    inference exists; sub-populations are treated as separate analyses with no shared
    model.

    '
  obstacle: '(1) Single-class analyses produce marginal distributions that are contaminated
    by selection effects and by the dominant low-mass contribution from a different
    sub-population whose rate is higher. (2) Rigid parametric families (e.g., a single
    power law) cannot represent a deficit or substructure in the shared parameter
    space, and fixed-boundary models (no gap vs. empty gap) yield inconclusive Bayes
    factors. (3) The classification boundary between sub-populations is itself uncertain,
    creating a mixed sample near the boundary.

    '
  transformation: 'Construct a hierarchical likelihood that (a) divides out the per-event
    parameter-estimation prior π_∅(θ) from each event''s posterior samples, (b) reweights
    by a detection efficiency ξ(Λ) computed from simulated injections spanning the
    full parameter space, (c) models the population as a mixture of sub-populations
    each with its own rate and redshift evolution, and (d) fits a piecewise power-law
    density with a notch filter of free depth A ∈ [0,1] between tunable boundaries
    M_gap_low and M_gap_high, allowing the data to determine whether and how deeply
    a deficit exists.

    '
  invariant_exploited: 'The factorization of the hierarchical likelihood into per-event
    detection efficiency (computable by injection) and a population-level prior (the
    model being inferred) allows the per-event prior to be divided out, so that the
    population posterior depends only on the data through the reweighted event samples—this
    is the standard hierarchical Bayes factorization. The piecewise power-law structure
    exploits the fact that the underlying distribution is expected to be smooth away
    from the gap region, so a low-dimensional notch parameter suffices to capture
    any deficit without overfitting.

    '
  cost_paid: '(1) Computational cost of injection campaigns spanning the full parameter
    space (masses 1–100 M_⊙, redshifts up to z ≈ 2) to estimate detection efficiency.
    (2) Model complexity cost: the notch depth A and gap boundaries are weakly constrained
    when the number of events in the gap region is small, leading to broad posteriors
    on A. (3) Classification ambiguity cost: events near the sub-population boundary
    contribute to multiple mixture components, diluting the discriminating power of
    the joint model. (4) The flexible model family (PDB, BGP, PP, FM) requires cross-model
    consistency checks to ensure robustness.

    '
  preconditions:
  - Each event must have well-calibrated posterior samples from a generative waveform
    or likelihood model
  - The detection efficiency must be estimable over the full parameter space via a
    representative injection campaign
  - Sub-populations must be at least partially separable in the shared parameter space
    (even if the boundary is fuzzy)
  - The number of events must be large enough to constrain the hyperparameters of
    the flexible model (typically ≳ 20–50 events per sub-population)
  failure_modes:
  - When the gap region contains very few events, the notch depth A is unconstrained
    and Bayes factors for no-gap vs. empty-gap remain inconclusive
  - When the classification boundary between sub-populations is ambiguous, the mixture
    components become degenerate and the joint rate inference is biased
  - When the detection efficiency is not well-estimated (e.g., injection campaign
    does not cover the full parameter space), the hierarchical reweighting introduces
    systematic bias in the inferred population
  - When a single outlier event is inconsistent with all mixture components (e.g.,
    a secondary in a mass range not covered by either sub-population), it pulls the
    population inference and inflates model uncertainty
sources:
- id: W4226083230
  title: Population of Merging Compact Binaries Inferred Using Gravitational Waves
    through GWTC-3
  url: https://doi.org/10.1103/physrevx.13.011048
solves:
- P-population-of-merging-compact-binaries-inferred-using-gr
uses:
- hierarchical-mixture-deconvolution
- piecewise-parametric-density-with-tunable-notch
breaks_obstacle:
- fragmented-single-class-population-analysis
- rigid-mass-model-cannot-represent-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2df22a14e1e5
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 61.58
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The gravitational-wave transient catalog GWTC-3 reveals three distinct populations of merging compact binaries—binary black holes, binary neutron stars, and neutron star–black hole systems—whose combined analysis for the first time spans component masses from 1 to 100 $M_\odot$ and exposes a relative dearth of sources between approximately 2 and 5 $M_\odot$ [s:001][s:004][s:006].
- **The Trick:** A hierarchical Bayesian population model with a broken power law plus a tunable-depth notch filter (the POWER LAW+DIP+BREAK model) simultaneously fits mass, spin, and redshift distributions across all three binary classes, allowing the data itself to determine whether a mass gap exists and how deep it is [s:011][s:016].
- **Counterfactual:** Without joint multi-class analysis, the NSBH merger rate—which substantially exceeds the BBH rate—would not overwhelm the BBH rate at low mass, and the marginal primary mass distribution $p(m_1)$ would differ substantially from the true population [s:006].

## 1. What Was the Problem?
Prior to GWTC-3, gravitational-wave observations were consistent with a mass gap for compact objects between the heaviest neutron stars and the least-massive black holes, thought to extend from roughly 3 to 5 $M_\odot$ [s:006]. However, the population of merging compact binaries was fragmented: BNS, NSBH, and BBH events had been analyzed separately, preventing a unified picture of the full compact object mass spectrum from 1 to 100 $M_\odot$ [s:004]. The inclusion of NSBH events—first observed in O3 via GW200105_162426 and GW200115_042309—enabled the first joint analysis of the entire compact object population, but this required new population models capable of handling three distinct source classes simultaneously [s:004][s:006]. The central challenge was to infer merger rates, mass distributions, spin properties, and redshift evolution across all three classes while properly accounting for detection selection effects and classification ambiguities near the NS/BH boundary [s:005][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous population studies fixed the redshift distribution of binaries, assuming a source-frame merger rate that was constant and uniform in comoving volume ($\kappa = 0$), which could not capture the observed evolution of the BBH merger rate with redshift [s:011][s:007]. Single-class analyses of BBHs alone produced marginal mass distributions $p(m_1)$ that missed the dominant low-mass contribution from NSBH systems, whose merger rate is substantially larger than the BBH rate [s:006]. Furthermore, simple power-law mass models could not represent a potential gap or substructure in the mass spectrum between approximately 2 and 5 $M_\odot$, and the Bayes factors for models with no gap ($A = 0$) or a completely empty gap ($A = 1$) were 0.073 and 1.4 respectively—showing no clear preference and indicating an inability to resolve the gap's nature with rigid models [s:017]. The classification boundary between NSs and BHs was also unclear, since gravitational-wave data do not identify which sources contain a NS through tidal deformability alone [s:018].

## 3. What Solution Worked
The collaboration employed a hierarchical Bayesian framework using multiple complementary population models: a POWER LAW+DIP+BREAK (PDB) model with a broken power law, a notch filter of variable depth $A$ between $M_\text{gap low}$ and $M_\text{gap high}$, and a low-pass filter at high masses [s:011]. They also used a BARYOCENTRIC PEAKED (BGP) model with a Gaussian peak, a POWER LAW+PEAKED (PP) model, a BROKEN POWER LAW+GAUSSIAN (BGP) model, and a FLEXIBLE MIXTURES (FM) model implemented in Vamana that characterizes the population as a mixture of components with Gaussian chirp mass, Gaussian aligned spin, and power-law mass ratio distributions [s:013]. Spin distributions were modeled both through direct component spin magnitudes and tilts (DEFAULT model) and through effective parameters $\chi_\text{eff}$ and $\chi_p$ [s:012]. The likelihood was computed via importance sampling over discrete posterior samples, dividing out the initial parameter estimation prior using $\pi_\emptyset(\theta)$, with detection efficiency $\xi(\Lambda)$ evaluated through simulated injections covering component masses from 1 to 100 $M_\odot$ and redshifts up to $z = 1.9$ [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Event selection:** Candidate events from GSTLAL, PYCBC, MBTA, and cWB searches were filtered by a false-alarm-rate threshold ($\text{FAR}_\text{min} < 0.25\ \text{yr}^{-1}$) and astrophysical probability ($p_\text{astro} > 0.5$), yielding a clean sample of compact binary coalescence signals [s:008][s:002].
2. **Parameter estimation:** Posterior samples were drawn from precessing waveform models (SEOBNRv4PHM and IMRPhenomXPHM) that include beyond-quadrupole radiation, providing component masses, spins, and redshifted masses for each event [s:009].
3. **Source classification:** Events were classified as BNS, NSBH, or BBH by comparing component masses to the maximum NS mass $M_{\text{max,TOV}} = 2.21^{+0.40}_{-0.18}\ M_\odot$, with a 50% probability threshold; four events had at least one component consistent with an NS [s:019][s:018].
4. **Hierarchical population inference:** The hierarchical likelihood (Eq. 5) divided out the per-event prior $\pi_\emptyset(\theta)$ and reweighted simulated injections to compute detection efficiency $\xi(\Lambda)$, enabling unbiased population posteriors across all three binary classes simultaneously [s:010].
5. **Mass gap characterization:** The notch filter depth $A$ in the PDB model was allowed to vary freely, and the data showed a relative dearth between approximately 2 and 5 $M_\odot$ but did not require a completely empty gap—the rate does not fall to zero above 2.5 $M_\odot$, and six events have at least 5% posterior support within the gap [s:006][s:017].
6. **Redshift evolution:** The BBH merger rate density was found to increase with redshift, with the rate inferred to be between 17.9 and 44 $\text{Gpc}^{-3}\ \text{yr}^{-1}$ at a fiducial redshift, allowing for evolution [s:001][s:007].

## 5. Concrete Walkthrough / Core Equation

The POWER LAW+DIP+BREAK model defines the primary mass distribution as a piecewise power law with a notch filter [s:011]:

$$p(m|\lambda) = n(m|M_\text{gap low}, M_\text{gap high}, A) \times \ell(m|m_\text{max}, \eta) \times \begin{cases} m^{\alpha_1} & \text{if } m < M_\text{gap high} \\ m^{\alpha_2} & \text{if } m > M_\text{gap high} \\ 0 & \text{if } m < m_\text{min} \end{cases}$$

where $n$ is the notch filter with depth $A$ applied between $M_\text{gap low}$ and $M_\text{gap high}$, and $\ell$ is a low-pass filter with power-law index $\eta$ at mass $m_\text{max}$ [s:011]. Below we verify a concrete toy instantiation of the piecewise power-law structure with a notch filter, confirming that the distribution correctly vanishes below $m_\text{min}$, follows $\alpha_1$ below the gap, is suppressed by the notch inside the gap, and follows $\alpha_2$ above the gap [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters for POWER LAW+DIP+BREAK piecewise structure
m_min = 1.0          # minimum mass (solar masses)
M_gap_low = 2.5      # lower edge of mass gap
M_gap_high = 5.0     # upper edge of mass gap
alpha1 = 2.0         # power-law index below gap
alpha2 = -2.3        # power-law index above gap
A = 0.8              # notch depth (0=no gap, 1=empty gap)

def notch_filter(m, m_lo, m_hi, depth):
    """Notch filter: 1 outside gap, (1 - depth) inside gap."""
    inside = (m >= m_lo) & (m <= m_hi)
    return np.where(inside, 1.0 - depth, 1.0)

def piecewise_power_law(m, m_min, m_lo, m_hi, a1, a2, depth):
    """Evaluate p(m) for m >= m_min, zero otherwise."""
    valid = m >= m_min
    m_safe = np.where(valid, m, 1.0)  # avoid division issues
    base = np.where(m_safe < m_hi, m_safe**a1, m_safe**a2)
    base = np.where(m_safe < m_lo, m_safe**a1, base)
    nf = notch_filter(m_safe, m_lo, m_hi, depth)
    return np.where(valid, base * nf, 0.0)

# Test masses
m_test = np.array([0.5, 1.0, 2.0, 3.0, 4.0, 6.0, 10.0])
p = piecewise_power_law(m_test, m_min, M_gap_low, M_gap_high, alpha1, alpha2, A)

# Verify: below m_min => zero
assert p[0] == 0.0, "Must be zero below m_min"
# Verify: at m_min => m_min^alpha1 * 1.0
assert np.isclose(p[1], 1.0**alpha1), "At m_min should equal m_min^alpha1"
# Verify: inside gap => suppressed by (1 - A)
assert np.isclose(p[3], 3.0**alpha1 * (1.0 - A)), "Inside gap should be notch-suppressed"
# Verify: above gap => m^alpha2
assert np.isclose(p[5], 6.0**alpha2), "Above gap should follow alpha2"
```

## 6. Verification & Where It Breaks

The population analysis was validated through multiple independent models—PDB, BGP, PP, and FM—all producing consistent broad features of the mass spectrum [s:022][s:013]. The BBH merger rate inferred here is consistent with the previously reported rate from GWTC-2 analysis [s:014]. The BNS merger rate was cross-checked with a simplified estimate assuming uniform NS masses between 1 and 2.5 $M_\odot$ and constant comoving rate density out to $z = 0.15$, yielding $105.5^{+190.2}_{-83.9}\ \text{Gpc}^{-3}\ \text{yr}^{-1}$, which tends to be lower than flexible model estimates because it cannot leverage information from nearby BBH and NSBH regions [s:014]. However, the analysis has clear limitations: the mass gap's existence cannot be definitively resolved, as Bayes factors for no-gap and empty-gap models show no clear preference [s:017]. The NS mass distribution inferred from gravitational waves is broader than the Galactic BNS subpopulation peaked around $1.33 \pm 0.09\ M_\odot$, with more than 93% of posterior realizations broader than a single Gaussian peak [s:020]. GW190814's secondary component is a significant outlier from both BNS/NSBH and BBH populations, with a p-value of only 0.2%–3.3% depending on model inclusion [s:021]. Finally, calibration uncertainties were absent from SEOBNRv4PHM analyses for GW200316, GW200129, and GW200112, introducing potential systematic error [s:009].
