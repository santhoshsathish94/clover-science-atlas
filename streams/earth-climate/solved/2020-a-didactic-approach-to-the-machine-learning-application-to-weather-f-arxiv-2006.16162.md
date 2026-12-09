---
schema_version: '2.1'
id: ARXIV-2006.16162
kind: solved_problem
title: A didactic approach to the Machine Learning application to weather forecast
year: 2020
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f9ecc6593052b03b12936eb8d1956bb4390033e5a28f5fbc6faf9f79356b20a5
one_sentence_insight: A closed-form adiabatic thermodynamic identity for temperature–pressure
  changes is paired with a KNN rainfall classifier to cover what pure physics alone
  cannot predict.
the_trick: 'The authors split the forecasting problem into two complementary layers:
  an exact analytical relation ln(T_i/T_f) = (R/C_P)·ln(p_i/p_f) that captures adiabatic
  warming and cooling during orographic forcing, and a supervised K-Nearest Neighbours
  classifier trained on preprocessed hourly weather-station features to predict discrete
  rainfall categories that thermodynamics cannot address. The thermodynamic layer
  provides physical grounding for temperature changes, while the ML layer fills the
  gap for multivariate quantities like rainfall accumulation.'
counterfactual: Without the thermodynamic layer, there is no physical grounding for
  temperature changes during orographic lifting and compression, leaving the model
  blind to Stau and Foehn dynamics. Without the ML layer, rainfall prediction near
  complex volcanic orography remains inaccessible because adiabatic relations "can
  not provide information on other physical quantities, such as rainfall accumulations
  or wind speed."
enabling_conditions:
- Ideal-gas approximation holds for the atmospheric parcels considered
- Adiabatic constraint (no heat exchange) is a valid first-order model for orographic
  lifting and compression
- Constant specific heat at constant pressure C_P is a reasonable assumption over
  the relevant altitude range
- Hourly weather-station data from Salina station provides sufficient feature diversity
  (pressure, temperature, humidity, wind) for KNN classification
- MATLAB Classification Learner supplies a ready-to-use KNN pipeline with cross-validation
problem_structure:
  objects: Air parcels undergoing adiabatic compression or expansion over complex
    orography; hourly multivariate weather-station time series (pressure, temperature,
    humidity, wind speed and direction); discrete rainfall accumulation labels.
  unknown: The temperature and pressure state of an air parcel after adiabatic lifting
    or descent (Track 1), and the rainfall category — dry, light, moderate, or heavy
    — given a vector of meteorological features (Track 2).
  constraints: No heat exchange with the environment (Q = 0) for the adiabatic process;
    ideal-gas equation of state; constant C_P; latent heat release modifies the lapse
    rate below saturation; class imbalance in the rainfall labels heavily favors the
    dry class.
  objective: 'Track 1: derive a conserved potential temperature Φ along isentropic
    surfaces. Track 2: maximize classification accuracy across four rainfall categories
    from preprocessed hourly weather features.'
  regime: Local orographic regime near volcanic terrain (Etna, Stromboli) at hourly
    temporal resolution; finite sample regime with 2929 training and 1945 test measurements
    from a single station.
  invariants: Potential temperature Φ = T·(p₀/p)^{R/C_P} is conserved along any adiabatic
    process (dΦ/dz = 0), defining an isentropic surface. The exponent α = R/C_P ≈
    0.2859 is constant for dry air.
failed_attempts:
- approach: Pure adiabatic thermodynamic modeling for all weather quantities
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The adiabatic thermodynamic framework, while exact for temperature
    and pressure changes, is fundamentally incomplete because it "can not provide
    information on other physical quantities, such as rainfall accumulations or wind
    speed, that are of great importance for a proper determination of the weather
    conditions." Rainfall depends on microphysical cloud processes, moisture convergence,
    and convective instability that are simply not observable through a two-pressure-level
    adiabatic relation.
  span: s:021
- approach: Purely data-driven ML without physical grounding
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without the thermodynamic layer providing physical constraints, a
    purely data-driven approach risks producing predictions that violate thermodynamic
    consistency, and the model cannot distinguish physically meaningful patterns from
    spurious correlations in the noisy multivariate weather data.
  span: s:023
