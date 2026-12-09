---
schema_version: '2.1'
id: ARXIV-1101.2755
kind: solved_problem
title: Reactor antineutrino anomaly
year: 2011
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 8e2bab99dd01648868bf9d99a18d241ec2ba3604cd0caebb9c53371739ff6f4f
raw_observation:
  what_was_getting_in_the_way: The predicted reactor antineutrino flux per fission was computed from a
    1980s-era conversion of ILL electron spectra using only 30 effective beta branches, a phenomenological
    model that missed systematic corrections in the daughter-nuclear charge distribution and neutron lifetime
    updates, locking the predicted rate at a value that made all short-baseline experiments appear consistent
    with no oscillation [s:006][s:011][s:012].
  what_changed: The authors re-evaluated the antineutrino spectra by combining accurate ILL electron reference
    data with the full physical distribution of beta branches from nuclear databases for all fission products
    of ²³⁵U, ²³⁹Pu, ²⁴¹Pu, and ²³⁸U, and updated the neutron mean lifetime from 926 s to 885.7 s, raising
    the predicted cross section per fission by roughly 3% [s:006][s:012][s:017].
  what_moved: The weighted average of observed-to-predicted event ratios across 19 short-baseline reactor
    experiments dropped to 0.943 ± 0.023, a 5.7% deficit significant at 98.6% C.L., which the authors
    named the reactor antineutrino anomaly [s:007].
one_sentence_insight: A ~3% upward revision of the predicted antineutrino flux, driven by a better nuclear-data
  conversion and a corrected neutron lifetime, turned an apparently consistent set of short-baseline measurements
  into a coherent ~6% deficit [s:007][s:012].
the_trick: Recompute the predicted cross section per fission from first principles using complete fission-product
  beta-branch databases and updated fundamental constants, then re-evaluate every past experiment's observed/predicted
  ratio against the new prediction rather than trusting the old normalization [s:006][s:021][s:026]. The
  key mechanism is that all experiments shared the same flawed denominator, so a systematic error in the
  prediction was invisible — it simply shifted every ratio downward together without any single experiment
  showing a compelling enough deficit to demand re-examination [s:003][s:007].
counterfactual: Without the spectral re-evaluation, the Bugey-4 ratio would have remained at ~0.98 (good
  agreement), and no anomaly would have been visible; the deficit only appears because the denominator
  (predicted rate) shifted upward while all measured event rates stayed fixed [s:024][s:026].
enabling_conditions:
- Complete fission-product beta-branch databases from nuclear data repositories covering all relevant
  isotopes (²³⁵U, ²³⁹Pu, ²⁴¹Pu, ²³⁸U)
- Updated PDG neutron lifetime value (885.7 s) replacing the older 926 s value used in the original ILL
  analysis
- Accurate ILL electron reference spectra from 1980s measurements still available as anchor data
- Sufficient ensemble of 19 short-baseline experiments with known fuel compositions to construct a covariance-weighted
  average
- Shared 2.0% fully-correlated systematic uncertainty from common ILL beta-spectra normalization enabling
  coherent re-evaluation
problem_structure:
  objects: Reactor electron-antineutrino spectra S_k(E_ν) per fissile isotope k ∈ {²³⁵U, ²³⁹Pu, ²⁴¹Pu,
    ²³⁸U}; inverse-beta-decay cross section σ_{V-A}(E_ν); fuel-composition fission fractions f_k; observed
    event rates N_obs per experiment; predicted event rates N_pred per experiment.
  unknown: The true observed-to-predicted event ratio R = N_obs / N_pred for each short-baseline experiment,
    and whether a coherent deficit across all experiments constitutes a real oscillation signal or a flux-prediction
    artifact.
  constraints: Each experiment's predicted rate is a weighted sum σ^{pred}_f = Σ_k f_k · σ_{f,k} over
    fuel isotopes; the 2.0% fully-correlated systematic uncertainty from shared ILL normalization couples
    all experiments; the ²³⁸U spectrum carries ~15% ab initio uncertainty; neutron lifetime introduces
    ~0.5% uncertainty in the cross-section prefactor κ.
  objective: Determine whether the weighted average of observed/predicted ratios across 19 short-baseline
    experiments deviates significantly from unity, and if so, whether the deficit is consistent with a
    sterile-neutrino oscillation or a residual flux-prediction error.
  regime: Short baselines of 15–100 m where the three-flavor oscillation probability is negligible (Δm²₂₁/|Δm²₃₁|
    ≈ 0.032), making any deficit attributable to either a new oscillation frequency (|Δm²| ≳ 1 eV²) or
    a systematic normalization error.
  invariants: Each experiment's measured event rate N_obs is fixed and unchanged; the fuel-composition
    fission fractions f_k are fixed per experiment; the V−A cross-section shape σ_{V-A}(E_ν) is unchanged
    — only the normalization (predicted rate) shifts.
