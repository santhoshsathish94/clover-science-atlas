---
schema_version: '2.1'
id: ARXIV-1605.08829
kind: solved_problem
title: Experimental Observation of the Quantum Anomalous Hall Effect in a Magnetic Topological Insulator
year: 2013
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ae89e731c6bb86d992018ffdbdbb6f3cb72b1b0b58c7390f95f601979b9a4e0d
one_sentence_insight: A thin ferromagnetic topological insulator film exhibits quantized Hall resistance
  at zero magnetic field, eliminating the need for external magnets.
the_trick: Doping Bi₂Te₃-family topological insulators with isovalent Cr ions via the van Vleck mechanism
  produces a ferromagnetic insulating ground state whose exchange gap, when perpendicular to the film
  plane, opens a topological gap supporting dissipationless chiral edge transport. Growing nearly charge-neutral
  5-QL films by MBE on SrTiO₃(111) allows a back-gate voltage to tune the chemical potential precisely
  into that exchange gap.
counterfactual: Without ferromagnetic ordering breaking time-reversal symmetry, or if the exchange gap
  failed to exceed the bulk semiconductor gap, the chemical potential would not sit inside a topological
  gap and no quantized plateau would appear at zero field.
enabling_conditions:
- Isovalent Cr doping of (Bi,Sb)₂Te₃ produces ferromagnetic order with Curie temperature of 15 K via the
  van Vleck mechanism
- Nearly charge-neutral 5-QL thin films grown by MBE on dielectric SrTiO₃(111) substrates enable back-gate
  tuning of the chemical potential
- Measurement temperature below 15 K (down to 30 mK) to remain within the ferromagnetic phase
- Exchange gap must be large enough and oriented perpendicular to the film plane to open a topological
  gap at the Dirac point
problem_structure:
  objects: Two-dimensional electron system in a thin film of magnetically doped topological insulator
    (Cr-doped Bi₂Te₃ family), characterized by Hall resistance ρyx, longitudinal resistance ρxx, chemical
    potential μ, and magnetization M.
  unknown: Whether a quantized Hall conductance σxy = e²/h (equivalently ρyx = h/e²) can be realized at
    zero external magnetic field with vanishing longitudinal resistance.
  constraints: Time-reversal symmetry must be broken by ferromagnetic ordering; the exchange gap must
    exceed the bulk semiconductor gap; the chemical potential must be tuned inside the topological gap;
    temperature must remain below the Curie temperature.
  objective: Demonstrate a zero-field quantized Hall plateau at h/e² with simultaneously suppressed longitudinal
    resistance, confirming dissipationless chiral edge transport without Landau levels.
  regime: Two-dimensional thin-film limit at low temperature (below 15 K), near charge neutrality, in
    the topological gap regime of a magnetically doped topological insulator.
  invariants: Quantized Hall conductance σxy = e²/h (one chiral edge channel); topological invariant (Chern
    number) remains unchanged under applied magnetic field, confirming a single topological state with
    no quantum phase transition.
failed_attempts:
- approach: Mn doping of HgTe quantum wells (2D topological insulator platform) to realize QAH
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Even in the HgTe/Mn system, an external magnetic field might still be required to align
    the Mn moments, defeating the goal of zero-field operation and making the effect indistinguishable
    from conventional QHE.
  span: s:005
- approach: General theoretical proposals (Haldane model, magnetic topological insulator predictions)
    without experimental realization
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: No material system had yet demonstrated a quantized anomalous Hall resistance at zero
    magnetic field, despite theoretical predictions that magnetic topological insulators should host this
    effect—the critical experimental observable remained unmeasured.
  span: s:003
- approach: Growing high-quality, nearly charge-neutral thin films of magnetically doped topological insulators
    by MBE
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Realizing QAH in thin films demanded that the ferromagnetic exchange gap be both perpendicular
    to the film plane and large enough to overcome the semiconductor bulk gap, which required precise
    compositional tuning and near-charge-neutral growth conditions that were themselves a significant
    materials challenge.
  span: s:005
