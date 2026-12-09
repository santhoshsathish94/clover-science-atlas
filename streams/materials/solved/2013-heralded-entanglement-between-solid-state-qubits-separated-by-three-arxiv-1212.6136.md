---
schema_version: '2.1'
id: ARXIV-1212.6136
kind: solved_problem
title: Heralded entanglement between solid-state qubits separated by three metres
year: 2013
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b44fb4b59fc4f96d92da143395e3e653cf4d4803c036f82956e366c5b3dcbf38
raw_observation:
  what_was_getting_in_the_way: NV centres in different diamonds emit photons at frequencies differing
    by 3.5 GHz due to local strain, making them indistinguishable for interference-based entanglement
    [s:010]. Only ~3% of NV emission falls in the zero-phonon line, making resonant photon detection extremely
    challenging against laser scatter and dark-count backgrounds [s:013].
  what_changed: The authors applied a DC electric field via on-chip gate electrodes to Stark-tune one
    NV centre's optical transition into resonance with the other, and implemented a two-round heralding
    protocol with qubit flipping between rounds to reject photon-loss false positives [s:010][s:009].
  what_moved: Remote entanglement fidelity reached (73±4)% for ψ⁻ and (64±5)% for ψ⁺ between solid-state
    qubits 3 metres apart, with 99.98% probability that fidelity exceeds the classical limit of 0.5 [s:018][s:019].
one_sentence_insight: Two-round heralding with qubit flipping converts fragile single-photon detection
  into a robust entanglement witness insensitive to photon loss and optical path length [s:009].
the_trick: Flip both qubits with microwave pulses between two optical excitation rounds so that the false-positive
  state |↑↑⟩ maps to |↓↓⟩, which emits no photons in the second round. Only the genuine entangled Bell
  state survives the flip and produces photons in both rounds, making double-photon detection a definitive
  herald of entanglement. This algebraic identity—X⊗X leaves |ψ⁻⟩ invariant while annihilating |↑↑⟩—turns
  an ambiguous single-click signal into a loss-insensitive, path-length-insensitive proof of entanglement
  [s:009].
counterfactual: Without the second round, any single detected photon would be consistent with both the
  entangled state and the unentangled |↑↑⟩ state due to photon loss, destroying the heralding guarantee
  [s:009]. The protocol would collapse into an unambiguous false-positive problem indistinguishable from
  genuine entanglement.
enabling_conditions:
- DC Stark tuning via on-chip gate electrodes to overcome 3.5 GHz strain-induced frequency mismatch between
  NV centres [s:010]
- Dynamical charge-state preparation and resonance-probing protocol that gates experiments on verified
  optical resonance [s:012]
- Cross-polarized excitation-detection and time-gated detection windows reducing scattered laser background
  to ~1% [s:013]
- Solid-immersion lenses and spectral filtering yielding resonant photon detection probability ~70× above
  background [s:013]
- Fast real-time logic circuit for single-shot heralded qubit readout in Z, X, or −X bases [s:015]
problem_structure:
  objects: Two NV-centre electron spin qubits in separate diamond samples, each optically coupled to photonic
    modes; joint spin-photon product states in {|↑⟩, |↓⟩}⊗{|0⟩, |1⟩} per site; Bell-state subspace spanned
    by |ψ⁺⟩ and |ψ⁻⟩.
  unknown: Whether a heralded double-photon detection event reliably projects the two distant spin qubits
    into a specific Bell state, and what the state fidelity is under realistic noise.
  constraints: 3.5 GHz strain-induced frequency mismatch between NV centres [s:010]; ~3% ZPL fraction
    limiting resonant photon yield [s:013]; charge-state spectral diffusion of several linewidths [s:012];
    finite detector efficiency and photon loss making single-click heralding ambiguous [s:009]; phonon-induced
    indistinguishability limited to (80±5)% visibility [s:014].
  objective: Demonstrate heralded entanglement with fidelity strictly above the classical bound of 0.5,
    verified by spin-spin correlation measurements in multiple bases.
  regime: Solid-state spin-photon interface regime at ~3 m separation, room-temperature-to-cryogenic NV
    ensembles, pulsed optical excitation with GHz-bandwidth spectral diffusion, and sub-unit detector
    efficiency.
  invariants: The X⊗X flip maps |ψ⁻⟩ to itself (invariant) while mapping |↑↑⟩ to |↓↓⟩ (orthogonal, photon-dark),
    preserving the heralding discrimination regardless of photon loss or path-length asymmetry [s:009].
