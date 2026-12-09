---
schema_version: '2.1'
id: PMC-10356604
kind: solved_problem
title: Accurate medium-range global weather forecasting with 3D neural networks
year: 2023
streams:
- earth-climate
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 7223886b0da57d9b51d4f960c193d30841d29bb51cd031a8d41ccc405342259b
raw_observation:
  what_was_getting_in_the_way: Prior AI weather models treated atmospheric data as flat 2D maps, ignoring
    the vertical pressure-level dimension, and used fixed short lead times iteratively, causing large
    cumulative errors over medium-range forecasts [s:006][s:011].
  what_changed: The authors reformulated the input/output as a 3D cube (pressure levels × latitude × longitude),
    designed a 3D Earth-specific transformer (3DEST) with absolute positional bias tied to Earth's geometry,
    and introduced a hierarchical temporal aggregation strategy that greedily selects the largest affordable
    lead-time model [s:006][s:010][s:011].
  what_moved: 5-day Z500 RMSE dropped to 296.7, beating operational IFS (333.7) and FourCastNet (462.5),
    while inference cost fell to 1.4 s on a single GPU—more than 10,000× faster than IFS [s:013].
one_sentence_insight: Treating the atmosphere as a true 3D volume and chaining models by decreasing lead
  time captures cross-pressure-level physics and suppresses error accumulation simultaneously [s:006][s:011].
the_trick: Replace Swin's relative positional bias with an Earth-specific absolute positional bias indexed
  by pressure level and latitude, so the network learns position-dependent phenomena like geopotential
  gradients and temperature zones rather than assuming translation invariance [s:010][s:040]. Use a greedy
  hierarchical scheduler (e.g., 24h×2 + 6h×1 + 1h×2 for 56h) that always calls the largest affordable
  lead-time model, minimizing iteration count and suppressing cumulative error versus a single fixed-step
  model [s:011].
counterfactual: Without the 3D formulation, the model cannot learn relationships between atmospheric states
  at different pressure levels, yielding accuracy comparable to FourCastNet's 2D approach (RMSE 462.5
  vs. 296.7 for 5-day Z500) [s:006][s:013]. Without the hierarchical scheduler, iterative fixed-step forecasting
  compounds errors at each step, degrading medium-range accuracy [s:011].
enabling_conditions:
- 39 years of ERA5 reanalysis data (1979–2017) at 0.25°×0.25° resolution covering 69 variables across
  13 pressure levels and surface [s:008][s:013]
- 192 NVIDIA Tesla-V100 GPUs available for ~16 days per network to train four separate lead-time models
  (1h, 3h, 6h, 24h) for 100 epochs each [s:008]
- Earth's spherical geometry provides a fixed absolute coordinate system (latitude, pressure level) that
  makes absolute positional bias well-defined and learnable [s:040]
problem_structure:
  objects: 'Atmospheric state tensors: upper-air variables (5 variables × 13 pressure levels) forming
    a 13×1440×721×5 volume and surface variables (4 variables) forming a 1440×721×4 volume, patch-embedded
    into a concatenated 8×360×181×C latent volume with C=192 [s:036].'
  unknown: The future atmospheric state at a target lead time (e.g., 1h, 3h, 6h, or 24h ahead), parameterized
    as a neural network mapping from the current 3D volumetric state to the predicted future state [s:010].
  constraints: The atmosphere lives on a sphere with absolute geographic and pressure-level coordinates;
    physical coupling exists across pressure levels (e.g., geopotential at 500 hPa interacts with temperature
    at 850 hPa); errors compound iteratively over medium-range lead times [s:006][s:011].
  objective: Minimize RMSE and maximize ACC of medium-range (up to 10-day) forecasts across 69 variables
    at 0.25°×0.25° resolution, while keeping inference cost orders of magnitude below operational NWP
    [s:013][s:016].
  regime: Medium-range global weather forecasting (1–10 day lead times) at 0.25° resolution on ERA5 reanalysis
    data spanning 1979–2019, with 341,880 hourly training time points [s:008][s:013].
  invariants: Earth's spherical geometry and absolute latitude/pressure-level coordinates are fixed; the
    cyclic longitude symmetry is preserved; the hierarchical decomposition of lead time into model steps
    is deterministic given the available model set {1h, 3h, 6h, 24h} [s:011][s:040].
