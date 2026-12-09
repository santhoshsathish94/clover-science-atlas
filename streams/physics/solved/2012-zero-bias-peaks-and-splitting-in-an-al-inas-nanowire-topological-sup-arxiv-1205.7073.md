---
schema_version: '2.1'
id: ARXIV-1205.7073
kind: solved_problem
title: Zero-bias peaks and splitting in an Al–InAs nanowire topological superconductor as a signature
  of Majorana fermions
year: 2012
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ee51052734bc7a042f076530fe69f60b29cde14f515cfbfeb0abc6eb51393396
raw_observation:
  what_was_getting_in_the_way: A gold pedestal sitting directly under the aluminum superconductor in type
    I devices acted as a perfect electrostatic shield, so turning the global back-gate knob did nothing
    to the wire beneath the superconductor and the chemical potential there could never be pushed into
    the narrow topological window [s:016].
  what_changed: The authors built type II devices with no supporting pillar under the aluminum contact,
    so local gates could finally tune the chemical potential under the superconductor into the thin window
    where the Zeeman energy exceeds the induced gap but the chemical potential stays below the topological
    ceiling [s:011][s:009].
  what_moved: A zero-bias conductance peak appeared only inside a limited gate-voltage range, stayed pinned
    to zero energy, split above roughly 70 mT, and vanished when the field was rotated about 75 degrees
    away from the wire axis [s:019][s:028][s:030].
one_sentence_insight: Removing the gate-screening pedestal let a zero-bias peak appear, split, and die
  with field angle, marking Majorana end states.
the_trick: Delete the gold pillar under the superconducting contact so that local gates control the chemical
  potential in the proximitized segment, then park that chemical potential just barely inside the topological
  window rather than deep inside it. Sitting near the phase boundary makes the topological gap small,
  which stretches the Majorana wavefunctions until they overlap and split the peak in a way that is diagnostic.
  Then interrogate the peak along four independent axes at once — gate voltage, field magnitude, field
  angle, and temperature — because each trivial look-alike (Kondo, Andreev bound states, weak anti-localization)
  fails at least one of those tests.
counterfactual: 'Without a tunable chemical potential under the superconductor, the wire stays in the
  trivial phase and no zero-bias peak ever appeared in either type I device, so the experiment has nothing
  to explain [s:016][s:029]. Conversely, a peak alone proves nothing: it is the joint pattern of pinning,
  splitting, angular collapse, and thermal death that rules out the trivial impostors.'
enabling_conditions:
- Type II device geometry with no supporting pillar beneath the aluminum contact, so local gates reach
  the chemical potential under the superconductor [s:011]
- Stacking-fault-free wurtzite InAs nanowire (50-60 nm diameter) with strong spin-orbit coupling, suspended
  about 50 nm above the substrate [s:010]
- Room-temperature vacuum annealing for about 24 hours, raising conductance roughly twenty-fold before
  cooldown [s:012]
- Base electron temperature around 30 mK, cold enough that an 18 microvolt peak width is resolvable [s:019][s:027]
- Induced pairing gap large enough to exceed the achievable Zeeman energy, so the topological window is
  non-empty [s:009]
- Ability to rotate the field direction in the wire-spin-orbit plane, giving an independent handle on
  the topological gap [s:028]
problem_structure:
  objects: 'A one-dimensional semiconductor nanowire with strong spin-orbit coupling, a segment of it

    proximitized by a thin s-wave superconducting strip, electrostatic gates that set the local

    chemical potential, and an externally applied magnetic field whose magnitude and direction are

    both controllable. The measured object is the differential conductance as a function of bias

    voltage at the wire ends.'
  unknown: 'Whether a zero-bias conductance feature is a genuine Majorana bound state localized at the
    wire

    ends, or one of several trivial look-alikes, and if genuine, what its energy splitting, spatial

    extent, and parameter dependence are.'
  constraints: 'The topological phase occupies a narrow region requiring the Zeeman energy to exceed the
    induced

    gap while the chemical potential stays below the topological ceiling, so the window is thin and

    easily exited by disorder or parameter drift [s:009]. Temperature must stay well below the

    induced gap. Multiple distinct physical mechanisms produce zero-bias peaks, so the identification

    is confounded unless several control axes are varied simultaneously [s:014][s:031].'
  objective: 'Identify the topological phase boundary experimentally and certify the zero-bias feature
    as a

    Majorana end state by demonstrating zero-energy pinning, field-induced splitting consistent with

    finite Majorana overlap, angular collapse, and thermal smearing, while excluding trivial

    alternatives.'
  regime: 'Quasi-one-dimensional, proximitized semiconductor nanowire at millikelvin temperatures, with
    the

    induced gap and Zeeman energy of comparable magnitude (tens of microelectronvolts, tens of

    millitesla) and a wire length comparable to the Majorana overlap length.'
  invariants: 'The zero-bias peak stays pinned to the Fermi energy across a wide range of gate voltage,
    which is

    the signature of a state whose energy is protected rather than tuned. The peak height and width

    track electron temperature rather than gate settings, marking it as a thermal image of a

    zero-energy state. The peak exists only while the field has a component perpendicular to the

    spin-orbit effective field.'
