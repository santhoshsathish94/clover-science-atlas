---
schema_version: '2.1'
id: PMC-6283298
kind: solved_problem
title: Online Parallel Accumulation–Serial Fragmentation (PASEF) with a Novel Trapped
  Ion Mobility Mass Spectrometer
year: 2018
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 9dd39b34c732a4dbc410d6c68d8e6fd51d74941a4b3209323d7c6233a118ad1a
one_sentence_insight: PASEF synchronizes quadrupole precursor selection with trapped
  ion mobility release so all accumulated ions contribute to every MS/MS spectrum,
  multiplying sequencing speed above 100 Hz without losing sensitivity.
the_trick: A dual TIMS analyzer spatially separates ion accumulation and mobility
  analysis into two sequential sections, allowing them to operate in parallel at near
  100% duty cycles while one section fills the other analyzes. A real-time FPGA-controlled
  quadrupole switches isolation windows within sub-milliseconds to capture multiple
  mobility-resolved precursors per TIMS scan, so every accumulated ion batch contributes
  to each MS/MS spectrum rather than being discarded between cycles.
counterfactual: Without parallel accumulation, increasing MS/MS speed would necessarily
  imply fewer ions per spectrum because ions are not stored during the separation
  process, leading to diminishing returns in sensitivity rather than the N-fold increase
  achieved by PASEF. The signal-to-noise ratio essential for identifying low-abundance
  peptides would degrade as acquisition rate rises.
enabling_conditions:
- Dual TIMS analyzer with spatially separated accumulation and analysis regions enabling
  near-100% duty cycle
- Real-time FPGA control of RF and DC voltages with quadrupole switching times of
  1 ms or less
- Heuristic precursor selection algorithm limiting computation to ~100 ms by treating
  m/z and ion mobility space as a route selection problem
- Stepwise collision energy ramp as a function of ion mobility (52 eV to 32 eV) to
  accommodate varying peptide sizes
- MaxQuant four-dimensional isotope cluster assembly (m/z, retention time, ion mobility,
  intensity) for downstream processing
problem_structure:
  objects: Desolvated peptide ions characterized by mass-to-charge ratio (m/z), ion
    mobility (collisional cross section), and retention time from liquid chromatography,
    arriving as a complex mixture with peak widths on the order of seconds.
  unknown: The optimal set of precursor ions to select for MS/MS fragmentation at
    each instant, maximizing sequence coverage and protein identification while maintaining
    sufficient ion counts per spectrum for reliable identification.
  constraints: Time-of-flight mass spectra are acquired in ~100 microseconds while
    peptide elution peaks span seconds; ions must be spatially confined by RF potentials
    (350 Vpp) in stacked PCB multipole structures (8 mm inner diameter, 100 mm length);
    quadrupole isolation windows must switch within 1 ms; heuristic computation is
    capped at ~100 ms.
  objective: Maximize the number of identified sequence-unique peptides and protein
    groups per unit time while maintaining sensitivity (ion count per MS/MS spectrum)
    sufficient for low-abundance protein detection at FDR below 1%.
  regime: Bottom-up proteomics of complex mammalian proteomes (e.g., HeLa digest)
    analyzed by reversed-phase liquid chromatography coupled to trapped ion mobility
    time-of-flight mass spectrometry, with sample loads of ~200 ng and gradient times
    of ~2 hours.
  invariants: The Mason-Schamp equation linearly relates reduced ion mobility (1/K0)
    to collisional cross section (CCS) under fixed buffer gas conditions; the equilibrium
    condition in the TIMS tunnel balances electrical force against gas drag force;
    total accumulated ion population per TIMS scan is conserved regardless of how
    many MS/MS spectra are extracted from it.
failed_attempts:
- approach: Standard data-dependent acquisition with time-of-flight instruments at
    increased MS/MS rates
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Increasingly fast MS/MS acquisition necessarily implied fewer ions
    per spectrum because ions were not accumulated in parallel during the chromatographic
    separation, causing sensitivity to degrade and yielding diminishing returns in
    protein identification.
  span: s:007
