---
schema_version: '2.1'
id: PMC-3757088
kind: solved_problem
title: Reading DNA at single-nucleotide resolution with a mutant MspA nanopore and
  phi29 DNA polymerase
year: 2012
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 8feab5f2565d5d0e97ac4c9383594a0250c963f8df1b70d9c8d64e86fb1172a6
one_sentence_insight: Pairing a mutation-engineered MspA nanopore with phi29 DNA polymerase
  as a molecular motor achieves single-nucleotide resolution by controlling translocation
  speed while sensing individual bases.
the_trick: MspA's short, narrow constriction (~1.2 nm wide, ~0.6 nm long) blocks ionic
  current from only one or two nucleotides at a time, giving nucleotide-level sensitivity.
  phi29 DNAP acts as a molecular motor that ratchets single-stranded DNA through the
  pore one base at a time (~28 ms per step), slow enough for each base's current signature
  to be measured distinctly.
counterfactual: Without phi29 DNAP's motor control, DNA translocates through MspA
  at >1 nt/μs—millions of times faster than the measurement bandwidth—making individual
  nucleotide current levels impossible to resolve. Without MspA's narrow constriction,
  even slow translocation produces current changes too small to distinguish one base
  from another.
enabling_conditions:
- MspA constriction is short (~0.6 nm) and narrow (~1.2 nm) enough to isolate current
  blockade to one or two nucleotides simultaneously
- phi29 DNAP can generate ~37 pN of force, sufficient to counteract electrophoretic
  driving force (~10 pN) and maintain controlled stepping
- Blocking oligomer with abasic residues allows electric-field-triggered unzipping
  to expose the primer 3' end on demand
- Open pore current Io ~110 pA provides sufficient signal-to-noise ratio for detecting
  ~40 pA current differences between nucleotides
- Butterworth and Savitzky-Golay filtering at 2.5–5 kHz bandwidth resolves ~28 ms
  step durations without aliasing
problem_structure:
  objects: A single-stranded DNA molecule, a protein nanopore (MspA) embedded in a
    lipid bilayer, a DNA polymerase motor (phi29 DNAP), ionic current measured in
    picoamperes, and a blocking oligomer controlling initiation timing.
  unknown: The mapping from each nucleotide identity (A, T, C, G) to a distinct steady-state
    ionic current level, and the temporal sequence of those levels as a function of
    DNA sequence order.
  constraints: DNA must translocate through a single constriction at a rate slow enough
    for each nucleotide's current blockade to be resolved above noise (1-sigma < 1%
    of Io). The constriction volume must be small enough that only one or two nucleotides
    contribute to current blockade at any instant.
  objective: Resolve distinct, reproducible current levels for each of the four nucleotide
    types during controlled single-nucleotide translocation, enabling direct sequence
    readout without amplification or labeling.
  regime: Single-molecule, single-pore regime at physiological ionic strength (0.3
    M KCl), moderate applied voltage (+180 mV), and controlled translocation speeds
    of ~35 nt/s (median step duration ~28 ms).
  invariants: Open pore current Io is stable (~110 ± 6 pA) across experiments. Current
    levels for a given nucleotide context are reproducible across pores (scale factors
    0.96–1.04, additive offsets ±0.03). The phi29 DNAP motor steps in discrete single-nucleotide
    increments regardless of sequence.
failed_attempts:
- approach: α-hemolysin nanopore combined with DNA polymerase for controlled translocation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: α-hemolysin's constriction is too wide to produce nucleotide-specific
    current differences, so even though phi29 DNAP or other polymerases slowed DNA
    to 2.5–40 nt/sec, the resulting current modulations could not distinguish individual
    nucleotide identities.
  span: s:006
- approach: Sensitive nanopores (e.g., MspA) without motor control
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Without a molecular motor to slow translocation, DNA moves through
    MspA at >1 nt/μs, far exceeding the measurement bandwidth, so individual nucleotide
    current signatures are averaged into an unreadable blur.
  span: s:008