failed_attempts:
- approach: Phenomenological 30-branch conversion of ILL electron spectra to antineutrino spectra, tuned
    to reproduce the total electron spectrum without resolving individual fission-product contributions.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The 30-branch phenomenological model obscured two systematic errors — incomplete treatment
    of the daughter-nuclear charge Z distribution at low energies and reliance on mean Z dependence rather
    than full distribution at high energies (E_ν > 4 MeV) — making it impossible to identify whether the
    small per-experiment deficits were real or artifacts of the prediction itself [s:011][s:012].
  span: s:011
- approach: Using the old neutron lifetime value of 926 s in the cross-section prefactor κ, as adopted
    in the original ILL analysis.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The neutron mean lifetime had been updated from 926 s to 885.7 s, a change that increases
    the predicted cross section by about 4% through the κ prefactor, but this updated constant was never
    incorporated into the prediction against which experiments were compared, leaving a ~4% normalization
    bias uncorrected [s:017].
  span: s:017
- approach: Relying on individual experiment ratios to detect the anomaly through statistical significance
    alone.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Because every experiment compared its measured rate to the same old prediction, a systematic
    error in the prediction was invisible — it simply shifted all experiments' ratios downward together,
    and the small individual deficits (e.g., 0.976 ± 0.024) were not statistically compelling enough to
    demand a re-examination of the prediction itself [s:003][s:007].
  span: s:003
operator_interface:
  requires:
  - A set of N experiments whose measured observables are fixed and whose predicted denominators all share
    a single stale reference model
  - A complete physical model of the reference computation (all contributing sub-processes enumerated,
    not a reduced phenomenological proxy)
  - Updated values for fundamental constants entering the reference model's prefactors
  produces:
  - A revised predicted denominator per experiment, shifting every observed/predicted ratio by a correlated
    amount
  - A covariance-weighted average ratio vector exposing a coherent deficit invisible under the old prediction
  - A fully-correlated systematic uncertainty budget reflecting shared reference-model normalization
  conflicts_with:
  - Experiments whose measured rates are themselves derived from the same stale prediction (circular normalization,
    e.g., CHOOZ using Bugey-4 measured cross section)
  - Cases where the reference model's dominant uncertainty source is a single sub-component with >10%
    weight and >15% uncertainty (e.g., ab initio calculation for a minor isotope)
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Recompute a shared theoretical denominator from first-principles using complete component-level
    data and updated fundamental constants, then re-evaluate all existing measured-to-predicted ratios
    against the new denominator, converting a previously invisible systematic bias in the reference into
    a coherent, statistically significant deficit across all measurements.

    '
  before_state: 'N experiments each report an observed/predicted ratio R_i ≈ 1 ± few percent, all computed
    against a single phenomenological reference model built from a reduced-parameter proxy (30 effective
    branches) and an outdated fundamental constant. The shared systematic error in the denominator is
    invisible because it shifts all R_i uniformly downward by a small amount that is individually sub-threshold.

    '
  obstacle: 'The predicted denominator — the quantity against which every measurement is compared — was
    computed from a reduced phenomenological model that omitted full component-level detail and used a
    stale fundamental constant. Because all experiments share this same flawed denominator, a systematic
    bias in it is degenerate with a uniform downward shift in all ratios, which is statistically indistinguishable
    from noise at the few-percent level.

    '
  transformation: '(1) Replace the reduced-parameter proxy model with a full first-principles summation
    over all contributing sub-processes, anchored to high-quality reference data where available. (2)
    Update all fundamental constants entering the model''s prefactors to their current best values. (3)
    Recompute the predicted denominator for each experiment using its specific composition weights. (4)
    Divide each experiment''s fixed measured observable by the new predicted denominator. (5) Construct
    a covariance-weighted average of the revised ratios with a fully-correlated systematic uncertainty
    reflecting the shared reference normalization.

    '
  invariant_exploited: 'The measured observables (event counts, energies, baselines) are invariant under
    changes to the theoretical prediction; only the denominator moves. The weighted-sum structure σ_pred
    = Σ_k f_k σ_k means that per-isotope corrections propagate linearly through composition weights, so
    a ~3% correction in each component produces a predictable ~3% shift in the total, which is then coherently
    visible across all experiments sharing the same reference.

    '
  cost_paid: 'Requires complete enumeration of all contributing sub-processes (thousands of decay branches
    vs. 30 effective branches), introducing a new ~15% uncertainty for any sub-component that cannot be
    anchored to direct measurement and must be computed ab initio. Also introduces sensitivity to the
    current value of a contested fundamental constant (neutron lifetime), adding ~0.5% uncertainty that
    shifts the anomaly''s significance.

    '
  preconditions:
  - A shared reference model used as the denominator by multiple independent experiments, where the model's
    systematic error is currently invisible because it shifts all ratios uniformly
  - Measured observables that are independent of the reference model (not circularly derived from it)
  - A complete physical decomposition of the reference model's components available in databases or computable
    from first principles
  - Updated fundamental constants available from authoritative sources
  failure_modes:
  - If any experiment's measured rate is itself derived from the same stale reference model (circular
    normalization), re-evaluating the denominator does not produce an independent ratio and the anomaly
    is not cleanly exposed
  - If the dominant uncertainty in the new reference model is a single sub-component with large fractional
    uncertainty and non-negligible composition weight, the new prediction's uncertainty may swallow the
    deficit
  - If the fundamental constant enters with a contested value (multiple measurements disagree), the anomaly's
    significance becomes sensitive to which value is adopted, weakening the claim
  - If the fully-correlated systematic uncertainty is underestimated, the deficit's statistical significance
    is overstated; if overestimated, it is understated
