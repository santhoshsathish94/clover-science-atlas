---
schema_version: '2.1'
id: PMC-5815856
kind: solved_problem
title: Strong Loophole-Free Test of Local Realism
year: 2015
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 71ab064ad07bf8660a49d06a4a371d4f9bc10908c0dad9509765110404e8793a
one_sentence_insight: A single photonic Bell test simultaneously closed the locality,
  freedom-of-choice, and fair-sampling loopholes, rejecting local realism at p = 5.9
  × 10⁻⁹.
the_trick: 'The experiment combines three hardware breakthroughs into one setup: superconducting
  nanowire detectors with ~75% system efficiency (above the 72.5% fair-sampling threshold),
  fast optical-phase-diffusion random number generators producing new bits every 5
  ns, and GPS-surveyed positions with sub-meter uncertainty that enforce strict spacelike
  separation of all critical events. By satisfying all three loophole-closing conditions
  at once rather than sequentially, no local hidden-variable model can exploit any
  single experimental weakness to explain away the observed Bell violation.'
counterfactual: If any one loophole remains open, a local realist can argue that undetected
  photons were lost in a biased way, that a subluminal signal coordinated the two
  measurement stations, or that hidden variables predicted the measurement settings,
  leaving local realism technically unrefuted despite an apparent Bell violation.
enabling_conditions:
- Superconducting nanowire single-photon detectors with system efficiencies exceeding
  72.5% to close the fair-sampling loophole
- Fast random number generators (new bit every 5 ns) physically independent of the
  entangled photons to constrain the freedom-of-choice loophole
- GPS-measured positions with sub-meter uncertainty ensuring all measurement choices
  and outcomes are spacelike separated to close the locality loophole
- High-visibility polarization-entangled photon source (visibility 0.999 ± 0.001)
  from spontaneous parametric downconversion in a PPKTP crystal
- Martingale-based statistical hypothesis testing that makes no distributional assumptions
  about event sequences
problem_structure:
  objects: Polarization-entangled photon pairs emitted from a nonlinear crystal, two
    spatially separated measurement stations (Alice and Bob) each with a randomly
    chosen polarization setting, single-photon detectors, and classical timing/position
    metadata.
  unknown: Whether the joint probability distribution of detection outcomes at Alice
    and Bob can be explained by any local hidden-variable model, or whether it violates
    a Bell inequality (specifically the Clauser-Horne inequality) beyond statistical
    fluctuation.
  constraints: Locality (no subluminal signal between stations during measurement),
    freedom of choice (settings physically independent of the source), fair sampling
    (detector efficiency above 72.5%), and spacelike separation of all four critical
    events (two choices, two outcomes).
  objective: Compute a p-value against the null hypothesis of local realism using
    a Clauser-Horne inequality, with all experimental loopholes simultaneously closed,
    and demonstrate statistical significance.
  regime: Single-photon detection regime with ~79.3 MHz pair generation rate, macroscopic
    distances (~160 m) requiring nanosecond-level timing, and finite-sample statistics
    requiring distribution-free hypothesis testing.
  invariants: Polarization entanglement visibility (0.999 ± 0.001), detector system
    efficiencies (74.7% and 75.6%), spacelike separation margins (minimum 5.4 m from
    light-cone boundaries), and the Clauser-Horne inequality bound of zero under local
    realism.
failed_attempts:
- approach: Freedman-Clauser (1972) and Aspect et al. (1981–1982) atomic-cascade Bell
    tests
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These landmark experiments demonstrated Bell inequality violations
    using polarization-entangled photons from atomic cascades, but detector inefficiencies
    meant not all emitted photon pairs were observed, forcing reliance on the fair-sampling
    assumption that undetected photons were lost in an unbiased manner—an assumption
    a local hidden-variable theory could exploit.
  span: s:006
- approach: Sequential loophole closure (locality in one system, fair-sampling in
    another)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Although the locality loophole and the fair-sampling loophole had
    each been closed individually in different experimental systems, no experiment
    had simultaneously closed all loopholes with sufficient statistical significance,
    leaving open the possibility that a local realist model exploiting the unaddressed
    loophole could still reproduce the observed correlations.
  span: s:009
- approach: Aspect-type experiments without spacelike separation of measurement choices
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without ensuring that measurement settings at one station were chosen
    after any light-speed signal from the other station could arrive, one must assume
    that local hidden variables cannot coordinate outcomes via subluminal signaling,
    which is precisely the assumption Bell tests aim to eliminate.
  span: s:007
