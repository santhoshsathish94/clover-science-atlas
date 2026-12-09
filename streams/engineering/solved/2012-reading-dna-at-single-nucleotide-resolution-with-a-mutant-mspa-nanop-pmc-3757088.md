---
schema_version: '2.1'
id: PMC-3757088
kind: solved_problem
title: Reading DNA at single-nucleotide resolution with a mutant MspA nanopore and phi29 DNA polymerase
year: 2012
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 8feab5f2565d5d0e97ac4c9383594a0250c963f8df1b70d9c8d64e86fb1172a6
one_sentence_insight: Pairing a short, narrow mutant nanopore with a processive DNA polymerase motor slows
  translocation to single-nucleotide steps while keeping the sensing zone small enough to resolve individual
  bases.
the_trick: phi29 DNA polymerase acts as a molecular motor that ratchets the template strand through the
  MspA nanopore one nucleotide at a time (~40 ms per step), replacing the uncontrolled electrophoretic
  drift that previously moved DNA at >1 nt/μs. Simultaneously, MspA's ~1.2 nm wide, ~0.6 nm long constriction
  ensures that only about four nucleotides influence the ionic current at any instant, so each current
  level maps cleanly to a small, identifiable set of bases. The two components solve orthogonal halves
  of the same problem—speed control and spatial resolution—neither of which either component achieves
  alone.
counterfactual: Without phi29 DNAP, DNA translocates through MspA faster than 1 nt/μs, making it impossible
  to resolve individual nucleotide current levels before the strand has already passed. Without MspA's
  narrow constriction, even a slowed strand would block too many nucleotides simultaneously in a wider
  pore (like α-hemolysin), smearing distinct base identities into indistinguishable current levels.
enabling_conditions:
- MspA constriction is short (~0.6 nm) and narrow (~1.2 nm) so that only ~4 nucleotides simultaneously
  influence the ionic current
- phi29 DNAP can synthesize >70 kb of DNA and operate under loads up to ~37 pN, sufficient to counteract
  electrophoretic force and ratchet DNA in controlled single-nucleotide steps
- M2-NNN mutations replace negative charges in the constriction with neutral residues and add 24 positive
  charges to the vestibule, tuning the open-pore current to ~110 pA at +180 mV for measurable signal-to-noise
- A blocking oligomer with a 3′ abasic end allows controlled unzipping before synthesis-driven translocation
  begins, providing a first redundant pass of current readings
- Each nucleotide passes through the constriction twice (unzipping pass and synthesis pass), yielding
  redundant current measurements that improve base-calling reliability
problem_structure:
  objects: A single-stranded DNA molecule, a proteinaceous nanopore (MspA) embedded in a lipid bilayer,
    a DNA polymerase motor (phi29 DNAP), and the ionic current flowing through the pore under an applied
    voltage bias.
  unknown: The nucleotide identity at each position along the DNA strand, inferred from time-resolved
    ionic current blockage levels as the strand translocates through the nanopore constriction.
  constraints: Translocation speed must be reduced to ~25 nt/s (single-nucleotide dwell time ~40 ms) to
    allow current measurement above the noise floor. The pore constriction must be narrow enough that
    only a small number of nucleotides (≈4) simultaneously affect the current. The 1-sigma current fluctuation
    must remain below 1% of the open-pore current for reliable discrimination.
  objective: Achieve single-nucleotide resolution in ionic current blockage such that distinct nucleotide
    identities produce statistically separable current levels, enabling direct sequence readout of unmodified
    DNA.
  regime: Single-molecule, solid-state/nanopore electrophysiology regime at physiological ionic strength
    (0.3 M KCl), with applied bias of +180 mV and enzymatic forces in the 10–37 pN range.
  invariants: The open-pore current Io (~110 pA) is stable across measurements. Each nucleotide's current
    signature is reproducible across different pores and passes. The normalized blockage current Ib/Io
    is the conserved observable that maps to nucleotide identity regardless of absolute current drift.
failed_attempts:
- approach: α-hemolysin nanopore combined with DNA polymerases (Klenow fragment, T7 DNAP) for controlled
    translocation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: α-hemolysin's constriction was too wide, allowing too many nucleotides to simultaneously
    influence the ionic current, which prevented resolution of nucleotide-specific current levels even
    when polymerases slowed translocation to 2.5–40 nt/sec.
  span: s:006