sources:
- id: ARXIV-1101.2755
  title: Reactor antineutrino anomaly
  url: https://doi.org/10.1103/physrevd.83.073006
solves:
- P-reactor-antineutrino-anomaly
uses:
- precision_instrumentation_or_calibration
breaks_obstacle:
- stale-normalization-denominator-hides-coherent-deficit
depends_on: []
combines_with:
- ARXIV-1203.1669
provenance:
  memory_snapshot_sha: 578b5a1f06ca
  domain_engineer:
    role: eng-04
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 59.17
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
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
    exec_on: eng-06
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The predicted reactor antineutrino flux per fission was computed from ILL electron spectra converted via a phenomenological model of 30 effective beta branches, a procedure that obscured systematic errors in the daughter-nuclear charge distribution and used an outdated neutron mean lifetime of 926 s, locking the predicted rate at a value that made all short-baseline experiments appear broadly consistent with no oscillation [s:006][s:011][s:017].
- **What Changed:** The authors re-evaluated the antineutrino spectra by combining accurate ILL electron reference data with the full physical distribution of beta branches of all fission products from nuclear databases for ²³⁵U, ²³⁹Pu, ²⁴¹Pu, and ²³⁸U, and updated the neutron mean lifetime to its PDG average value of 885.7 s, raising the predicted cross section per fission by roughly 3% [s:006][s:012][s:017].
- **What Moved:** The weighted average of observed-to-predicted event ratios across short-baseline reactor experiments dropped to 0.943 ± 0.023, a 5.7% deficit significant at 98.6% C.L., which the authors named the reactor antineutrino anomaly [s:007].
- **One-Sentence Insight:** A ~3% upward revision of the predicted antineutrino flux, driven by a better nuclear-data conversion and a corrected neutron lifetime, turned an apparently consistent set of short-baseline measurements into a coherent ~6% deficit [s:007][s:012].
- **The Trick:** Recompute the predicted cross section per fission from first principles using complete fission-product beta-branch databases and updated fundamental constants, then re-evaluate every past experiment's observed/predicted ratio against the new prediction rather than trusting the old normalization [s:006][s:021][s:026].
- **Counterfactual:** Without the spectral re-evaluation, the Bugey-4 ratio would have remained in good agreement with the old prediction, and no anomaly would have been visible; the deficit only appears because the denominator (predicted rate) shifted upward while all measured event rates stayed fixed [s:024][s:026].