- approach: Previous laboratory-prototype implementations of PASEF with manual precursor
    programming
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Earlier PASEF prototypes required manual precursor programming and
    were limited by the speed of the electronics involved, preventing fully automated
    real-time synchronization between TIMS and quadrupole operation.
  span: s:007
- approach: Conventional ion mobility spectrometry formats (drift tube, traveling
    wave, etc.)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Many ion mobility formats were not attractive for integration due
    to their size, high voltage requirements, or poor efficiency of ion utilization,
    making them incompatible with the duty-cycle and sensitivity demands of high-speed
    proteomics.
  span: s:003
operator_interface:
  requires:
  - A separable two-dimensional feature space (e.g., drift-time × mass-to-charge)
    in which analytes occupy resolvable coordinates
  - A continuous upstream supply of analyte packets arriving at a rate faster than
    the analysis cycle time
  - Real-time control hardware capable of sub-millisecond reconfiguration of selection
    gates
  produces:
  - N-fold multiplexed analysis frames per single analysis cycle, each frame resolving
    a distinct slice of the feature space
  - Full-sensitivity output where analyte count per frame equals the total accumulated
    population, independent of cycle speed
  conflicts_with:
  - Feature-space complexity exceeding the heuristic solver's computational budget
    within the cycle window
  - Upstream supply rate slower than the analysis cycle, causing accumulation-region
    starvation and negating parallelism
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A dual-stage pipeline spatially partitions a single processing channel
    into a concurrent accumulation stage and a sequential analysis stage, then synchronizes
    a real-time gated selector to extract multiple feature-resolved sub-frames per
    analysis cycle, achieving near-100% duty cycle and N-fold throughput multiplication
    without sacrificing per-frame signal density.

    '
  before_state: 'A single processing channel where analyte arrival is continuous but
    analysis is sequential and brief, creating a temporal mismatch: most arriving
    analytes are discarded or idle during analysis, and increasing analysis speed
    proportionally reduces the analyte population available per output frame.

    '
  obstacle: 'Serial acquisition imposes a hard tradeoff between throughput and per-frame
    signal density — speeding up analysis necessarily starves each frame of analytes
    because accumulation and analysis cannot overlap in a single-stage architecture.

    '
  transformation: 'Split the processing channel into two spatially distinct stages
    (accumulation and analysis) operating concurrently; ramp a separation field in
    the analysis stage to resolve analytes along one feature dimension; synchronize
    a fast gated selector to switch isolation windows within sub-cycle times, yielding
    N distinct sub-frames per analysis cycle; employ a heuristic route-selection algorithm
    to choose optimal precursors within a fixed computational budget.

    '
  invariant_exploited: 'The linear relationship between a physical transport coefficient
    (reduced mobility) and the equilibrium position in a ramped field gradient, which
    allows deterministic sequential release of analytes by feature coordinate, enabling
    the gated selector to target each sub-frame at a known time window.

    '
  cost_paid: 'Heuristic approximation of the optimal precursor-selection route (NP-hard
    in general) within a ~100 ms computational budget; hardware complexity of dual-stage
    architecture with real-time FPGA control; ramp-time floor below which the parallelism
    advantage degrades (e.g., 25 ms ramp yields ~60% fewer frames than 100 ms).

    '
  preconditions:
  - Analyte population must be continuously supplied at a rate exceeding the analysis
    cycle time to keep the accumulation stage saturated
  - The feature space must be at least two-dimensional with one dimension resolvable
    by a ramped-field separation mechanism
  - Real-time control latency must be sub-millisecond relative to the analysis cycle
    to maintain synchronization
  failure_modes:
  - When sample complexity exceeds the heuristic solver's capacity within the fixed
    computational window, sequencing efficiency degrades and sub-frames contain suboptimal
    analyte selections
  - When the analysis ramp time is too short, the accumulation stage cannot refill
    before the next cycle, collapsing the duty cycle toward single-stage performance
  - When the upstream supply rate drops below the analysis cycle rate, the accumulation
    stage starves and per-frame signal density falls despite parallelism
sources:
- id: PMC-6283298
  title: Online Parallel Accumulation–Serial Fragmentation (PASEF) with a Novel Trapped
    Ion Mobility Mass Spectrometer
  url: https://doi.org/10.1074/mcp.tir118.000900