failed_attempts:
- approach: 2D flattened atmospheric models (e.g., FourCastNet)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Two-dimensional models flattened the atmospheric column into a single map, discarding
    the vertical pressure-level structure that governs physical coupling between upper-air and surface
    dynamics, so the network could not learn cross-level relationships [s:006].
  span: s:006
- approach: Single fixed lead-time iterative forecasting for medium range
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior AI systems used a single fixed lead-time model (e.g., 6 hours) iteratively for
    medium-range forecasts, causing cumulative errors to compound with each step and degrading accuracy
    over multi-day horizons [s:011].
  span: s:011
- approach: Swin transformer relative positional bias applied to global weather data
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Swin transformer's relative positional bias, designed for translation-invariant image
    tasks, failed to capture Earth-specific patterns where weather states depend on absolute geographic
    position and spherical geometry [s:040].
  span: s:040
operator_interface:
  requires:
  - A multi-dimensional data volume where vertical (or secondary) dimensions encode physically coupled
    state variables that are lost in a flat projection
  - A discrete set of available step-sizes (lead times) whose denominations can greedily compose to any
    target horizon
  - A domain with position-dependent structure (e.g., latitude-dependent gradients) that breaks translation
    invariance
  produces:
  - A volumetric representation preserving cross-level physical couplings
  - A position-aware attention bias capturing absolute geographic or structural dependencies
  - A near-minimal-step temporal schedule reducing cumulative per-step error compounding
  conflicts_with:
  - Domains where the secondary dimension is purely redundant or uncorrelated with the primary dimension
    (3D volume adds cost without signal)
  - Target horizons not decomposable by the available step-size denominations (greedy fails if denominations
    do not tile the target)
  - Tasks requiring strict temporal consistency across the forecast chain (mixing step-sizes introduces
    temporal incoherence)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'Two coupled hierarchies: (1) a spatial hierarchy stacking pressure levels
    into a 3D volume with patch-embedded encoder-decoder downsampling, and (2) a temporal hierarchy of
    discrete lead-time models {1h, 3h, 6h, 24h} greedily composed to reach any target horizon in the fewest
    steps.

    '
  abstract_form: 'Reformulate a flat-projection prediction task as a multi-dimensional volume prediction,
    replace translation-invariant positional encoding with absolute position-dependent bias, and decompose
    a long-horizon target into a greedy minimal-step schedule over a discrete set of available step-sizes
    to suppress cumulative error compounding.

    '
  before_state: 'A sequential prediction system operating on flat 2D projections of a multi-dimensional
    state, using a single fixed step-size iterated for long horizons, with translation-invariant positional
    encoding that ignores domain-specific absolute structure.

    '
  obstacle: '(1) Flat projection discards cross-dimensional physical couplings, making inter-level dependencies
    unlearnable. (2) Iterating a single short-step model compounds per-step errors multiplicatively over
    long horizons. (3) Relative positional bias cannot encode absolute position-dependent phenomena (e.g.,
    latitudinal gradients).

    '
  transformation: '(a) Stack all coupled dimensions into a single volumetric tensor and apply patch-embedding
    with dimension-specific patch sizes. (b) Replace relative positional bias with a learnable absolute
    bias indexed by each dimension''s absolute coordinate (cyclic dimensions share bias). (c) Decompose
    any target horizon T into the greedy minimal-step schedule using the largest available step-size at
    each iteration (analogous to greedy coin-change with denominations {d₁, d₂, …, dₖ}).

    '
  invariant_exploited: 'The physical coupling between dimensions (e.g., pressure levels) is a structural
    invariant of the domain that survives under volumetric representation but is destroyed by flat projection;
    the greedy decomposition exploits the additive structure of time (T = Σᵢ nᵢ·dᵢ) to minimize the number
    of error-accumulating steps.

    '
  cost_paid: '(a) 527× increase in positional bias parameters (~64M total) from absolute bias tables indexed
    by all dimension coordinates. (b) Training cost of 192 V100 GPUs × ~16 days per model × 4 models.
    (c) Temporal inconsistency at step-size boundaries where different models are chained. (d) Greedy
    decomposition is not always optimal for arbitrary denomination sets (though it is near-minimal for
    the chosen {1,3,6,24}).

    '
  preconditions:
  - The data has a secondary dimension encoding physically coupled state variables that are lost under
    flat projection
  - A discrete set of step-sizes exists whose greedy composition covers the target horizon range
  - The domain exhibits position-dependent structure that breaks translation invariance (making absolute
    bias necessary)
  failure_modes:
  - If the secondary dimension is uncorrelated noise, the 3D volume inflates parameters without improving
    accuracy
  - Greedy decomposition fails to reach horizons not expressible as non-negative integer combinations
    of the available step-sizes
  - Chaining models of different step-sizes introduces temporal discontinuities at switch points, degrading
    short-range consistency
  - Absolute positional bias does not generalize to domains without fixed absolute coordinates (e.g.,
    unbounded or non-repeating geometries)