## 1. What Was the Problem?
Reactor antineutrino experiments at short baselines (15–100 m) had been measuring the ratio of observed to predicted inverse-beta-decay events for decades, and the results were broadly consistent with the no-oscillation hypothesis, though with a slight downward bias: the measured/expected ratio was 0.976 ± 0.024 [s:003]. The predicted antineutrino flux per fission was computed from ILL electron spectra measured in the 1980s, converted to antineutrino spectra via a phenomenological model of 30 effective beta branches adjusted to reproduce the total electron spectrum [s:011]. This conversion procedure was the sole basis for the predicted rate used by every short-baseline experiment. Meanwhile, long-baseline experiments like KamLAND and CHOOZ had established the three-flavor neutrino mixing framework with |Δm²₃₁| ≈ 2.4 × 10⁻³ eV² and Δm²₂₁/|Δm²₃₁| ≈ 0.032, leaving θ₁₃ as the least-constrained mixing angle [s:002][s:004]. The question was whether the slight short-baseline deficit was a real oscillation signal or an artifact of the flux prediction [s:003][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was not experimental precision but the theoretical prediction against which experiments were compared. The ILL electron spectra were converted to antineutrino spectra using 30 effective beta branches adjusted to fit the total electron spectrum, a phenomenological shortcut that obscured two systematic errors: at low energies, the treatment of the daughter-nuclear charge Z distribution was incomplete, and at high energies (E_ν > 4 MeV), only the mean dependence of Z on the beta-branch endpoint was used rather than the full distribution of contributing nuclei [s:011][s:012]. Additionally, the neutron mean lifetime had been updated from 926 s (used in the original ILL analysis) to 885.7 s, a change that increases the predicted cross section through the κ prefactor [s:017]. Because every experiment compared its measured rate to the same old prediction, a systematic error in the prediction was invisible — it simply shifted all experiments' ratios downward together, and the small individual deficits were not statistically compelling enough to demand a re-examination of the prediction itself [s:003][s:007].

## 3. What Solution Worked
The authors performed a complete re-evaluation of the reactor antineutrino spectra using a mixed approach: accurate ILL electron spectra as reference, combined with the full physical distribution of beta branches of all fission products from nuclear databases, replacing the 30-branch phenomenological model [s:006][s:012]. For ²³⁸U, which cannot be measured in thermal-neutron ILL flux, they used ab initio summation over all beta decays of fission products, with ~15% uncertainty acceptable because ²³⁸U contributes less than 10% of total fissions [s:013]. They also updated the cross-section prefactor κ using the PDG neutron lifetime of 885.7 s and λ = 1.2694, yielding κ = 0.956 × 10⁻⁴³ cm² [s:016][s:017]. The net effect was a +2.5% shift for ²³⁵U, +3.1% for ²³⁹Pu, +3.7% for ²⁴¹Pu, and +9.8% for ²³⁸U in the predicted cross section per fission [s:021]. They then recomputed the observed/predicted ratio for every major short-baseline experiment — Bugey-3, Bugey-4, ILL, Goesgen, Rovno, Krasnoyarsk, SRP — using the new predictions while keeping all measured event rates unchanged [s:022][s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Rebuild the antineutrino spectra from nuclear data.** Replace the 30-branch phenomenological conversion with a full summation over thousands of fission-product beta decays, anchored to ILL electron spectra, producing a ~3% higher flux for ²³⁵U, ²³⁹Pu, and ²⁴¹Pu [s:006][s:012].
2. **Update the cross-section prefactor.** Use the PDG neutron lifetime τ_n = 885.7 s and λ = 1.2694 to compute κ = 0.956 × 10⁻⁴³ cm², a small increase over the old value [s:016][s:017].
3. **Compute new predicted cross sections per fission.** For each fissile isotope, integrate the new spectrum S_k(E_ν) against the V−A cross section σ_{V-A}(E_ν), weighted by the fuel composition f_k of each experiment, yielding σ^{pred,new}_f values higher than old predictions by the per-isotope shifts of +2.5%, +3.1%, +3.7%, and +9.8% for ²³⁵U, ²³⁹Pu, ²⁴¹Pu, and ²³⁸U respectively [s:014][s:020][s:021].
4. **Re-evaluate every experiment's ratio.** Keep each experiment's measured event rate fixed, divide by the new predicted rate, and apply off-equilibrium corrections where justified (e.g., +1.0% for Bugey-3 at 300-day irradiation) [s:024][s:031].
5. **Construct a covariance-weighted average.** Build a 19-element vector of observed/predicted ratios with a 2.0% fully-correlated systematic uncertainty (from shared ILL beta-spectra normalization) plus experiment-specific correlated errors, yielding a weighted average R = 0.943 ± 0.023 [s:040][s:041].
6. **Interpret the deficit.** The 5.7% deficit is consistent with being independent of baseline distance (≥15 m), pointing to either a sterile neutrino with |Δm²_new| ≳ 1 eV² and sin²(2θ_new) ≈ 0.115, or a residual flux-prediction error, or a correlated experimental artifact [s:007][s:008].

## 5. Concrete Walkthrough / Core Equation
The core algebraic identity is the weighted-sum prediction of the cross section per fission: σ^{pred}_f = Σ_k f_k · σ^{pred}_{f,k}, where f_k are the fission fractions of each isotope and σ^{pred}_{f,k} is the isotope-specific predicted cross section. We verify this with the Bugey-4 fuel composition and old vs. new predictions. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Fuel fractions at Bugey-4 from [s:024]
f = np.array([0.538, 0.328, 0.056, 0.078])  # 235U, 239Pu, 241Pu, 238U

# Measured cross section per fission at Bugey-4 [s:023]
sigma_measured = 5.752  # 10^-43 cm^2/fission

# Old and new total predicted cross sections per fission [s:024][s:026]
sigma_pred_old = 5.850
sigma_pred_new = 6.102

# Per-isotope shift factors from [s:021]: +2.5%, +3.1%, +3.7%, +9.8%
shift = np.array([1.025, 1.031, 1.037, 1.098])

# Solve for old per-isotope values: f · sigma_old = sigma_pred_old
# and f · (sigma_old * shift) = sigma_pred_new
# Use least-squares to find sigma_old_per_isotope
A_stacked = np.vstack([f, f * shift])  # stack both constraints
b_stacked = np.array([sigma_pred_old, sigma_pred_new])
sigma_old_per_isotope, _, _, _ = np.linalg.lstsq(A_stacked, b_stacked, rcond=None)

# Verify weighted sums reproduce both totals
assert abs(np.dot(f, sigma_old_per_isotope) - sigma_pred_old) < 0.01
assert abs(np.dot(f, sigma_old_per_isotope * shift) - sigma_pred_new) < 0.01

# Verify Bugey-4 observed/predicted ratio with new prediction [s:026]
R_new = sigma_measured / sigma_pred_new
assert abs(R_new - 0.943) < 0.001, f"R_new {R_new:.4f} != 0.943"

# Verify old ratio was in good agreement (close to 1) [s:024]
R_old = sigma_measured / sigma_pred_old
assert abs(R_old - 0.983) < 0.005, f"R_old {R_old:.4f} not near 0.983"

print(f"sigma_old_per_isotope = {sigma_old_per_isotope}")
print(f"R_old = {R_old:.4f}, R_new = {R_new:.4f}")
```

The weighted sum σ^{pred}_f = Σ_k f_k σ_{f,k} is the key identity: changing the per-isotope predictions by a few percent propagates through the fuel-composition weights to shift the total predicted rate, which directly moves every experiment's observed/predicted ratio downward [s:020][s:021][s:026].

## 6. Verification & Where It Breaks
The anomaly's statistical significance rests on the assumption that the 2.0% fully-correlated systematic uncertainty (from shared ILL beta-spectra normalization) is the dominant correlated error across all 19 experiments [s:041]. If the true correlated systematic is larger, the 5.7% deficit loses significance; if smaller, it strengthens. The authors explicitly note that the deficit is consistent with being independent of baseline distance at distances ≳ 15 m, which is the signature required for a sterile neutrino with |Δm²| ≳ 1 eV² [s:007][s:008]. However, the authors themselves stress that alternative explanations remain viable: a correlated artifact in the experiments, or a residual error in the antineutrino flux prediction itself [s:008]. The ²³⁸U spectrum carries ~15% uncertainty from ab initio calculations, and while its small fission-fraction contribution (<10%) limits its impact, improvements in ²³⁸U nuclear data (e.g., from FRM II measurements) could shift the total prediction [s:013]. The neutron lifetime controversy (τ_n = 885.7 s vs. 878 s vs. 881.4 s) introduces a further ~0.5% uncertainty in κ, which would partially close or widen the gap depending on which value is adopted [s:018][s:019]. The CHOOZ experiment's reliance on the Bugey-4 measured cross section as its prediction (rather than a theoretical prediction) means its ratio must be reinterpreted in light of the new flux calculation, adding a layer of model dependence [s:037][s:038].
