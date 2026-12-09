---
schema_version: '2.1'
id: PMC-13642343
kind: solved_problem
title: Thermal conductivity predictions with foundation atomistic models
year: 2026
streams:
- materials
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 523eda5fd5bcc8014621572821b26f5fb5dbb3c55fea9de500e908a847c1a91f
one_sentence_insight: Foundation atomistic models can predict thermal conductivity
  and expansion at near-DFT accuracy when evaluated through mode-resolved transport
  metrics that expose hidden error cancellation.
the_trick: Decompose macroscopic thermal conductivity into particle-like and wave-like
  contributions via the Wigner Transport Equation, then define per-phonon-mode Symmetric
  Relative Mean Error (SRME) alongside macroscopic Symmetric Relative Error (SRE)
  so that fortuitous cancellation of microscopic errors is immediately visible as
  a large SRME paired with a small SRE.
counterfactual: Without the SRME decomposition, a model like MACE-MP-0 could appear
  accurate on macroscopic κ for materials such as BeTe where large microscopic errors
  cancel, masking poor physics awareness and yielding unreliable predictions on new
  compositions.
enabling_conditions:
- Availability of foundation MLPs (e.g., MACE-MP-0) trained on broad DFT datasets
  (MPtrj) covering diverse chemistries zero-shot.
- Access to third-order interatomic force constants from fMLP PES derivatives to compute
  anharmonic linewidths and mode Grüneisen parameters.
- Reference DFT-PBE phonon data (phononDB-PBE) for 103 binary compounds to benchmark
  macroscopic and mode-resolved observables.
- A fine-tuning protocol requiring only a handful of DFT supercell frames with rattling
  and volume perturbations to close the gap to within 2%.
problem_structure:
  objects: Second-order (harmonic) and third-order (anharmonic) derivatives of the
    potential energy surface, phonon frequencies, group velocities, isotopic and anharmonic
    linewidths, mode Grüneisen parameters, and macroscopic thermal conductivity and
    thermal expansion tensors.
  unknown: The mapping from fMLP-predicted interatomic force constants to experimentally
    observable thermal conductivity κ(T) and thermal expansion γ(T), and whether agreement
    with DFT is genuine or artifactual.
  constraints: Macroscopic κ depends inversely on the square of third-order PES derivatives
    while γ depends linearly on them, so errors in different derivative orders can
    cancel at the macroscopic level. Materials with imaginary phonon frequencies (structural
    instabilities) yield κ = 0 and γ = 0, producing degenerate metric values. Radial
    cutoffs in fMLPs miss long-range non-analytical corrections for polar dielectrics.
  objective: Quantify fMLP accuracy for thermomechanical observables via macroscopic
    SRE and mode-resolved SRME metrics, distinguishing genuine physical accuracy from
    fortuitous error compensation, and identify fine-tuning protocols that achieve
    first-principles accuracy.
  regime: Crystalline binary compounds (rocksalt, zincblende, wurtzite) at finite
    temperature, spanning 34 chemical species and 103 compositions; about 20% require
    full Wigner Transport Equation treatment because particle-like and wave-like contributions
    are comparable.
  invariants: For non-negative single-phonon conductivity contributions, SRE ≤ SRME
    always holds, providing a lower bound on macroscopic error. The sum rule κ = Σ
    κᵢ over all phonon modes is exact. Mode Grüneisen parameters depend linearly on
    third-order force constants, providing complementary sensitivity to κ.
failed_attempts:
- approach: Energy-based formation-energy metrics (e.g., Matbench F1 scores) used
    to assess fMLP accuracy
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Energy-based metrics measure thermodynamic stability but fail to
    expose subtle discontinuities in the potential energy surface that matter for
    phonon dynamics and anharmonic transport, leaving thermal conductivity accuracy
    unassessed.
  span: s:033
- approach: Macroscopic thermal conductivity comparison without mode-resolved decomposition
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Macroscopic κ aggregates second-order and third-order PES derivative
    errors that can cancel, creating a false impression of accuracy; without microscopic
    decomposition one cannot distinguish genuine physical accuracy from fortuitous
    error compensation, as demonstrated by BeTe.
  span: s:020
- approach: Conventional machine-learning potentials trained on material-specific
    DFT databases
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Conventional MLPs require significant work to generate first-principles
    training databases and their applicability is limited to specific materials' compositions
    or structural phases, preventing broad chemical coverage.
  span: s:004
- approach: Harmonic (idealized) atomic vibration descriptors for fMLP evaluation
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Accuracy of fMLPs had been assessed almost entirely through descriptors
    based on formation energies or idealized harmonic atomic vibrations, leaving a
    critical gap in quantifying their ability to describe realistic anharmonic atomic
    dynamics and technologically relevant observables.
  span: s:002