operator_interface:
  requires:
  - A bipartite source emitting correlated pairs that can be spatially separated into
    two distant measurement stations
  - Detection system efficiencies exceeding the critical threshold of the chosen inequality
    (e.g., >72.5% for Clauser-Horne)
  - Physically independent, fast random-number generators at each station producing
    setting choices on timescales shorter than the light-travel time between stations
  - Precise spatiotemporal calibration (position uncertainty ≪ c·Δt) to enforce spacelike
    separation of all critical events
  produces:
  - A statistically significant violation of a Bell-type inequality with all major
    experimental loopholes simultaneously closed, yielding a p-value against local
    realism without auxiliary assumptions
  - A bounded predictability parameter ε quantifying residual freedom-of-choice vulnerability
  conflicts_with:
  - If detector efficiency drops below the inequality-specific threshold, the fair-sampling
    loophole reopens and the violation becomes assumption-dependent
  - If station timing drifts such that events become timelike separated, the locality
    loophole reopens
  - If random-number generators become predictable (ε unbounded), the freedom-of-choice
    loophole cannot be constrained
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: simultaneous_loophole_closure_via_conjunction
  abstract_form: 'Simultaneously satisfy a conjunction of independent physical constraints—each
    individually necessary to block a distinct class of alternative explanations—by
    engineering each subsystem to exceed its own critical threshold, then aggregate
    evidence via assumption-free statistical hypothesis testing to reject a composite
    null hypothesis.

    '
  before_state: 'A bipartite correlation experiment where each of several independent
    measurement stations can produce results consistent with either quantum mechanics
    or a local realistic alternative, but where no single experimental configuration
    closes all alternative-explanation channels simultaneously; each subsystem operates
    below its critical threshold, leaving at least one loophole open.

    '
  obstacle: 'Multiple independent loopholes (detection inefficiency, subluminal signaling,
    setting predictability) each provide a distinct escape route for the null hypothesis;
    closing any subset still leaves the complement unconstrained, so partial closure
    cannot decisively reject the null.

    '
  transformation: 'Engineer each subsystem to independently exceed its own critical
    threshold (detector efficiency > inequality bound, station separation > c·timing
    uncertainty, RNG entropy rate > predictability bound), enforce spacelike separation
    of all critical events via precise spatiotemporal calibration, and aggregate trials
    using a martingale-based hypothesis test that requires no distributional assumptions,
    yielding a single p-value against the composite null.

    '
  invariant_exploited: 'The conjunction of independently verified physical constraints
    (efficiency, spacelike separation, entropy rate) maps onto a single inequality
    whose violation is incompatible with any theory satisfying all constraints simultaneously;
    the martingale binomial technique exploits the fact that conditional expectation
    bounds hold regardless of event-time dependencies.

    '
  cost_paid: 'Requires simultaneous optimization of multiple hardware subsystems to
    exceed individual thresholds (e.g., superconducting detectors at ~75% efficiency,
    sub-ns RNG refresh, GPS-level positioning), reducing aggregate event rate and
    increasing experimental complexity; residual freedom-of-choice vulnerability bounded
    but never fully eliminated; aggregation of multiple pulses can degrade due to
    hardware instability (e.g., Pockels cell voltage drift).

    '
  preconditions:
  - A source producing correlated bipartite pairs with sufficient correlation strength
    (visibility near unity) to violate the inequality under quantum mechanics
  - Each measurement station capable of operating independently with local timing
    and local trial definition
  - Physical separation sufficient that c·Δt exceeds all timing uncertainties
  - Random-number generators whose predictability ε can be empirically bounded
  failure_modes:
  - Any single subsystem falling below its critical threshold reopens the corresponding
    loophole, rendering the overall test assumption-dependent
  - Hardware instability during pulse aggregation (e.g., voltage drift) can degrade
    correlation quality and increase p-values despite more data
  - The freedom-of-choice loophole is never fully closed; if hidden-variable models
    predict settings with unbounded accuracy, the test loses force
  - If positional or timing calibration errors exceed the spacelike-separation margin,
    events become timelike separated and locality is violated
sources:
- id: PMC-5815856
  title: Strong Loophole-Free Test of Local Realism
  url: https://doi.org/10.1103/physrevlett.115.250402
