---
schema_version: '2.1'
id: PMC-6555805
kind: solved_problem
title: Over 16% efficiency organic photovoltaic cells enabled by a chlorinated acceptor
  with increased open-circuit voltages
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 91d62a278384959d961304d3eb83ea17458526f179dfbd9913ab7bb4b5bb3273
one_sentence_insight: Swapping fluorine for chlorine on a non-fullerene acceptor broadens
  absorption and raises current while unexpectedly boosting voltage by cutting non-radiative
  energy loss, yielding 16.5% efficiency.
the_trick: Chlorination of the BTP backbone narrows the bandgap and red-shifts absorption,
  which raises short-circuit current, but the expected LUMO downshift that should
  kill open-circuit voltage is more than offset by a 2.5× increase in electroluminescence
  quantum efficiency. This higher EQE_EL signals dramatically reduced non-radiative
  reorganization energy (ΔE₃ drops from 0.230 eV to 0.206 eV), so the voltage loss
  from the deeper LUMO is overcompensated by the suppressed non-radiative loss, producing
  a net 33 mV VOC gain alongside a 0.5 mA/cm² JSC gain.
counterfactual: Without the reduced non-radiative loss, the 100 meV LUMO downshift
  from chlorination would have dominated the energy-loss budget, driving VOC below
  the fluorinated counterpart's 0.834 V and yielding a lower overall PCE despite broader
  absorption — exactly what happened with the earlier IT-4Cl acceptor.
enabling_conditions:
- Chlorine's larger atomic radius strengthens intermolecular π–π packing, broadening
  film-state absorption by an additional 93 nm beyond the solution red-shift.
- The BTP axisymmetric backbone geometry preserves favorable dipole orientation (0.6882
  Debye) and low reorganization energy after chlorination, which is the root cause
  of reduced ΔE₃.
- The specific donor–acceptor pairing (PBDB-TF:BTP-4Cl at 1:1 ratio, 100 nm film,
  100 °C annealing) enables the morphology needed to realize both improved charge
  transport and low non-radiative loss simultaneously.
problem_structure:
  objects: Non-fullerene small-molecule electron acceptors (BTP-4F, BTP-4Cl) blended
    with a polymer donor (PBDB-TF) in a bulk-heterojunction thin film; molecular energy
    levels (HOMO, LUMO), optical absorption spectra, and device-level photovoltaic
    metrics (JSC, VOC, FF, PCE).
  unknown: The optimal halogen substitution pattern on the BTP acceptor core that
    simultaneously maximizes PCE by broadening absorption (raising JSC) without sacrificing
    VOC through excessive LUMO downshift or non-radiative voltage loss.
  constraints: Halogenation shifts both HOMO and LUMO downward, with LUMO shifting
    ~80 meV more than HOMO, which mechanically reduces the donor-HOMO-to-acceptor-LUMO
    offset that sets the VOC ceiling. Non-radiative loss ΔE₃ is coupled to molecular
    reorganization energy and cannot be independently tuned without changing the molecular
    scaffold.
  objective: Maximize power conversion efficiency (PCE) by jointly optimizing JSC
    (via broader absorption) and VOC (via minimized total energy loss ΔE = ΔE₁ + ΔE₂
    + ΔE₃), subject to the molecular design constraint that halogen choice shifts
    frontier orbital levels.
  regime: Small-molecule non-fullerene acceptor OPVs operating near 15–17% PCE, where
    absorption is already substantial but further spectral broadening trades off against
    voltage loss through LUMO energetics.
  invariants: The radiative loss components ΔE₁ (~0.263 eV) and ΔE₂ (~0.065–0.074
    eV) remain approximately constant across fluorinated and chlorinated variants;
    only the non-radiative component ΔE₃ varies significantly with halogen identity.
failed_attempts:
- approach: Direct chlorination of IT-series acceptors (IT-4F → IT-4Cl) to broaden
    absorption
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Replacing fluorine with chlorine in IT-4F to form IT-4Cl produced
    a 40 nm absorption red-shift and increased JSC, but the 100 meV LUMO downshift
    caused a VOC loss that outweighed the current gain, yielding no net PCE improvement
    — the chlorination benefit saturated because the voltage penalty grew superlinearly
    with the LUMO shift.
  span: s:006
- approach: Halogenation as a general bandgap-narrowing strategy assuming LUMO downshift
    is the dominant loss channel
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The established design rule treated LUMO downshift as the sole determinant
    of VOC loss, ignoring that non-radiative energy loss ΔE₃ — which depends on reorganization
    energy and is not directly observable from orbital energies alone — could independently
    compensate or dominate the voltage budget, making the net VOC outcome non-identifiable
    from LUMO position alone.
  span: s:028
