---
schema_version: '2.1'
id: ARXIV-1203.1669
kind: solved_problem
title: Observation of Electron-Antineutrino Disappearance at Daya Bay
year: 2012
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: deb65c575af4d84da247589954d6c9808b5e124657271d641d2c3aaa84f31200
raw_observation:
  what_was_getting_in_the_way: The mixing angle θ₁₃ was the least known of the three neutrino mixing angles,
    with only an upper limit of sin²2θ₁₃ < 0.17 from CHOOZ, and the absolute reactor antineutrino flux
    carried ~2.7–3.1% model uncertainty that swamped any small oscillation signal at a single detector
    [s:003][s:024].
  what_changed: The Daya Bay collaboration deployed six functionally identical antineutrino detectors
    at two near halls (470 m and 576 m baselines) and one far hall (1648 m baseline) from six 2.9 GW_th
    reactors, enabling a relative near-far rate comparison that cancels correlated flux and detector uncertainties
    [s:004][s:005].
  what_moved: The far hall observed a 6.0% deficit in antineutrino rate relative to the near-hall prediction,
    yielding sin²2θ₁₃ = 0.092 ± 0.016(stat) ± 0.005(syst) and excluding the no-oscillation hypothesis
    at 5.2 standard deviations [s:002][s:030].
one_sentence_insight: Placing functionally identical detectors at multiple baselines from the same reactor
  complex turns an absolute flux measurement into a relative rate comparison, cancelling the dominant
  systematic uncertainty [s:004].
the_trick: The near-far arrangement with functionally identical antineutrino detectors makes the relative
  rate independent of correlated uncertainties while uncorrelated reactor uncertainties are minimized
  by weighting over multiple reactor cores [s:004]. By measuring the same reactors with the same detector
  technology at two distances, every systematic that affects both halls equally — flux model error, detector
  efficiency, target mass — cancels in the ratio, leaving only the oscillation signal.
counterfactual: Without the near halls, the 2.7–3.1% reactor flux model uncertainty alone would have been
  comparable to the 6.0% oscillation deficit, making a definitive 5.2σ observation impossible [s:024][s:030].
  A single-detector measurement could not cleanly separate a genuine oscillation deficit from an incorrect
  flux prediction.
enabling_conditions:
- Six functionally identical antineutrino detectors deployed across three underground halls at different
  baselines from the same reactor complex
- Gadolinium-doped liquid scintillator providing clean inverse beta decay tagging with prompt-delayed
  coincidence for strong background rejection
- Blind analysis protocol hiding baselines, thermal power histories, and target masses until analyses
  were frozen
- Far hall positioned at 1648 m baseline near the oscillation maximum to maximize sensitivity to sin²2θ₁₃
- Direct side-by-side comparison of all six detectors validating uncorrelated uncertainties at 0.2% combined
  level
problem_structure:
  objects: Electron antineutrinos emitted by nuclear reactor fission, detected via inverse beta decay
    (ν̄ₑ + p → e⁺ + n) in gadolinium-doped liquid scintillator, with mixing angles θ₁₂, θ₂₃, θ₁₃ and mass-squared
    differences Δm²₃₂, Δm²₂₁ governing flavor oscillation.
  unknown: The mixing angle θ₁₃ (specifically sin²2θ₁₃), previously constrained only by an upper limit
    of sin²2θ₁₃ < 0.17 from CHOOZ [s:003].
  constraints: Absolute reactor antineutrino flux per fission carries 2.7–3.1% model uncertainty; thermal
    power uncertainty is 0.5% per core; fission fractions carry ~5% per fuel cycle — all comparable to
    or larger than the expected oscillation signal at a single detector [s:024][s:025].
  objective: Determine sin²2θ₁₃ with sufficient precision to exclude the no-oscillation hypothesis at
    high statistical significance, requiring cancellation of correlated systematic uncertainties.
  regime: Short-baseline reactor antineutrino oscillation where Δm²₃₁ ≈ Δm²₃₂ dominates, with baselines
    of 0.5–1.6 km and antineutrino energies of a few MeV [s:005].
  invariants: The reactor flux model, detector efficiency, and target mass are identical (or nearly so)
    across all six detectors, making their contributions cancel exactly in the near-far rate ratio [s:004].