failed_attempts:
- approach: Direct two-photon interference (Hong-Ou-Mandel) between photons from strain-mismatched NV
    centres without frequency tuning
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Local strain in the host lattice induces a 3.5 GHz frequency mismatch—over 100 linewidths—between
    NV centres in different diamonds, rendering their emitted photons distinguishable and preventing the
    two-photon interference required for heralded entanglement [s:010].
  span: s:010
- approach: Single-photon heralding without a second verification round
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Photon loss and imperfect detector efficiency make detection of a single photon consistent
    with both the desired entangled state and the unentangled false-positive |↑↑⟩ state, so a single click
    cannot definitively herald entanglement [s:009].
  span: s:009
- approach: Unconditional resonant photon detection without charge-state stabilisation or background suppression
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Charge fluctuations near the NV centre cause spectral jumps of several linewidths [s:012],
    and the extremely low ZPL fraction (~3%) means resonant photon detection probability is tiny compared
    to scattered laser photons and detector dark counts [s:013], pushing the signal-to-background ratio
    below the threshold where heralding is meaningful.
  span: s:013
operator_interface:
  requires:
  - Two subsystems each capable of local entanglement between an internal degree of freedom and an emitted
    signal carrier
  - A tunable parameter (e.g. DC field) that can shift one subsystem's emission frequency into resonance
    with the other
  - A discrete flip operation on the internal degree of freedom that maps the false-positive state to
    a non-emitting state while preserving the target entangled superposition
  - Classical communication channel between subsystems for heralding coordination
  produces:
  - Heralded entanglement between two spatially separated internal degrees of freedom, verified by double-signal
    detection, with fidelity exceeding the classical bound
  - Protocol robustness to signal loss and optical path length mismatch (no phase stability required between
    remote paths)
  conflicts_with:
  - When signal indistinguishability (e.g. spectral diffusion) degrades below the two-photon interference
    visibility floor, fidelity drops proportionally
  - When detector afterpulsing creates false second-round detections, corrupting the heralding discrimination
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'Apply a discrete symmetry operation (X⊗X flip) between two repeated interaction rounds
    so that the target entangled state is invariant under the symmetry while all false-positive states
    are mapped to a distinguishable (non-emitting) sector, then use double-detection as a definitive herald
    that annihilates all false-positive contributions.

    '
  before_state: 'Two spatially separated subsystems, each locally entangled with its emitted signal carrier,
    but with (a) emission frequencies mismatched by >> linewidth due to local disorder, and (b) single-photon
    detection ambiguous because signal loss makes one-click events consistent with both the target entangled
    state and the false-positive state |↑↑⟩.

    '
  obstacle: '(1) Frequency mismatch from local strain shifts emission frequencies by >100 linewidths,
    destroying two-photon interference. (2) Single-photon heralding is fundamentally ambiguous: photon
    loss makes a single detection consistent with the unentangled false-positive state, so no single-click
    protocol can definitively herald entanglement.

    '
  transformation: 'Three-step compound operator: (i) Apply a DC field to Stark-tune one subsystem''s transition
    frequency into resonance with the other, restoring indistinguishability. (ii) Execute two rounds of
    local entangling excitation separated by a global X⊗X flip on both subsystems'' internal states. (iii)
    Heralded readout: require double-signal detection (one click per round) as the sole acceptance criterion.
    The X⊗X symmetry leaves the Bell state |ψ⁻⟩ invariant while mapping |↑↑⟩→|↓↓⟩ (non-emitting), so double-detection
    uniquely identifies the entangled manifold and annihilates all false-positive contributions.

    '
  invariant_exploited: 'The Bell state |ψ⁻⟩ = (|↑↓⟩ + |↓↑⟩)/√2 is an eigenstate of X⊗X with eigenvalue
    +1, making it invariant under the flip. The false-positive |↑↑⟩ is mapped to |↓↓⟩, which is orthogonal
    to the emitting subspace. This exact group-theoretic orthogonality (s ⊥ n under X⊗X) ensures zero
    signal loss for the target state while completely eliminating false positives—no variance inflation,
    no residual contamination.

    '
  cost_paid: 'Two excitation rounds instead of one (2× protocol duration). Resonant photon detection probability
    ~4×10⁻⁴ per pulse (limited by ZPL fraction ~3% and solid-immersion lens collection efficiency). Requires
    ~158 hours to accumulate 739 heralding events. Requires on-chip gate electrodes for DC Stark tuning
    and real-time fast logic for single-shot heralding.

    '
  preconditions:
  - Each subsystem must support local spin-photon (or internal-state–signal-carrier) entanglement via
    resonant excitation
  - A continuously tunable parameter must exist to shift one subsystem's emission frequency into resonance
    with the other (Stark shift available)
  - A discrete flip operation must exist on the internal degree of freedom that preserves the target entangled
    superposition while mapping false-positive states to non-emitting states
  - Signal carriers must be detectable with sufficient signal-to-background ratio to distinguish true
    emission from noise
  failure_modes:
  - Spectral diffusion (charge-state fluctuations) during the protocol degrades photon indistinguishability,
    reducing two-photon interference visibility below the ~80% demonstrated here
  - Detector afterpulsing creates correlated false clicks in the second round, mimicking double-detection
    from the false-positive state and reducing fidelity (especially for ψ⁺)
  - If the Stark-tunable parameter range is insufficient to compensate the frequency mismatch, resonance
    cannot be achieved and interference is impossible
  - Signal loss between rounds (e.g. decoherence of the internal state during the microwave flip) breaks
    the X⊗X symmetry protection, reintroducing false-positive ambiguity
