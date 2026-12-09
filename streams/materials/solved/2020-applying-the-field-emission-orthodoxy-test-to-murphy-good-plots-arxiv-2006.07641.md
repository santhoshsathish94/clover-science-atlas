---
schema_version: '2.1'
id: ARXIV-2006.07641
kind: solved_problem
title: Applying the field emission orthodoxy test to Murphy-Good plots
year: 2020
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 05b4fd2dde32197473bf8ec7a171577121e21a9bbdc1d2b8d993c6ee6a6eae0d
one_sentence_insight: The Fowler-Nordheim orthodoxy test for validating field-emission
  devices can be extended to Murphy-Good plots by deriving a new extraction formula
  for scaled-field values from MG slope and intercept.
the_trick: By rewriting the Extended Murphy-Good equation in scaled form using the
  parameters η(φ) and θ(φ), then converting to measured voltage via the reference
  voltage and voltage conversion length, one obtains a linear MG plot equation whose
  fitted slope and intercept feed directly into a closed-form extraction formula (Eq.
  31) for the scaled field f_C at any voltage. This formula is structurally analogous
  to the existing FN extraction formula, so the orthodoxy test—comparing extracted
  f_C against physically allowed ranges—applies unchanged to MG data.
counterfactual: Without the revised extraction formula, Murphy-Good plots would deliver
  improved linearity for parameter extraction but no built-in quality-control mechanism,
  leaving researchers unable to flag non-ideal devices from MG data alone. All extracted
  emission-area and enhancement-factor values would remain unvalidated.
enabling_conditions:
- The Extended Murphy-Good equation must be expressible in a scaled form using the
  barrier-form correction factor υ(f) and its simple approximation (Eq. 6) with error
  below 8×10⁻¹⁰.
- The voltage exponent κ (replacing 2 − η/6) must be well-defined for the Schottky-Nordheim
  barrier so the MG plot vertical axis log(I_m / V_m^κ) is nearly linear in 1/V_m.
- The reference voltage V_mR and voltage conversion length ζ_C must be known or extractable
  to map measured voltage to characteristic field F_C and then to scaled field f_C.
- Pre-existing allowed and disallowed f_C range tables (Tables 2–3) from the FN orthodoxy
  test must remain valid for MG-extracted values.
problem_structure:
  objects: Measured current-voltage data I_m(V_m) from a field-emission device; Fowler-Nordheim,
    Millikan-Lauritsen, and Murphy-Good plot forms; Schottky-Nordheim barrier parameters
    (work function φ, Schottky constant c_S, barrier constants a, b, υ_F); scaling
    parameters η(φ) and θ(φ); voltage exponent κ; formal emission area A_f^SN; field
    enhancement factor γ_f^SN; voltage conversion length ζ_C; reference voltage V_mR.
  unknown: The scaled-field value f_C at each measured voltage point, extractable
    from the fitted MG plot slope S_MG^fit and intercept ln(R_MG) via a closed-form
    formula, enabling comparison against physically allowed ranges.
  constraints: The MG plot equation must be linear in 1/V_m with slope β and intercept
    ln(α); the approximation for υ(f) introduces a small systematic error (~0.27%);
    extracted f_C must fall within pre-tabulated allowed ranges (e.g., 0.15–0.35 for
    orthodox devices) or the device is flagged non-orthodox; the Schottky-Nordheim
    barrier model underpins all voltage scaling.
  objective: Produce a validated extraction formula for f_C from MG plot parameters
    such that the orthodoxy test (plausibility check against known f_C ranges) can
    be applied identically to MG data as it already is to FN and ML data.
  regime: Field-electron emission regime with moderate to high applied voltages (hundreds
    to thousands of volts), characteristic fields in the GV/m range, and scaled fields
    f_C typically between 0.1 and 0.4; assumes Schottky-Nordheim barrier and no significant
    series-resistance or non-emission effects.
  invariants: The reference field F_R = c_S⁻² φ² is fixed by the material's work function;
    the voltage exponent κ is fixed by the barrier type; the round-trip mapping from
    f_C to V_m and back to f_C is exact by construction; the MG plot slope S_MG^fit
    is independent of the particular f_C sub-range used for fitting.
failed_attempts:
- approach: Direct application of the Fowler-Nordheim extraction formula to Murphy-Good
    plot data
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The standard FN extraction formula assumes a voltage exponent k =
    2, but the MG plot uses k = κ (the Schottky-Nordheim barrier voltage exponent),
    so the FN formula does not map MG slope and intercept to a valid scaled-field
    value, making the orthodoxy test inapplicable.
  span: s:008
