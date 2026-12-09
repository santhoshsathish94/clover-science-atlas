---
schema_version: '2.1'
id: W3120450552
kind: solved_problem
title: 'Phanerozoic paleotemperatures: The earth’s changing climate during the last
  540 million years'
year: 2021
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 77f0cd4c3b77927f098e70b1fc260fa65acc59fceef2b19073396950b59280f4
one_sentence_insight: Mapping five Köppen climate belts from rock evidence and computing
  a weighted area-times-temperature average yields a global paleotemperature curve
  free of tropical-only bias.
the_trick: The authors combine two independent evidence streams—lithologic climate
  indicators mapped onto paleogeographic grids for long-term (>50 Myr) global average
  temperature, and oxygen isotope ratios for shorter-term (10–20 Myr) tropical fluctuations—then
  adjust the isotopic record at seven specific intervals where it conflicts with geological
  constraints. The Köppen belt mapping converts qualitative rock types into quantitative
  area fractions that, multiplied by fixed mean annual temperatures, produce a physically
  grounded GAT estimate that isotopic data alone cannot provide.
counterfactual: Without the Köppen belt mapping, the Phanerozoic temperature curve
  would be essentially a tropical-only record, missing the critical distinction between
  icehouse and hothouse states and unable to constrain polar or deep-ocean temperatures
  at all. Raw isotopic data alone would imply implausible tropical ocean temperatures
  exceeding 50°C during the early Paleozoic.
enabling_conditions:
- A global database of over 15,000 lithologic climate indicators (tillites, coals,
  evaporites, bauxites, etc.) plotted on paleogeographic maps at 5-million-year intervals
- A compilation of over 22,000 oxygen isotope measurements with Savitzky-Golay smoothing
  to extract long-term and short-term signals
- Stable Hadley Cell circulation keeping equatorial wet and subtropical arid belt
  widths relatively constant, so gradient changes are driven by temperate and polar
  belt widths
- Modern Köppen belt mean annual temperatures as fixed calibration anchors for the
  area-weighted GAT computation
problem_structure:
  objects: Five Köppen climate belts (Equatorial Rainy, Subtropical Arid, Warm Temperate,
    Cool Temperate, Polar) each characterized by surface-area fraction and mean annual
    temperature; oxygen isotope (δ¹⁸O) measurements as a secondary scalar field; lithologic
    indicators as categorical presence/absence markers on paleogeographic grids.
  unknown: Global average temperature (GAT) as a continuous function of time over
    540 million years, plus the pole-to-equator temperature gradient through time.
  constraints: No single proxy is sufficient; isotopic data are strongly biased toward
    tropical latitudes (sparse above 40° N/S); seawater δ¹⁸O composition is debated
    over 30+ years; evaporitic anomalies and freshwater influx introduce systematic
    biases in subtropical epeiric seas; seven specific time intervals require geological
    override of isotopic data.
  objective: Produce a synthetic, multi-proxy Phanerozoic GAT curve that reconciles
    isotopic measurements with lithologic and paleontological constraints, distinguishing
    icehouse from hothouse climate states.
  regime: Deep-time (>50 Myr resolution for GAT; 10–20 Myr for tropical fluctuations)
    over 540 Myr; sample regime of >15,000 lithologic indicators and >22,000 isotope
    measurements; does not resolve sub-1-Myr Milankovitch-scale fluctuations.
  invariants: Equatorial wet and subtropical arid belt widths remain stable (controlled
    by Hadley Cell circulation); each belt's assigned MAT is fixed to modern analogues;
    the five belt area fractions must sum to 1.0 at every time slice; the long-term
    isotopic baseline is defined by a 60-Myr running average.
failed_attempts:
- approach: Extreme hothouse curves from raw isotopic temperatures (Mills et al.,
    2019; Wing and Huber, 2019)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Raw δ¹⁸O isotope measurements were used directly as tropical temperature
    proxies without accounting for regional variations in seawater isotopic composition
    or proposed Phanerozoic changes in the ¹⁸O/¹⁶O ratio of seawater itself, producing
    implausible tropical ocean temperatures as high as 50°C during the early Paleozoic.
  span: s:018
- approach: Isotopic-only GAT curves built exclusively from δ¹⁸O data
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The isotopic record is strongly biased toward tropical regions with
    measurements above 40° N or S latitude being sparse, meaning curves built exclusively
    from δ¹⁸O data measure tropical temperature, not global temperature, and cannot
    constrain polar or deep-ocean conditions at all.
  span: s:005