- approach: Alternative DNA polymerases (Klenow fragment, T7 DNAP) as molecular motors
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Klenow and T7 polymerases lack the sustained force generation (~37
    pN) and processivity (>70 kb) of phi29 DNAP, making them unable to reliably counteract
    electrophoretic forces and maintain controlled single-nucleotide stepping over
    readable sequence lengths.
  span: s:005
operator_interface:
  requires:
  - A sensing aperture whose spatial extent is smaller than the target information
    unit (sub-unit confinement zone)
  - A controllable-rate actuator that can drive sequential traversal of discrete units
    through the confinement zone at a speed compatible with measurement bandwidth
  - A trigger mechanism to initiate controlled traversal from a held state
  produces:
  - Discrete, distinguishable output levels per information unit during traversal,
    with temporal resolution matched to unit-by-unit passage
  - A step-wise signal trace whose level sequence can be aligned to a known or hypothesized
    unit sequence via pattern matching
  conflicts_with:
  - Extended repetitive unit sequences where adjacent units produce indistinguishable
    output levels
  - Traversal rates exceeding the measurement bandwidth's ability to resolve individual
    unit signatures
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Confining a sequential signal to a sub-unit-width sensing aperture
    while coupling it to a rate-controlled actuator transforms an unresolvable high-speed
    stream into a discretely measurable step-wise trace with one distinguishable output
    level per information unit.

    '
  before_state: 'A sequential stream of discrete information units traverses a sensing
    region at a rate too high for individual unit resolution, or the sensing region
    is wide enough to average multiple units into a single indistinguishable signal.

    '
  obstacle: 'Two coupled obstructions: (1) the sensing aperture is too wide relative
    to the information unit, causing multi-unit averaging that destroys per-unit discrimination;
    (2) without rate control, traversal speed exceeds measurement bandwidth, making
    even a narrow aperture unable to resolve individual units in time.

    '
  transformation: '(a) Geometrically confine the sensing aperture to a width and length
    smaller than a single information unit, so that only one unit occupies the detection
    zone at any instant. (b) Attach a processive, rate-limited actuator to the stream
    that drives unit-by-unit traversal through the confined zone at a speed matched
    to the measurement bandwidth, replacing uncontrolled bulk motion with deterministic
    stepping.

    '
  invariant_exploited: 'The physical extent of a single information unit sets a hard
    lower bound on the sensing aperture; by ensuring the aperture is strictly smaller
    than this bound, the measured signal becomes a function of exactly one unit at
    a time, making per-unit discrimination a geometric necessity rather than a statistical
    inference.

    '
  cost_paid: 'Requires a specific actuator matched to the stream type (processive
    enzymatic motor with known force-velocity characteristics); traversal rate is
    capped by the actuator''s stepping speed (~28 ms per unit), limiting total throughput;
    signal levels require per-setup calibration (multiplicative scale factors 0.96–1.04
    and additive offsets ±0.03) due to electrode potential variability; repetitive
    unit sequences produce degenerate output levels.

    '
  preconditions:
  - The information units are discrete, sequential, and individually distinguishable
    by their physical interaction with the confined sensing zone
  - A processive actuator exists that can grip the stream and drive it through the
    aperture at a controlled, sub-bandwidth rate
  - The actuator can be held in a stable pre-initiation state and released by a controllable
    trigger (e.g., chemical or electrical)
  - The sensing aperture can be fabricated or engineered to be geometrically smaller
    than one information unit
  failure_modes:
  - Adjacent units in the stream produce indistinguishable output levels (e.g., extended
    repetitive sequences), causing missing or merged steps in the trace
  - Actuator stalls or dissociates, releasing uncontrolled bulk traversal that exceeds
    measurement bandwidth
  - Electrode or interface potential drifts between measurement events, breaking cross-event
    comparability of output levels without recalibration
  - Step durations fall below the measurement bandwidth's temporal resolution, producing
    unresolvable short-lived current levels