operator_interface:
  requires:
  - A learned or ab-initio potential energy surface whose second- and third-order
    force constants are computable (analytically or via finite differences)
  - A harmonic phonon solver capable of producing mode-resolved frequencies, group
    velocities, and linewidths on a q-point mesh
  - A decomposition of the macroscopic observable into non-negative per-mode additive
    contributions (so that SRME is well-defined and SRE ≤ SRME holds)
  produces:
  - Per-mode symmetric relative mean error (SRME) exposing whether macroscopic agreement
    is genuine or due to error cancellation
  - Macroscopic symmetric relative error (SRE) on the integrated observable
  - '{''A fine-tuning signal'': ''SRME-guided selection of minimal DFT frames for
    targeted model correction''}'
  conflicts_with:
  - Materials with imaginary phonon frequencies (structural instabilities) where per-mode
    contributions are undefined and SRME saturates to its maximum
  - Systems where long-range non-analytical corrections (e.g., LO-TO splitting in
    polar dielectrics) are not captured by the finite-cutoff interatomic potential
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a macroscopic observable into per-component additive contributions,
    evaluate agreement at both the aggregate and component levels, and use the discrepancy
    between aggregate and component-level errors as a diagnostic for whether apparent
    accuracy reflects genuine correctness or fortuitous cancellation.

    '
  before_state: 'A learned model produces a single macroscopic prediction whose agreement
    with a reference appears acceptable, but the internal per-component errors are
    unknown and may be large and mutually cancelling.

    '
  obstacle: 'Macroscopic aggregation of signed or non-negative per-component errors
    can produce fortuitous cancellation, creating a false impression of accuracy;
    without component-level decomposition, one cannot distinguish genuine physical
    fidelity from error compensation, and the model''s reliability on unseen inputs
    remains unverifiable.

    '
  transformation: '(1) Decompose the macroscopic observable into per-component contributions
    via a transport or response formalism. (2) Compute a macroscopic symmetric relative
    error (SRE) on the aggregate and a symmetric relative mean error (SRME) on individual
    components. (3) Compare SRE and SRME: large SRME with small SRE flags cancellation;
    correlated low values confirm genuine accuracy. (4) Use SRME as a fine-tuning
    target—select minimal reference-data frames that minimize per-component disagreement,
    achieving aggregate accuracy without exhaustive retraining.

    '
  invariant_exploited: 'For non-negative additive contributions, SRE ≤ SRME holds
    by the triangle inequality on symmetric relative deviations; this algebraic identity
    provides a rigorous lower bound on component-level error from aggregate error
    alone, making SRME a strictly finer diagnostic than SRE.

    '
  cost_paid: 'Computing per-mode contributions requires solving the full phonon dispersion
    and third-order interatomic force constants on a dense q-point mesh, which is
    orders of magnitude more expensive than evaluating the macroscopic observable
    alone; the fine-tuning protocol additionally requires a small number of reference-quality
    (e.g., DFT) frames with atomic perturbations.

    '
  preconditions:
  - The macroscopic observable must decompose into a sum (or integral) of non-negative
    per-component contributions
  - A reference method (e.g., first-principles) must be available on at least a few
    configurations to enable SRME computation and fine-tuning
  - The learned model must produce a differentiable potential energy surface so that
    second- and third-order force constants can be computed
  failure_modes:
  - Components with imaginary or vanishing frequencies (structural instabilities)
    render per-mode contributions undefined, causing SRME to saturate at its maximum
    and losing diagnostic power
  - If the model's interatomic cutoff is shorter than the physically relevant interaction
    range, systematic errors in long-range contributions are invisible to the SRME
    decomposition because both reference and model miss the same physics
  - When training-data noise (e.g., heterogeneous convergence thresholds) dominates
    model error, SRME improvements from fine-tuning plateau at the noise floor rather
    than approaching zero
sources:
- id: PMC-13642343
  title: Thermal conductivity predictions with foundation atomistic models
  url: https://doi.org/10.1038/s41467-026-76391-w
solves:
- P-thermal-conductivity-predictions-with-foundation-atomist
uses:
- phonon-boltzmann-thermal-transport
- gruneisen-quasi-harmonic-expansion
breaks_obstacle:
- macroscopic-error-cancellation-masks-microscopic-inaccuracy
- foundation-model-evaluation-blind-to-anharmonic-pes-derivatives
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 8dd2e64674f8
  domain_engineer:
    role: eng-05
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 60.79
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Foundation atomistic machine-learning potentials (fMLPs) can predict experimentally observable thermal conductivity and thermal expansion at first-principles accuracy if evaluated through the Wigner Transport Equation and the Grüneisen quasi-harmonic framework, with fine-tuning on just a handful of DFT frames closing the gap to within 2% for conductivity [s:002][s:039].
- **The Trick:** Decompose macroscopic thermal conductivity into particle-like (κP) and wave-like coherence (κC) contributions from the Wigner Transport Equation, then define microscopic Symmetric Relative Mean Error (SRME) metrics on single-phonon contributions to expose whether agreement between fMLP and DFT is genuine or merely error cancellation [s:008][s:021].
- **Counterfactual:** Without the SRME decomposition, a model like MACE-MP-0 could appear accurate on macroscopic κ for materials like BeTe where large microscopic errors cancel, masking poor physics awareness and leading to unreliable predictions on new compositions [s:018][s:020].

