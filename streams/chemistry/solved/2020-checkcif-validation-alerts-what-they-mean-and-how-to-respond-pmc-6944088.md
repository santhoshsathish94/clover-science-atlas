---
schema_version: '2.1'
id: PMC-6944088
kind: solved_problem
title: 'checkCIF validation ALERTS: what they mean and how to respond'
year: 2020
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e173248dbb8b16453469eefd7e72a4b0d5e084a438358ffc859f629b824a422f
one_sentence_insight: Crystal-structure solution is now automated, but validation, reporting, and archiving
  of results remain the real bottleneck where less-trained authors miss critical errors.
the_trick: The IUCr/checkCIF system layers approximately 500 automated tests (via PLATON) on top of standard
  CIF validation, checking internal consistency, completeness, and expected parameter values across three
  archived data types (CIF, FCF, unmerged reflection data). Tiered ALERT levels (A, B, C, G) flag issues
  that individually seem minor but in combination reveal serious problems like missed symmetry, twinning,
  or disordered solvent.
counterfactual: Without this validation pipeline, crystal structures would enter the Cambridge Structural
  Database as curated but unqualified entries, leaving downstream users unable to evaluate whether reported
  geometries or bond distances involve restrained or constrained parameters. Authors relying on low R
  values and good-looking ORTEP plots would continue publishing structures with undetected pseudo-symmetry,
  twinning, or disorder.
enabling_conditions:
- Three data types must be archived together (name.cif, name.fcf, unmerged hkl/res with checksums)
- PLATON/checkCIF must be run on the final CIF to generate tiered ALERTS
- Reflection data must be inspected directly, not just coordinate-based tests
- Difference-density maps must be examined for residual features
problem_structure:
  objects: 'Crystallographic refinement results: CIF files containing cell parameters, symmetry assignments,
    refined atomic coordinates, displacement parameters, R values, and embedded reflection data (HKL,
    RES, FCF).'
  unknown: Whether a reported crystal structure is correct — specifically whether it suffers from missed
    symmetry, missed twinning, unmodeled disordered solvent, incorrect absolute structure, or inadequate
    data quality.
  constraints: Data must reach adequate resolution (sin(θ)/λ ≥ 0.65 Å⁻¹, ~0.77 Å real-space). Reflection
    data must be archived unmerged with σ(I). SHELXL refinements must embed HKL and RES files with checksums.
    S must be close to 1.0. Data-to-parameter ratio must be sufficient.
  objective: Ensure every archived crystal structure is internally consistent, complete, and free of undetected
    systematic errors (missed symmetry, twinning, solvent voids, absorption artifacts) before publication
    and CSD deposition.
  regime: Routine single-crystal X-ray and neutron diffraction structures across all length scales, from
    small molecules to macromolecules, where automated solution programs (SHELXT, SIR, SUPERFLIP) have
    made structure solution trivial but validation remains manual or semi-automated.
  invariants: Bragg's law relationship (nλ = 2d·sinθ) linking reciprocal-space resolution to real-space
    detail. The requirement that reported chemistry must match the true electron density. The checksum
    integrity of archived reflection files. The Flack parameter constraint for absolute structure in non-centrosymmetric
    space groups.
failed_attempts:
- approach: Relying solely on automated structure-solution programs (SHELXT, SUPERFLIP, SIR) without detailed
    post-solution analysis
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Structure solution became a trivial black-box operation, but the large volume of automated
    routine determinations left less time for detailed analysis, causing less crystallographically trained
    authors to fall into pitfalls such as pseudo-symmetry that easily comes together with twinning.
  span: s:003
- approach: Using a low R value as the primary criterion for a good structure
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A low R value is frequently used as a criterion for a good structure, but that goal is
    often achieved by limiting data resolution or removing outliers without proper justification, masking
    underlying problems rather than resolving them.
  span: s:040