failed_attempts:
- approach: Type I device architecture with a gold supporting pillar beneath the aluminum superconductor,
    relying on the global back-gate to tune the chemical potential
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The gold pillar fully screened the global back-gate voltage from the wire segment under
    the superconductor, so the chemical potential there was frozen and the wire never entered the topological
    phase; consequently no zero-bias peak was ever observed in either of two separate type I devices,
    and the experiment could not even reach the regime where the signature exists [s:016][s:029].
  span: s:016
- approach: Identifying Majorana states from a zero-bias conductance peak alone, without systematic multi-parameter
    control
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Several unrelated mechanisms — the Kondo effect, finite-energy Andreev bound states,
    and reflectionless scattering — all produce zero-bias conductance peaks, so a peak by itself carries
    no discriminating information and the true origin cannot be identified without varying chemical potential,
    field magnitude, field orientation, and temperature together [s:014][s:031].
  span: s:031
- approach: Operating deep inside the topological phase far from the phase boundary
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Deep in the phase the topological gap is large, so the Majorana wavefunctions are short
    and do not overlap; the resulting peak is unsplit and carries none of the finite-length information
    that would distinguish it from a trivial state, and small disorder or parameter drift can push the
    system out of the thin window entirely [s:009][s:021].
  span: s:009
operator_interface:
  requires:
  - A one-dimensional channel with strong spin-orbit coupling proximitized by an s-wave superconductor,
    yielding an effective spinless p-wave pairing
  - Independent electrostatic control of chemical potential in the proximitized region (local gate must
    reach under the superconductor)
  - In-plane magnetic field with tunable magnitude and orientation relative to the spin-orbit axis
  - Tunneling-spectroscopy readout (differential conductance vs. bias voltage) at sub-gap energy resolution
  produces:
  - A zero-bias conductance peak pinned to the Fermi energy, appearing only within a narrow chemical-potential
    window just above the topological transition, with characteristic splitting at higher fields and angular
    dependence consistent with Majorana wavefunction overlap
  - Discrimination criteria (energy pinning, angular dependence, temperature scaling, splitting behavior)
    separating the topological signature from trivial zero-bias conductance anomalies
  conflicts_with:
  - Device architecture that fully screens the gate from the proximitized region (no access to topological
    window)
  - Magnetic field oriented parallel to the spin-orbit effective field (topological gap cannot open)
  - Chemical potential driven far outside the narrow topological window (system reverts to trivial phase)
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Remove a structural screening barrier that blocks electrostatic access to a narrow parameter
    window, then use systematic multi-parameter sweeps (gate voltage, field magnitude, field angle, temperature)
    to isolate and fingerprint a boundary-localized spectral signature against trivial alternatives.

    '
  before_state: 'A one-dimensional quantum channel is proximitized by a pairing medium and subjected to
    an external field, but a structural element (a conducting pedestal) fully screens the electrostatic
    gate from the active region, leaving the chemical potential fixed at a value outside the topological
    window. No zero-energy spectral feature is observable.

    '
  obstacle: 'A device-architecture-induced gate-screening barrier prevents tuning the chemical potential
    into the narrow parameter window where the topological phase exists, making the target spectral signature
    experimentally inaccessible regardless of field strength.

    '
  transformation: '(1) Fabricate a variant device geometry that eliminates the screening element beneath
    the contact, restoring local-gate control of the chemical potential in the proximitized region. (2)
    Sweep gate voltage to locate the narrow window where the topological condition is satisfied. (3) Within
    that window, perform correlated sweeps of field magnitude, field orientation, and temperature, and
    compare the observed conductance features against numerical scattering simulations to fingerprint
    the boundary-localized state by its energy pinning, splitting, angular dependence, and thermal scaling.

    '
  invariant_exploited: 'The topological phase boundary is defined by a gap-closing condition in chemical
    potential at fixed field; the boundary-localized spectral state is pinned to zero energy by particle-hole
    symmetry of the effective BdG Hamiltonian and is insensitive to gate voltage within the topological
    window, unlike trivial subgap states whose energy shifts with chemical potential.

    '
  cost_paid: 'Device yield is reduced because removing the structural pillar compromises mechanical stability
    and reproducibility; the topological window is extremely narrow in gate voltage (requiring fine tuning);
    the observed peak height is far below the ideal quantized value due to thermal smearing and background
    conductance; trivial alternatives (Kondo, Andreev bound states) are suppressed but not fully excluded
    by the available measurements.

    '
  preconditions:
  - A one-dimensional channel with strong spin-orbit coupling and induced s-wave pairing exists
  - An external field can be applied in-plane with tunable magnitude and orientation relative to the spin-orbit
    axis
  - Local electrostatic gates can reach the proximitized region without full screening
  - Tunneling spectroscopy with sub-gap energy resolution (< induced gap) is available
  failure_modes:
  - If the structural screening cannot be removed (type I geometry), the chemical potential remains inaccessible
    and no topological signature appears
  - If the field is oriented parallel to the spin-orbit effective field, the topological gap cannot open
    and the boundary state vanishes
  - If temperature exceeds the topological gap energy scale, thermal smearing washes out the zero-energy
    peak
  - If disorder or parameter fluctuations push the chemical potential outside the narrow window, the system
    reverts to trivial phase
  - Trivial mechanisms (Kondo effect, accidental Andreev bound states) can mimic the zero-bias peak; definitive
    identification requires additional non-local or shot-noise measurements beyond the available observables