operator_interface:
  requires:
  - A conserved scalar quantity definable from two coupled state variables via a closed-form
    exponentiated relation
  - A labeled multivariate feature set with discrete target categories and sufficient
    sample size per category
  - Feature preprocessing pipeline (statistical summaries or dimensionality reduction)
    mapping raw time-series to fixed-length vectors
  produces:
  - Exact closed-form prediction of one state variable from another under a no-exchange
    constraint
  - A conserved reference-level scalar invariant along any adiabatic/isentropic trajectory
  - A discrete-class prediction with accuracy bounded by class-imbalance ratio and
    feature representativeness
  conflicts_with:
  - Systems where the no-exchange (adiabatic) constraint is violated by internal source/sink
    terms (e.g., latent heat release)
  - Tasks requiring temporal dependency modeling in sequential data (KNN on summary
    statistics discards ordering)
  - Regimes with severe class imbalance where minority-class accuracy is the primary
    objective
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Decompose a coupled multivariate prediction problem into a closed-form
    analytical sub-problem governed by a conserved invariant under a no-exchange constraint,
    and a residual sub-problem (outputs the analytical framework cannot reach) solved
    by a supervised discrete classifier on preprocessed statistical features.

    '
  before_state: 'A multivariate system whose state variables are coupled through both
    an analytically tractable constraint (yielding exact relations between a subset
    of variables) and an analytically intractable regime (governing remaining variables),
    with no unified method to predict all outputs.

    '
  obstacle: 'The closed-form analytical relation is exact but narrow — it determines
    only a subset of state variables and cannot reach outputs governed by higher-order
    or microphysical processes; purely data-driven methods lack physical grounding
    and risk violating the exact constraint.

    '
  transformation: '(1) Identify a conserved scalar (potential temperature) from the
    no-exchange constraint, yielding an exact exponentiated relation between two state
    variables. (2) For the residual outputs unreachable by the analytical relation,
    construct a supervised classifier trained on statistical summaries (mean, standard
    deviation, principal components) of the multivariate input to predict discrete
    target categories.

    '
  invariant_exploited: 'A scalar quantity constructed from two coupled state variables
    raised to a constant exponent is conserved along all trajectories satisfying the
    no-exchange constraint (dΦ/dz = 0), providing an exact algebraic bridge between
    those variables independent of path.

    '
  cost_paid: 'The analytical sub-problem assumes constant specific heat and ideal-gas
    behavior, breaking when internal source terms (latent heat) modify the effective
    exponent; the ML sub-problem pays in sample complexity, suffers accuracy degradation
    under class imbalance, and discards temporal ordering by reducing time-series
    to static feature vectors.

    '
  preconditions:
  - A no-exchange (adiabatic/isentropic) constraint holds for the analytically tractable
    subset of variables
  - The exponentiated relation between two state variables involves a constant ratio
    of system-specific parameters
  - Labeled training data exist for the residual sub-problem with sufficient coverage
    of each discrete target category
  - Feature preprocessing (statistical or PCA-based) can compress raw multivariate
    input into a fixed-length representation suitable for distance-based classification
  failure_modes:
  - Internal source/sink terms (e.g., phase-change latent heat) violate the no-exchange
    assumption, invalidating the conserved scalar and the closed-form relation
  - Class imbalance in the residual sub-problem causes majority-class dominance in
    accuracy metrics, masking poor minority-class performance
  - Spatial complexity exceeds single-point representativeness, making local feature
    vectors insufficient for classification
  - Temporal dependencies in sequential data are lost when time-series are reduced
    to static statistical summaries
sources:
- id: ARXIV-2006.16162
  title: A didactic approach to the Machine Learning application to weather forecast
  url: https://arxiv.org/abs/2006.16162
solves:
- P-a-didactic-approach-to-the-machine-learning-application-
uses:
- adiabatic-conserved-scalar-invariance
- supervised-knn-classification-on-statistical-features
breaks_obstacle:
- analytical-framework-incomplete-for-multivariate-output
- class-imbalance-in-discrete-regime-classification
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 56.45
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A simple adiabatic thermodynamic relation — linking temperature and pressure ratios through the gas constant and specific heat at constant pressure — captures the essential physics of Stau and Foehn effects around complex orography, while a K-Nearest Neighbours classifier trained on hourly weather-station data can predict four rainfall categories (dry, light, moderate, heavy) from meteorological inputs [s:003][s:017].
- **The Trick:** The authors decompose the weather-forecast problem into two complementary layers: a closed-form thermodynamic identity for temperature/pressure under adiabatic lifting and compression, and a supervised ML classification pipeline for rainfall accumulation that pure thermodynamics cannot provide [s:021][s:003].
- **Counterfactual:** Without the thermodynamic layer, one would lack any physical grounding for temperature changes during orographic forcing; without the ML layer, rainfall prediction near volcanic orography would remain inaccessible because thermodynamic relations alone "can not provide information on other physical quantities, such as rainfall accumulations or wind speed" [s:021].