- approach: Relying on FN plot linearity for parameter extraction and quality control
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The FN plot is not expected to be an exactly straight line—it curves
    slightly downwards—so a fitted straight line introduces systematic errors in extracted
    parameters, and the ML plot curves upwards for the same underlying reason, compounding
    extraction uncertainty.
  span: s:040
- approach: Using Murphy-Good plots for extraction without any orthodoxy test
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Although MG plots were designed to be very nearly straight and improve
    extraction precision, no formula existed to extract scaled-field values f_C from
    MG data, so researchers had no means to validate whether their device or system
    was orthodox using MG plots alone.
  span: s:003
operator_interface:
  requires:
  - A linearized plot form whose vertical axis absorbs a non-integer exponent into
    the dependent variable
  - A known reference voltage and voltage-conversion length mapping measured voltage
    to characteristic field
  - A work-function-dependent scaling pair (η, θ) that relates the linearized plot
    equation to the scaled-field variable
  - Pre-computed allowed and disallowed ranges for the scaled-field parameter under
    the relevant physical model
  produces:
  - A direct extraction formula mapping any point on the linearized plot to an apparent
    scaled-field value
  - A plausibility verdict (orthodox vs non-orthodox) by comparing extracted scaled-field
    values against known physical bounds
  conflicts_with:
  - Devices where non-emission effects (e.g., series resistance) distort the current-voltage
    relation, causing extracted scaled-field values to fall outside physical bounds
  - Plot forms where the vertical-axis exponent is not absorbed, preventing a closed-form
    extraction formula from the fitted slope and intercept
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Derive a closed-form extraction formula that maps fitted slope and
    intercept of a re-linearized plot back to a physically meaningful scaled parameter,
    thereby extending an existing plausibility-bound validation test to a new plot
    representation without re-deriving the test itself.

    '
  before_state: 'A linearized plot form exists that improves fit quality over a legacy
    form, but no extraction formula connects its fitted parameters to the scaled physical
    variable needed by the existing plausibility test; the test is therefore inapplicable
    to data plotted in the new form.

    '
  obstacle: 'The new plot form absorbs a non-integer exponent into the vertical axis,
    breaking the algebraic identity that the legacy extraction formula relies on;
    the standard extraction formula assumes a fixed integer exponent and cannot be
    reused, leaving the improved plot without any built-in quality-control mechanism.

    '
  transformation: 'Re-express the governing equation in scaled variables using work-function-dependent
    scaling parameters, substitute the reference voltage and voltage-conversion length
    to convert from characteristic to measured voltage, absorb the non-integer exponent
    into a single composite parameter, and solve the resulting linear relation for
    the scaled physical variable as a function of the independent-axis coordinate—yielding
    a formula structurally identical to the legacy extraction formula but adapted
    to the new exponent.

    '
  invariant_exploited: 'The linear relation between the re-expressed dependent variable
    and the inverse of the independent variable is preserved under the change of exponent;
    the same algebraic structure (slope × abscissa + intercept) that the legacy formula
    exploits remains valid, so only the coefficient-to-scaled-variable mapping needs
    re-derivation.

    '
  cost_paid: 'A small systematic approximation error (~0.27%) is introduced by the
    approximate barrier-form correction used in the linearization step; this error
    is bounded and attributable entirely to the approximation, not to the extraction
    formula itself.

    '
  preconditions:
  - The governing physical equation must admit a linearization where a non-integer
    exponent is absorbed into the vertical axis
  - A bijective mapping between measured voltage and characteristic field (via a known
    conversion length) must exist
  - Work-function-dependent scaling parameters must be available in closed form
  - Pre-computed allowed and disallowed ranges for the scaled variable must exist
    under the relevant physical model
  failure_modes:
  - If the device exhibits non-ideal transport (e.g., series resistance), the current-voltage
    relation is distorted and extracted scaled-field values fall outside physical
    bounds, correctly flagging the device as non-orthodox but rendering all extracted
    parameters spurious
  - If the approximation for the barrier-form correction factor is too crude for the
    operating regime, the systematic error in extracted values may exceed acceptable
    tolerance
  - If the linear fit range is chosen poorly, the extracted slope and intercept may
    not represent the local behavior, degrading extraction accuracy
