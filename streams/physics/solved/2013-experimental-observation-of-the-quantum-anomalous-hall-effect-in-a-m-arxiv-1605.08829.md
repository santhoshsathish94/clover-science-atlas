---
schema_version: '2.1'
id: ARXIV-1605.08829
kind: solved_problem
title: Experimental Observation of the Quantum Anomalous Hall Effect in a Magnetic
  Topological Insulator
year: 2013
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ae89e731c6bb86d992018ffdbdbb6f3cb72b1b0b58c7390f95f601979b9a4e0d
one_sentence_insight: A thin ferromagnetic topological-insulator film of Cr-doped
  (Bi,Sb)₂Te₃ carries a quantized Hall current of exactly h/e² with zero external
  magnetic field.
the_trick: Doping a Bi₂Te₃-family three-dimensional topological insulator with isovalent
  Cr 3d magnetic ions via the van Vleck mechanism produces a ferromagnetically ordered
  insulating ground state whose perpendicular exchange field opens a magnetic gap
  in the topological surface bands. When a back-gate voltage tunes the Fermi level
  into that gap, only a single dissipationless chiral edge channel remains conducting,
  yielding a quantized Hall resistance of h/e² without any Landau levels or applied
  field.
counterfactual: Without the simultaneous presence of a topologically nontrivial bulk
  gap and ferromagnetic exchange order, one would need high-mobility samples and strong
  external magnetic fields to form Landau levels, reverting to the conventional quantum
  Hall effect. The magnetic dopants that provide ferromagnetism also introduce disorder
  that degrades mobility, so without the topological protection of the chiral edge
  state, residual bulk conduction would overwhelm the quantized signal.
enabling_conditions:
- Thin-film MBE growth of Cr₀.₁₅(Bi₀.₁Sb₀.₉)₁.₈₅Te₃ (5 QL) on SrTiO₃(111) yielding
  nearly charge-neutral films
- Van Vleck ferromagnetic mechanism from Cr 3d doping providing long-range magnetic
  order with Curie temperature of 15 K
- Back-gate tunability to position the chemical potential inside the magnetically
  induced bulk gap
- Simultaneous topological nontriviality of the bulk band structure and time-reversal
  symmetry breaking by ferromagnetic order
problem_structure:
  objects: Thin-film magnetic topological insulator (Cr-doped Bi₂Te₃ family), characterized
    by bulk band topology, surface Dirac cone states, ferromagnetic exchange field,
    gate-tunable chemical potential, and chiral edge channels.
  unknown: Whether a quantized Hall conductance of e²/h (Hall resistance h/e²) can
    be realized at zero external magnetic field, and whether the longitudinal resistance
    can be suppressed to confirm dissipationless edge transport.
  constraints: The bulk must be insulating (Fermi level inside the magnetic gap),
    ferromagnetic order must break time-reversal symmetry, and the film thickness
    must be small enough (5 QL) to allow gate control of the chemical potential while
    maintaining topological surface transport.
  objective: Demonstrate a plateau in zero-field Hall resistance at exactly h/e² with
    vanishing longitudinal resistance, confirming a single chiral edge channel without
    Landau levels.
  regime: Two-dimensional transport regime at temperatures below the Curie temperature
    (15 K), in films of 5 quintuple layers, with low bulk carrier mobility (< 1000
    cm²/(Vs)) that paradoxically aids localization of dissipative bulk states.
  invariants: The quantized Hall conductance σxy = e²/h is topologically protected
    as long as the bulk gap remains open and time-reversal symmetry is broken; the
    Chern number of the occupied band is a topological invariant that cannot change
    continuously.
failed_attempts:
- approach: Mn doping of HgTe quantum wells (2D topological insulator) to realize
    QAH effect
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Even in this approach, an external magnetic field might still be
    required to align the Mn magnetic moments, which defeats the central goal of zero-field
    operation and reintroduces the very experimental complexity the QAH effect was
    meant to eliminate.
  span: s:005
- approach: Conventional quantum Hall effect systems requiring high-mobility samples
    with strong external fields
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The magnetic dopants needed for ferromagnetic order introduce disorder
    that degrades carrier mobility, making it combinatorially difficult to simultaneously
    satisfy the requirements of high mobility for clean Landau level formation and
    sufficient magnetic doping for ferromagnetism.
  span: s:008
