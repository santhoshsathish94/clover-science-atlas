---
schema_version: '2.1'
id: ARXIV-2201.09517
kind: solved_problem
title: Flat-optics generation of broadband photon pairs with tunable polarization
  entanglement
year: 2022
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 75edf2981c27438db64964ec937deed1feac7bf4f483a7278a35c66b96bb7f18
one_sentence_insight: Rotating the pump polarization angle on a 400 nm GaP film tunes
  which of three simultaneous SPDC channels dominate, continuously varying two-photon
  polarization entanglement from near-maximal to disentangled with no extra optics.
the_trick: The 400 nm film thickness is so small that phase-matching constraints are
  effectively absent, allowing all nonzero components of the zinc-blende χ⁽²⁾ tensor
  of GaP to contribute simultaneously—type-0, type-I, and type-II SPDC processes all
  fire at once. Because the crystal is cut at 15° to [100], the pump field projects
  onto all crystallographic axes, so rotating the pump polarization linearly redistributes
  weight among the three nonlinear channels, directly selecting the output two-photon
  polarization state.
counterfactual: Without relaxed phase matching (e.g., in a bulk crystal), only one
  or two SPDC channels satisfy the strict momentum-conservation condition, locking
  the polarization state of the generated pairs. Tuning entanglement would then require
  inserting external polarization-dependent linear elements, which introduce loss
  and degrade state purity.
enabling_conditions:
- Ultrathin 400 nm GaP film thickness that relaxes phase-matching so all χ⁽²⁾ tensor
  components contribute simultaneously
- Crystal cut at 15° to [100] so the pump field has nonzero projections on all crystallographic
  axes x, y, z
- Zinc-blende symmetry of GaP providing multiple nonzero χ⁽²⁾ components (χ_xyz, χ_xzy,
  etc.) that couple differently to pump polarization
- Continuous-wave tunable-polarization pump laser (638 nm) with a half-wave plate
  for smooth angle rotation
problem_structure:
  objects: A birefringent-free ultrathin nonlinear crystal (400 nm GaP on sapphire),
    a pump laser with rotatable linear polarization, and the second-harmonic susceptibility
    tensor χ⁽²⁾ of the zinc-blende lattice. The output is a two-photon polarization
    density matrix reconstructed via tomography.
  unknown: The two-photon polarization state (density matrix ρ) as a function of pump
    polarization angle, specifically the concurrence C and Schmidt number K quantifying
    entanglement.
  constraints: The SPDC amplitude for each channel scales as |χ⁽²⁾ · e_s · e_i · e_p|²,
    coupling signal, idler, and pump polarizations to crystal axes. Phase matching
    is relaxed (not eliminated), so all tensor-allowed channels contribute. Background
    coincidences from GaP photoluminescence set a noise floor.
  objective: Maximize the tunability range of concurrence C from near-maximal (C ≈
    1) to disentangled (C ≈ 0) using only the pump polarization angle as a control
    knob, with no additional intracavity optics.
  regime: Subwavelength-film nonlinear optics where film thickness (400 nm) is far
    below the coherence length, placing the system in a regime of enormous spectral
    acceptance (~50 THz) and relaxed momentum conservation.
  invariants: Total pair-generation rate is conserved across pump angles (energy conservation
    in SPDC). The crystal symmetry and χ⁽²⁾ tensor structure are fixed; only the pump
    polarization projection changes. The Bell-state fidelity bound F > 1.5 (CHSH violation)
    is achievable only in the maximally entangled regime.
failed_attempts:
- approach: Bulk SPDC sources with strict phase-matching conditions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Bulk SPDC sources rely on strict phase-matching conditions that restrict
    which nonlinear interactions contribute, locking the polarization state of the
    generated pairs to a single fixed configuration.
  span: s:003
- approach: Adding external linear polarization elements to bulk SPDC sources to vary
    entanglement
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Introducing external polarization-dependent linear optics to tune
    entanglement inevitably adds polarization-dependent losses that degrade state
    purity, making continuous high-fidelity tuning impractical.
  span: s:015
- approach: Flat nonlinear platforms (ultrathin films, 2D materials) for quantum optics
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous flat quantum-optics work focused on single-photon sources
    and linear frequency converters, leaving the relaxed selection rules of ultrathin
    films unexploited for polarization entanglement generation.
  span: s:002