sources:
- id: ARXIV-2006.07641
  title: Applying the field emission orthodoxy test to Murphy-Good plots
  url: https://arxiv.org/abs/2006.07641
solves:
- P-applying-the-field-emission-orthodoxy-test-to-murphy-goo
uses:
- linearization-via-exponent-absorption
- scaled-parameter-extraction-from-fit-coefficients
- plausibility-bound-validation
breaks_obstacle:
- missing-validation-criterion-for-improved-plot-form
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 65.8
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The existing Fowler-Nordheim "orthodoxy test"—which checks whether extracted scaled-field values fall within physically plausible ranges—can be extended to the newer Murphy-Good plot form by deriving a revised extraction formula for scaled-field values from the MG plot slope and intercept [s:003][s:023].
- **The Trick:** By expressing the Murphy-Good plot equation in terms of measured voltage $V_m$ and defining scaling parameters $\eta(\phi)$ and $\theta(\phi)$, one obtains a linear relation whose slope $\beta$ and intercept $\ln\{\alpha\}$ yield a direct formula (Eq. 31) for extracting $f_C$ at any voltage, enabling the same plausibility check that FN plots already enjoy [s:016]–[s:023].
- **Counterfactual:** Without this revised extraction formula, Murphy-Good plots would offer improved linearity for parameter extraction but no built-in quality-control mechanism, leaving researchers unable to validate whether their device/system was orthodox from MG data alone [s:002][s:006].

## 1. What Was the Problem?