sources:
- id: ARXIV-1205.7073
  title: Zero-bias peaks and splitting in an Al–InAs nanowire topological superconductor as a signature
    of Majorana fermions
  url: https://doi.org/10.1038/nphys2479
solves:
- P-zero-bias-peaks-and-splitting-in-an-al-inas-nanowire-top
uses:
- proximity-induced-pairing-in-strong-soc-channel
- gate-tunable-chemical-potential-access
breaks_obstacle:
- missing-transport-readout-for-topological-phase
- gate-screening-by-device-architecture
depends_on: []
combines_with:
- ARXIV-1002.4033
provenance:
  memory_snapshot_sha: c23059944d7c
  domain_engineer:
    role: eng-04
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 63.33
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** In type I devices, a gold pedestal directly beneath the aluminum superconductor fully screened the global gate voltage, making it impossible to tune the chemical potential under the superconductor into the topological window [s:016].
- **What Changed:** The authors fabricated type II devices with no supporting pillar under the aluminum contact, enabling local gates to tune the chemical potential into the narrow topological window where $E_z > \Delta_{\text{ind}}$ but $\mu^2 < \Delta_{\text{ind}}^2 - E_z^2$ [s:011][s:009].
- **What Moved:** A zero-bias conductance peak appeared only in a limited gate-voltage range, stuck rigidly to zero energy, split at higher fields consistent with finite Majorana wavefunction overlap, and vanished when the field was rotated ~75° away from the wire axis [s:019][s:028][s:030].
- **One-Sentence Insight:** A zero-bias conductance peak pinned to the Fermi energy, appearing only within a narrow chemical-potential window just above the topological transition and splitting with field in a manner consistent with finite-length Majorana wavefunction overlap, constitutes strong evidence for Majorana bound states at the ends of a proximitized nanowire [s:002][s:030].
- **The Trick:** Gate-tune the chemical potential into the thin topological window by removing the screening pedestal, then track the ZBP's persistence, splitting, and angular dependence as fingerprints of Majorana physics rather than trivial Andreev or Kondo effects [s:016][s:029].
- **Counterfactual:** Without tunable chemical potential under the superconductor (type I devices), no ZBP was ever observed, confirming that access to the topological phase is the essential experimental prerequisite [s:016][s:029].

## 1. What Was the Problem?