operator_interface:
  requires:
  - A 2D-confined electronic system with a topologically nontrivial band structure (inverted bulk gap)
  - A mechanism to break time-reversal symmetry internally (e.g., magnetic ordering) without external
    field
  - An exchange gap exceeding the bulk chemical potential spread so the Fermi level sits inside the topological
    gap
  - Sufficient material quality (low bulk carrier density) to allow electrostatic gating through the gap
  produces:
  - Dissipationless quantized transverse conductance at exactly e²/h (one chiral edge channel) at zero
    external field
  - A robust two-terminal resistance standard (h/e²) without cryogenic magnets
  conflicts_with:
  - Temperature above the ordering temperature of the symmetry-breaking mechanism (thermal fluctuations
    restore symmetry)
  - Exchange gap smaller than bulk band bending or disorder broadening (Fermi level cannot be placed inside
    the topological gap)
  - Excessive bulk conductivity from charge disorder that shunts the chiral edge channel
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: internal_symmetry_breaking_for_topological_protection
  abstract_form: 'Introduce an internal (self-generated) symmetry-breaking field into a topologically
    nontrivial confined system so that a quantized transport channel emerges without any external control
    field, replacing externally imposed quantization conditions with intrinsically ordered ground states.

    '
  before_state: 'A confined electronic system with a topologically nontrivial band structure but preserved
    time-reversal symmetry, requiring an external field to break the symmetry and activate quantized edge
    transport.

    '
  obstacle: 'The quantized transport channel is gated by a symmetry (time-reversal) that can only be broken
    externally, making the effect contingent on an applied control field and impractical for autonomous
    operation.

    '
  transformation: 'Dope the confined system with symmetry-breaking agents (magnetic ions) whose ordering
    mechanism (van Vleck) produces long-range internal order below a critical temperature, opening a gap
    at the band-crossing point that is topologically nontrivial and supports exactly one chiral transport
    channel when the chemical potential is gated into the gap.

    '
  invariant_exploited: 'Bulk-boundary correspondence: the topological invariant (Chern number) of the
    occupied bands is robust to continuous perturbations; once the internal symmetry is broken and the
    Fermi level is inside the exchange gap, the number of chiral edge channels is quantized and immune
    to backscattering from non-magnetic disorder.

    '
  cost_paid: 'Requires low-temperature operation below the ordering temperature of the dopant system;
    introduces residual bulk conductivity from charge disorder that limits the dissipationless regime
    to finite but imperfect quantization; demands precise compositional tuning to achieve near-charge
    neutrality for gating.

    '
  preconditions:
  - The undoped confined system must have a topologically nontrivial band inversion (nonzero topological
    invariant in the time-reversal-symmetric phase)
  - The dopant must produce ferromagnetic (or other time-reversal-breaking) order with sufficient exchange
    coupling to open a gap at the Dirac point
  - The exchange gap must exceed the disorder broadening and bulk band bending so the chemical potential
    can be tuned inside it
  - The film thickness must be small enough that surface (or edge) states dominate over bulk conduction
  failure_modes:
  - Thermal energy exceeds the ordering temperature, restoring the symmetry and closing the topological
    gap
  - Dopant concentration too high, introducing excessive bulk carriers that short-circuit the edge channel
  - Exchange gap too small relative to disorder broadening, preventing the chemical potential from being
    placed inside the gap
  - Film too thick, allowing bulk states to dominate transport and wash out the quantized plateau
sources:
- id: ARXIV-1605.08829
  title: Experimental Observation of the Quantum Anomalous Hall Effect in a Magnetic Topological Insulator
  url: https://doi.org/10.1126/science.1234414
solves:
- P-experimental-observation-of-the-quantum-anomalous-hall-e
uses:
- magnetic-ion-doping-for-symmetry-breaking
- thin-film-growth-with-electrostatic-gating
- chiral-edge-channel-transport
breaks_obstacle:
- external-field-dependence-of-quantized-transport
- insufficient-exchange-gap-vs-bulk-gap
- charge-disorder-in-doped-thin-films
depends_on: []
combines_with:
- W2118492507
- ARXIV-2309.10985
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 63.06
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
    exec_on: eng-12
    box: BoxD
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
- **One-Sentence Insight:** A thin film of Cr-doped (Bi,Sb)₂Te₃, a magnetic topological insulator, can exhibit a quantized anomalous Hall resistance of h/e² at zero external magnetic field, realizing the quantum anomalous Hall (QAH) effect without Landau levels [s:003].
- **The Trick:** Doping Bi₂Te₃-family topological insulators with isovalent 3d magnetic ions (Cr) via the van Vleck mechanism produces a ferromagnetic insulating ground state whose exchange gap, when perpendicular to the film plane, opens a topological gap that supports dissipationless chiral edge transport [s:005].
- **Counterfactual:** Without the ferromagnetic ordering breaking time-reversal symmetry, or if the exchange gap failed to exceed the bulk semiconductor gap, the chemical potential would not sit inside a topological gap and no quantized plateau would appear at zero field [s:005].

## 1. What Was the Problem?
The quantum Hall effect (QHE) requires two-dimensional electron systems under strong external magnetic fields to form well-defined Landau levels, producing quantized Hall resistance plateaus at h/νe² [s:004]. This makes the QHE impractical for low-power electronics because it demands high-mobility samples and large magnets [s:004]. Numerous theoretical proposals existed to realize a QHE without any applied magnetic field, including Haldane's lattice model and predictions for magnetic topological insulators [s:004][s:009]. Among these, using a thin film of a magnetic topological insulator was identified as one of the most promising routes [s:004]. The key challenge was experimental: no material system had yet demonstrated a quantized anomalous Hall resistance at zero magnetic field, despite the theoretical prediction that magnetic topological insulators should host this effect [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The QAH effect was first predicted to occur by Mn doping of HgTe quantum wells (the 2D topological insulator platform), but even in that system an external magnetic field might still be required to align the Mn moments, defeating the goal of zero-field operation [s:005]. The Bi₂Te₃-family topological insulators offered a different doping route—using isovalent 3d magnetic ions like Cr—but realizing QAH in thin films demanded that the resulting ferromagnetic exchange gap be both perpendicular to the film plane and large enough to overcome the semiconductor bulk gap [s:005]. Growing high-quality, nearly charge-neutral thin films of magnetically doped topological insulators by molecular beam epitaxy was itself a significant materials challenge [s:005][s:011]. Prior to this work, no experiment had confirmed the predicted zero-field quantized Hall plateau in any such system [s:003].