sources:
- id: ARXIV-1212.6136
  title: Heralded entanglement between solid-state qubits separated by three metres
  url: https://doi.org/10.1038/nature12016
solves:
- P-heralded-entanglement-between-solid-state-qubits-separat
uses:
- stark-tuning-frequency-resonance
- two-round-heralding-with-qubit-flip
- charge-state-probe-verification
breaks_obstacle:
- strain-induced-frequency-mismatch
- photon-loss-heralding-ambiguity
- low-zero-phonon-line-signal-to-background
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: ef133a59ffe0
  domain_engineer:
    role: eng-05
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 60.26
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-11
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** NV centres in different diamonds emit photons at frequencies differing by 3.5 GHz due to local strain, making them indistinguishable for interference-based entanglement [s:010]. Additionally, only ~3% of NV emission falls in the zero-phonon line, making resonant photon detection extremely challenging against laser scatter and dark-count backgrounds [s:013].
- **What Changed:** The authors applied a DC electric field via on-chip gate electrodes to Stark-tune one NV centre's optical transition into resonance with the other, and implemented a two-round heralding protocol with qubit flipping between rounds to reject photon-loss false positives [s:010][s:009].
- **What Moved:** Remote entanglement fidelity reached (73±4)% for ψ⁻ and (64±5)% for ψ⁺ between solid-state qubits 3 meters apart, with 99.98% probability that fidelity exceeds the classical limit of 0.5 [s:018][s:019].
- **One-Sentence Insight:** Two-round heralding with qubit flipping converts fragile single-photon detection into a robust entanglement witness insensitive to photon loss and optical path length [s:009].
- **The Trick:** Flip both qubits between two optical excitation rounds so that the false-positive state |↑↑⟩ becomes |↓↓⟩ (emitting no photons), making double-photon detection a definitive herald [s:009].
- **Counterfactual:** Without the second round, any single detected photon would be consistent with both the entangled state and the unentangled |↑↑⟩ state due to photon loss, destroying the heralding guarantee [s:009].