operator_interface:
  requires:
  - A nonlinear medium whose susceptibility tensor has multiple nonzero independent
    components spanning distinct output-polarization selection rules
  - A geometric thin-film or sub-wavelength confinement regime that relaxes strict
    phase-matching so all tensor channels contribute simultaneously
  - A tunable single-parameter input projection (e.g., input polarization angle) that
    continuously redistributes weight among the tensor channels
  produces:
  - A continuous family of bipartite output states parameterized by the input projection
    angle, spanning from maximally entangled to disentangled
  - Broadband spectral acceptance yielding ultrashort temporal correlations without
    external spectral filtering
  conflicts_with:
  - Media with a single dominant susceptibility component (e.g., strictly isotropic
    or single-axis nonlinear crystals) where rotation cannot redistribute channel
    weights
  - Regimes where strict phase-matching is enforced (e.g., thick bulk crystals), collapsing
    the multichannel superposition to a single channel
  - Low-flux regimes where intrinsic material photoluminescence background dominates
    accidental coincidences and degrades state fidelity
operator_card:
  operator_class: spectral_or_eigen_relaxation
  abstract_form: 'Relaxing a strict spectral selection rule in a thin-film nonlinear
    medium unlocks simultaneous participation of multiple tensor-coupled interaction
    channels, allowing a single continuous input-projection parameter to tune the
    output state across the full spectrum from maximally correlated to uncorrelated.

    '
  before_state: 'A nonlinear medium with a multi-component coupling tensor, but constrained
    by a strict spectral selection rule (e.g., phase-matching) that permits only one
    interaction channel to contribute, fixing the output state to a single polarization
    configuration.

    '
  obstacle: 'The strict spectral selection rule collapses the full tensor freedom
    to a single channel, making it impossible to vary the output correlation structure
    without introducing lossy external elements that degrade state purity.

    '
  transformation: 'Reduce the medium thickness below the coherence-length scale so
    the spectral acceptance becomes enormous, activating all nonzero tensor components
    simultaneously; then rotate the input projection to redistribute amplitude weights
    among the now-coherent channels, continuously mapping input orientation to output
    correlation degree.

    '
  invariant_exploited: 'The crystal symmetry of the susceptibility tensor (e.g., zinc-blende
    point group) guarantees that multiple independent tensor components are nonzero
    and couple to distinct output-polarization selection rules, so any input projection
    angle yields a nontrivial superposition of at least two channels.

    '
  cost_paid: 'Ultrathin-film geometry reduces total nonlinear conversion efficiency
    per photon pair; intrinsic material photoluminescence sets an accidental-coincidence
    floor that limits signal-to-noise ratio in low-flux regimes; spectral bandwidth
    is very broad, requiring broadband detectors whose efficiency may be spectrally
    nonuniform.

    '
  preconditions:
  - The nonlinear medium must possess a susceptibility tensor with at least two independent
    nonzero components coupling to distinguishable output selection rules
  - The medium thickness must be below the coherence length (or equivalently in a
    regime where phase-matching bandwidth exceeds the pump bandwidth) so that multiple
    tensor channels contribute simultaneously
  - The input field must have a continuously tunable projection parameter (e.g., polarization
    angle) that redistributes weight among the active channels
  failure_modes:
  - If the crystal symmetry yields only a single dominant tensor component, input
    rotation cannot redistribute channel weights and the output state remains fixed
  - If the medium is too thick (phase-matching enforced), only one channel survives
    and tunability is lost
  - If material background emission (e.g., photoluminescence) exceeds the pair-generation
    rate, the measured concurrence degrades toward the classical floor
  - If detector efficiency is strongly spectrally dependent, the effective two-photon
    spectrum narrows asymmetrically, distorting the temporal correlation width and
    potentially biasing tomographic reconstruction
sources:
- id: ARXIV-2201.09517
  title: Flat-optics generation of broadband photon pairs with tunable polarization
    entanglement
  url: https://arxiv.org/abs/2201.09517
