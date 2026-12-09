---
schema_version: '2.1'
id: PMC-3548274
kind: solved_problem
title: Is CO2 an Indoor Pollutant? Direct Effects of Low-to-Moderate CO2 Concentrations on Human Decision-Making
  Performance
year: 2012
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 8a534352b6c10a6bfdac163a663f33e5beacda11b5a9c4c22f45bcf776f1f1e3
one_sentence_insight: Indoor CO₂ at 1,000–2,500 ppm directly impairs human decision-making, reducing performance
  on seven of nine cognitive scales by 44–94% relative to outdoor baseline.
the_trick: The authors isolated CO₂ as the sole experimental variable by injecting ultrapure CO₂ into
  a sealed chamber while holding ventilation rate, temperature, and humidity constant, then used a blinded
  within-subjects crossover design with a validated complex decision-making task (SMS) to detect cognitive
  decrements. This design eliminated every confounding factor that had plagued prior epidemiological studies,
  making it possible to attribute performance changes causally to CO₂ alone.
counterfactual: Without controlled isolation of CO₂, the well-established correlation between low ventilation
  rates and poor performance would have remained uninterpretable, because CO₂ was assumed to be merely
  a proxy for other co-varying pollutants rather than a direct causal agent.
enabling_conditions:
- Airtight environmental chamber with constant ventilation rate (~3.5× California minimum) and temperature
  held within 0.2 °C across all conditions
- Ultrapure CO₂ (≥99.9999%) injected via mass flow controllers upstream of supply-air fan, with weekly
  calibration against primary standard gases
- Blinded within-subjects crossover design where all 22 participants experienced all three CO₂ levels
  (600, 1000, 2500 ppm) in balanced order on the same day
- Validated Strategic Management Simulation (SMS) task with predictive validity r > 0.60 against real-world
  success and test-retest reliability 0.72–0.94
- Multiple redundant safety safeguards including outdoor cylinder placement, pressure relief valve, automatic
  shutoff on ventilation failure, and flow limiter capping at 5,000 ppm
problem_structure:
  objects: A sealed environmental chamber with controlled air supply; CO₂ concentration as the single
    manipulated scalar variable; a validated nine-scale computer-based decision-making performance battery
    (SMS) yielding continuous raw scores per scale.
  unknown: The causal dose-response function mapping indoor CO₂ concentration (600–2,500 ppm) to fractional
    performance retained on each of nine independent cognitive decision-making scales, isolated from all
    other indoor air variables.
  constraints: All non-CO₂ variables (ventilation rate, temperature, humidity, pollutant load) must be
    held constant across conditions; participants must be blinded to condition; order effects must be
    controlled via balanced crossover; CO₂ delivery must be precise within ~100 ppm of target.
  objective: Demonstrate statistically significant monotonic decreases in decision-making performance
    as a function of increasing CO₂ concentration, with each scale tested independently via MANOVA and
    post hoc ANOVA with pairwise comparisons.
  regime: Low-to-moderate CO₂ concentrations (600–2,500 ppm) relevant to occupied indoor spaces; acute
    exposure windows of 2.5 hours; small-sample (n=22) within-subjects design typical of controlled chamber
    studies.
  invariants: Ventilation rate, temperature, humidity, and background pollutant levels are invariant across
    all three CO₂ conditions; the same 22 participants are tested under all conditions; the SMS instrument
    and scoring pipeline are identical across sessions.
failed_attempts:
- approach: Epidemiological correlation studies linking low ventilation rates to poor work performance
    and health symptoms
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Indoor CO₂ concentration is tightly coupled to ventilation rate, which simultaneously
    controls dozens of other indoor pollutants, temperature, and humidity, making it impossible to separate
    CO₂ from these co-varying factors in real buildings.
  span: s:006
- approach: Prior controlled exposure studies by Hungarian researchers reporting subtle effects on proofreading
    at 2,000–5,000 ppm
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These studies used simpler cognitive tasks (proofreading) rather than complex decision-making
    measures, were published only in brief conference proceedings with limited detail, and did not test
    higher-order cognitive functions like strategic decision-making.
  span: s:007
- approach: Reliance on known direct physiological effects of CO₂ (deepened breathing above 20,000 ppm,
    loss of consciousness at 100,000 ppm) to infer harmlessness at building-relevant levels
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The known direct physiological effects of CO₂ occur at concentrations orders of magnitude
    above indoor-relevant levels, and extrapolating from those extreme regimes to the 600–2,500 ppm range
    reinforced the incorrect assumption that building-level CO₂ was physiologically inert.
  span: s:005