- approach: Using purely coordinate-based ADDSYM algorithm to detect missed symmetry
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The ADDSYM algorithm tests only a subset of the information in the experimental reflection
    data (coordinates only), so it can be insufficient when pseudo-symmetry is present; it must be supplemented
    by reflection-data inspection including checking significant intensity values for supposedly systematic
    extinctions.
  span: s:024
- approach: Applying TwinRotMat to reflection files after strongly deviating reflections have been removed
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: TwinRotMat twinning detection breaks down when applied to reflection files where strongly
    deviating reflections have already been removed from refinement, because the key diagnostic signals
    for twinning are precisely those outliers.
  span: s:026
- approach: Using a strong damping factor (DAMP) in SHELXL to force convergence
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: A strong damping factor may erroneously give the illusion of a converged structure with
    unreasonably low standard uncertainties, masking genuine refinement problems rather than resolving
    them.
  span: s:033
- approach: Treating a good-looking ORTEP illustration as sufficient proof of structure quality
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Not all published structures are based on the best attainable data; a good-looking ORTEP
    illustration is often considered sufficient proof even when sub-optimal crystal quality, disorder,
    or twinning is present, leading to structures that end up in the CSD as largely unqualified entries.
  span: s:004
operator_interface:
  requires:
  - A structured model refined against noisy observational data with known parameter uncertainties
  - Multiple complementary data artifacts (model file, intensity file, raw reflection file) available
    with checksums for integrity verification
  - A known or hypothesized generative model against which residuals can be computed
  produces:
  - Tiered severity-ranked validation report flagging internal inconsistencies, completeness gaps, and
    anomalous parameter values
  - Diagnostic decomposition of residual structure into attributable error sources (missed symmetry, missed
    twinning, disordered components, absorption artifacts)
  - Quantified quality metrics (goodness-of-fit, data-to-parameter ratio, residual distribution shape)
    replacing single-scalar proxy judgments
  conflicts_with:
  - When raw observational data has been pre-filtered (outlier removal, resolution truncation) before
    validation, diagnostic tools that rely on full data distributions (e.g., twinning detection from strongly
    deviating reflections) lose their input signal
  - When the generative model class is fundamentally wrong (e.g., wrong crystal system assumed), residual-based
    diagnostics cannot distinguish model-class error from parameter error
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'A layered automated validation pipeline that subjects a refined model and its underlying
    observational data to a battery of tiered consistency, completeness, and plausibility checks, producing
    a severity-ranked diagnostic report that replaces single-scalar quality proxies with multi-dimensional
    structural verification.

    '
  before_state: 'A refined model fitted to noisy observational data, accompanied by raw and processed
    data artifacts, where quality is assessed by a single aggregate scalar (e.g., residual sum of squares)
    and no systematic verification of internal consistency, completeness, or structural plausibility has
    been performed.

    '
  obstacle: 'The volume of automated routine determinations outpaces expert manual inspection, so models
    with missed higher-order structure (symmetry, twinning, disordered components) enter shared databases
    as unqualified entries indistinguishable from rigorously validated ones; a single quality scalar (low
    residual) can be artificially achieved by data truncation or outlier removal, masking structural errors.

    '
  transformation: 'Apply a multi-tier automated check battery across all available data artifacts (model
    parameters, computed-vs-observed intensities, raw reflection data) with checksummed integrity; each
    check produces a severity-ranked alert; specific diagnostic sub-tools are triggered for identified
    alert classes (missed symmetry via coordinate-based search, twinning via intensity-overlap detection,
    disordered components via void analysis, residual features via difference maps); final quality is
    assessed through distributional and ratio-based metrics rather than a single scalar.

    '
  invariant_exploited: 'Internal consistency invariants: a correctly specified model must simultaneously
    satisfy completeness (all data accounted for), parameter plausibility (values within physically expected
    ranges), residual whiteness (no systematic structure in residuals), and cross-artifact coherence (model,
    computed intensities, and raw data mutually consistent under checksums). Violation of any invariant
    is a necessary signal of model misspecification, even when the aggregate residual scalar appears acceptable.

    '
  cost_paid: 'Computational overhead of running ~500+ automated checks plus targeted diagnostic sub-tools;
    requires archival and checksumming of three distinct data artifacts (increasing storage and submission
    burden); diagnostic tools have domain-specific failure boundaries (e.g., coordinate-only symmetry
    search misses pseudo-symmetry detectable only in full reflection data; twinning detection fails when
    deviating reflections have been pre-removed).

    '
  preconditions:
  - Multiple complementary data artifacts must be available and checksummed (model file, computed-vs-observed
    intensity file, raw unmerged observational data)
  - A generative model class must be specified against which residuals and consistency checks are defined
  - Raw observational data must not have been pre-filtered in ways that destroy the signal needed by diagnostic
    sub-tools
  - Severity tiers must be defined so that combinations of lower-severity alerts can escalate to higher-severity
    concerns
  failure_modes:
  - Pre-filtering of raw data (outlier removal, resolution truncation) before validation destroys the
    input signal for distribution-based diagnostic tools, making them blind to the very anomalies they
    are designed to detect
  - When the assumed model class is fundamentally wrong, residual-based diagnostics cannot distinguish
    between model-class misspecification and parameter-level error, producing misleadingly clean alerts
  - Coordinate-only symmetry detection can miss pseudo-symmetry that is only visible in full reflection-data
    inspection, requiring supplementation by data-level checks
  - Over-reliance on any single diagnostic scalar (e.g., goodness-of-fit near 1.0) can be gamed by damping
    factors or data truncation, recreating the single-proxy failure the system was designed to prevent