operator_interface:
  requires:
  - A system with a topologically nontrivial gapped bulk band structure supporting
    protected boundary modes
  - A mechanism to break time-reversal symmetry and open a gap in the boundary-state
    spectrum
  - A tunable gate or chemical-potential knob to position the Fermi level inside the
    induced gap
  - Sufficiently low temperature to maintain the ordering that breaks the protecting
    symmetry
  produces:
  - A quantized dissipationless transport channel at zero external field, with conductance
    quantized to a topological invariant times a fundamental constant
  - Robustness of the quantized channel against moderate disorder that localizes bulk
    states without destroying the boundary mode
  conflicts_with:
  - Temperatures exceeding the ordering temperature of the symmetry-breaking mechanism
  - Systems lacking a topologically nontrivial bulk band structure to host protected
    boundary modes
  - Excessive disorder that localizes boundary channels in addition to bulk states
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: symmetry_breaking_topological_gap_engineering
  abstract_form: 'Introduce a time-reversal-symmetry-breaking internal order into
    a topologically nontrivial gapped system, then tune a conjugate thermodynamic
    variable (chemical potential) into the resulting spectral gap so that a single
    dissipationless boundary channel carries quantized transport without any external
    symmetry-breaking field.

    '
  before_state: 'A system with a topologically nontrivial bulk band structure but
    preserved time-reversal symmetry, yielding degenerate counter-propagating boundary
    modes that carry no net quantized transport; an external field would be needed
    to break the degeneracy and produce a net chiral channel.

    '
  obstacle: 'Breaking the protecting symmetry internally (via dopants or intrinsic
    order) introduces disorder that degrades bulk coherence, creating a trade-off
    between achieving the required symmetry breaking and maintaining clean transport;
    conventional approaches requiring an external aligning field defeat the goal of
    zero-field operation.

    '
  transformation: '(1) Dope the topologically nontrivial system with symmetry-breaking
    agents that simultaneously induce long-range internal order and open a gap in
    the boundary-state spectrum. (2) Tune a gate or chemical-potential parameter to
    position the Fermi level inside the induced gap, eliminating bulk conduction channels.
    (3) The remaining single chiral boundary channel carries quantized transport robust
    to moderate disorder.

    '
  invariant_exploited: 'The bulk topological invariant (Chern number) is robust to
    continuous deformations that do not close the bulk gap; once the Fermi level is
    inside the gap, the boundary-channel conductance is pinned to an integer multiple
    of a fundamental conductance quantum regardless of the microscopic details of
    disorder or edge geometry.

    '
  cost_paid: 'Low temperature required (below the ordering temperature of the internal
    order parameter); residual bulk dissipation persists at finite temperature due
    to thermally activated or variable-range-hopping channels; a small external field
    may still be needed to fully localize residual bulk states, though the quantized
    boundary transport itself is zero-field.

    '
  preconditions:
  - The undoped system must possess a topologically nontrivial bulk band structure
    with protected boundary modes
  - The symmetry-breaking mechanism must produce long-range order at a temperature
    accessible in experiment
  - The system must be thin enough or gated enough that the chemical potential can
    be tuned into the magnetically induced gap
  - The doping level must be low enough that the topological bulk gap survives (not
    destroyed by excessive disorder)
  failure_modes:
  - Temperature exceeds the ordering temperature of the symmetry-breaking order, collapsing
    the gap and restoring degenerate counter-propagating channels
  - Excessive dopant concentration closes or trivializes the bulk topological gap,
    destroying the protected boundary modes
  - Disorder is so strong that it localizes the boundary channel itself, not just
    bulk states, destroying quantized transport
  - Chemical potential cannot be tuned into the gap due to insufficient gating range
    or excessive background doping
sources:
- id: ARXIV-1605.08829
  title: Experimental Observation of the Quantum Anomalous Hall Effect in a Magnetic
    Topological Insulator
  url: https://doi.org/10.1126/science.1234414