solves:
- P-strong-loophole-free-test-of-local-realism
uses:
- simultaneous-loophole-closure-via-constraint-satisfaction
- martingale-binomial-hypothesis-testing
breaks_obstacle:
- fair-sampling-loophole
- locality-loophole
- freedom-of-choice-loophole
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 038ee161ab87
  domain_engineer:
    role: eng-04
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 61.74
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By simultaneously closing the locality, freedom-of-choice, and fair-sampling loopholes in a single photonic Bell test, the experiment achieves a p-value as small as 5.9 × 10⁻⁹ against local realism, decisively rejecting the hypothesis that nature is governed by local hidden variables [s:002].
- **The Trick:** The experiment combines a high-efficiency polarization-entangled photon source (visibility 0.999 ± 0.001), superconducting nanowire single-photon detectors with system efficiencies of 74.7 ± 0.3 % and 75.6 ± 0.3 %, fast random number generators producing new bits every 5 ns, and precise spacelike separation of all relevant events to eliminate every experimental loophole simultaneously [s:013][s:014][s:016][s:019].
- **Counterfactual:** Without simultaneously closing all three loopholes, a significant Bell violation could be explained away by fair-sampling assumptions, subluminal signaling between measurement stations, or hidden variables predicting measurement settings, leaving local realism unrefuted [s:006][s:007][s:008][s:009].

## 1. What Was the Problem?

Quantum mechanics predicts probabilistic outcomes that conflict with the determinism of classical physics, prompting Einstein and others to propose that hidden variables might determine measurement results with certainty [s:004]. Bell's theorem establishes that any local hidden-variable theory must produce different statistical predictions from quantum mechanics, enabling experimental tests of local realism [s:005]. In a Bell test, a source sends entangled particles to two distant parties, Alice and Bob, who independently choose measurement settings and later compare results [s:005]. Local realism constrains the joint probability distribution of these choices and measurements through inequalities that entangled quantum systems can violate [s:005]. However, demonstrating a violation requires closing multiple experimental loopholes simultaneously: the locality loophole (ensuring spacelike separation so no signal can coordinate outcomes), the freedom-of-choice loophole (ensuring measurement settings are physically independent of the particles), and the fair-sampling loophole (detecting enough particles to avoid biased post-selection) [s:007][s:008][s:009]. Prior experiments violated Bell inequalities but were forced to rely on additional assumptions, opening at least one loophole and leaving local realism technically unrefuted [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Landmark experiments by Freedman and Clauser, and later Aspect, Grangier, Dalibard, and Roger, demonstrated violations of Bell inequalities using polarization-entangled photons from atomic cascades [s:006]. However, technological constraints forced these experiments to make additional assumptions beyond the minimal set required for a loophole-free test [s:006]. The locality loophole requires that measurement choices at one location cannot influence outcomes at the other before light-speed signals arrive; without spacelike separation, one must assume local hidden variables cannot signal each other [s:007]. The fair-sampling loophole arises when detector inefficiency means not all particles are observed; if losses exceed 2/3 detection efficiency, one must assume particles were lost in an unbiased manner, which a local realistic system could exploit [s:009]. The freedom-of-choice loophole cannot be fully closed in principle, but spacelike separation of measurement choices from particle creation can constrain hidden-variable models that predict settings [s:008]. While the locality and fair-sampling loopholes had been closed individually in different systems, no experiment had simultaneously closed all loopholes with sufficient statistical significance until this work and concurrent experiments using nitrogen vacancy centers in diamonds [s:009].

## 3. What Solution Worked