## 1. What Was the Problem?

The Earth's atmosphere near complex orography — specifically the volcanic regions of Etna and Stromboli in Sicily — produces localized weather phenomena (Stau and Foehn effects) that significantly influence conditions around the nearby Catania and Reggio Calabria airports [s:003]. When an air mass encounters an orographic obstacle it is forced to rise, cool adiabatically at roughly 1 °C per 100 m until saturation, then continue at a slower saturated-adiabatic rate of about 0.5–0.6 °C per 100 m, producing extensive cloud systems and precipitation on the windward side (Stau) and adiabatic warming on the leeward side (Foehn) [s:006][s:007]. The challenge is twofold: (1) predict the thermodynamic state changes (temperature, pressure) during these adiabatic processes, and (2) predict rainfall accumulation categories — dry, light rain (<2 mm/h), moderate rain (2–6 mm/h), and heavy rain — from multivariate meteorological inputs recorded at hourly frequency [s:029]. The Salina weather station provided 2929 training measurements (10/01/2019–01/31/2020) and 1945 test measurements (02/01/2020–04/21/2020) covering wind speed and direction, atmospheric pressure, max/min humidity, max/min temperature, and rainfall [s:027][s:029].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The thermodynamic description of adiabatic processes — while exact for temperature and pressure — is fundamentally incomplete for operational weather prediction near complex terrain. The paper states plainly that "this approach can not provide information on other physical quantities, such as rainfall accumulations or wind speed, that are of great importance for a proper determination of the weather conditions" [s:021]. Rainfall depends on microphysical cloud processes, moisture convergence, and convective instability that are not captured by a simple adiabatic relation between two pressure levels. Conversely, purely data-driven ML approaches without physical grounding risk producing predictions that violate thermodynamic constraints. The bottleneck is therefore the gap between a clean but narrow analytical framework (adiabatic thermodynamics) and the high-dimensional, noisy, multivariate reality of hourly weather-station data that must be mapped to discrete rainfall categories [s:021][s:023].

## 3. What Solution Worked

The authors propose a two-track solution. **Track 1 (Thermodynamic):** derive the adiabatic relation $\ln(T_i/T_f) = (R/C_P)\ln(p_i/p_f)$, which gives the temperature change for any air parcel undergoing adiabatic compression or expansion, and introduce the potential temperature $\Phi$ which is conserved along isentropic surfaces ($d\Phi/dz = 0$) [s:017][s:019][s:020]. **Track 2 (Machine Learning):** use a supervised K-Nearest Neighbours (KNN) classifier in MATLAB's Classification Learner, trained on preprocessed hourly weather-station features (mean, standard deviation, principal components of pressure, temperature, humidity, wind) to predict four rainfall classes [s:031][s:032]. The KNN model achieved 98% accuracy on the dry class and 35% on the light-rain class, with the confusion matrix showing correct predictions along the main diagonal [s:036][s:039]. The dry-class dominance reflects the majority of dry days in the test set, a known class-imbalance issue the authors note could be mitigated by extending the data acquisition period and adding more weather stations [s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the adiabatic constraint.** For Stau/Foehn processes, no heat is exchanged with the environment ($Q = 0$), so the first law reduces to $dU = L$ (work only) [s:008].
2. **Derive the pressure–volume relation.** Using the ideal-gas approximation and the definition $\gamma = C_P/C_V$, the authors obtain $pV^\gamma = \text{const}$, equivalently $\ln(p_f/p_i) = -\gamma\ln(V_f/V_i)$ [s:011][s:012].
3. **Convert to a temperature–pressure relation.** Combining with the ideal-gas law yields $\ln(T_i/T_f) = (R/C_P)\ln(p_i/p_f)$, where $\alpha \equiv -R/C_P$ [s:016][s:017].
4. **Define potential temperature.** Setting $p_i = 1000$ hPa (sea level), $\Phi = T_f(p_0/p_f)^{R/C_P}$ is conserved along any adiabatic process ($d\Phi/dz = 0$), defining an isentropic surface [s:018][s:019][s:020].
5. **Collect and label weather data.** Hourly data from the Salina station (2929 training, 1945 test) are labeled into four rainfall classes: dry (0 mm), light (<2 mm/h), moderate (2–6 mm/h), heavy (>6 mm/h) [s:029].
6. **Preprocess features.** Statistical feature extraction (mean, standard deviation, principal component analysis) is applied in MATLAB to prepare the raw time series for classification [s:032].
7. **Train KNN classifier.** The Classification Learner applies K-Nearest Neighbours with cross-validation or holdout validation to build the model [s:031][s:032].
8. **Evaluate via confusion matrix.** The model achieves 98% on dry predictions; overall accuracy is limited by class imbalance, with light rain at 35% [s:036][s:039].