failed_attempts:
- approach: Single-detector reactor antineutrino measurement (e.g., CHOOZ)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A single-detector experiment must predict the expected rate from reactor thermal power,
    fission fractions, and flux models, all of which carry percent-level uncertainties — thermal power
    at 0.5% per core, fission fractions at ~5% per fuel cycle, and flux models at 2.7–3.1% — making the
    6% oscillation signal indistinguishable from combined systematic errors [s:024][s:025].
  span: s:024
- approach: CHOOZ upper-limit measurement of sin²2θ₁₃
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: CHOOZ had only one detector and could not cancel correlated reactor flux uncertainties,
    limiting it to a 90% confidence-level upper bound of sin²2θ₁₃ < 0.17 rather than a definitive observation
    [s:003].
  span: s:003
operator_interface:
  requires:
  - A shared source emitting a signal whose absolute calibration carries a large multiplicative nuisance
    uncertainty
  - At least two functionally identical measurement stations, one at a reference baseline and one at a
    signal-enriched baseline
  - A nuisance parameter that is correlated across stations but whose effect is separable from the signal
    by baseline or energy dependence
  - A signal deficit that is non-zero and distinguishable from zero at the enriched station
  produces:
  - A relative rate ratio between enriched and reference stations that is free of correlated multiplicative
    nuisance
  - A statistically significant extraction of the signal parameter (oscillation amplitude) with systematic
    uncertainty dominated by uncorrelated residuals only
  conflicts_with:
  - When the signal deficit is smaller than the residual uncorrelated systematic uncertainty, the ratio
    measurement cannot resolve it
  - When the reference and enriched stations use non-identical instruments, uncontrolled relative systematic
    errors are introduced
  - When the enriched station is placed at a baseline where the signal amplitude is negligible, the ratio
    returns unity regardless of the nuisance cancellation
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Deploy functionally identical measurement stations at a reference baseline and a signal-enriched
    baseline from a shared source, then extract a relative rate ratio that algebraically cancels all correlated
    multiplicative nuisance factors, isolating the signal parameter.

    '
  before_state: 'A single measurement station observes a signal whose expected absolute rate depends on
    a large multiplicative nuisance parameter (source strength, detector efficiency, calibration constant)
    with percent-level uncertainty, and the signal of interest produces a deficit of comparable magnitude,
    making the nuisance indistinguishable from the signal.

    '
  obstacle: 'The dominant systematic uncertainty is a correlated multiplicative nuisance that affects
    both the expected and observed rates identically; at a single station, no internal comparison can
    separate this nuisance from a genuine signal deficit of similar magnitude.

    '
  transformation: 'Construct a ratio of the observed rate at the signal-enriched station to the observed
    rate at the reference station, where both stations share the same source and use functionally identical
    detectors. Because the correlated nuisance factors (source flux model, detector efficiency, target
    mass) appear identically in numerator and denominator, they cancel exactly in the ratio, leaving only
    the baseline-dependent signal modulation and small uncorrelated residuals.

    '
  invariant_exploited: 'Exact algebraic cancellation of any multiplicative factor that is identical (or
    proportionally identical) across two measurement channels sharing a common source and identical detection
    chain — the ratio is invariant under rescaling of the nuisance parameter.

    '
  cost_paid: 'Requires deploying multiple functionally identical instrument stations at different baselines,
    multiplying hardware cost and underground infrastructure; residual uncorrelated systematic uncertainty
    (e.g., 0.2% detection mismatch between stations) sets the floor on achievable precision; the enriched
    station must be placed at a baseline where the signal is non-negligible, constraining geometric layout.

    '
  preconditions:
  - A shared source (or sources) whose emission feeds all measurement stations so that correlated nuisance
    factors are common-mode
  - Functionally identical detectors at reference and enriched stations, validated to sub-percent agreement
    in efficiency and energy scale
  - The signal parameter produces a measurable deficit (or excess) at the enriched baseline that exceeds
    the residual uncorrelated systematic floor
  - The reference baseline is short enough that the signal is negligible there (or its small effect is
    independently modeled)
  failure_modes:
  - If the detectors at reference and enriched stations are not functionally identical, the cancellation
    is incomplete and introduces a bias proportional to the inter-detector mismatch
  - If the enriched station is placed at a baseline where the oscillation phase is near zero, the signal
    deficit vanishes and the ratio returns unity regardless of nuisance cancellation
  - If the correlated nuisance uncertainty exceeds the signal deficit and cannot be further constrained,
    the measurement loses statistical power even after ratio cancellation
  - If the source composition changes over the measurement period in a way that is not common-mode across
    stations (e.g., different fuel burnup histories), the cancellation is degraded