Majorana fermions—quasiparticles that are their own antiparticles—were predicted to emerge at the ends of a one-dimensional spinless superconductor in the topological phase, but no definitive condensed-matter realization had been demonstrated [s:003][s:004]. The theoretical recipe requires a semiconductor nanowire with strong spin-orbit coupling, proximitized by a conventional s-wave superconductor, and subjected to a Zeeman field exceeding the induced pairing gap [s:007][s:008]. The expected signature is a sharp enhancement in the tunneling density of states and a $2e^2/h$ differential conductance at zero applied bias and $T = 0$, arising from Majorana end states [s:009]. The challenge was that the topological phase occupies a narrow region in parameter space—requiring simultaneous control of chemical potential, induced gap, and Zeeman energy—and that multiple trivial mechanisms (Kondo effect, Andreev bound states, reflectionless scattering) can also produce zero-bias peaks [s:014][s:031].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental obstacle was device architecture: in type I devices, a gold pillar directly beneath the aluminum superconductor screened the global back-gate, making it impossible to tune the chemical potential under the superconductor into the topological window [s:016]. Without this tuning knob, the wire remained in a trivial phase and no zero-bias peak was ever observed in two separate type I devices [s:029]. Even with tunable devices, distinguishing a genuine Majorana peak from trivial alternatives required systematic variation of multiple parameters—chemical potential, magnetic field magnitude and orientation, temperature—and comparison against numerical scattering simulations based on the Bogoliubov-de Gennes equations [s:013][s:014]. The topological phase condition $\mu^2 < \Delta_{\text{ind}}^2 - E_z^2$ defines a narrow window in chemical potential, and the Majorana states are expected to be robust only for parameters that keep the system within this window [s:009].

## 3. What Solution Worked