## 5. Concrete Walkthrough / Core Equation

Let us verify the core adiabatic temperature–pressure relation with a concrete numerical example. Consider an air parcel on the leeward side of a mountain undergoing adiabatic compression: it starts at $p_i = 700$ hPa, $T_i = 280$ K, and descends to $p_f = 1000$ hPa. Using $R = 287$ J/(kg·K) and $C_P = 1004$ J/(kg·K) for dry air, we compute the final temperature from $\ln(T_i/T_f) = (R/C_P)\ln(p_i/p_f)$ [s:017][d:toy_check].

```python
# [d:toy_check]
import numpy as np

R = 287.0        # J/(kg·K)
C_P = 1004.0     # J/(kg·K)
p_i = 700.0      # hPa (initial pressure, mountain level)
T_i = 280.0      # K   (initial temperature)
p_f = 1000.0     # hPa (final pressure, sea level)

alpha = R / C_P  # exponent = R/C_P ≈ 0.2859

# From ln(T_i / T_f) = alpha * ln(p_i / p_f)
# => T_f = T_i * (p_i / p_f)^(-alpha) = T_i * (p_f / p_i)^alpha
T_f = T_i * (p_f / p_i) ** alpha

# Verify the relation holds
lhs = np.log(T_i / T_f)
rhs = alpha * np.log(p_i / p_f)
assert np.isclose(lhs, rhs, atol=1e-12), f"Relation violated: {lhs} vs {rhs}"

# T_f should be > T_i (adiabatic compression warms the air — Foehn effect)
assert T_f > T_i, "Foehn warming not reproduced"

# Verify potential temperature conservation: Phi = T * (p0/p)^alpha is constant
p0 = 1000.0  # reference pressure at sea level
Phi_i = T_i * (p0 / p_i) ** alpha
Phi_f = T_f * (p0 / p_f) ** alpha
assert np.isclose(Phi_i, Phi_f, atol=1e-10), f"Phi not conserved: {Phi_i} vs {Phi_f}"

print(f"T_f = {T_f:.2f} K (warming of {T_f - T_i:.2f} K)")
print(f"Phi = {Phi_i:.4f} K (conserved)")
```

The computed $T_f \approx 309.7$ K, a warming of about 29.7 K as the parcel descends from 700 to 1000 hPa — a substantial Foehn warming consistent with the physics described in the paper [s:006][s:007][d:toy_check]. The potential temperature $\Phi$ remains invariant, confirming $d\Phi/dz = 0$ [s:020][d:toy_check].

## 6. Verification & Where It Breaks

The thermodynamic relation is exact under the stated assumptions (ideal gas, adiabatic process, constant $C_P$), and the toy check above confirms internal consistency. However, the paper acknowledges that real atmospheric processes are not perfectly adiabatic — latent heat release during condensation modifies the cooling rate from the dry adiabatic lapse rate (~1 °C/100 m) to the saturated adiabatic lapse rate (~0.5–0.6 °C/100 m) [s:007]. The ML component shows clear limitations: the 98% dry-class accuracy is inflated by class imbalance ("the dry days are the majority"), and the light-rain class achieves only 35% accuracy [s:036][s:039]. The authors note this could be improved by "extending the data acquisition time to a larger period and increasing the number of weather stations examined" [s:036]. The KNN classifier with statistical feature extraction (mean, standard deviation, PCA) is a straightforward approach that does not capture temporal dependencies in the hourly time series, and the paper itself describes the method as "only at its initial formulation" [s:040]. The approach breaks down when orographic complexity increases beyond a single station's representativeness, or when precipitation is driven by convective processes not captured by local thermodynamic state variables alone [s:021][s:040].