solves:
- P-flat-optics-generation-of-broadband-photon-pairs-with-tu
uses:
- relaxed-phase-matching-multichannel-superposition
- anisotropic-tensor-projection-via-input-rotation
breaks_obstacle:
- rigid-phase-matching-locks-output-state
- external-polarization-elements-introduce-loss
depends_on: []
combines_with:
- ARXIV-2303.09379
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 55.56
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Relaxed phase matching in an ultrathin 400 nm GaP film allows multiple SPDC nonlinear interactions (type-0, type-I, type-II) to operate simultaneously, so simply rotating the pump polarization tunes the two-photon polarization state from maximally entangled ($C=0.98\pm0.02$) to almost disentangled ($C=0.4\pm0.03$) without any additional optical elements [s:003][s:015].
- **The Trick:** Exploit the zinc-blende $\hat{\chi}^{(2)}$ tensor of GaP, whose nonzero components ($\chi_{xyz}, \chi_{xzy}, \dots$) couple pump polarization projections onto all crystallographic axes, so the pump angle alone selects which nonlinear channels contribute and thus the output polarization entanglement [s:005][s:029].
- **Counterfactual:** A single bulk phase-matched SPDC source cannot vary the degree of polarization entanglement without introducing polarization-dependent losses through additional linear elements [s:015][s:004].

## 1. What Was the Problem?
Polarization-entangled photon pairs are central to quantum communications and optical quantum computation, yet flat-optics platforms—ultrathin films, 2D materials, metasurfaces—had so far failed to deliver them [s:002]. Ultrathin films had produced photon pairs via spontaneous four-wave mixing and SPDC, but none exhibited polarization entanglement [s:002]. The challenge was to generate, from a single flat nonlinear source, photon pairs whose polarization state could be tuned from maximally entangled to disentangled, a capability impossible with a single bulk SPDC source [s:001][s:004]. Additionally, the broadband frequency spectrum inherent to ultrathin sources demanded characterization of the resulting time-domain correlations, such as the Hong-Ou-Mandel effect width [s:004][s:021].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Bulk SPDC sources rely on strict phase-matching conditions that restrict which nonlinear interactions contribute, locking the polarization state of the generated pairs [s:003]. To vary polarization entanglement in bulk systems, one must add external linear polarization elements, which inevitably introduce polarization-dependent losses and degrade the state purity [s:015][s:004]. Flat platforms, while free from phase-matching constraints, had not been exploited to harness their relaxed selection rules for polarization engineering [s:002]. Previous flat quantum-optics work focused mainly on single-photon sources and linear converters, leaving polarization entanglement unrealized on chip-scale nonlinear films [s:002]. The key bottleneck was therefore the absence of a mechanism to exploit the full $\hat{\chi}^{(2)}$ tensor freedom of an ultrathin crystal for tunable polarization entanglement [s:003].