- approach: Single-proxy reliance on any one evidence line (lithologic, isotopic,
    or CO₂ proxies alone)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: No single line of evidence—lithologic indicators, oxygen isotopes,
    or CO₂ proxies—was sufficient alone to estimate past temperatures reliably, because
    each carries distinct systematic biases (evaporitic anomalies, freshwater influx,
    seawater composition drift) that confound temperature inference.
  span: s:007
operator_interface:
  requires:
  - A set of >=2 independent proxy types measuring the same target variable but with
    complementary spatial or temporal coverage
  - A categorical or ordinal classification scheme partitioning the domain into discrete
    zones with assigned reference values
  - A long-term baseline extractable from one proxy via smoothing over a window much
    longer than the target fluctuation timescale
  produces:
  - A continuous scalar time-series of the target variable spanning the full temporal
    range of the combined proxies
  - A constrained gradient or contrast metric between end-member zones derived from
    zone-boundary positions
  conflicts_with:
  - When all available proxies share the same spatial bias (e.g., all tropical), the
    multi-proxy complementarity assumption fails
  - When the classification scheme's reference values are calibrated only on one end-member
    state and applied to a qualitatively different state without recalibration
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a scalar time-series estimation problem into a long-term
    trend estimated from a spatially distributed categorical zone-area-weighted average
    and a short-term fluctuation extracted as a deviation from a smoothed baseline
    of a second, spatially biased proxy, then synthesize by superposition after targeted
    correction of intervals where the second proxy conflicts with independent constraints.

    '
  before_state: 'Two or more independent proxy records of the same scalar quantity,
    each with distinct spatial coverage biases and temporal resolution limits; no
    single record spans the full domain or timescale reliably.

    '
  obstacle: 'Each proxy is spatially or temporally biased such that its raw output
    systematically misrepresents the domain-wide average; naive combination amplifies
    rather than cancels the bias because the biases are correlated with the signal
    in different ways.

    '
  transformation: '(1) Map a second proxy onto a discrete categorical partition of
    the domain, compute area-weighted zone-average to obtain a long-term trend. (2)
    Smooth the first proxy over a window >> target fluctuation timescale to extract
    a baseline, then take residuals as short-term deviations. (3) Identify and adjust
    intervals where the first proxy''s raw values conflict with independent categorical
    constraints. (4) Superimpose adjusted short-term deviations onto the long-term
    trend.

    '
  invariant_exploited: 'The relative widths of the two equatorial-most categorical
    zones are governed by a stable large-scale circulation feature (Hadley Cell),
    so changes in the pole-to-equator gradient are driven almost exclusively by the
    widths of the mid-latitude and polar zones—making zone-boundary migration a robust
    proxy for gradient change even when absolute zone temperatures are uncertain.

    '
  cost_paid: 'Fixed modern-calibrated reference temperatures per zone introduce systematic
    bias when applied to qualitatively different climate states (e.g., hothouse worlds);
    the method constrains gradients more reliably than absolute values. Seven specific
    temporal intervals required manual geological cross-checking and adjustment, introducing
    expert-judgment dependence. Temporal resolution is limited to >50 Myr for the
    trend component and >10 Myr for the fluctuation component.

    '
  preconditions:
  - At least two independent proxy types with complementary spatial or temporal coverage
    must exist for the same target variable
  - A discrete classification scheme with assigned reference values must be available
    and applicable across the full temporal range
  - A long-term baseline must be extractable from at least one proxy via smoothing
    over a window much longer than the target fluctuation timescale
  - Independent geological or physical constraints must exist to identify intervals
    where the spatially biased proxy produces implausible values
  failure_modes:
  - When all proxies share the same spatial bias (e.g., all tropical), the complementarity
    assumption fails and the synthesis reduces to a single biased record
  - When the categorical zone reference values are calibrated on one end-member state
    and applied to a qualitatively different state, absolute values are systematically
    biased (though gradients may remain robust)
  - When the temporal resolution of the spatially distributed proxy is coarser than
    the target fluctuation timescale, short-term features are lost in the trend component
  - When too many intervals require manual adjustment, the method becomes circular—geological
    constraints override the proxy data rather than cross-validating it
sources:
- id: W3120450552
  title: 'Phanerozoic paleotemperatures: The earth’s changing climate during the last
    540 million years'
  url: https://doi.org/10.1016/j.earscirev.2021.103503