## 3. What Solution Worked
The team grew 5-quintuple-layer (QL) thin films of Cr₀.₁₅(Bi₀.₁Sb₀.₉)₁.₈₅Te₃ on SrTiO₃(111) substrates by molecular beam epitaxy, with a composition tuned to be nearly charge neutral so that a back-gate voltage could fine-tune the chemical potential [s:005]. The films were patterned into Hall bar geometries and measured at low temperature (down to 30 mK) [s:013][s:014]. At zero magnetic field, the gate-tuned anomalous Hall resistance reached the quantized value h/e² near Vg = −1.5 V, accompanied by a sharp dip in longitudinal resistance to 0.098 h/e² [s:006]. Applying a magnetic field further suppressed the longitudinal resistance to zero above 10 T while the Hall resistance remained quantized at h/e², confirming a perfect quantum state with no quantum phase transition [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Material design:** Cr doping of (Bi,Sb)₂Te₃ via the van Vleck mechanism produces ferromagnetic ordering with a Curie temperature of 15 K, breaking time-reversal symmetry and opening a magnetically induced gap at the Dirac point [s:005][s:013].
2. **Film growth and gating:** 5 QL Cr₀.₁₅(Bi₀.₁Sb₀.₉)₁.₈₅Te₃ films grown by MBE on dielectric SrTiO₃(111) are nearly charge neutral, allowing a back-gate voltage to tune the chemical potential through the exchange gap [s:005].
3. **Zero-field quantization:** At Vg ≈ −1.5 V and zero magnetic field, the Hall resistance ρyx(0) exhibits a distinct plateau at h/e², while ρxx(0) drops sharply to 0.098 h/e², giving a Hall angle of 84.4° [s:006].
4. **Magnetic field confirmation:** Increasing the external field smoothly suppresses ρxx toward zero (vanishing above 10 T) while ρyx stays at h/e², confirming a single topological state with no phase transition [s:007].
5. **Scaling analysis:** The relation between σxy(0) and σxx(0) follows a power law σxy ∝ σxx^α, consistent with variable-range hopping (VRH) as the source of residual dissipative channels expected to vanish at zero temperature [s:008].

## 5. Concrete Walkthrough / Core Equation
The central identity of the quantum anomalous Hall effect is that the Hall conductance is quantized to σxy = e²/h, equivalently ρyx = h/e², when the Fermi level sits inside the magnetically induced topological gap and only one chiral edge channel is active [s:003][s:006]. We verify this numerically by computing the Hall resistance from the quantized conductance and confirming the von Klitzing resistance value. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Physical constants (CODATA values)
h = 6.62607015e-34   # Planck constant, J·s
e = 1.602176634e-19  # elementary charge, C

# Quantized Hall conductance for one chiral edge channel
sigma_xy = e**2 / h  # in siemens

# Corresponding Hall resistance
rho_yx = 1.0 / sigma_xy  # = h / e^2

# Von Klitzing resistance: h/e^2 ≈ 25812.807... ohms
R_K = h / e**2
print(f"h/e^2 = {R_K:.3f} ohms")

# Verify the quantization identity: rho_yx * sigma_xy = 1
assert np.isclose(rho_yx * sigma_xy, 1.0), "Quantization identity failed"

# Verify the resistance is close to the von Klitzing constant
assert np.isclose(R_K, 25812.80745, rtol=1e-6), "R_K check failed"

print(f"rho_yx = {rho_yx:.3f} ohms = h/e^2 ✓")
```

## 6. Verification & Where It Breaks
The QAH quantization was verified through multiple consistency checks: the zero-field Hall plateau at h/e² coincides with the charge neutral point, the longitudinal resistance dips simultaneously, and the scaling relation between σxy(0) and σxx(0) follows a power law consistent with variable-range hopping behavior expected for residual dissipative channels [s:006][s:008]. Applying a magnetic field smoothly drives ρxx to zero without any jump in ρyx, confirming a single topological state with no phase transition [s:007]. However, the effect is limited to temperatures below the Curie temperature of 15 K [s:013], and the sample mobilities are rather low (< 1000 cm²/(Vs)), meaning the residual longitudinal resistance (0.098 h/e² at zero field) reflects dissipative channels that have not yet been fully eliminated [s:008]. Complete vanishing of dissipation is expected only at zero temperature [s:007][s:008].