## 1. What Was the Problem?

Solid-state quantum registers based on NV centres in diamond offer long-lived electron spin qubits with optical interfaces, but connecting two such registers over distance requires generating entanglement between photons emitted from spatially separated NV centres [s:004][s:003]. The core challenge is that NV centres in different diamonds have optical transition frequencies shifted by local strain—here by 3.5 GHz, more than 100 linewidths—making their emitted photons distinguishable and unable to interfere on a beamsplitter [s:010]. Furthermore, only about 3% of NV emission falls in the zero-phonon line (ZPL) useful for the protocol, while the remaining 97% in the phonon side band constitutes background noise [s:013]. Photon loss and imperfect detector efficiency mean that detecting a single photon is ambiguous: it could indicate the desired entangled state or a false-positive |↑↑⟩ state [s:009]. Charge fluctuations near the NV centre cause spectral jumps of several linewidths, degrading optical coherence needed for indistinguishable photon emission [s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was obtaining a large flux of indistinguishable photons from distant NV centres [s:010]. Local strain in the host lattice induces large variations in photon frequency between different diamonds—here 3.5 GHz apart, over 100 linewidths—preventing two-photon interference [s:010]. Without indistinguishable photons, the Hong-Ou-Mandel interference needed for heralded entanglement cannot occur. Second, charge state instability near the NV centre causes photo-ionization and spectral diffusion: repump pulses change the local electrostatic environment, leading to jumps of several linewidths in optical transition frequencies [s:012]. Third, the extremely low ZPL fraction (~3%) means resonant photon detection probability is tiny compared to scattered laser photons and detector dark counts [s:013]. Finally, single-photon detection alone cannot herald entanglement because photon loss makes detection of one photon consistent with the unentangled state |↑↑⟩ [s:009].

## 3. What Solution Worked

The authors combined three key techniques: (1) DC Stark tuning via on-chip gate electrodes to bring the E_y transitions of two NV centres into resonance, overcoming the 3.5 GHz strain-induced frequency mismatch [s:010]; (2) a dynamical charge-state preparation and resonance-probing protocol that only initiates experiments when photon counts during a two-laser probe exceed a threshold, ensuring optical transitions are on resonance and spectral jumps are mitigated [s:012]; and (3) a two-round heralding protocol based on Barrett-Kok where both qubits are flipped between rounds, making double-photon detection a definitive signature of entanglement while rendering the protocol insensitive to photon loss and optical path length differences [s:009]. Cross-polarized excitation-detection and time-gated detection windows reduced scattered laser photon contribution to about 1%, while solid-immersion lenses and spectral filtering yielded a resonant photon detection probability of about 4×10⁻⁴ per pulse—about 70 times higher than background [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Charge state preparation:** A 10 μs green laser pulse pumps each NV centre into the desired negative charge state, followed by a 60 μs simultaneous E_y + A₁ probe to verify optical resonance by counting detected photons against a threshold [s:011].
2. **Optical frequency tuning:** A DC electric field applied to gate electrodes on NV B shifts its E_y transition frequency via the Stark effect, bringing it into resonance with NV A despite the 3.5 GHz strain-induced mismatch [s:010].
3. **First entangling round:** Both NV centres are prepared in (|↑⟩+|↓⟩)/√2, then excited by a resonant laser pulse. Spontaneous emission creates local spin-photon entanglement: each setup enters (|↑1⟩+|↓0⟩)/√2 [s:008].
4. **Qubit flip:** Both qubits are flipped with microwave pulses, mapping |↑↑⟩→|↓↓⟩ (which emits no photons in round 2) while preserving the entangled superposition components [s:009].
5. **Second entangling round:** Both centres are re-excited. Only the entangled state produces photons in both rounds; the false-positive |↑↑⟩ state (now |↓↓⟩) emits nothing [s:009].
6. **Heralded readout:** A fast logic circuit detects single photons in each round in real time and triggers single-shot qubit readout, projecting onto Z, X, or −X bases [s:015].
7. **Result:** 739 heralding events over 158 hours yielded state fidelities of (73±4)% for ψ⁻ and (64±5)% for ψ⁺, with 99.98% confidence that fidelity exceeds the classical bound of 0.5 [s:017][s:018][s:019].

## 5. Concrete Walkthrough / Core Equation

The Barrett-Kok protocol's key algebraic identity is that the two-round flip-and-re-excite sequence maps the four possible joint spin states into distinct photon-detection signatures, allowing double-photon detection to uniquely herald the Bell states. Let's verify the state evolution algebraically using fixed numpy arrays [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Define qubit basis: |up> = [1,0], |down> = [0,1]
up = np.array([1, 0], dtype=complex)
down = np.array([0, 1], dtype=complex)

# X-gate (microwave flip): swaps |up> and |down>
X = np.array([[0, 1], [1, 0]], dtype=complex)

# Initial superposition state for each qubit
psi_init = (up + down) / np.sqrt(2)

# After first excitation: entangled spin-photon state per qubit
# |psi> = (|up>|photon=1> + |down>|photon=0>) / sqrt(2)
# False-positive state: |up>|up> (both emit photon in round 1)

# After flip: X|up> = |down>, X|down> = |up>
assert np.allclose(X @ up, down), "Flip maps |up> to |down>"
assert np.allclose(X @ down, up), "Flip maps |down> to |up>"

# False-positive |up_up> becomes |down_down> -> no photon in round 2
# Entangled (|up_down> + |down_up>)/sqrt(2) becomes (|down_up> + |up_down>)/sqrt(2)
# which is the same state -> still emits photons in round 2

# Verify: the entangled Bell state is invariant (up to sign) under X⊗X
bell_minus = (np.kron(up, down) + np.kron(down, up)) / np.sqrt(2)
assert np.allclose(np.kron(X, X) @ bell_minus, bell_minus), \
    "Bell state psi- is invariant under X⊗X flip"

# Verify: |up_up> maps to |down_down> (orthogonal, no photons)
up_up = np.kron(up, up)
down_down = np.kron(down, down)
assert np.allclose(np.kron(X, X) @ up_up, down_down), \
    "|up_up> flips to |down_down> -> no second-round photons"
```

The critical identity is that X⊗X leaves the Bell state |ψ⁻⟩ invariant while mapping the false-positive |↑↑⟩ to |↓↓⟩, which emits no photons in the second round. This makes double-photon detection a definitive herald of entanglement [s:009].

## 6. Verification & Where It Breaks

The primary verification is the spin-spin correlation data: measurements in {Z,Z}, {X,X}, and {−X,X} bases show the characteristic parity patterns of ψ⁺ and ψ⁻ Bell states, with 739 heralding events collected over 158 hours [s:016][s:017]. The strict lower bound on state fidelity—(69±5)% for ψ⁻ and (58±6)% for ψ⁺—exceeds the classical limit of 0.5 with 99.98% and 91.8% probability respectively [s:018]. The best-estimate fidelities are (73±4)% and (64±5)% [s:019].

The dominant error source is imperfect photon indistinguishability, limited by phonon-induced transitions between optically excited states in NV A [s:014][s:020]. Two-photon interference visibility reaches (80±5)% [s:014], directly capping achievable fidelity. Secondary errors include microwave pulse errors (3.5%), spin initialization errors (2%), spin decoherence (<1%), and spin flips during optical excitation (1%) [s:022]. For ψ⁺ specifically, detector afterpulsing—where a first-round detection triggers a fake second-round click—distorts correlations and reduces fidelity [s:022]. The protocol breaks down when photon detection time differences exceed the coherence window, as the fidelity drops with increasing |δτ| [s:020][s:021]. Future improvements via lower temperatures, isotopically purified diamond, and optical cavities could increase fidelity and success rate by orders of magnitude [s:023][s:024].