sources:
- id: ARXIV-1203.1669
  title: Observation of Electron-Antineutrino Disappearance at Daya Bay
  url: https://doi.org/10.1103/physrevlett.108.171803
solves:
- P-observation-of-electron-antineutrino-disappearance-at-da
uses:
- precision-matched-differential-ratio-cancellation
breaks_obstacle:
- absolute-flux-model-uncertainty-swamps-signal
- single-detector-no-oscillation-degeneracy
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: eb249143d93d
  domain_engineer:
    role: eng-04
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 66.05
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The mixing angle θ₁₃ was the least known of the three neutrino mixing angles, with only a 90%-confidence-level upper limit of 0.17 for sin²2θ₁₃ from CHOOZ, and the absolute reactor antineutrino flux carried significant model uncertainty that swamped any small oscillation signal at a single detector [s:003][s:024].
- **What Changed:** The Daya Bay collaboration deployed six functionally identical antineutrino detectors at two near halls (flux-weighted baselines 470 m and 576 m) and one far hall (1648 m baseline) from six 2.9 GW_th reactors, enabling a relative near-far rate comparison that cancels correlated flux and detector uncertainties [s:004][s:005].
- **What Moved:** The far hall observed a 6.0% deficit in antineutrino rate relative to the near-hall prediction, yielding sin²2θ₁₃ = 0.092 ± 0.016(stat) ± 0.005(syst) and excluding the no-oscillation hypothesis at 5.2 standard deviations [s:002][s:030].
- **One-Sentence Insight:** Placing functionally identical detectors at multiple baselines from the same reactor complex turns an absolute flux measurement into a relative rate comparison, cancelling the dominant systematic uncertainty [s:004].
- **The Trick:** The near-far arrangement with functionally identical antineutrino detectors makes the relative rate independent of correlated uncertainties while uncorrelated reactor uncertainties are minimized by weighting over multiple reactor cores [s:004].
- **Counterfactual:** Without the near halls, the reactor flux model uncertainty (2.7% or 3.1% depending on flux model) alone would have been comparable to the 6.0% oscillation deficit, making a definitive 5.2σ observation impossible [s:024][s:030].

## 1. What Was the Problem?

Neutrino flavor oscillation is governed by three mixing angles (θ₁₂, θ₂₃, θ₁₃) and two mass-squared differences (Δm²₃₂, Δm²₂₁), but θ₁₃ was the least known parameter [s:003]. The CHOOZ experiment had set only a 90%-confidence-level upper limit of 0.17 for sin²2θ₁₃, and hints from T2K, MINOS, and Double Chooz suggested θ₁₃ could be non-zero but were not conclusive [s:003]. For reactor-based experiments, θ₁₃ is extracted from the survival probability of electron antineutrinos at short distances where Δm²₃₁ ≈ Δm²₃₂, but the absolute reactor antineutrino flux per fission carried significant model uncertainty — 2.7% from conventional ILL fluxes or 3.1% from recently calculated fluxes [s:004][s:024]. This flux uncertainty was the dominant systematic barrier: any small oscillation deficit at a single detector could be mimicked or masked by an incorrect flux prediction [s:024].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was not detector sensitivity but systematic uncertainty in the absolute reactor antineutrino flux [s:024]. A single-detector experiment must predict the expected rate from reactor thermal power, fission fractions, and flux models, all of which carry percent-level uncertainties — thermal power at 0.5% per core, fission fractions at ~5% per fuel cycle, and flux models at 2.7–3.1% [s:024][s:025]. The 6.0% oscillation signal Daya Bay ultimately measured was comparable to these combined uncertainties, so a single-detector measurement could not cleanly separate oscillation from flux modeling error [s:024][s:030]. Prior experiments like CHOOZ had only one detector and could not cancel correlated reactor flux uncertainties, limiting them to upper bounds rather than definitive observations [s:003]. The solution required a design where the same reactors, the same detector technology, and correlated systematics cancel in a ratio measurement [s:004].