solves:
- P-experimental-observation-of-the-quantum-anomalous-hall-e
uses:
- magnetic-exchange-symmetry-breaking
- electrostatic-chemical-potential-tuning
- dimensional-confinement-to-thin-film
breaks_obstacle:
- external-field-dependence-of-quantized-transport
- dopant-disorder-versus-coherence-tradeoff
depends_on: []
combines_with:
- W2118492507
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 64.79
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
- **One-Sentence Insight:** A thin film of Cr-doped (Bi,Sb)₂Te₃, a magnetic topological insulator, can exhibit a quantized anomalous Hall resistance of exactly h/e² at zero external magnetic field, realizing the quantum anomalous Hall (QAH) effect without Landau levels [s:003].
- **The Trick:** Doping the Bi₂Te₃ family of TIs with isovalent 3d magnetic ions via the van Vleck mechanism can lead to a ferromagnetic insulator ground state; for thin films, if the magnetic exchange field is perpendicular to the plane and overcomes the semiconductor gap, this induces the QAH effect [s:005].
- **Counterfactual:** Without the topological-insulator bulk gap and ferromagnetic exchange simultaneously, one would need high-mobility samples and strong external magnetic fields to form Landau levels, as in the conventional quantum Hall effect [s:004].

## 1. What Was the Problem?
The quantum Hall effect (QHE) requires a two-dimensional electron system in a strong external magnetic field to form well-defined Landau levels, yielding quantized Hall resistance plateaus at h/νe² [s:004]. This makes QHE impractical for low-power electronics because it demands large magnets and extremely high-mobility samples [s:004][s:008]. Numerous theoretical proposals existed to realize a quantum Hall effect without any magnetic field, including Haldane's lattice model and proposals using magnetic topological insulators [s:004][s:009]. Among these, thin films of magnetic topological insulators were identified as one of the most promising routes: the combination of a topologically nontrivial bulk band structure and ferromagnetic order should produce a quantized anomalous Hall conductance of e²/h at zero field [s:005][s:009]. However, experimental realization had remained elusive despite years of theoretical work, making this a central open challenge in condensed matter physics [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The QAH effect was first predicted to occur by Mn doping of HgTe quantum wells (the 2D topological insulator), but even there an external magnetic field might still be required to align the Mn moments, defeating the goal of zero-field operation [s:005]. The proposal by Yu et al. (2010) showed that doping the Bi₂Te₃ family of TIs with isovalent 3d magnetic ions via the van Vleck mechanism could instead produce a ferromagnetic insulator ground state, eliminating the need for an external aligning field [s:005][s:009]. The real bottleneck then shifted to materials growth: one needed thin films that were simultaneously (a) topologically insulating in the bulk, (b) ferromagnetically ordered with perpendicular magnetization, and (c) nearly charge-neutral so that a gate voltage could tune the Fermi level into the magnetically induced gap [s:005]. Conventional QHE systems required high mobility, but the magnetic dopants needed for ferromagnetism introduce disorder that degrades mobility [s:008].