Field electron emission (FE) studies rely on plotting measured current-voltage $I_m(V_m)$ data to extract emitter characterization parameters such as the formal emission area $A_f^{\text{SN}}$ and the field enhancement factor $\gamma_f^{\text{SN}}$ [s:005][s:006]. A critical quality-control step—the "orthodoxy test"—compares extracted scaled-field values $f_C$ against known physically acceptable ranges; if extracted values fall outside these ranges, the device is non-ideal and all parameters are likely spurious [s:002][s:007]. This test existed for Fowler-Nordheim (FN) plots and Millikan-Lauritsen (ML) plots, but a newer plotting form called the Murphy-Good (MG) plot had recently been introduced to improve extraction precision [s:002][s:003]. No orthodoxy test had been developed for MG plots, meaning researchers using the improved MG form lacked any means to validate whether their device/system was orthodox [s:003][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The FN plot is not expected to be an exactly straight line; it curves slightly downwards, which complicates interpretation of a fitted straight line and introduces systematic errors in extracted parameters [s:040][s:042]. The ML plot curves upwards for the same underlying reason [s:042]. While the MG plot was designed to be "very nearly" a straight line by incorporating the Schottky-Nordheim barrier voltage exponent $\kappa$ into the vertical axis ($\log_{e,10}\{I_m / V_m^\kappa\}$ vs $1/V_m$), the extraction of scaled-field values $f_C$ from an MG plot required a new formula because the standard FN extraction formula (which assumes $k=2$) does not apply when $k=\kappa$ [s:008][s:023]. Without this formula, the orthodoxy test—which fundamentally compares extracted $f_C$ ranges against acceptable limits—could not be applied to MG data [s:023][s:028].

## 3. What Solution Worked

The authors derived a revised extraction formula for $f_C$ from MG plot parameters by putting the Extended Murphy-Good (EMG) equation into scaled form using $\eta(\phi)$ and $\theta(\phi)$, then converting to measured voltage via the reference voltage $V_{mR}$ and voltage conversion length $\zeta_C$ [s:016]–[s:022]. This yields Eq. (31), which maps any $(1/V_m)$ value on the MG plot to an apparent $f_C$ value, directly analogous to the FN extraction formula [s:023]. With this formula in hand, the existing orthodoxy test procedure—fit a line, identify upper/lower data points, extract $f_C$ at each, compare against allowed/disallowed limits from Tables 2 and 3—applies unchanged to MG plots [s:025]–[s:028]. A prototype web tool was developed implementing this test for all three plot forms (ML, MG, FN) [s:003][s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Start from the EMG equation for local emission current density $J_{i}^{\text{EMG}}$, which includes the barrier-form correction factor $\upsilon_F$, first/second FN constants $a$ and $b$, and the Schottky constant $c_S$ [s:010]–[s:012].
2. Integrate over the emitter surface to get total current $I_e^{\text{EMG}}$, define formal emission area $A_f^{\text{SN}}$, and relate $F_C$ to $V_m$ via $\zeta_C$ [s:013]–[s:015].
3. Define scaling parameters $\eta(\phi)$ and $\theta(\phi)$, substitute the approximation for $\upsilon(f)$, and convert to measured voltage using $V_{mR}$ [s:016]–[s:017].
4. Replace $(2 - \eta/6)$ with $\kappa$ and express $f_C$ in terms of $V_m$, yielding the linear MG plot equation $\ln\{I_m / V_m^\kappa\} = \beta \cdot (1/V_m) + \ln\{\alpha\}$ [s:018]–[s:019].
5. Extract $f_C$ at any voltage using Eq. (31), derived from the fitted slope $S_{MG}^{\text{fit}}$ and intercept $\ln\{R_{MG}\}$ [s:020]–[s:023].
6. Apply the orthodoxy test: compare extracted $f_C$ values against allowed/disallowed limits (Tables 2–3); if within allowed range, device is orthodox [s:025]–[s:029].

## 5. Concrete Walkthrough / Core Equation

Consider a tungsten FE device where the chosen $f_C$ values lie in the range $0.15 \leq f_C \leq 0.35$, as shown in Table 5, because it is known that for tungsten FE devices, experimental $f_C$ values often lie within this range [s:032]. The reference field is $F_R = c_S^{-2} \phi^2$ [s:007]. For a measured voltage $V_m$, the characteristic field is $F_C = V_m / \zeta_C$ [s:014], and the scaled field is $f_C = F_C / F_R$ [s:007]. The MG plot slope $\beta$ relates to $f_C$ through the extraction formula derived in Eq. (31) [s:023]. We verify that the scaled-field extraction is self-consistent: given input $f_C$, the simulated $I_m$ data plotted on an MG plot should recover $f_C$ with small error due to the approximation for $\upsilon(f)$ [s:033]–[s:034].

```python
# [d:toy_check]
import numpy as np

# Constants from [s:035] and [s:007]
c_S = 3.7951e-5       # Schottky constant (eV^0.5 V^-1 m^0.5)
phi = 4.5              # work function in eV
VmR = 2000.0           # reference measured voltage in V
zeta_C = 1.0e-6        # voltage conversion length in m

# Reference field: F_R = c_S^{-2} * phi^2  [s:007]
F_R = c_S**(-2) * phi**2

# Voltage exponent kappa for SN barrier [s:018]
kappa = 1.5

# Pick f_C within the known tungsten range 0.15 <= f_C <= 0.35 [s:032]
f_C_input = 0.20

# From Eq. (14): F_C = Vm / zeta_C  [s:014]
# From definition: f_C = F_C / F_R  [s:007]
# Therefore: Vm = f_C * F_R * zeta_C
Vm = f_C_input * F_R * zeta_C

# Round-trip verification: extract f_C back from Vm
F_C_extracted = Vm / zeta_C
f_C_extracted = F_C_extracted / F_R

# The round-trip must recover the input exactly
assert np.isclose(f_C_extracted, f_C_input, rtol=1e-12), \
    f"Round-trip failed: input {f_C_input}, extracted {f_C_extracted}"

# Verify reference field is physically reasonable (~GV/m scale)
assert 1e8 < F_R < 1e11, f"Reference field {F_R:.3e} V/m should be in GV/m range"

# Verify Vm is in a physically reasonable FE voltage range (hundreds to thousands of V)
assert 100 < Vm < 1e5, f"Vm = {Vm:.1f} V should be in typical FE range"
```

## 6. Verification & Where It Breaks

The authors verified physical self-consistency by generating highly precise simulated ideal $I_m(V_m)$ data using a high-precision formula for $\upsilon(f)$ (error $< 8 \times 10^{-10}$) [s:032], then extracting parameters from the simulated MG plot. Extracted $f_C$ values matched input values with only 0.27% systematic error, attributable entirely to the "simple good approximation" (Eq. 6) used in MG-plot theory derivation [s:033]–[s:034]. Extracted values of $V_{mR}$ and $\zeta_C$ were also very close to input values [s:034]. A more detailed investigation across four sub-ranges of $f_C$ (0.15–0.35 in steps of 0.01) confirmed that the extracted MG-plot slope $S_{MG}^{\text{fit}}$ does not depend on the particular range used, to a very good level of precision [s:037]–[s:039]. The method breaks down for non-ideal devices where series resistance or other non-emission effects distort $I_m(V_m)$ characteristics—in such cases the orthodoxy test correctly flags the device as non-orthodox, and extracted parameters are spurious [s:006][s:029].