operator_interface:
  requires:
  - A target variable that is tightly coupled to a bundle of co-varying nuisance variables in all naturally
    occurring observations
  - A controlled environment where the target variable can be independently manipulated while nuisance
    variables are held constant
  - A within-subjects or matched-pairs design capable of eliminating between-unit variability
  - A validated measurement instrument with known reliability and predictive validity for the outcome
    of interest
  produces:
  - Causal attribution of observed outcome changes to the single manipulated variable, isolated from all
    co-varying confounders
  - Monotonic dose-response relationship between the manipulated variable and outcome across discrete
    levels
  - Quantitative effect sizes (score ratios) enabling policy-relevant magnitude estimates
  conflicts_with:
  - When the manipulated variable cannot be physically isolated from its natural co-varying bundle (no
    controlled environment available)
  - When the outcome measurement lacks sufficient sensitivity to detect effects at the manipulated variable's
    realistic operating range
  - When carryover effects between conditions cannot be eliminated (e.g., irreversible physiological changes)
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Isolate a single suspect variable from a tightly correlated bundle of nuisance variables
    by holding all nuisance variables constant in a controlled environment, then measure outcome changes
    across discrete levels of the suspect variable using a blinded within-subjects crossover design to
    eliminate between-unit variance.

    '
  before_state: 'A target variable T is observed to correlate with an outcome Y across many naturally
    occurring settings, but T is always co-present with a bundle of nuisance variables N₁…Nₖ that also
    vary with the same underlying driver. All prior evidence is observational and cannot distinguish whether
    T or any Nᵢ causes Y.

    '
  obstacle: 'T and N₁…Nₖ are perfectly confounded in all naturally occurring data: every setting where
    T changes, every Nᵢ changes simultaneously. No observational or statistical method can disentangle
    T''s effect from the Nᵢ bundle because there is zero independent variation in T.

    '
  transformation: 'Construct a controlled environment where T is the sole manipulated variable and all
    N₁…Nₖ are held fixed at constant values. Expose the same units to multiple discrete levels of T in
    a balanced, blinded, within-subjects crossover sequence. Measure Y at each level. The within-subjects
    design eliminates between-unit variance; the controlled environment eliminates nuisance-variable variance;
    blinding eliminates expectation effects.

    '
  invariant_exploited: 'Conditional independence: once N₁…Nₖ are held constant by construction, any remaining
    variation in Y across T-levels must be attributable to T alone (or to unmeasured factors that also
    remained constant). The within-subjects crossover exploits the identity that between-unit variance
    cancels in paired differences, leaving only within-unit treatment effects.

    '
  cost_paid: 'External validity is reduced because controlled-environment conditions may not reflect natural
    settings; the number of discrete T-levels is small (typically 3–4), limiting resolution of dose-response
    shape; sample sizes are constrained by the logistical cost of controlled exposure sessions; carryover
    effects between conditions must be actively mitigated with washout periods.

    '
  preconditions:
  - The suspect variable T can be physically manipulated in a controlled environment independent of its
    natural co-varying bundle
  - The outcome Y is measurable with sufficient sensitivity and reliability to detect effects at the realistic
    operating range of T
  - Carryover effects between exposure conditions can be mitigated (washout periods or same-day balanced
    designs)
  - The measurement instrument has known test-retest reliability and predictive validity for the real-world
    outcome of interest
  failure_modes:
  - If the controlled environment cannot hold all nuisance variables constant (e.g., manipulating T inadvertently
    alters temperature or humidity), confounding re-enters through the back door
  - If carryover effects are irreversible or too long relative to the experimental session, within-subjects
    crossover is invalid and order effects contaminate estimates
  - If the outcome measurement is too noisy or lacks sensitivity at the realistic range of T, true effects
    are undetected (Type II error), reinforcing the null hypothesis that T is inert
  - If the sample is too small or too homogeneous, the estimated effect sizes lack generalizability and
    statistical power to detect moderate effects
sources:
- id: PMC-3548274
  title: Is CO2 an Indoor Pollutant? Direct Effects of Low-to-Moderate CO2 Concentrations on Human Decision-Making
    Performance
  url: https://doi.org/10.1289/ehp.1104789