sources:
- id: PMC-3757088
  title: Reading DNA at single-nucleotide resolution with a mutant MspA nanopore and
    phi29 DNA polymerase
  url: https://doi.org/10.1038/nbt.2171
solves:
- P-reading-dna-at-single-nucleotide-resolution-with-a-mutan
uses:
- enzymatic_molecular_motor
breaks_obstacle:
- uncontrolled_translocation_rate_vs_sensing_resolution
- sub_unit_spatial_resolution_in_throughput_channel
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a7dd912226cf
  domain_engineer:
    role: eng-06
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 63.4
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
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
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Combining the high sensitivity of a mutant MspA nanopore with phi29 DNA polymerase as a molecular motor enables single-nucleotide resolution of DNA translocation through controlled, stepwise movement [s:002].
- **The Trick:** Use phi29 DNAP to control DNA translocation rate while MspA's short, narrow constriction (~1.2 nm wide, ~0.6 nm long) detects current changes from individual nucleotides [s:004].
- **Counterfactual:** Without phi29 DNAP's motor control, DNA translocation is too fast (>1 nt/μs) to read individual nucleotides, as demonstrated in control experiments [s:008].

## 1. What Was the Problem?
Nanopore DNA sequencing requires detecting ionic current modulations as DNA passes through a pore's constriction, but achieving single-nucleotide resolution has remained elusive [s:003]. The challenge involves two long-standing hurdles: (1) creating a pore sensitive enough to distinguish individual nucleotides, and (2) controlling DNA translocation speed to allow measurement of each nucleotide's current signature [s:002]. Previous systems could slow DNA movement but lacked nucleotide-specific current resolution, while sensitive pores allowed DNA to pass too quickly for individual base detection [s:003]. The goal was to read nucleotide-specific current levels as an unmodified strand of DNA passes through a nanopore, enabling direct sequencing without amplification [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches failed because they addressed only one of the two required capabilities. α-hemolysin pores could be combined with DNA polymerases to slow translocation to 2.5–40 nt/sec, but α-hemolysin lacks the ability to resolve nucleotide-specific current levels [s:006]. Conversely, sensitive pores like MspA allowed DNA to translocate too rapidly (>1 nt/μs) without motor control, making individual nucleotide detection impossible [s:008]. Other DNA polymerases like Klenow fragment and T7 DNAP could control movement but phi29 DNAP offers unique advantages: it synthesizes very long stretches of DNA (>70 kb) and can work under loads of up to ~37 pN, enough to counteract electrophoretic forces driving DNA through the pore [s:005]. No system had yet successfully combined both high sensitivity and controlled translocation [s:003].

## 3. What Solution Worked
The solution combines engineered M2-NNN MspA nanopore with phi29 DNAP using a blocking oligomer technique [s:007]. MspA's short, narrow constriction (~1.2 nm wide, ~0.6 nm long) affects fewer nucleotides than other pores, enabling nucleotide-level sensitivity [s:004]. The phi29 DNAP binds to DNA and a blocking oligomer, then acts as a molecular motor to pull single-stranded DNA through MspA in controlled single-nucleotide steps [s:005]. The system operates at +180 mV applied voltage with 0.3 M KCl buffer, producing open pore current Io = 110 ± 6 pA [s:007]. During synthesis, DNA moves at controlled rates with median current level durations of ~28 ms and current differences up to 40 pA [s:002]. The phi29 DNAP's 5′-3′ extension and 3′-5′ exonuclease functions both move DNA in single-nucleotide steps, enabling precise translocation control [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Establish MspA pore in lipid bilayer:** Single MspA pores are inserted into a membrane separating cis and trans chambers containing 0.3 M KCl buffer, with +180 mV applied to the trans side [s:007].
2. **Prepare DNA-motor complex:** Anneal 80–91 nt DNA template to a 23-nt primer with a 15 or 29 nt blocking oligomer containing seven abasic residues at its 3′ end [s:007].
3. **Bind phi29 DNAP:** Add phi29 DNAP to form a complex that threads through MspA, with the DNAP resting on the pore's entrance [s:007].
4. **Initiate unzipping:** Electric force (~10 pN) on the template strand causes the blocking oligomer to unzip 3′ to 5′, exposing the extendable 3′ end of the primer [s:006].
5. **Trigger DNA synthesis:** Add 10 mM MgCl₂ and 100 μM each of dNTPs to allow phi29 DNAP to synthesize DNA, pulling the template through MspA in controlled steps [s:009].
6. **Detect current levels:** As each nucleotide passes through MspA's constriction, distinct current levels emerge (0.18–0.4 of Io) with median durations of ~28 ms [s:009].
7. **Filter and analyze:** Apply Butterworth filter at 2.5 kHz, downsample to 5 kHz, then use Savitzky-Golay filter and step detection to extract current levels [s:022].
8. **Align to sequence:** Use Needleman-Wunsch algorithm to correlate current patterns across multiple events and align to known DNA sequence [s:016].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified current level detection scenario where we verify the relationship between measured current and open pore current. The paper reports that current levels during synthesis range between 0.18 and 0.4 of Io, with specific values: ~0.20 Io for dT3, ~0.40 Io for dA3, ~0.37 Io for dC4, and ~0.30 Io for dG3 [s:013]. We can verify that these fractional values, when multiplied by the open pore current Io = 110 pA, produce physically reasonable current measurements [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Open pore current from paper [s:007]
Io = 110.0  # pA

# Fractional current levels from paper [s:013]
dT3_fraction = 0.20
dA3_fraction = 0.40
dC4_fraction = 0.37
dG3_fraction = 0.30

# Calculate absolute currents
dT3_current = Io * dT3_fraction
dA3_current = Io * dA3_fraction
dC4_current = Io * dC4_fraction
dG3_current = Io * dG3_fraction

# Verify ordering: dT3 < dG3 < dC4 < dA3
assert dT3_current < dG3_current < dC4_current < dA3_current, "Current ordering violated"

# Verify all currents are within reported range (0.18-0.4 of Io)
assert 0.18 * Io <= dT3_current <= 0.4 * Io, "dT3 outside range"
assert 0.18 * Io <= dG3_current <= 0.4 * Io, "dG3 outside range"
assert 0.18 * Io <= dC4_current <= 0.4 * Io, "dC4 outside range"
assert 0.18 * Io <= dA3_current <= 0.4 * Io, "dA3 outside range"

print(f"dT3: {dT3_current:.1f} pA, dG3: {dG3_current:.1f} pA, dC4: {dC4_current:.1f} pA, dA3: {dA3_current:.1f} pA")
```

## 6. Verification & Where It Breaks
The system was verified using six different DNA sequences with readable regions 42–53 nucleotides long, producing current traces that map to known DNA sequences [s:002]. For repetitive 'CAT' trinucleotide sequences, 475 events across 5 pores showed a repeated stair-step current motif, with a single dG substitution causing a perturbed pattern for about four steps before returning to the CAT motif [s:015]. Heteromeric DNA sequences produced consistent current patterns with distinct features corresponding to individual nucleotide steps, with 47 events across 4 pores for heteromer DNA 1 [s:016]. The average 1-sigma fluctuation in levels is below 1% of Io, demonstrating high reproducibility [s:028].

**Where it breaks:** Missing levels occur when adjacent current levels are indistinguishable or when step durations are too short to observe [s:017]. Extended homopolymer regions remain challenging to identify confidently [s:019]. The system requires development of automatic sequence extraction algorithms to translate current patterns into DNA sequences for unknown DNA [s:019]. Small voltage offsets due to electrode potential differences reduce comparability between events on different setups, requiring multiplicative scale factors (0.96–1.04) and additive offsets (±0.03) for proper comparison [s:024].