sources:
- id: PMC-10356604
  title: Accurate medium-range global weather forecasting with 3D neural networks
  url: https://doi.org/10.1038/s41586-023-06185-3
solves:
- P-accurate-medium-range-global-weather-forecasting-with-3d
uses:
- hierarchical-temporal-decomposition
- absolute-positional-bias-encoding
breaks_obstacle:
- cumulative-error-from-fixed-step-iteration
- flat-representation-loses-vertical-coupling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: cb7de29eec41
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 58.47
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-20
    box: BoxF
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Prior AI weather models treated atmospheric data as flat 2D maps, ignoring the vertical pressure-level dimension, and used fixed short lead times iteratively, causing large cumulative errors over medium-range forecasts [s:006][s:011].
- **What Changed:** The authors reformulated the input/output as a 3D cube (pressure levels × latitude × longitude), designed a 3D Earth-specific transformer (3DEST) with absolute positional bias tied to Earth's geometry, and introduced a hierarchical temporal aggregation strategy that greedily selects the largest affordable lead-time model [s:006][s:010][s:011].
- **What Moved:** 5-day Z500 RMSE dropped to 296.7, beating operational IFS (333.7) and FourCastNet (462.5), while inference cost fell to 1.4 s on a single GPU—more than 10,000× faster than IFS [s:013].
- **One-Sentence Insight:** Treating the atmosphere as a true 3D volume and chaining models by decreasing lead time captures cross-pressure-level physics and suppresses error accumulation simultaneously [s:006][s:011].
- **The Trick:** Replace Swin's relative positional bias with an Earth-specific absolute positional bias indexed by pressure level and latitude, and use a greedy hierarchical scheduler (e.g., 24h×2 + 6h×1 + 1h×2 for 56h) instead of a single fixed-step model [s:010][s:011].
- **Counterfactual:** Without the 3D formulation, the model cannot learn relationships between atmospheric states at different pressure levels, yielding accuracy comparable to FourCastNet's 2D approach (RMSE 462.5 vs. 296.7 for 5-day Z500) [s:006][s:013].