## 1. What Was the Problem?

Foundation models for atomistic materials chemistry—such as MACE-MP-0, CHGNet, M3GNet, SevenNet, and ORB-v1-MPtraj—promise quantum-accurate interatomic forces across chemically diverse compounds at drastically reduced computational cost [s:002][s:004]. However, their accuracy had been assessed almost entirely through descriptors based on formation energies or idealized harmonic atomic vibrations, leaving a critical gap: no rigorous, physically interpretable quantification existed of their ability to describe realistic anharmonic atomic dynamics and technologically relevant observables like thermal conductivity and thermal expansion [s:002]. Thermal conductivity is determined by atomic structure and interatomic forces and is relevant for technologies ranging from energy harvesting to efficient neuromorphic computing [s:004]. The pressing problem was connecting the atomic-physics awareness encoded in fMLPs—specifically the smoothness of second- and third-order potential energy surface (PES) derivatives—to their utility in predicting experimentally observable thermomechanical properties across diverse compositions and structures [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Conventional machine-learning potentials (MLPs) require significant work to generate first-principles training databases, and their applicability is limited to specific materials' compositions or structural phases [s:004]. Foundation models (fMLPs) were developed to bypass these limitations by training on broad datasets like MPtrj, but evaluating their accuracy for thermomechanical properties proved non-trivial [s:004][s:005]. Energy-based metrics (like Matbench F1 scores) measure thermodynamic stability but fail to expose subtle discontinuities in the PES that matter for phonon dynamics [s:033]. The real bottleneck was that macroscopic thermal conductivity depends on second-order (harmonic) and third-order (anharmonic) PES derivatives, and errors in these derivatives can cancel at the macroscopic level, creating a false impression of accuracy [s:020][s:021]. Without microscopic decomposition metrics, one could not distinguish genuine physical accuracy from fortuitous error compensation—for example, BeTe showed visible differences in energy-linewidth distributions that largely cancelled when integrated into the macroscopic conductivity [s:018].

## 3. What Solution Worked

The authors introduced a framework connecting fMLP accuracy to thermomechanical observables via two complementary physics channels: (1) the Wigner Transport Equation (WTE) for thermal conductivity κ(T), which decomposes into particle-like propagation κP and wave-like coherence κC contributions, and (2) the quasi-harmonic Grüneisen approach for thermal expansion γ(T), where mode Grüneisen parameters depend linearly on third-order PES derivatives [s:005][s:008][s:010]. They defined two new benchmark metrics: the Symmetric Relative Error (SRE) on macroscopic κ and γ, and the Symmetric Relative Mean Error (SRME) on single-phonon contributions, enabling detection of microscopic error compensation [s:021][s:022]. Applied to 103 diverse binary compounds (rocksalt, zincblende, wurtzite; 34 chemical species) from the phononDB-PBE database, the framework showed MACE-MP-0 achieves zero-shot conductivity within a factor of 2 of DFT-PBE for 69% of materials and Grüneisen parameter within a factor of 2 for 67% [s:012][s:029]. A fine-tuning protocol using just 3 DFT-PBE supercell frames (512 atoms each) with rattling and volume perturbations, followed by 600 gradient updates, brought LiBr predictions to within 2% for conductivity and 0.5% for Grüneisen parameter [s:036][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Compute harmonic and anharmonic vibrational properties from fMLP forces.** Using fMLP-predicted interatomic force constants, calculate phonon frequencies ℏω(q)s, group velocities, isotopic linewidths Γi(q)s, and anharmonic linewidths Γa(q)s from third-order PES derivatives [s:007][s:012].
2. **Solve the Wigner Transport Equation in relaxation-time approximation.** The total conductivity κTOT = κP + κC, where κP (particle-like, equivalent to Boltzmann transport) dominates in simple crystals and κC (wave-like tunneling) dominates in disordered glasses; about 20% of the 103 compounds studied required the full WTE because κP ~ κC [s:008][s:014].
3. **Compute the Grüneisen parameter via the quasi-harmonic approximation.** Mode Grüneisen parameters γ(q)s are obtained from volume derivatives of second-order force constants, giving complementary information to κ since γ depends linearly on third-order PES derivatives while κ depends inversely on their square [s:009][s:010].
4. **Define SRE and SRME metrics.** SRE measures macroscopic agreement; SRME measures per-phonon-mode agreement. A large SRME with small SRE signals error cancellation (e.g., BeTe for κ), while correlated low SRME and SRE signals genuine accuracy (e.g., BeO for κ) [s:020][s:021].
5. **Benchmark five fMLPs.** MACE-MP-0 ranked highest: mean SRE[κ] = 0.528, mean SRME[κ] = 0.669, mean SRE[γ] = 0.374, mean SRME[γ] = 0.941, with Matbench F1 = 0.669 [s:030][s:031].
6. **Fine-tune for first-principles accuracy.** For LiBr, fine-tuning MACE-MP-0 on 3 DFT frames (rattling + ±1% volume) for 600 gradient updates achieved SRME[κ] < 0.1 (within 2% of DFT-PBE conductivity) and 0.5% accuracy on Grüneisen parameter [s:038][s:039].

## 5. Concrete Walkthrough / Core Equation

Consider a toy system with 3 phonon modes whose single-phonon conductivity contributions are κ₁, κ₂, κ₃. The macroscopic conductivity is their sum: κ = κ₁ + κ₂ + κ₃. The SRME measures the mean absolute symmetric relative deviation across modes, while SRE measures the symmetric relative deviation of the sum. If fMLP and DFT disagree strongly on individual modes but errors cancel in the sum, SRME will be large while SRE is small—exactly the BeTe scenario [s:021][s:018]. We verify the algebraic identity that SRE ≤ SRME when all contributions are non-negative (as for conductivity), using fixed arrays. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# DFT and fMLP single-phonon conductivity contributions (non-negative)
kappa_dft = np.array([2.0, 3.0, 5.0])
kappa_fmlp = np.array([1.0, 4.0, 4.0])

# Macroscopic conductivities
K_dft = kappa_dft.sum()   # 10.0
K_fmlp = kappa_fmlp.sum() # 9.0

# Symmetric Relative Error (SRE) on macroscopic kappa
# SRE = |K_dft - K_fmlp| / (0.5 * (K_dft + K_fmlp)) = 1.0 / 9.5 = 2/19
SRE = abs(K_dft - K_fmlp) / (0.5 * (K_dft + K_fmlp))

# Symmetric Relative Mean Error (SRME) on single-phonon contributions
# Per-mode: |Δ| / (0.5*(a+b))
# Mode 1: |2-1| / (0.5*(2+1)) = 1/1.5 = 2/3
# Mode 2: |3-4| / (0.5*(3+4)) = 1/3.5 = 2/7
# Mode 3: |5-4| / (0.5*(5+4)) = 1/4.5 = 2/9
SRME = np.mean(np.abs(kappa_dft - kappa_fmlp) / (0.5 * (kappa_dft + kappa_fmlp)))

# Identity: for non-negative contributions, SRE <= SRME (SRE is a lower bound)
assert SRE <= SRME + 1e-12, f"SRE={SRE} should be <= SRME={SRME}"

# Verify SRE = 1.0 / 9.5 = 2/19
assert np.isclose(SRE, 2.0 / 19.0), f"SRE should be 2/19 ≈ 0.1053, got {SRE}"

# Verify SRME = mean(2/3, 2/7, 2/9) = (2/3 + 2/7 + 2/9) / 3
expected_SRME = (2.0/3.0 + 2.0/7.0 + 2.0/9.0) / 3.0
assert np.isclose(SRME, expected_SRME), f"SRME mismatch: {SRME} vs {expected_SRME}"
```

## 6. Verification & Where It Breaks

The framework was validated on 103 binary compounds spanning rocksalt, zincblende, and wurtzite structures with 34 chemical species, using DFT-PBE as the reference [s:012]. MACE-MP-0 achieved the best zero-shot performance with conductivity within a factor of 2 for 69% of materials [s:029], but even the best fMLP tends to systematically underestimate thermal conductivity due to underestimating vibrational frequencies and sometimes overestimating anharmonic linewidths [s:027]. The approach breaks down in several identifiable ways: (1) fMLPs trained with radial cutoffs (e.g., 6 Å for MACE-MP-0) do not fully capture long-range non-analytical corrections (NAC) responsible for LO-TO splitting in polar dielectrics, leading to systematic phonon frequency errors [s:017]; (2) materials with imaginary phonon frequencies (structural instabilities) yield κ = 0 and γ = 0, producing SRD = −2 and SRME = 2, indicating complete failure [s:025]; (3) the MPtrj training dataset contains noise from varying DFT convergence thresholds across tasks, which becomes a limiting factor as fMLP accuracy improves [s:034]. The fine-tuning protocol demonstrated that simultaneous fine-tuning across three compositions using only three atomic configurations per material achieves conductivity and Grüneisen parameter within 5% of DFT reference, making high-throughput screening feasible [s:042].