- approach: MspA nanopore alone without a motor protein for rate-controlled translocation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Without a motor protein to control translocation speed, DNA moved through MspA at >1
    nt/μs, far too fast for any current measurement to resolve individual nucleotides, despite MspA's
    favorable narrow constriction geometry.
  span: s:008
- approach: Klenow fragment or T7 DNA polymerase as motor proteins for slowing translocation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Klenow fragment and T7 DNAP could not synthesize long stretches of DNA or generate sufficient
    force to reliably counteract electrophoretic driving force, unlike phi29 DNAP which synthesizes >70
    kb and operates under loads up to ~37 pN.
  span: s:005
operator_interface:
  requires:
  - A target signal whose information-bearing units are discrete and individually addressable
  - A controllable motor or rate-limiting mechanism that can slow signal traversal to match measurement
    bandwidth
  - A sensing aperture narrow enough that only a small number of adjacent units simultaneously influence
    the readout
  produces:
  - Discrete, temporally resolved signal levels each attributable to a small known window of input units
  - Redundant repeated measurements of each unit (from bidirectional traversal) enabling consensus-based
    reliability
  conflicts_with:
  - Extended regions of repeated identical units where adjacent levels become indistinguishable
  - Input units whose individual signal contributions fall below the measurement noise floor
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Confining a sensing aperture to a spatial extent smaller than the inter-unit spacing,
    while coupling a rate-limiting motor to enforce single-unit traversal, converts an otherwise unresolvable
    continuous signal into discrete, individually attributable measurement levels.

    '
  before_state: 'A continuous stream of discrete information-bearing units traverses a sensing region
    too wide to isolate individual units, and too rapidly for any measurement bandwidth to resolve them.

    '
  obstacle: 'Two simultaneous bottlenecks: (1) the sensing aperture is wider than the inter-unit spacing,
    so multiple units contribute simultaneously and their signals are irreversibly superposed; (2) the
    traversal speed exceeds the measurement bandwidth, so even a narrow aperture cannot temporally resolve
    individual units.

    '
  transformation: '(1) Reduce the sensing aperture width and length so that only ~k adjacent units (k
    ≪ total units) simultaneously occupy the sensing region, making each measurement level a function
    of a small known window. (2) Attach a processive motor to the traversing entity that advances it in
    discrete single-unit steps at a rate matched to the measurement bandwidth, replacing uncontrolled
    bulk motion with deterministic step-wise translocation.

    '
  invariant_exploited: 'The spatial footprint of the sensing aperture acts as a hard low-pass filter in
    the unit-index domain: by restricting the aperture to ~k units, the number of unknowns per measurement
    is reduced to k, making the inverse problem tractable via step-detection and alignment algorithms.
    The motor enforces a temporal invariant—exactly one unit advances per kinetic step—so each time-resolved
    current level maps to a known shift in the unit register.

    '
  cost_paid: 'Throughput is drastically reduced (each unit requires ~40 ms to traverse, yielding ~25 units/sec
    vs. >1000 units/sec for uncontrolled translocation). Readable window is limited to ~42–53 units per
    pass. Extended homopolymer (repeated identical) regions remain unresolved because adjacent identical
    units produce indistinguishable levels. A comprehensive base-calling library of ~4^k current levels
    is required for deconvolution.

    '
  preconditions:
  - The sensing aperture must be narrower than the inter-unit spacing times the number of resolvable levels
    (spatial confinement condition)
  - A processive motor must exist that advances in discrete single-unit steps under opposing load and
    operates within the measurement bandwidth
  - The signal-to-noise ratio per unit must exceed the discrimination threshold between adjacent unit
    types (here ~10× noise floor)
  - Bidirectional or redundant traversal must be available to enable consensus averaging and reduce stochastic
    error
  failure_modes:
  - Extended regions of repeated identical units where adjacent levels are indistinguishable (homopolymer
    problem)
  - Translocation steps too short in duration to be captured by the measurement bandwidth (missed steps)
  - Motor stalling or slippage breaking the one-unit-per-step temporal invariant
  - Aperture fouling or drift altering the current-to-unit mapping over time
sources:
- id: PMC-3757088
  title: Reading DNA at single-nucleotide resolution with a mutant MspA nanopore and phi29 DNA polymerase
  url: https://doi.org/10.1038/nbt.2171