operator_interface:
  requires:
  - A substitutable molecular scaffold with at least two competing substituent sites
    whose electronic effects on frontier-orbital energies are known to shift in opposite
    directions relative to a loss channel
  - A measurable radiative-recombination proxy (e.g., electroluminescence quantum
    efficiency) that can be used to decompose total energy loss into radiative and
    non-radiative additive components
  - A substituent pair where the heavier substituent broadens the absorption spectrum
    but is expected to downshift the acceptor level and thus reduce the thermodynamic
    voltage ceiling
  produces:
  - A molecular variant with simultaneously broadened absorption and reduced non-radiative
    loss, yielding net improvement in both current and voltage outputs relative to
    the lighter-substituent baseline
  - A quantified decomposition of total energy loss into radiative-above-gap, radiative-below-gap,
    and non-radiative additive terms, enabling targeted further optimization of the
    dominant loss channel
  conflicts_with:
  - When the substituent-induced reorganization-energy reduction is insufficient to
    compensate the frontier-orbital downshift, the voltage penalty dominates and net
    efficiency drops
  - When the molecular scaffold's dipole orientation or packing geometry does not
    support the steric and electronic effects of the heavier substituent, the loss-reduction
    mechanism fails to activate
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A targeted single-site substitution on a molecular scaffold is chosen
    such that the substituent simultaneously broadens the absorption spectrum (increasing
    current output) and reduces a dominant non-radiative loss channel (increasing
    voltage output), where the loss reduction more than compensates the expected thermodynamic
    penalty from the substituent''s electronic effect on frontier-orbital energies.

    '
  before_state: 'A molecular scaffold with a lighter substituent (e.g., fluorine)
    whose electronic structure yields a known trade-off: heavier substitution would
    broaden absorption but lower the acceptor energy level, reducing the maximum achievable
    voltage output.

    '
  obstacle: 'The substituent''s electronic effect on frontier-orbital energies monotonically
    lowers the thermodynamic voltage ceiling, so any gain in current from broader
    absorption is offset by voltage loss, yielding no net improvement in the target
    figure of merit.

    '
  transformation: 'Replace the lighter substituent with a heavier one that induces
    a secondary structural/electronic effect (reduced reorganization energy) which
    suppresses the dominant non-radiative loss channel by a magnitude exceeding the
    frontier-orbital downshift penalty, thereby inverting the expected trade-off.

    '
  invariant_exploited: 'Additive decomposition of total energy loss into independent
    radiative and non-radiative components, where the non-radiative component is logarithmically
    related to a measurable radiative-recombination efficiency — allowing one loss
    channel to be reduced without affecting the others.

    '
  cost_paid: 'The frontier-orbital downshift (~100 meV) is still incurred; the net
    gain depends on the non-radiative loss reduction (~24 meV) exceeding the effective
    voltage penalty after accounting for the radiative loss floor. The substitution
    also imposes formulation constraints (solvent choice, blend-ratio optimization)
    due to altered intermolecular packing.

    '
  preconditions:
  - The molecular scaffold must possess a substituent site where the heavier substituent's
    steric/electronic influence on molecular reorganization energy is significant
    enough to measurably reduce non-radiative recombination.
  - The radiative loss components (ΔE₁, ΔE₂) must remain approximately invariant under
    substitution so that the non-radiative reduction is the dominant driver of the
    net loss change.
  - A reliable experimental proxy for radiative recombination efficiency (e.g., EQE_EL)
    must be measurable to confirm the loss decomposition.
  failure_modes:
  - If the substituent does not significantly alter reorganization energy, the non-radiative
    loss remains unchanged and the frontier-orbital downshift dominates, reducing
    net efficiency.
  - If the scaffold's geometry or dipole orientation prevents the heavier substituent
    from inducing favorable packing or electronic coupling, the loss-reduction mechanism
    does not activate.
  - If radiative loss components increase under substitution (e.g., due to altered
    oscillator strength or bandgap narrowing), they may offset the non-radiative gain,
    canceling the net improvement.
sources:
- id: PMC-6555805
  title: Over 16% efficiency organic photovoltaic cells enabled by a chlorinated acceptor
    with increased open-circuit voltages
  url: https://doi.org/10.1038/s41467-019-10351-5