sources:
- id: PMC-6944088
  title: 'checkCIF validation ALERTS: what they mean and how to respond'
  url: https://doi.org/10.1107/s2056989019016244
solves:
- P-checkcif-validation-alerts-what-they-mean-and-how-to-res
uses:
- automated-tiered-validation-pipeline
- multi-artifact-checksummed-archival
- diagnostic-tool-chain-for-missed-structure
breaks_obstacle:
- unqualified-archived-entries-in-shared-database
- missed-higher-symmetry-in-routine-determination
- low-r-value-as-false-quality-proxy
depends_on: []
combines_with:
- W2145538332
provenance:
  memory_snapshot_sha: a3ed1d368f60
  domain_engineer:
    role: eng-12
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 57.49
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-13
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The bottleneck in modern crystallographic publication is not structure solution — which has become a "trivial black-box operation" — but the final analysis, validation, reporting, and proper archiving of experimental data and refinement results, where less crystallographically trained authors risk falling into well-known pitfalls such as pseudo-symmetry [s:003].
- **The Trick:** The IUCr/checkCIF system provides an automated, tiered ALERT framework (A, B, C, and G levels) that systematically checks archived CIF data for internal consistency, completeness, and expected parameter values, while embedding PLATON/checkCIF tests covering some 500 additional checks for missed symmetry, missed twinning, and missed solvent-accessible voids [s:007][s:008].
- **Counterfactual:** Without this validation pipeline, crystal structures would enter the Cambridge Structural Database as "curated but otherwise largely unqualified database entries," with no way for downstream users to evaluate whether reported geometries, intermolecular contacts, or bond distances involve restrained or constrained parameters [s:005][s:004].

## 1. What Was the Problem?