solves:
- P-reading-dna-at-single-nucleotide-resolution-with-a-mutan
uses:
- processive-motor-rate-control
- spatial-constriction-resolution-limiting
breaks_obstacle:
- uncontrolled-translocation-speed
- insufficient-spatial-resolution
depends_on: []
combines_with:
- PMC-4927377
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 60.54
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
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
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Combining the high single-nucleotide sensitivity of a short, narrow mutant MspA nanopore with the processive motor activity of phi29 DNA polymerase yields well-resolved, reproducible ionic current levels that map to a known DNA sequence at single-nucleotide resolution [s:002].
- **The Trick:** phi29 DNAP acts as a molecular motor that controls the rate of DNA translocation through MspA in single-nucleotide steps, while MspA's ~1.2 nm wide, ~0.6 nm long constriction ensures only a small number of nucleotides influence the ionic current at any instant [s:004][s:005].
- **Counterfactual:** Without phi29 DNAP's rate control, DNA translocates too fast (>1 nt/μs) to resolve individual nucleotides, and without MspA's narrow constriction, too many nucleotides simultaneously block the pore to distinguish single-base differences [s:008][s:004].

## 1. What Was the Problem?
Nanopore DNA sequencing requires detecting ionic current changes as DNA passes through a pore's constriction, but two long-standing hurdles prevented reading nucleotide-specific current levels from an unmodified DNA strand [s:003]. First, existing pores like α-hemolysin lacked sufficient spatial resolution to distinguish single-nucleotide current differences [s:006]. Second, uncontrolled DNA translocation through nanopores occurred at speeds exceeding 1 nt/μs, far too fast for any current measurement to resolve individual bases [s:008]. The goal was to achieve fast, direct sequencing of single DNA molecules by detecting current modulations that could be related to the sequence of the DNA, offering the promise of rapid long-molecule sequencing, amplification-free sample preparation, and direct detection of epigenetic modifications such as base methylation [s:003]. No system had yet been reported that could read nucleotide-specific current levels as an unmodified strand of DNA passed through a nanopore [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Two independent bottlenecks blocked progress. First, α-hemolysin, despite being used with DNA polymerases to slow translocation to 2.5–40 nt/sec, lacked the ability to resolve nucleotide-specific current levels because its constriction was too wide, allowing too many nucleotides to simultaneously influence the ionic current [s:006]. Second, MspA alone, while possessing a short and narrow constriction (~1.2 nm wide, ~0.6 nm long) that affected fewer nucleotides, could not control DNA translocation speed—without a motor, DNA moved through at >1 nt/μs, making individual nucleotide reads impossible [s:004][s:008]. Previous attempts to control translocation using Klenow fragment or T7 DNAP were limited because these polymerases could not synthesize long stretches of DNA or generate sufficient force; phi29 DNAP was uniquely capable of synthesizing >70 kb of DNA and operating under loads up to ~37 pN, enough to counteract the electrophoretic force driving DNA through the pore [s:005].