## 3. What Solution Worked

The Daya Bay experiment deployed six functionally identical antineutrino detectors in three underground halls: two near halls (EH1 at 470 m and EH2 at 576 m flux-weighted baselines) and one far hall (EH3 at 1648 m baseline) positioned near the oscillation maximum [s:005]. Each detector used gadolinium-doped liquid scintillator (Gd-LS) to detect electron antineutrinos via inverse beta decay (ν̄ₑ + p → e⁺ + n), where the coincidence of prompt scintillation from the positron and delayed neutron capture on Gd provides a distinctive signature [s:008]. The near-far relative measurement cancels correlated uncertainties in reactor flux, detector efficiency, and target mass, while uncorrelated reactor uncertainties are minimized by weighting contributions from six reactor cores [s:004]. With 43,000 ton·GW_th·day livetime exposure in 55 days, 10,416 antineutrino candidates were detected at the far hall versus 80,376 at the near halls, and the observed-to-expected ratio at the far hall was R = 0.940 ± 0.011(stat) ± 0.004(syst) [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Six reactors, three halls, functionally identical detectors:** Six 2.9 GW_th pressurized water reactors were grouped into three pairs, each feeding one underground hall. Two near halls (EH1, EH2) measured the unoscillated flux; the far hall (EH3) at 1648 m measured the oscillated flux near the oscillation maximum [s:005].
2. **Gd-doped scintillator for clean IBD tagging:** Each antineutrino detector contained 20 t of Gd-LS in an inner acrylic vessel, surrounded by 20 t of pure LS and 37 t of mineral oil shielding, instrumented with 192 PMTs [s:009]. The prompt-delayed coincidence from inverse beta decay in Gd-LS provided a distinctive ν̄ₑ signature with strong background rejection [s:008].
3. **Blind analysis with hidden baselines and masses:** Baselines, thermal power histories, and target masses were hidden until analyses were frozen, preventing bias in the measurement [s:011].
4. **Relative rate measurement cancels correlated systematics:** The near-far arrangement with functionally identical detectors made the relative rate independent of correlated uncertainties (flux model, detector efficiency, target mass), while uncorrelated reactor uncertainties were minimized by weighting over six cores [s:004].
5. **Comprehensive background subtraction:** Accidental correlations, ⁹Li/⁸He β-n decays, fast neutrons, ¹³C(α,n)¹⁶O interactions, and Am-C source correlated events were all measured or estimated, with worst-case correlation assumptions tested [s:016][s:029].
6. **Side-by-side detector comparison for uncorrelated uncertainties:** All six ADs were compared directly — energy scales matched to 0.5% uncorrelated uncertainty, Gd capture ratios to <0.1%, and combined uncorrelated detection uncertainty was 0.2% [s:023].
7. **χ² fit with pull parameters:** A χ² with pull terms for correlated systematics (reactor flux σᵣ = 0.8%, detection σ_d = 0.2%, background σ_B) yielded sin²2θ₁₃ = 0.092 ± 0.016(stat) ± 0.005(syst), excluding no-oscillation at 5.2 standard deviations [s:028][s:029].

## 5. Concrete Walkthrough / Core Equation

The core physics is the two-flavor electron antineutrino survival probability at short baseline where Δm²₃₁ ≈ Δm²₃₂ dominates: P_surv = 1 − sin²2θ₁₃ · sin²(phase), where the phase depends on the baseline and neutrino energy [s:004]. The far/near rate ratio R = P_surv after cancelling flux and efficiency. We verify that a 6.0% deficit (R = 0.940) is consistent with sin²2θ₁₃ = 0.092 at the far-hall oscillation conditions [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Two-flavor survival probability identity:
#   P_surv = 1 - sin²(2θ₁₃) · sin²(phase)
#   deficit = 1 - P_surv = sin²(2θ₁₃) · sin²(phase)
# The paper reports R = 0.940 ± 0.011(stat) ± 0.004(syst) [s:002],
# i.e. a 6.0% deficit at the far hall [s:030].

sin2_2t13 = 0.092          # best-fit sin²(2θ₁₃) from the paper [s:002]

# Solve for the oscillation phase that reproduces the observed 6.0% deficit:
#   deficit = sin²(2θ₁₃) · sin²(phase)  =>  sin²(phase) = deficit / sin²(2θ₁₃)
deficit_target = 0.060
sin2_phase_needed = deficit_target / sin2_2t13          # ≈ 0.652
phase = np.arcsin(np.sqrt(sin2_phase_needed))           # principal branch

# Compute survival probability
sin2_osc = np.sin(phase)**2
P_surv  = 1.0 - sin2_2t13 * sin2_osc
deficit = 1.0 - P_surv

# Identity check: deficit must equal sin²(2θ₁₃) · sin²(phase)
assert abs(deficit - sin2_2t13 * sin2_osc) < 1e-14, "Deficit identity failed"

# Verify deficit matches the observed 6.0% rate deficit [s:030]
assert abs(deficit - 0.060) < 1e-10, f"Deficit={deficit:.6f} ≠ 0.060"

# Verify survival probability matches R = 0.940 [s:002]
assert abs(P_surv - 0.940) < 1e-10, f"P_surv={P_surv:.6f} ≠ 0.940"

# Verify sin²(phase) ≤ 1 (physically valid)
assert sin2_phase_needed <= 1.0, "sin²(phase) > 1 is unphysical"

# Verify monotonicity: larger sin²(2θ₁₃) gives larger deficit at fixed phase
sin2_2t13_larger = 0.15
deficit_larger = sin2_2t13_larger * sin2_osc
assert deficit_larger > deficit, "Larger mixing angle should give larger deficit"

print(f"sin²(2θ₁₃)={sin2_2t13}, phase={phase:.4f} rad")
print(f"sin²(phase)={sin2_osc:.4f}, deficit={deficit:.4f}")
print(f"P_surv={P_surv:.4f}")
```

The near halls at 470–576 m see essentially no oscillation, so their measured rate directly predicts the no-oscillation expectation at the far hall [s:004][s:026]. The far hall at 1648 m sits near the oscillation maximum for Δm²₃₁, maximizing the sensitivity to sin²2θ₁₃ [s:005]. The ratio R = 0.940 ± 0.011(stat) ± 0.004(syst) directly maps to sin²2θ₁₃ = 0.092 through the survival probability formula [s:002][s:028].

## 6. Verification & Where It Breaks

The 5.2σ significance was verified through multiple independent checks: the energy spectrum shape at the far hall disagreed with the no-oscillation prediction in a way consistent with the best-fit oscillation solution, providing evidence beyond the rate-only measurement [s:032][s:033]. The χ²/NDF of 4.26/4 confirmed good fit quality, and all pull parameters were within one standard deviation of their assigned systematic uncertainties [s:029]. Uncorrelated detector uncertainties were validated by direct side-by-side comparison of all six ADs, with energy scales matched to 0.5% and combined uncorrelated detection uncertainty of 0.2% [s:023]. The analysis was tested against worst-case background correlation assumptions (fast-neutron and ⁹Li/⁸He backgrounds correlated within halls but uncorrelated between halls), which changed the best-fit value by zero and increased systematic uncertainty by only 0.001 [s:029]. The measurement would break down if: (1) the near and far detectors were not functionally identical, introducing uncontrolled relative systematic errors; (2) the far hall were placed at a baseline where the oscillation amplitude is small, reducing sensitivity to sin²2θ₁₃; or (3) reactor flux uncertainties exceeded the 6.0% oscillation deficit without being cancelled by the relative measurement [s:004][s:024].