## 3. What Solution Worked
The team grew thin films of Cr₀.₁₅(Bi₀.₁Sb₀.₉)₁.₈₅Te₃ with a thickness of 5 quintuple layers on SrTiO₃(111) substrates by molecular beam epitaxy [s:005]. This specific composition makes the film nearly charge neutral, allowing a back-gate voltage to fine-tune the chemical potential into either the electron- or hole-conductive regime [s:005]. The Cr doping provides long-range ferromagnetic order with a Curie temperature of 15 K, and the perpendicular exchange field opens a magnetic gap in the topological surface states [s:005][s:013]. When the gate voltage is tuned to Vg ≈ −1.5 V (the charge neutral point), the zero-field anomalous Hall resistance reaches a distinct plateau at the quantized value h/e², accompanied by a sharp dip in longitudinal resistance down to 0.098 h/e² [s:006]. Applying a magnetic field above 10 T drives the longitudinal resistance to vanish completely while the Hall resistance remains quantized, confirming a perfect quantum anomalous Hall state [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Film growth by MBE:** Thin films of Cr₀.₁₅(Bi₀.₁Sb₀.₉)₁.₈₅Te₃ (5 QLs) are grown on dielectric SrTiO₃(111) by molecular beam epitaxy, yielding nearly charge-neutral films whose carrier type can be gated [s:005].
2. **Ferromagnetic ordering:** Cr 3d ions provide ferromagnetic order, with a Curie temperature of 15 K confirmed by temperature-dependent zero-field Hall resistance measurements [s:005][s:013].
3. **Magnetic gap opening:** The perpendicular exchange field from Cr moments breaks time-reversal symmetry and opens a gap in the topological surface band structure, as depicted in the schematic of broken TRS sub-bands [s:005][s:013].
4. **Gate tuning to charge neutrality:** At Vg ≈ −1.5 V, the chemical potential sits inside the magnetically induced gap, so the bulk is insulating and only the edge channel conducts [s:006].
5. **Quantized Hall resistance at zero field:** The zero-field Hall resistance ρyx(0) exhibits a distinct plateau at h/e², the predicted quantized value for a single chiral edge state [s:006].
6. **Suppression of dissipation:** The longitudinal resistance ρxx(0) dips sharply to 0.098 h/e², giving a Hall angle of 84.4°, indicating residual dissipative channels but dominant edge transport [s:006].
7. **Field-assisted localization:** Applying a magnetic field above 10 T localizes remaining dissipative bulk states, driving ρxx to zero while ρyx stays at h/e², with no quantum phase transition in between [s:007].
8. **Scaling confirms VRH:** The relation σxy ∝ σxx^α in double-logarithmic scale is consistent with variable-range hopping, confirming that residual dissipation comes from bulk localized states rather than edge-state breakdown [s:008][s:014].

## 5. Concrete Walkthrough / Core Equation
The central identity of the quantum anomalous Hall effect is that the Hall conductance is quantized to σxy = e²/h (equivalently, the Hall resistance ρyx = h/e² for a single chiral edge channel) [s:003][s:006]. The Hall angle θ satisfies tan(θ) = ρyx / ρxx. In the experiment, ρyx = h/e² and ρxx = 0.098 h/e², giving tan(θ) = 1/0.098 ≈ 10.204, so θ ≈ 84.4°, matching the reported value [s:006]. We verify this algebraic identity below. `[d:toy_check]`

```python
# [d:toy_check]
import numpy as np

# Quantized Hall resistance for one edge channel
rho_yx = 1.0  # in units of h/e^2

# Measured longitudinal resistance at zero field (from paper)
rho_xx = 0.098  # in units of h/e^2

# Hall angle
theta_rad = np.arctan(rho_yx / rho_xx)
theta_deg = np.degrees(theta_rad)

# Verify the reported Hall angle of 84.4 degrees
assert abs(theta_deg - 84.4) < 0.1, f"Got {theta_deg:.2f} deg, expected ~84.4"

# Verify that tan(84.4°) ≈ rho_yx / rho_xx
ratio = rho_yx / rho_xx
assert abs(np.tan(np.radians(84.4)) - ratio) < 0.01, "Hall angle identity failed"
print(f"Hall angle: {theta_deg:.2f}°, ratio rho_yx/rho_xx: {ratio:.3f}")
```
`[d:toy_check]`

## 6. Verification & Where It Breaks
The QAH quantization was verified through multiple independent checks: the zero-field Hall resistance plateau at h/e², the sharp dip in longitudinal resistance, the consistency of σxy = e²/h with σxx → 0, and the power-law scaling σxy ∝ σxx^α consistent with variable-range hopping in residual bulk channels [s:006][s:007][s:008]. Applying a magnetic field above 10 T drives ρxx to zero while ρyx remains at h/e² with no intervening phase transition, confirming topological protection of the edge state [s:007]. However, the effect breaks down above the Curie temperature of 15 K, where ferromagnetic order is lost [s:013]. The residual longitudinal resistance (0.098 h/e² rather than zero) at zero field indicates that dissipative bulk channels have not been fully localized, and these are expected to vanish only at zero temperature [s:006][s:007]. The sample mobility was rather low (< 1000 cm²/(Vs)), which paradoxically makes the QAH effect more robust by localizing bulk states, unlike conventional QHE which demands high mobility [s:008].