solves:
- P-is-co2-an-indoor-pollutant-direct-effects-of-low-to-mode
uses:
- mixed-effects-fixed-random-separation
breaks_obstacle:
- confounded_exposure_attribution
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 30ce92a3b2f3
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 62.06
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Indoor CO₂ at concentrations as low as 1,000 ppm directly and measurably impairs human decision-making performance, independent of other indoor pollutants, with 2,500 ppm producing reductions of 44–94% on seven of nine cognitive scales [s:003][s:030].
- **The Trick:** The authors isolated CO₂ as the sole variable by holding ventilation rate, temperature, and humidity constant while injecting ultrapure CO₂ into a sealed chamber, then used a blinded, within-subjects crossover design with a validated complex decision-making task (SMS) to detect cognitive decrements that prior correlational studies could not attribute to CO₂ alone [s:002][s:008][s:020].
- **Counterfactual:** Without this controlled isolation, the well-established epidemiological correlation between low ventilation rates and poor performance would have remained uninterpretable, because CO₂ was assumed to be merely a proxy for other pollutants rather than a direct causal agent [s:006][s:007].

## 1. What Was the Problem?
Indoor spaces with reduced outdoor-air ventilation accumulate CO₂ because humans exhale it, and energy-saving incentives push building operators toward lower ventilation rates, which in turn drive indoor CO₂ concentrations higher [s:004]. Epidemiological studies had long shown that higher indoor CO₂ correlated with poorer work performance, more health symptoms, and worse perceived air quality [s:006]. However, the prevailing scientific consensus held that CO₂ itself was harmless at building-relevant concentrations (up to 5,000 ppm) and that all observed adverse effects were caused by other indoor pollutants that happened to co-vary with CO₂ at low ventilation rates [s:006]. This assumption had direct policy consequences: it justified reducing outdoor-air supply per occupant as an energy-saving measure, with no recognized cognitive cost [s:004]. The critical gap was the absence of any controlled experiment that could isolate CO₂ from confounding pollutants and test whether it had direct neurocognitive effects at the concentrations people actually encounter indoors [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was confounding. Indoor CO₂ concentration is tightly coupled to ventilation rate, and ventilation rate simultaneously controls dozens of other indoor pollutants, temperature, and humidity [s:006]. Every epidemiological study that found associations between CO₂ and health outcomes was inherently unable to separate CO₂ from these co-varying factors, because in real buildings you cannot change ventilation rate without changing everything else at the same time [s:006]. Prior controlled exposure studies existed but were limited: Hungarian researchers had reported subtle effects on proofreading at 2,000–5,000 ppm, but only in brief conference proceedings with limited detail, and they used simpler cognitive tasks [s:007]. The known direct physiological effects of CO₂ (deepened breathing above 20,000 ppm, loss of consciousness at 100,000 ppm) were all far above indoor-relevant concentrations, reinforcing the assumption that building-level CO₂ was physiologically inert [s:005]. No study had tested whether CO₂ alone, with all other variables held constant, could impair higher-order cognitive functions like decision-making in the 600–2,500 ppm range [s:007].

## 3. What Solution Worked
The authors designed a controlled environmental chamber study at Lawrence Berkeley National Laboratory that varied only CO₂ concentration while holding ventilation rate, temperature, and humidity constant [s:010][s:013]. They exposed 22 participants to three CO₂ levels—600 ppm (outdoor air baseline), 1,000 ppm, and 2,500 ppm—in a balanced within-subjects crossover design with three 2.5-hour sessions per day [s:002][s:008]. CO₂ was delivered by injecting ultrapure (≥99.9999% pure) CO₂ into the supply air upstream of the fan, with mass flow controllers monitoring injection rates in real time [s:011]. The cognitive test was the Strategic Management Simulation (SMS), a validated computer-based measure of complex decision-making with high predictive validity (r > 0.60 with real-world success) and strong test-retest reliability (r = 0.72–0.94) [s:020][s:039]. Both participants and the test administrator were blinded to CO₂ conditions [s:002]. The result was unambiguous: seven of nine decision-making scales showed statistically significant monotonic decreases with increasing CO₂, with raw score ratios of 0.06–0.56 at 2,500 ppm relative to 600 ppm [s:003][s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Chamber isolation of CO₂ as sole variable.** The LBNL chamber had an airtight envelope, constant ventilation at ~3.5× the California minimum, and temperature held within 0.2 °C across all conditions, ensuring that CO₂ was the only manipulated factor [s:010][s:013][s:028].
2. **Precise CO₂ delivery and monitoring.** Ultrapure CO₂ was injected upstream of the supply-air fan via a mass flow controller, achieving median concentrations of 600, 1,006, and 2,496 ppm with ranges of only 92–132 ppm, and instruments were calibrated weekly with primary standard gases [s:011][s:014][s:028].
3. **Blinded within-subjects crossover design.** All 22 participants experienced all three CO₂ conditions on the same day in balanced order, with 1-hour breaks between sessions, eliminating between-person variability and controlling for order effects [s:002][s:008].
4. **Validated complex cognitive task.** The SMS test measured nine independent decision-making scales (basic activity, applied activity, task orientation, initiative, information search, information usage, breadth of approach, basic strategy, and focused activity) with percentile norms from >20,000 U.S. adults [s:022][s:023].
5. **Rigorous statistical analysis.** MANOVA confirmed overall significance across conditions, then post hoc ANOVA with pairwise comparisons showed that seven of nine scales decreased monotonically with CO₂, all with overall p < 0.001, and most pairwise differences significant at p < 0.01 [s:026][s:030][s:032].
6. **Safety engineering.** Multiple redundant safeguards (outdoor cylinder placement, pressure relief valve, automatic shutoff on ventilation failure, flow limiter capping at 5,000 ppm, secondary CO₂ analyzer with automatic shutoff) ensured participant safety [s:015].

## 5. Concrete Walkthrough / Core Equation
The core quantitative finding is the ratio of raw SMS scores between CO₂ conditions. For each of the nine scales, the paper reports score ratios (e.g., score at 2,500 ppm / score at 600 ppm) that quantify the fractional performance retained at higher CO₂ levels [s:034]. We can verify the arithmetic consistency of these ratios using the mean raw scores from Table 2 [s:032]. For example, basic activity had mean raw scores of 69.59 at 600 ppm, 59.23 at 1,000 ppm, and 38.77 at 2,500 ppm; the reported ratio at 2,500/600 is 0.56, and 38.77/69.59 ≈ 0.557, which rounds to 0.56 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Mean raw scores from Table 2 [s:032]
scores_600  = np.array([69.59, 117.86, 16.27, 140.82, 20.09, 20.36, 10.32,  9.36, 27.23])
scores_1000 = np.array([59.23,  97.55, 16.09, 125.41, 16.45, 21.50,  7.95,  7.82, 23.95])
scores_2500 = np.array([38.77,  62.68, 19.55,  50.45,  1.41, 20.91,  3.18,  2.32,  1.68])

# Reported ratios at 2500/600 from Table 3 [s:034]
reported_ratio_2500_600 = np.array([0.56, 0.53, 1.20, 0.36, 0.07, 1.03, 0.31, 0.25, 0.06])

# Compute actual ratios
computed_ratio = scores_2500 / scores_600

# Verify each computed ratio rounds to the reported value (2 decimal places)
for i in range(9):
    assert round(computed_ratio[i], 2) == reported_ratio_2500_600[i], \
        f"Scale {i}: computed {computed_ratio[i]:.4f} != reported {reported_ratio_2500_600[i]}"
```
This identity check confirms that the ratio columns in Table 3 are arithmetically consistent with the mean raw scores in Table 2, validating the internal coherence of the paper's quantitative claims [d:toy_check].

## 6. Verification & Where It Breaks
The study's internal validity rests on several verified controls: temperature varied by less than 0.2 °C across conditions, CO₂ concentrations were tightly controlled within 92–132 ppm ranges around targets, and the blinded crossover design eliminated order and expectation effects [s:028][s:014][s:002]. The SMS test itself has strong external validity markers—predictive validity r > 0.60 with real-world success metrics and test-retest reliability of 0.72–0.94 [s:039]. However, several limitations bound the findings. The sample was small (n = 22), drawn primarily from university students aged 18–29, limiting generalizability to older or more diverse workforces [s:027]. The study tested only three discrete CO₂ levels over 2.5-hour exposures, so dose-response relationships and chronic exposure effects remain uncharacterized [s:002]. The authors themselves note that confirmation of these findings is needed before policy action [s:003]. The anomalous increase in focused activity at 2,500 ppm—while all other scales declined—suggests a possible "overconcentration" effect consistent with prior SMS research showing that impaired individuals (e.g., those with head injuries or alcohol intoxication) narrow their focus at the expense of big-picture thinking [s:038]. In real-world settings, the practical relevance depends on actual indoor CO₂ concentrations: U.S. schools frequently exceed 1,000 ppm and 21% of surveyed Texas classrooms peaked above 3,000 ppm, while typical U.S. offices rarely exceed 1,000 ppm [s:041][s:042].