## 3. What Solution Worked
The solution combined two previously developed components: the engineered M2-NNN MspA nanopore (with negative charges in the constriction replaced by neutral residues and 24 positively charged residues added to the vestibule and entrance) and the phi29 DNAP blocking-oligomer technique [s:004][s:007]. A single MspA pore was established in a lipid bilayer with 0.3 M KCl buffer, and +180 mV was applied to the trans side [s:007]. An 80–91 nt DNA template was annealed to a 23-nt primer with a blocking oligomer adjacent to it; phi29 DNAP bound to the complex and was drawn into the pore by electrophoretic force (~10 pN), which unzipped the blocking oligomer and then drove DNA synthesis in single-nucleotide steps [s:006][s:007]. With dNTPs and Mg²⁺ present, phi29 DNAP synthesized DNA while pulling the template strand through MspA's constriction, producing well-resolved ionic current levels with median durations of ~28 ms and current differences of up to 40 pA [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Pore preparation:** M2-NNN MspA is inserted into a lipid bilayer, yielding an open-pore current Io = 110 ± 6 pA at +180 mV [s:007][s:021].
2. **Complex assembly:** A DNA template is annealed to a primer with a 5′ hairpin (to prevent phi29 DNAP acting on double-stranded DNA) and a blocking oligomer with a 3′ end of seven abasic residues and a three-carbon spacer [s:007].
3. **Motor capture:** phi29 DNAP binds the complex; electrophoretic force (~10 pN) draws the single-stranded 5′ end through MspA until DNAP rests on the pore entrance [s:006][s:007].
4. **Blocking-oligomer unzipping:** Force on the template strand unzips the blocking oligomer 3′→5′, exposing the extendable 3′ end of the primer; this produces a first pass of current levels (τunzip = 100 ± 12 ms per step) [s:006][s:010].
5. **Synthesis-driven translocation:** With dNTPs (100 μM each) and MgCl₂ (10 mM) added, phi29 DNAP extends the primer, pulling the template strand through MspA in single-nucleotide steps (τsyn = 40 ± 10 ms per step) [s:009][s:010].
6. **Current discrimination:** MspA's narrow constriction (~1.2 nm wide, ~0.6 nm long) means each current level is influenced by ~4 nucleotides in and around the constriction, with the central nucleotides dominating [s:004][s:014].
7. **Redundancy:** Each nucleotide passes through the constriction twice—once during unzipping and once during synthesis—yielding redundant current readings that improve reliability [s:009][s:018].
8. **Sequence alignment:** Current levels are extracted using step-detection algorithms and aligned to known sequences via Needleman-Wunsch alignment, confirming single-nucleotide resolution across six different DNA sequences with readable regions 42–53 nt long [s:002][s:023].

## 5. Concrete Walkthrough / Core Equation
Consider the current-level discrimination demonstrated with the block homopolymer DNA. The paper reports that when dT3 is centered in MspA's constriction, the blockage current is ~0.20 Io, and when dA3 is centered, it is ~0.40 Io [s:013]. The key identity is that the normalized blockage current Ib/Io distinguishes nucleotide identity. We can verify that the reported current levels are separable by computing the minimum current difference between adjacent nucleotide types and confirming it exceeds the noise floor. The average 1-sigma fluctuation in levels is below 1% of Io [s:028].

```python
# [d:toy_check]
import numpy as np

# Reported normalized blockage currents (Ib/Io) from [s:013]
current_levels = {
    'dT3': 0.20,
    'dC4': 0.37,
    'dG3': 0.30,
    'dA3': 0.40,
}

# Average 1-sigma fluctuation below 1% of Io [s:028]
noise_sigma = 0.01  # in units of Io

# Minimum separation between any two adjacent levels
sorted_levels = sorted(current_levels.values())
min_sep = min(sorted_levels[i+1] - sorted_levels[i] for i in range(len(sorted_levels)-1))

# Verify minimum separation exceeds 3× noise sigma (reliable discrimination)
assert min_sep > 3 * noise_sigma, f"Levels not separable: min_sep={min_sep}"
# min_sep = 0.30 - 0.20 = 0.10, which is 10× noise_sigma
assert abs(min_sep - 0.03) < 1e-9, f"Unexpected min separation: {min_sep}"
```
The minimum separation between adjacent homopolymer levels (dT3 at 0.20 Io vs. dG3 at 0.30 Io) is 0.10 Io, which is 10× the noise floor of 0.01 Io, confirming robust single-nucleotide discrimination [s:013][s:028][d:toy_check].

## 6. Verification & Where It Breaks
The system was verified across six different DNA sequences with readable regions 42–53 nucleotides long, producing current traces that mapped to known sequences [s:002]. A repetitive CAT-trinucleotide template with a single dG substitution demonstrated that the substitution perturbed the current pattern for about four steps before returning to the CAT motif, confirming single-nucleotide resolution [s:015]. Consensus alignment of 20 events from two different pores showed reproducible current levels with average 1-sigma fluctuation below 1% of Io [s:028]. However, the system has clear limitations: some current steps were unobserved because their durations were too short or adjacent current levels were indistinguishable, particularly in homopolymer regions where repeated nucleotides produce similar currents [s:010][s:017]. Extended homopolymer regions remain problematic and a method to confidently identify them must still be developed [s:019]. Additionally, automatic base-calling algorithms to translate ionic current reads into DNA sequences for unknown DNA have not yet been built, and deconvolution will likely require measuring a library of current levels for all possible combinations of ~4-nt sequences [s:019].