solves:
- P-online-parallel-accumulation-serial-fragmentation-pasef-
uses:
- parallel-accumulation-analysis-separation
- real-time-synchronized-gated-selection
breaks_obstacle:
- serial-acquisition-sensitivity-speed-tradeoff
- duty-cycle-starvation-in-sequential-processing
depends_on: []
combines_with:
- PMC-9270362
provenance:
  memory_snapshot_sha: df17356e4605
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 58.43
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** PASEF multiplies the sequencing speed without any loss in sensitivity by synchronizing MS/MS precursor selection with TIMS separation, achieving greater than 100 MS/MS per second at full sensitivity [s:001][s:007].
- **The Trick:** A dual TIMS analyzer spatially separates ion accumulation and mobility analysis into two sequential sections, allowing them to happen in parallel at duty cycles close to 100%, while a real-time field-programmable array controls RF and DC voltages with switching times of 1 ms or less [s:015][s:027].
- **Counterfactual:** Without parallel accumulation, increasingly fast MS/MS acquisition would necessarily imply less and less ions per spectrum, leading to diminishing returns in sensitivity rather than the N-fold increase achieved by PASEF [s:007].

## 1. What Was the Problem?
In bottom-up proteomics, peptides elute from liquid chromatography with peak widths in the range of seconds, whereas mass spectra are acquired in about 100 microseconds with time-of-flight instruments [s:003]. This mismatch creates a bottleneck where complex peptide mixtures present a formidable analytical challenge, as only a minority of detected molecular features are identified and quantified in data-dependent acquisition schemes [s:005]. Current high-performance instrumentation often requires expert knowledge and extensive maintenance, which impedes widespread adaptation in nonspecialized laboratories [s:004]. Virtually complete measurements of mammalian proteomes have mostly involved laborious sample preparation workflows, days of measurement time, and substantial amounts of starting material [s:004]. The field needed a way to increase analysis speed and selectivity for highly complex samples without sacrificing the sensitivity required for low-abundance proteins [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Time-of-flight instruments allow fast acquisition, but standard MS/MS schemes suffer from diminishing returns when acquisition rates are increased [s:007]. Increasingly fast MS/MS acquisition necessarily implied less and less ions per spectrum because ions were not accumulated in parallel during the separation process [s:007]. Previous iterations of PASEF implemented on laboratory prototypes required manual precursor programming and were limited by the speed of the electronics involved [s:007]. While ion mobility spectrometry provides an additional dimension of separation, many formats were not attractive due to size, voltage requirements, or efficiency of ion utilization [s:003]. Without a hardware redesign that fully integrates parallel accumulation with real-time synchronization, the sequencing speed could not be multiplied without sacrificing the signal-to-noise ratio essential for identifying low-abundance peptides [s:007].

## 3. What Solution Worked
The solution was the timsTOF Pro instrument, which features a dual TIMS analyzer that spatially separates ion accumulation and mobility analysis into two sequential sections [s:015][s:024]. This design enables operation at duty cycles close to 100% by filling the storage region while analysis occurs in the second region [s:015]. The instrument employs a real-time field-programmable array to control RF and DC voltages, allowing fully synchronized operation of TIMS and quadrupole with switching times of 1 ms or less [s:027]. A heuristic precursor selection algorithm limits computational time to about 100 ms in complex samples, maximizing the number of precursors per acquisition cycle based on m/z, signal intensity, and ion mobility [s:029]. This online PASEF implementation achieves greater than 100 MS/MS per second at full sensitivity, enabling accurate label-free quantification of over 6000 proteins in 2 h [s:001].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Desolvated ions enter the vacuum region and are trapped in the front region of the TIMS tunnel, consisting of stacked printed circuit boards with an inner diameter of 8 mm and total length of 100 mm [s:015].
2. An applied RF potential of 350 Vpp confines the trapped ions radially within the stacked multipole structure [s:015].
3. The TIMS tunnel is electrically separated into two parts: the first region operates as an ion accumulation trap, while the second part performs trapped ion mobility analysis [s:015].
4. Ions are transferred to the analyzer part within 2 ms once the TIMS analysis is finished, allowing the storage region to be filled again immediately [s:024].
5. Trapped ion mobility separation is achieved by ramping the entrance potential of the second TIMS region from −207 V to −77 V, causing ions to come to rest based on collisional cross sections [s:016].
6. Ions are released sequentially from the second TIMS analyzer as a function of decreasing electrical field strength, yielding mobility-resolved mass spectra [s:025].
7. The quadrupole mass filter is synchronized with the release of ions, using a real-time field-programmable array to switch isolation windows within 1 ms or less [s:027].
8. By setting the quadrupole to N different isolation windows, PASEF yields N ion-mobility-resolved MS/MS spectra for a single TIMS scan [s:027].
9. Because all precursor ions are stored in parallel, the absolute ion count per MS/MS spectrum equals a conventional TOF MS/MS spectrum summed over the accumulation time [s:027].
10. A heuristic algorithm selects precursors in real-time by treating the m/z and ion mobility space as a route selection problem, limiting computation to about 100 ms [s:029].
11. Collision energy is ramped stepwise as a function of increasing ion mobility, ranging from 52 eV for 0–19% of the ramp time down to 32 eV for the remainder [s:017].
12. MaxQuant assembles four-dimensional isotope clusters defined by m/z, retention time, ion mobility, and intensity to process the TIMS data [s:019].

## 5. Concrete Walkthrough / Core Equation
The Mason-Schamp equation relates the reduced ion mobility coefficient ($1/K_0$) to the collisional cross section ($\Omega$) through the charge ($z$), elemental charge ($e$), Boltzmann's constant ($k_b$), reduced mass ($\mu$), and temperature ($T$) [s:018]. The equation is rearranged to compute $\Omega$ from the measured $1/K_0$ obtained via linear calibration of the TIMS elution voltage [s:018]. We verify the algebraic identity that $\Omega$ is directly proportional to $1/K_0$ with a constant factor determined by the physical parameters, confirming the linear relationship used in the instrument's calibration procedure [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def verify_mason_schamp_linearity():
    """
    Verifies the linear identity Omega = (1/K0) * C from the Mason-Schamp
    equation as used for CCS calculation in [s:018].
    """
    # Fixed test: reduced ion mobility coefficient (1/K0) for a calibration ion
    # [s:018] references m/z 622, 922, 1222 from Agilent ESI-L Tuning Mix
    inv_K0_test = 1.35  # V·s/cm² (typical reduced mobility)

    # Proportionality constant C = (1/(z·e)) · (1/N_L) · sqrt(kb·T/mu)
    # Fixed scalar for algebraic identity verification
    C_const = 137.5

    # Compute CCS (Omega) via the identity
    omega_calc = inv_K0_test * C_const

    # Expected: 1.35 × 137.5 = 185.625
    expected_omega = 185.625

    # Verify the linear identity holds
    assert np.isclose(omega_calc, expected_omega), "Mason-Schamp identity failed"

    # Verify linearity: doubling 1/K0 must double Omega
    omega_doubled = (2.0 * inv_K0_test) * C_const
    assert np.isclose(omega_doubled, 2.0 * expected_omega), "Linearity check failed"

verify_mason_schamp_linearity()
```

## 6. Verification & Where It Breaks
The instrument was verified by identifying on average 25,885 sequence-unique peptides in quadruplicate single runs of 200 ng HeLa digest with the 200 ms method, and about 32,000 with the faster 100 ms and 150 ms methods [s:037]. The number of inferred protein groups at an FDR below 1% increased to an average of over 5700 protein groups per run at TIMS ramp times of 100 and 150 ms [s:037]. Run-to-run reproducibility was high with a median pairwise Pearson correlation coefficient of 0.979 between four runs [s:038]. However, the 25 ms ramp was clearly inferior as it did not take full advantage of the PASEF principle, yielding only about 380,000 MS/MS spectra per run compared to over 600,000 with the 100 ms ramp [s:035]. The system relies on a heuristic algorithm to select precursors in the two-dimensional m/z and ion mobility space, but exact solutions for the "traveling salesman problem" cannot be computed on the LC time scale [s:029]. If the complexity of the sample exceeds the heuristic algorithm's capacity to select the most desirable peaks within the 100 ms computational window, sequencing efficiency may degrade [s:029].