solves:
- P-phanerozoic-paleotemperatures-the-earth-s-changing-clima
uses:
- lithologic-indicator-to-climate-belt-mapping
- area-weighted-belt-temperature-averaging
- isotopic-deviation-from-long-term-baseline
- geological-constraint-based-proxy-adjustment
breaks_obstacle:
- single-proxy-latitude-bias
- implausible-extreme-proxy-values
- multi-evidence-reconciliation
depends_on: []
combines_with:
- W1991308688
provenance:
  memory_snapshot_sha: c2bb0d707dc4
  domain_engineer:
    role: eng-07
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 61.24
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Global average temperature over the last 540 million years can be reconstructed by mapping the past extent of five Köppen climate belts from lithologic indicators and computing a weighted area-times-temperature average, rather than relying solely on oxygen isotope proxies that are strongly biased toward tropical latitudes [s:005][s:012].
- **The Trick:** The authors combine two independent lines of evidence—lithologic climate indicators (coals, evaporites, tillites, bauxites, etc.) for long-term (>50 Myr) global average temperature and pole-to-equator gradients, and δ¹⁸O isotope measurements for shorter-term (10–20 Myr) tropical temperature fluctuations—then adjust the isotopic record where it conflicts with geological constraints [s:007][s:019].
- **Counterfactual:** Without the Köppen belt mapping, the Phanerozoic temperature curve would be essentially a tropical-only record, missing the critical distinction between icehouse and hothouse states and unable to constrain polar or deep-ocean temperatures at all [s:005][s:014].

## 1. What Was the Problem?