Authors of crystal-structure papers are expected to archive experimental data in computer-readable CIF format and submit an IUCr/checkCIF validation report listing ALERTS — potential errors, unusual findings, and suggestions for improvement [s:002]. The volume of automated "routine" crystal-structure determinations has grown so large that less crystallographically trained authors, depending on automated procedures, can easily fall into pitfalls such as pseudo-symmetry, leading to reported chemistry that may be wrong when signals like short intermolecular contacts or apparently anomalous bond distances are ignored [s:003]. Not all published structures are based on the best attainable data; a good-looking ORTEP illustration is often considered sufficient proof, even when sub-optimal crystal quality, disorder, or twinning is present [s:004]. The problem is compounded because reported structures end up in the CSD as largely unqualified entries, making it critical that all experimental data, data-reduction details, and refinement details are archived so that users can perform their own evaluation [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The real bottleneck is not structure solution — programs like SHELXT, SUPERFLIP, and SIR have made preliminary solution of the phase problem "a trivial black-box operation" in most cases [s:003]. The bottleneck is the final analysis, validation, reporting, and archiving, where the large volume of automated routine determinations leaves less time for detailed analysis of results [s:003]. Without proper validation, authors may miss issues such as pseudo-symmetry that easily comes together with twinning [s:003][s:024]. The purely coordinate-based ADDSYM algorithm for detecting missed symmetry can be insufficient when pseudo-symmetry is present, because it tests only a subset of the information in the experimental reflection data and needs to be supplemented by reflection-data inspection, including checking significant intensity values for supposedly systematic extinctions [s:024]. Twinning detection via TwinRotMat can also be hampered when applied to reflection files where strongly deviating reflections have already been removed from refinement [s:026]. Furthermore, a low R value is frequently used as a criterion for a good structure, but that goal is often achieved by limiting data resolution or removing outliers without proper justification [s:040].

## 3. What Solution Worked

The solution is a layered, automated validation system: IUCr/checkCIF checks archived CIF data for completeness, internal consistency, and expected parameter values, while PLATON/checkCIF adds approximately 500 additional tests for missed symmetry, missed twinning, and missed solvent-accessible voids [s:007][s:008]. Three types of archived information are required: (a) crystal data in `name.cif`, (b) the final FCF file with calculated and observed intensities, and (c) unmerged h, k, l, I_obs, σ(I_obs) reflection data [s:009]. For SHELXL-based refinements, the HKL and RES files are embedded directly in the CIF with checksums [s:009]. The system uses tiered ALERT levels (A, B, C, G) where lower-level ALERTS may in combination point to a serious issue [s:007]. Specific diagnostic tools address specific problems: PLATON/ADDSYM for missed symmetry [s:023], TwinRotMat for twinning [s:026], SQUEEZE for disordered solvent [s:034], and difference-density maps for residual issues [s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data collection to adequate resolution:** Collect diffraction data up to at least copper sphere resolution, sin(θ)/λ = 1/1.5418 = 0.65 Å⁻¹, corresponding to 27.5° in θ for Mo Kα radiation and a real-space resolution of 0.77 Å, about half the C—C bond distance [s:012].
2. **Archive three data types:** Store `name.cif` (cell parameters, symmetry, refined model parameters, R values), `name.fcf` (calculated and observed intensities with σ(I)/weight), and unmerged reflection data (`name.hkl` and `name.res` embedded in CIF with checksums) [s:009].
3. **Run checkCIF validation:** Submit the CIF to the IUCr/checkCIF server or a local PLATON/checkCIF installation to generate tiered ALERTS covering completeness, consistency, and expected parameter values [s:007][s:018].
4. **Check for missed symmetry:** Use PLATON/ADDSYM (an extended MISSYM algorithm) with varying tolerance settings; hydrogen atoms and disordered atoms are ignored, and atom-type differences are also ignored to catch mis-assignments [s:023].
5. **Check for twinning:** Apply TwinRotMat, which identifies reflections with I_obs >> I_calc overlapped by strong reflections from a rotation-related twin-component lattice [s:026].
6. **Handle disordered solvent:** Apply SQUEEZE to identify solvent-accessible volume and calculate its scattering contribution, or model explicitly with constraints and restraints [s:034][s:032].
7. **Inspect difference-density maps:** Examine F_obs − F_calc maps for missed hydrogen atoms (positive density ~1 Å from light atoms), misplaced hydrogens, absorption artifacts near heavy atoms, and residual disorder [s:036][s:037][s:038].
8. **Validate refinement quality:** Check that S is close to 1.0, that the data-to-parameter ratio is sufficient, and that normal probability plots are not too S-shaped [s:040][s:041].
9. **Determine absolute structure:** For non-centrosymmetric structures, refine the Flack x parameter using Bijvoet pairs; invert coordinates when the parameter exceeds 0.5 [s:042].

## 5. Concrete Walkthrough / Core Equation

The paper specifies that copper sphere resolution corresponds to sin(θ)/λ = 1/1.5418 = 0.65 Å⁻¹, which equals 27.5° in θ for Mo Kα radiation (wavelength 0.71073 Å) [s:012]. We can verify this using Bragg's law: sin(θ)/λ = 1/d, where d = 2·sin(θ)/λ gives the real-space resolution. The paper states this resolution is 0.77 Å, about half the C—C bond distance [s:012]. We verify the Bragg relationship and the stated resolution value. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Mo Kalpha wavelength in Angstroms
wavelength_Mo = 0.71073  # Angstroms

# Copper sphere resolution: sin(theta)/lambda = 1/1.5418
sin_theta_over_lambda = 1.0 / 1.5418  # = 0.6486... ~ 0.65 A^-1
assert abs(sin_theta_over_lambda - 0.65) < 0.01, "sin(theta)/lambda should be ~0.65"

# Bragg's law: d = 1 / (2 * sin(theta)/lambda) => real-space resolution
# Actually: sin(theta)/lambda = 1/(2d) is NOT Bragg's law form.
# Bragg: n*lambda = 2*d*sin(theta) => sin(theta)/lambda = 1/(2d)
# So d = 1 / (2 * sin(theta)/lambda)
d_resolution = 1.0 / (2.0 * sin_theta_over_lambda)
assert abs(d_resolution - 0.77) < 0.01, f"Resolution should be ~0.77 A, got {d_resolution}"

# Verify theta for Mo Kalpha at this resolution
sin_theta = sin_theta_over_lambda * wavelength_Mo
theta_deg = np.degrees(np.arcsin(sin_theta))
assert abs(theta_deg - 27.5) < 0.2, f"theta should be ~27.5 deg, got {theta_deg}"

# Verify C-C bond distance is ~1.54 A, so 0.77 is about half
C_C_bond = 1.54
assert abs(d_resolution - C_C_bond / 2.0) < 0.01, "0.77 A should be ~half of C-C bond"

print(f"sin(theta)/lambda = {sin_theta_over_lambda:.4f} A^-1")
print(f"d_resolution = {d_resolution:.4f} A")
print(f"theta(Mo Kalpha) = {theta_deg:.2f} deg")
print("All checks passed.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The checkCIF system verifies internal consistency across three archived data types — CIF, FCF, and unmerged reflection data — with checksums ensuring file integrity [s:009]. The SQUEEZE algorithm for disordered solvent depends critically on data quality: "improper handling of low-angle data or omitting those data may seriously hamper the usefulness of the electron count," since disordered solvents contribute in particular to low-angle data [s:034]. The SQUEEZE implementation does not include resonant scattering contributions for e.g. disordered CHCl₃, making absolute-structure determination of a light-atom main molecule less reliable [s:035]. TwinRotMat twinning detection breaks down when strongly deviating reflections have already been removed from the refinement file [s:026]. ADDSYM can miss pseudo-symmetry because it tests only coordinates, not the full reflection data; in such cases, refinement based on proposed higher-symmetry options must provide the final verdict, and sometimes even the diffraction data do not carry enough information to decide between e.g. P1 and P without knowledge of enantiopurity [s:024]. A strong damping factor (DAMP) in SHELXL "may erroneously give the illusion of a converged structure with unreasonably low s.u.'s" and should be removed from final refinement cycles [s:033].