solves:
- P-over-16-efficiency-organic-photovoltaic-cells-enabled-by
uses:
- halogen-substitution-for-electronic-level-tuning
- non-radiative-loss-decomposition-via-electroluminescence
breaks_obstacle:
- voltage-loss-dominates-current-gain-in-substituted-acceptors
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bab1aa934ec6
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 61.38
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Replacing fluorine with chlorine on a non-fullerene acceptor broadens absorption and raises short-circuit current while unexpectedly increasing open-circuit voltage through reduced non-radiative energy loss, yielding a record 16.5% power conversion efficiency [s:002][s:007].
- **The Trick:** Chlorination enhances intramolecular charge transfer and narrows the bandgap for higher JSC, while the resulting lower reorganization energy in BTP-4Cl suppresses non-radiative voltage loss (ΔE₃ = 0.206 eV vs. 0.230 eV for BTP-4F), more than compensating the expected LUMO downshift [s:007][s:031].
- **Counterfactual:** Had the chlorinated acceptor retained the same non-radiative loss as its fluorinated counterpart, the 100 meV LUMO downshift would have dominated and VOC would have dropped, yielding a lower overall PCE despite the broader absorption [s:006][s:017].

## 1. What Was the Problem?
Organic photovoltaic cells had surpassed 15% power conversion efficiency, but further gains required broader optical absorption to capture more of the solar spectrum [s:004]. Halogenation of electron-accepting units is the most effective molecular design strategy for enhancing intramolecular charge transfer and reducing bandgaps in non-fullerene small molecular acceptors [s:005]. However, chlorination — which is easier to synthesize and more effective at enhancing charge transfer than fluorination — consistently produces downshifted LUMO levels that reduce open-circuit voltage in devices [s:006]. For example, replacing fluorine with chlorine in IT-4F to form IT-4Cl caused a 100 meV LUMO downshift and a 40 nm absorption red-shift, but the resulting device showed decreased overall PCE because the VOC sacrifice outweighed the JSC gain [s:006]. The central challenge was to broaden optical absorption via chlorination while maintaining or improving VOC in OPV cells [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The established molecular design rule states that halogenation lowers both HOMO and LUMO levels, with the LUMO more strongly affected — an 80 meV LUMO shift versus 50 meV HOMO shift when going from BTP-4F to BTP-4Cl [s:010]. This LUMO downshift directly reduces the energy offset between donor HOMO and acceptor LUMO that sets the maximum achievable VOC [s:010][s:017]. Prior chlorinated acceptors like IT-4Cl exhibited exactly this problem: increased JSC from broader absorption was offset by significant VOC loss, yielding no net PCE improvement [s:006]. The bottleneck was not absorption or charge transport but rather the non-radiative energy loss (ΔE₃), which had not been systematically addressed through molecular design [s:028][s:031]. Researchers lacked a strategy to simultaneously exploit chlorination's absorption-broadening benefit while mitigating its expected voltage penalty [s:006].

## 3. What Solution Worked
The authors synthesized BTP-4Cl by replacing the fluorine atoms of Y6 (renamed BTP-4F) with chlorine atoms [s:007][s:009]. The chlorinated acceptor showed a ~20 nm red-shift in optical absorption and a ~100 meV LUMO downshift, consistent with molecular design theory [s:007]. However, in devices blended with polymer donor PBDB-TF, BTP-4Cl unexpectedly delivered a higher VOC of 0.867 V compared to 0.834 V for BTP-4F [s:007][s:021]. The key enabling factor was a dramatically higher electroluminescence quantum efficiency (EQE_EL = 3.47 × 10⁻⁴ for BTP-4Cl vs. 1.40 × 10⁻⁴ for BTP-4F), indicating reduced non-radiative energy loss of ~24 meV [s:007][s:031]. This yielded simultaneously improved JSC (25.4 vs. 24.9 mA cm⁻²) and VOC, producing a record 16.5% PCE at 0.09 cm² and 15.3% at 1 cm² [s:020][s:021][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Chlorination broadens absorption:** BTP-4Cl's main absorption peak redshifts by 14 nm (746 nm vs. 732 nm for BTP-4F) in solution, with a larger 93 nm film-state redshift due to stronger intermolecular π–π packing from chlorine's larger atomic size [s:014].
2. **Molecular energy levels shift as predicted:** SWV measurements confirm BTP-4Cl has a HOMO downshifted by 30 meV and LUMO downshifted by 100 meV relative to BTP-4F, narrowing the electrochemical bandgap by 70 meV [s:015].
3. **Unexpected VOC increase occurs:** Despite the LUMO downshift, BTP-4Cl devices achieve VOC = 0.867 V versus 0.834 V for BTP-4F — a 33 mV increase [s:021].
4. **Reduced non-radiative loss explains the VOC gain:** The total energy loss ΔE drops from 0.573 eV (BTP-4F) to 0.533 eV (BTP-4Cl), with the non-radiative component ΔE₃ falling from 0.230 eV to 0.206 eV [s:027].
5. **Higher EQE_EL drives lower ΔE₃:** BTP-4Cl's EQE_EL of 3.47 × 10⁻⁴ is substantially higher than BTP-4F's 1.40 × 10⁻⁴, linked to lower reorganization energy in BTP-4Cl [s:031].
6. **Radiative losses remain similar:** Both devices show comparable ΔE₁ (~0.263 eV) and slightly lower ΔE₂ for BTP-4Cl (0.065 vs. 0.074 eV) [s:027][s:030].
7. **Charge transport improves:** Photo-CELIV mobility increases from 7.45 × 10⁻⁵ to 1.82 × 10⁻⁴ cm² V⁻¹ s⁻¹, and carrier lifetime extends from 1.5 µs to 2.4 µs, supporting higher JSC and FF [s:024].
8. **Device architecture:** Inverted ITO/ZnO/PBDB-TF:BTP-4X/MoO₃/Al with 1:1 donor:acceptor ratio, 100 ± 10 nm active layer, and 100 °C thermal annealing [s:034].

## 5. Concrete Walkthrough / Core Equation
The total energy loss ΔE in an OPV cell decomposes into three additive components: ΔE = ΔE₁ + ΔE₂ + ΔE₃, where ΔE₁ is radiative loss above the bandgap, ΔE₂ is radiative loss below the bandgap, and ΔE₃ is non-radiative loss [s:028]. The non-radiative loss ΔE₃ is calculated from the electroluminescence quantum efficiency (EQE_EL) via the relation ΔE₃ = −kT·ln(EQE_EL), where kT ≈ 0.02585 eV at room temperature [s:031]. We verify this identity using the reported EQE_EL values for both devices [d:toy_check].

```python
# [d:toy_check]
import numpy as np

kT = 0.02585  # eV, thermal voltage at 300 K

# Reported EQE_EL values from [s:031]
EQE_EL_BTP4F = 1.40e-4
EQE_EL_BTP4Cl = 3.47e-4

# Calculate non-radiative losses: dE3 = -kT * ln(EQE_EL)
dE3_BTP4F = -kT * np.log(EQE_EL_BTP4F)
dE3_BTP4Cl = -kT * np.log(EQE_EL_BTP4Cl)

# Verify against reported values: 0.230 eV and 0.206 eV [s:027]
assert abs(dE3_BTP4F - 0.230) < 0.005, f"Got {dE3_BTP4F:.3f}"
assert abs(dE3_BTP4Cl - 0.206) < 0.005, f"Got {dE3_BTP4Cl:.3f}"

# Verify total loss decomposition: dE = dE1 + dE2 + dE3 [s:027]
dE_BTP4Cl = 0.263 + 0.065 + dE3_BTP4Cl
assert abs(dE_BTP4Cl - 0.533) < 0.01, f"Got {dE_BTP4Cl:.3f}"
```
The computed ΔE₃ values of ~0.230 eV and ~0.206 eV match the paper's tabulated values, confirming the logarithmic relationship between EQE_EL and non-radiative voltage loss [d:toy_check].

## 6. Verification & Where It Breaks
The 16.5% PCE was certified by NIM (China) using a 0.807 cm² mask, recording 15.08% for the 1 cm² device, confirming reproducibility beyond the small-area champion cell [s:022]. Statistical analysis of 100 independent devices yielded an average PCE of 16.1% ± 0.2%, demonstrating robust fabrication reproducibility [s:020][s:021]. The EQE_EL advantage of BTP-4Cl over BTP-4F was observed not only in the PBDB-TF blend but also when blended with different polymer donors, suggesting the reduced non-radiative loss is an intrinsic molecular property [s:031]. However, the approach relies on the specific molecular architecture of the BTP backbone — the axisymmetric structure with its particular dipole orientation (0.6882 Debye for BTP-4Cl) may not generalize to all acceptor scaffolds [s:011]. The device also requires chlorobenzene processing solvent rather than chloroform due to film morphology issues, and the optimized donor:acceptor ratio shifts from 1:1.2 to 1:1, indicating formulation sensitivity [s:034]. The mechanism attributes lower ΔE₃ to reduced reorganization energy rather than solely to higher EQE_EL, meaning the full causal chain is not completely isolated [s:031].