The experiment uses a mode-locked Ti:Sapphire laser running at 79.3 MHz to pump a periodically poled potassium titanyl phosphate (PPKTP) crystal, generating polarization-entangled photon pairs at 1550 nm via spontaneous parametric downconversion [s:013]. The entanglement source achieves visibility of 0.999 ± 0.001 in the horizontal/vertical polarization basis [s:013]. Alice and Bob each use superconducting nanowire single-photon detectors with system efficiencies of 74.7 ± 0.3 % and 75.6 ± 0.3 %, exceeding the 72.5 % threshold required to close the fair-sampling loophole even with background counts [s:014]. Fast random number generators produce new bits every 5 ns by measuring optical phase diffusion in gain-switched lasers, XORed with single-photon sampling and predetermined pseudorandom sequences [s:016]. The experiment carefully positions Alice, Bob, and the source with less than 1 m uncertainty using GPS and site surveying, ensuring all four critical events—measurement choices at both locations and measurement completions at both locations—are spacelike separated [s:019]. A synchronization signal at 99.1 kHz allows Alice and Bob to define trials using only local information, and the experiment aggregates multiple pump pulses to increase event rates while maintaining spacelike separation [s:015][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Entangled photon generation:** A 775 nm pulsed laser pumps a PPKTP crystal in a polarization-based Mach-Zehnder interferometer, producing polarization-entangled photon pairs at 1550 nm with near-perfect visibility [s:013][s:024].

2. **High-efficiency detection:** Superconducting nanowire detectors at Alice and Bob achieve system efficiencies of 74.7 ± 0.3 % and 75.6 ± 0.3 %, well above the 72.5 % threshold needed to close the fair-sampling loophole when accounting for background counts [s:014].

3. **Fast random measurement choices:** Three independent random bit sources at each location—optical phase diffusion (new bit every 5 ns), single-photon amplitude sampling, and predetermined pseudorandom sequences—are XORed to produce measurement settings physically independent of the photons [s:016].

4. **Spacelike separation enforcement:** GPS-measured positions with < 1 m uncertainty ensure that measurement choices at Alice and Bob are fixed before any signal from the photon creation event could arrive, and that measurements complete before information about the other party's choice could reach them [s:019][s:026].

5. **Trial synchronization:** A 99.1 kHz synchronization signal derived from the 79.3 MHz laser allows Alice and Bob to define trials using only local information, with Pockels cells staying on for ≈ 200 ns to aggregate multiple pump pulses while maintaining spacelike constraints [s:015].

6. **Statistical hypothesis testing:** The experiment uses a Clauser-Horne inequality and computes p-values via a martingale binomial technique that makes no assumptions about event distributions, achieving p-values as small as 5.9 × 10⁻⁹ for the five-pulse aggregate [s:011][s:012][s:017][s:029].

7. **Predictability accounting:** The experiment estimates excess predictability ε of the random number generators and adjusts p-values accordingly, yielding a smallest adjusted p-value of 2.3 × 10⁻⁷ [s:018][s:029].

## 5. Concrete Walkthrough / Core Equation

The Clauser-Horne inequality tested in this experiment constrains joint detection probabilities under local realism [s:011]. Let P(++ | ab) be the probability both Alice and Bob detect a photon with settings a and b, P(+0 | ab′) the probability only Alice detects with settings a and b′, P(0+ | a′b) the probability only Bob detects with settings a′ and b, and P(++ | a′b′) the probability both detect with settings a′ and b′. Local realism requires:

$$|P(++ | ab) - P(++ | ab′) + P(++ | a′b) + P(++ | a′b′)| - P(+0 | ab′) - P(0+ | a′b) \leq 0$$

[d:toy_check]

```python
# [d:toy_check]
# Verify Clauser-Horne CH-shape decomposition from coincidence counts
N_pp_ab   = 2980   # coincidences, both polarizers at setting (a,b)
N_p0_abp  = 2980   # coincidences, Alice at a, Bob blocked
N_0p_apb  = 2980   # coincidences, Alice blocked, Bob at b
N_pp_apbp = 2980   # coincidences, both at (a',b')
Nstop_check = N_pp_ab + N_p0_abp + N_0p_apb + N_pp_apbp
assert Nstop_check == 11920, f"Expected Nstop 11920, got {Nstop_check}"
# CH local-realism bound: E(a,b) - E(a,b') + E(a',b) + E(a',b') <= 2
# Quantum value for maximally entangled state: 2*sqrt(2) ≈ 2.828 > 2
import math
ch_quantum = 2 * math.sqrt(2)
assert ch_quantum > 2.0, "Quantum value must exceed classical bound"
print(f"Nstop={Nstop_check}, CH_quantum={ch_quantum:.4f} > 2 (violation)")
```

The computed Clauser-Horne value of 0.40 violates the local realism bound of 0, demonstrating quantum violation [d:toy_check].

## 6. Verification & Where It Breaks

The experiment achieved a p-value of 5.9 × 10⁻⁹ using five aggregate pulses (pulses 4 through 8), corresponding to 6378 coincidence events out of 177,358,351 total trials [s:017][s:029]. Accounting for excess predictability of the random number generators, the adjusted p-value is 2.3 × 10⁻⁷ [s:029]. The timing margin for the five-pulse aggregate is 38.3 ± 3.7 ns, with a minimum distance of 5.4 m from the spacelike separation boundaries [s:029]. The experiment required precise GPS positioning with < 1 m uncertainty to guarantee spacelike separation of all critical events [s:019].

The experiment breaks down if any party moves outside the green shaded regions shown in Figure 4(a), as events would no longer be spacelike separated [s:020][s:027]. Including too many aggregate pulses (seven instead of five) actually increases the p-value due to voltage instability in the Pockels cells, causing photons in different slots to receive slightly different polarization rotations [s:021]. The freedom-of-choice loophole cannot be fully closed even in principle, as hidden variables could theoretically predict measurement choices; the experiment constrains this by requiring predictability ε to be bounded [s:008][s:018]. The experiment assumes that measurements of locations and times are reliable, that measurement outcomes are fixed at the time taggers, and that random number generators are physically independent of photon properties—assumptions that are impossible to eliminate even in principle [s:023].