The authors fabricated type II nanowire devices where the central pillar beneath the aluminum contact was removed, allowing local gates (LG, RG) to tune the chemical potential under the superconductor [s:011]. They then performed systematic measurements of differential conductance as a function of bias voltage, local gate voltage, global gate voltage, magnetic field magnitude, field orientation, and temperature [s:017][s:018]. A zero-bias conductance peak was observed in device D4 at $V_{GG} = -18.3$ V, emerging at $B \sim 35$ mT and splitting above $B \sim 70$ mT, with peak height $\sim 0.1e^2/h$ and width $\sim 18$ μV consistent with an electron temperature of $\sim 30$ mK [s:019][s:020]. The peak appeared only within a limited gate-voltage range, was robustly pinned to zero energy, disappeared at $T \sim 100$ mK, and vanished when the field was rotated to $\sim 75°$ from the wire axis [s:027][s:028][s:030]. Numerical BdG scattering simulations with realistic parameters reproduced the qualitative behavior [s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Device fabrication:** Stacking-fault-free 50–60 nm diameter wurtzite InAs nanowires were grown by Au-assisted VLS MBE, suspended ~50 nm above an oxidized Si substrate, with a 100 nm thick Al strip contacting the center and local gates placed 80 nm from the superconductor edge [s:010][s:011].
2. **Surface cleaning:** Devices were vacuum-annealed at room temperature for ~24 hours, increasing conductance by ~20-fold before cooldown to 10 mK (electron temperature ~30 mK) [s:012].
3. **Gate tuning to topological window:** The local gate $V_{RG}$ controlled the chemical potential under the superconductor; the ZBP appeared only at sufficiently negative $V_{GG}$ (~−15 V to −18.5 V) where the wire entered the topological phase with $E_z > \Delta_{\text{ind}}$ [s:018][s:009].
4. **Field-dependent ZBP observation:** At $B = 0$, conductance showed a dip flanked by shoulders at $\sim 45$ μV (the induced gap $\Delta_{\text{ind}}$); at $B \sim 30$ mT the shoulders merged into a broad ZBP; at $B = 50$ mT a distinct peak of height $\sim 0.1e^2/h$ and width $\sim 18$ μV emerged; splitting appeared at higher and lower gate voltages [s:019][s:020].
5. **Splitting mechanism:** The ZBP split when the topological gap was small (near the phase boundary), causing large Majorana wavefunction extent and overlap; the splitting persisted as parallel peaks until the superconducting gap collapsed at $B \sim 100$ mT [s:021][s:024][s:026].
6. **Temperature dependence:** The ZBP height and width ($\sim 18$ μV at base temperature) tracked electron temperature and the peak disappeared at lattice temperature $T_l \sim 100$ mK, consistent with thermal smearing of a zero-energy state [s:027].
7. **Angular dependence:** Rotating the field in the wire–spin-orbit plane, the ZBP nearly disappeared at $\sim 75°$, consistent with the requirement that the Zeeman field be perpendicular to the spin-orbit effective field to open the topological gap [s:028].
8. **Elimination of trivial explanations:** Weak anti-localization was ruled out (single channel, field-angle dependence); conventional Kondo was ruled out (tuned beyond quantum dot regime, large capacitance, expected Zeeman splitting of Kondo peak); finite-energy Andreev bound states may be excluded by the robust zero-energy pinning and large g-factor argument [s:031].

## 5. Concrete Walkthrough / Core Equation

The paper gives the minimal gap at $p = 0$ as $E_g = \sqrt{\Delta_{\text{ind}}^2 + \mu^2 - 2E_z^2}$, which closes when $E_z^2 = \Delta_{\text{ind}}^2 + \mu^2$ [s:009]. The topological phase condition is $E_z > \Delta_{\text{ind}}$ and $\mu^2 < \Delta_{\text{ind}}^2 - E_z^2$, which requires $\Delta_{\text{ind}} > E_z$ for any solution to exist [s:009]. The paper also gives the gap at the Fermi momentum for $E_z \gg E_{so}, \Delta_{\text{ind}}, |\mu|$ as $E_g(p_F) = 4\Delta_{\text{ind}}\Delta/E_z$, which decreases with increasing $E_z$ [s:009]. We verify these algebraic identities with concrete numbers. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Gap at p=0: Eg(p=0) = sqrt(Delta_ind^2 + mu^2 - 2*Ez^2)  [s:009]
# Gap closes at p=0 when Ez^2 = Delta_ind^2 + mu^2
Delta_ind = 50.0  # ueV (induced gap, s:015)
mu = 0.0          # ueV (at Fermi level)
Ez_critical = np.sqrt(Delta_ind**2 + mu**2)  # = Delta_ind when mu=0
assert abs(Ez_critical - Delta_ind) < 1e-10, f"Ez_crit={Ez_critical}, expected {Delta_ind}"

# Topological window: mu^2 < Delta_ind^2 - Ez^2  [s:009]
# Requires Delta_ind > Ez for real mu_max
Ez = 35.0  # ueV (below Delta_ind=50)
mu_max = np.sqrt(Delta_ind**2 - Ez**2)  # = sqrt(2500-1225) = sqrt(1275)
assert abs(mu_max - np.sqrt(1275.0)) < 1e-10, f"mu_max={mu_max}"
assert mu_max > 0, "Topological window must be non-empty"

# Gap at p=0 with Ez=35, mu=0: Eg = sqrt(2500 + 0 - 2*1225) = sqrt(50)
Eg_p0 = np.sqrt(Delta_ind**2 + mu**2 - 2*Ez**2)
assert abs(Eg_p0 - np.sqrt(50.0)) < 1e-10, f"Eg(p=0)={Eg_p0}"

# Gap at p_F for Ez >> E_so, ind, |mu|: Eg(pF) = 4*Delta_ind*Delta/Ez [s:009]
Delta = 50.0  # ueV (superconducting gap, same scale as Delta_ind here)
Eg_pF = 4.0 * Delta_ind * Delta / Ez
assert abs(Eg_pF - 4.0*50.0*50.0/35.0) < 1e-10, f"Eg(pF)={Eg_pF}"

# Verify gap decreases with increasing Ez (paper states this) [s:009]
Eg_pF_40 = 4.0 * Delta_ind * Delta / 40.0
assert Eg_pF_40 < Eg_pF, "Gap at pF should decrease with increasing Ez"

print(f"Ez_critical(mu=0) = {Ez_critical:.1f} ueV")
print(f"mu_max(Ez=35) = {mu_max:.4f} ueV")
print(f"Eg(p=0, mu=0, Ez=35) = {Eg_p0:.4f} ueV")
print(f"Eg(pF, Ez=35) = {Eg_pF:.4f} ueV, Eg(pF, Ez=40) = {Eg_pF_40:.4f} ueV")
```

## 6. Verification & Where It Breaks

The ZBP evidence is strong but the authors explicitly state it does not provide a definite proof of a Majorana state [s:002]. Several observations support the Majorana interpretation: the peak is pinned to zero energy over a wide range of gate voltage, appears only above a threshold field consistent with the topological transition ($B \sim 35$ mT vs. expected $\sim 30$ mT for $g = 20$), splits in a manner consistent with finite Majorana overlap length ($\sim 160$ nm, close to the superconductor width $L = 150$ nm), disappears with temperature at $\sim 100$ mK, and vanishes when the field is rotated $\sim 75°$ from the wire axis [s:019][s:020][s:024][s:025][s:027][s:028]. However, the peak height ($\sim 0.1e^2/h$) is far below the expected $2e^2/h$ for a perfect Majorana resonance, attributable to temperature averaging, background conductance, or Majorana coupling [s:027]. The authors note that their experimental findings cannot rule out exotic scenarios such as orbital Kondo effects [s:031]. The splitting behavior at high field is attributed to the shrinking gap at the Fermi momentum $E_g(p_F)$ rather than the $p = 0$ gap, and the "sudden death" of the unsplit ZBP near $70$ mT coincides with the aluminum critical field [s:022][s:024]. Non-local Josephson and shot-noise experiments were suggested as future tests to distinguish Majorana from trivial origins [s:032].