Reconstructing global average temperature (GAT) over the Phanerozoic (last 540 million years) requires integrating multiple, independent lines of evidence because no single proxy is sufficient on its own [s:007]. Oxygen isotope measurements (δ¹⁸O in carbonate or apatite microfossils) have been the dominant tool, but the isotopic record is strongly biased toward tropical regions, with measurements above 40° N or S latitude being sparse [s:005]. This means curves built exclusively from δ¹⁸O data are measurements of tropical temperature, not global temperature [s:005]. Furthermore, isotopic estimates for the early Paleozoic imply extreme tropical temperatures (up to +24°C difference at 500 Ma compared to lithologic indicators), which seem physically implausible—implying tropical oceans as warm as 50°C (122°F) [s:018]. The challenge was to produce a synthetic, multi-disciplinary model that reconciles isotopic data with geological and paleontological constraints [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior Phanerozoic paleotemperature curves fell into two camps: "hothouse" and "extreme hothouse" versions for the middle and early Paleozoic [s:007]. The extreme hothouse curves (e.g., Mills et al., 2019; Wing and Huber, 2019) relied on raw isotopic temperatures that implied tropical ocean temperatures as high as 50°C during the early Paleozoic and late Precambrian [s:018]. The bottleneck was twofold. First, the isotopic record does not account for regional variations in the isotopic composition of seawater, or proposed Phanerozoic changes in the ¹⁸O/¹⁶O ratio of seawater itself—a debate ongoing for more than 30 years [s:018]. Second, evaporitic anomalies in subtropical epeiric seas preferentially removed the lighter isotope ¹⁶O, making isotopic temperatures erroneously too cool, while freshwater influx made them erroneously too warm [s:022]. No single line of evidence—lithologic indicators, oxygen isotopes, or CO₂ proxies—was sufficient alone to estimate past temperatures reliably [s:007].

## 3. What Solution Worked

The authors built a synthetic model combining two complementary approaches [s:007]. For long-term (>50 Myr) global temperature, they mapped past extents of five major Köppen climate belts (Equatorial Rainy, Subtropical Arid, Warm Temperate, Cool Temperate, and Polar) using a global database of over 15,000 lithologic indicators of climate (tillites, dropstones, glendonites, coals, evaporites, calcretes, bauxites, laterites, etc.) [s:009][s:012]. Each belt's surface area percentage was multiplied by its mean annual temperature (MAT) to compute GAT [s:013]. For shorter-term (10–20 Myr) tropical temperature change (ΔT°trop), they used a compilation of >22,000 oxygen isotope measurements, applying Savitzky-Golay smoothing and a 60-million-year running average to extract the long-term isotopic signal, then computed ΔT°trop as the deviation from that baseline [s:017][s:019]. Seven time intervals where raw isotopic estimates conflicted with geological or paleontological evidence were identified and adjusted [s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Map Köppen climate belts from lithologic indicators.** Over 15,000 lithologic indicators (coals, evaporites, calcretes, reefs, bauxites, tillites, dropstones, glendonites, palms, crocodiles, etc.) were plotted on paleogeographic maps at 5-million-year intervals to delineate five climate belts for each time slice [s:009][s:012].
2. **Compute GAT by area-weighted belt temperatures.** For each time slice, the surface-area percentage of each Köppen belt was multiplied by its assigned MAT and summed. For the modern world: GAT = 0.23×(26°C) + 0.28×(22°C) + 0.20×(16°C) + 0.20×(5°C) + 0.09×(−20°C) = 14.5°C [s:013].
3. **Derive pole-to-equator temperature gradient from belt widths.** The relative widths of the equatorial wet and subtropical arid belts remain stable (controlled by Hadley Cell circulation), so changes in the pole-to-equator gradient are driven nearly exclusively by the changing widths of the Warm Temperate, Cool Temperate, and Polar belts [s:014].
4. **Extract tropical ΔT°trop from oxygen isotopes.** A compilation of >22,000 δ¹⁸O measurements was smoothed and averaged over a 60-million-year running window to establish a long-term baseline; ΔT°trop is the deviation of the isotopic record from this baseline [s:017][s:019].
5. **Adjust isotopic data where it conflicts with geology.** Seven intervals (Cambrian 540–485 Ma, latest Ordovician 445–443 Ma, parts of the Permo-Carboniferous 340–275 Ma, Triassic 252–200 Ma, Early Cretaceous 125–95 Ma, latest Cretaceous 80–65 Ma, and Cenozoic 65–0 Ma) were flagged and modified to remove spurious thermal maxima during icehouse conditions and eliminate cooling events incompatible with hothouse indicators [s:020][s:021].
6. **Synthesize the final model.** The Köppen-derived GAT curve (long-term trend) and the adjusted isotopic ΔT°trop (short-term fluctuations) were combined into a single Phanerozoic temperature model spanning 540 million years [s:007][s:019].

## 5. Concrete Walkthrough / Core Equation

The core equation is a weighted-area average of Köppen belt temperatures to compute GAT. For the modern world, the Equatorial Rainy Belt covers 23% of Earth's surface at 26°C, the Arid Belt covers 28% at 22°C, the Warm Temperate Belt covers 20% at 16°C, the Cool Temperate Belt covers 20% at 5°C, and the Polar Belt covers 9% at −20°C [s:013]. The GAT is simply the sum of each belt's area fraction times its MAT [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Modern-world Köppen belt area fractions and MATs from [s:013]
fractions = np.array([0.23, 0.28, 0.20, 0.20, 0.09])
temps     = np.array([26.0, 22.0, 16.0,  5.0, -20.0])

# Verify fractions sum to 1.0
assert np.isclose(fractions.sum(), 1.0), "Fractions must sum to 1"

# Compute GAT as area-weighted average
gat = np.dot(fractions, temps)

# Paper states GAT = 14.5°C for modern world [s:013]
assert np.isclose(gat, 14.5, atol=0.1), f"GAT={gat:.2f}, expected ~14.5"

# Mid-Cretaceous example: 25%, 29%, 44%, 2%, 0% [s:013]
frac_cr = np.array([0.25, 0.29, 0.44, 0.02, 0.00])
temps_cr = np.array([26.0, 22.0, 16.0, 5.0, 0.0])
gat_cr = np.dot(frac_cr, temps_cr)
assert np.isclose(gat_cr, 20.0, atol=0.1), f"Cretaceous GAT={gat_cr:.2f}, expected ~20.0"
```

## 6. Verification & Where It Breaks

The Köppen belt method is calibrated on modern icehouse values and may not reflect temperatures in past hothouse worlds, since the assigned MATs for each belt are fixed to modern analogues [s:013][s:015]. The method's primary strength is constraining the pole-to-equator temperature gradient through time, not absolute GAT values [s:014]. Past hothouse worlds with GATs between 19°C and 20°C have been the most frequent (~60% of the Phanerozoic), while icehouse worlds with GATs similar to the modern world (>15°C) are relatively rare (~10%) [s:015]. The isotopic component breaks down in several intervals: evaporitic anomalies make Permo-Carboniferous isotopic temperatures erroneously too cool, and early Paleozoic isotopic data imply implausibly high tropical temperatures exceeding 40°C [s:021][s:022]. The authors flag seven specific intervals requiring adjustment, demonstrating that raw isotopic data alone cannot produce a reliable Phanerozoic temperature curve without geological cross-checks [s:020]. The model also does not resolve extremely rapid (<1 million year) temperature fluctuations during coldest intervals, which are triggered by Milankovitch insolation variations and are only schematically illustrated [s:008].