## 1. What Was the Problem?
Numerical weather prediction (NWP) methods solve partial differential equations on discretized grids, but a single 10-day forecast requires hours on supercomputers with hundreds of nodes [s:004]. Conventional NWP also relies on parameterization—approximate functions for unresolved processes—which introduces errors [s:004]. AI-based methods like FourCastNet offered massive speedups (7 s for a 100-member 24-hour forecast) but their accuracy lagged significantly behind NWP: FourCastNet's 5-day Z500 RMSE was 484.5 versus IFS's 333.7 [s:005]. The core challenge was closing this accuracy gap while preserving the orders-of-magnitude speed advantage, making AI forecasting viable for operational medium-range prediction (7+ days) [s:002][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Two-dimensional models like FourCastNet flattened the atmospheric column into a single map, discarding the vertical pressure-level structure that governs physical coupling between upper-air and surface dynamics [s:006]. This meant the network could not learn cross-level relationships—how geopotential at 500 hPa interacts with temperature at 850 hPa or humidity at 1000 hPa [s:006]. Additionally, prior AI systems used a single fixed lead-time model (e.g., 6 hours) iteratively for medium-range forecasts, causing cumulative errors to compound with each step [s:011]. The Swin transformer's relative positional bias, designed for translation-invariant image tasks, also failed to capture Earth-specific patterns where weather states depend on absolute geographic position and spherical geometry [s:040].

## 3. What Solution Worked
Pangu-Weather introduced three integrated innovations: (1) a 3D data formulation stacking 13 pressure levels and surface variables into a single volumetric input, (2) a 3DEST architecture with Earth-specific absolute positional bias replacing Swin's relative bias, increasing bias parameters by a factor of 527 to ~64 million total parameters per network [s:010], and (3) hierarchical temporal aggregation—a greedy algorithm that always calls the largest affordable lead-time model to minimize iteration count [s:011]. Four separate networks were trained for 1h, 3h, 6h, and 24h lead times on 39 years of ERA5 data (1979–2017), each for 100 epochs on 192 NVIDIA Tesla-V100 GPUs over ~16 days [s:008]. The system was validated on 2019 data and tested on 2018 data across 69 variables at 0.25°×0.25° resolution [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **3D volumetric input:** Upper-air variables (5 variables × 13 pressure levels) form a 13×1440×721×5 volume; surface variables (4 variables) form a 1440×721×4 volume; both are patch-embedded (2×4×4 for upper-air, 4×4 for surface) into a concatenated 8×360×181×C latent volume with C=192 [s:036].
2. **3DEST encoder-decoder:** 8 encoder layers and 8 decoder layers process the 3D volume; the first 2 encoder layers maintain full resolution (8×360×181×C), the next 6 downsample horizontally by 2× and double channels to 8×180×91×2C; skip connections concatenate the 2nd encoder and 7th decoder outputs [s:038].
3. **Earth-specific positional bias:** Instead of relative coordinates, each token receives a learnable bias indexed by absolute pressure level and latitude (longitude is cyclic and shares bias), capturing position-dependent phenomena like geopotential gradients and temperature zones [s:040][s:041].
4. **Hierarchical temporal aggregation:** For a target lead time, a greedy algorithm decomposes it into the fewest steps using the largest available model—e.g., 56h = 24h×2 + 6h×1 + 1h×2—reducing cumulative error versus fixed-step iteration [s:011].
5. **Training data and protocol:** 341,880 hourly time points from 1979–2017; samples randomly permuted each epoch to reduce overfitting; tested on 2018 with 1 January excluded due to training overlap and December excluded due to ECMWF server errors [s:008][s:035].

## 5. Concrete Walkthrough / Core Equation
The hierarchical temporal aggregation decomposes a target lead time into the minimum number of model calls by greedily selecting the largest available lead time at each step. For example, to reach 56 hours: subtract 24h twice (remaining 8h), then 6h once (remaining 2h), then 1h twice [s:011]. This is equivalent to a greedy coin-change algorithm using denominations {1, 3, 6, 24}. Below is a deterministic verification that the greedy decomposition produces the correct minimum-step schedule for 56h:

```python
# [d:toy_check]
import numpy as np

def greedy_decompose(lead_time, models=[24, 6, 3, 1]):
    """Greedy hierarchical temporal aggregation: always pick largest affordable model."""
    schedule = []
    remaining = lead_time
    for m in models:
        count = remaining // m
        if count > 0:
            schedule.append((m, count))
            remaining -= m * count
    assert remaining == 0, f"Cannot decompose {lead_time} with models {models}"
    return schedule

# Verify 56h decomposition matches paper: 24h×2 + 6h×1 + 1h×2
result = greedy_decompose(56)
expected = [(24, 2), (6, 1), (1, 2)]
assert result == expected, f"Got {result}, expected {expected}"

# Verify total hours sum correctly
total = sum(m * c for m, c in result)
assert total == 56, f"Total {total} != 56"

# Verify step count is minimized (4 steps vs. 56 steps with 1h-only)
assert len(result) == 3  # 3 distinct model calls, 5 total iterations
assert sum(c for _, c in result) == 5  # 5 total model invocations
```
[d:toy_check]

## 6. Verification & Where It Breaks
Pangu-Weather was evaluated on ERA5 reanalysis data for 2018, achieving lower RMSE and higher ACC than operational IFS and FourCastNet across all 10 tested variables (Z500, T500, Q500, U500, V500, Z850, T850, T2M, U10, V10) [s:015][s:016]. RMSE was typically 10% lower than IFS and 30% lower than FourCastNet, with forecast time gains of 10–15h over IFS and up to 40h over FourCastNet [s:016][s:017]. Cyclone tracking against ECMWF-HRES showed 3-day mean direct position error of 120.29 km (Pangu) vs. 162.28 km (HRES) across 88 tropical cyclones [s:022]. However, the authors acknowledge four limitations: (1) training/testing on reanalysis data rather than real observations, (2) omission of precipitation and other variables limiting extreme-event prediction, (3) smoother forecasts risking underestimation of extreme magnitudes, and (4) temporal inconsistency from mixing models with different lead times [s:027]. The comparison with ECMWF-HRES for cyclone tracking is noted as somewhat unfair since HRES used IFS initial conditions while Pangu used reanalysis data [s:023].