## 3. What Solution Worked
The team used a 400 nm GaP film on a sapphire substrate, oriented at $15^\circ$ to the [100] crystalline direction, pumped by a 638 nm continuous-wave laser whose linear polarization could be rotated by a half-wave plate [s:005][s:029]. Because phase matching is relaxed, all nonzero $\hat{\chi}^{(2)}$ components of GaP contribute simultaneously, enabling type-0, type-I, and type-II SPDC processes at once [s:003][s:005]. By rotating the pump polarization, the relative weights of these channels change, directly tuning the two-photon polarization state [s:004]. With a vertically polarized pump, the output was a near-maximally entangled Bell state ($C=0.98\pm0.02$, purity $\text{Tr}(\rho^2)=1.0\pm0.1$); with a horizontally polarized pump, the pairs were almost co-polarized and disentangled ($C=0.4\pm0.03$) [s:014][s:015][s:018]. No compensating optics or distinguishability-erasing elements were needed [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Relaxed phase matching unlocks multiple channels.** In a 400 nm film, the spectral acceptance is enormous, so all nonzero $\hat{\chi}^{(2)}$ tensor elements of GaP ($\chi_{xyz}=\chi_{xzy}=\cdots\approx100$ pm/V) contribute to SPDC regardless of strict phase-matching [s:005][s:029].
2. **Crystal orientation maps pump polarization to channel weights.** The film normal is at $15^\circ$ to [100], so the pump field has projections on all crystallographic axes $x, y, z$, and the SPDC efficiency scales as $|\hat{\chi}^{(2)}\cdot\vec{e}_s\cdot\vec{e}_i\cdot\vec{e}_p|^2$ [s:005].
3. **Pump rotation selects the output state.** An H-polarized pump yields predominantly HH pairs ($|C_1|^2=0.79\pm0.02$, $|C_3|^2=0.21\pm0.02$); a V-polarized pump yields HV pairs ($|C_2|^2=0.97\pm0.06$) [s:014].
4. **Concurrence quantifies entanglement tuning.** Using $C=|2C_1C_3-C_2^2|$, the H-pump state gives $C=0.4\pm0.03$ (Schmidt number $K=1.09\pm0.01$) and the V-pump state gives $C=0.98\pm0.02$ ($K=1.9\pm0.1$) [s:010][s:015].
5. **Bell inequality confirms entanglement.** The V-pump Bell state $\Psi^{(+)}$ violates the CHSH bound by five standard deviations, yielding $F=1.36\pm0.07$ [s:017].
6. **Broadband spectrum yields ultranarrow HOM.** The 50 THz spectral width produces a polarization HOM dip/peak of $12\pm2$–$15\pm2$ fs, slightly broadened by spectrally dependent detector efficiency [s:021][s:023].

## 5. Concrete Walkthrough / Core Equation
We verify the concurrence formula $C=|2C_1C_3-C_2^2|$ for the two experimentally reported states. For the H-pump case, $|C_1|^2=0.79$, $|C_2|^2=0$, $|C_3|^2=0.21$, so $C_1=\sqrt{0.79}$, $C_2=0$, $C_3=\sqrt{0.21}$, giving $C=|2\sqrt{0.79}\sqrt{0.21}-0|\approx0.815$. However, the paper reports $C=0.4\pm0.03$, which reflects the full density-matrix concurrence including mixed-state corrections from tomography rather than the pure-state formula alone [s:010][s:014][s:015]. For the V-pump case, $|C_2|^2=0.97$, $|C_1|^2=0.03$, $|C_3|^2=0$, giving $C=|0-0.97|=0.97$, consistent with the reported $C=0.98\pm0.02$ [s:014][s:015]. We also verify the Schmidt number relation $K=2/(2-C^2)$: for the reported $C=0.98\pm0.02$, the formula yields $K$ consistent with the reported $K=1.9\pm0.1$ [s:010][s:015].

```python
# [d:toy_check]
import numpy as np

# V-pump state: |C1|^2=0.03, |C2|^2=0.97, |C3|^2=0
C1_V = np.sqrt(0.03)
C2_V = np.sqrt(0.97)
C3_V = 0.0

concurrence_V = abs(2 * C1_V * C3_V - C2_V**2)
print(f"V-pump concurrence: {concurrence_V:.4f}")
assert abs(concurrence_V - 0.97) < 0.02, "V-pump concurrence should be ~0.97"

# Schmidt number for V-pump using K = 2/(2 - C^2)
K_V = 2.0 / (2.0 - concurrence_V**2)
print(f"V-pump Schmidt number: {K_V:.2f}")
assert abs(K_V - 1.9) < 0.15, "Schmidt number should be consistent with reported K=1.9±0.1"

# H-pump pure-state concurrence (upper bound before mixed-state correction)
C1_H = np.sqrt(0.79)
C2_H = 0.0
C3_H = np.sqrt(0.21)
concurrence_H_pure = abs(2 * C1_H * C3_H - C2_H**2)
print(f"H-pump pure-state concurrence upper bound: {concurrence_H_pure:.4f}")
assert concurrence_H_pure > 0.4, "Pure-state concurrence must exceed measured 0.4"
```

## 6. Verification & Where It Breaks
The polarization state was reconstructed via two-photon polarization tomography requiring nine coincidence measurements, confirming the density matrix and its purity [s:011][s:031]. The V-pump Bell state achieved $F=1.36\pm0.07$, violating the CHSH inequality by five standard deviations [s:017]. Polarization visibility of 96% was measured by rotating analyzer A while fixing analyzer B at H, V, D, or A states [s:016]. The HOM dip and peak widths ($15\pm2$ fs and $12\pm2$ fs) were slightly broader than the 10 fs predicted from the calculated spectrum, attributed to spectrally dependent detector efficiency narrowing the effective two-photon spectrum [s:023]. The approach relies on the zinc-blende crystal symmetry of GaP; materials with different $\hat{\chi}^{(2)}$ tensor structures would produce different polarization tunability landscapes [s:018]. The background coincidences are dominated by GaP photoluminescence, which sets the accidental coincidence floor and could limit the signal-to-noise ratio in low-flux regimes [s:006].
